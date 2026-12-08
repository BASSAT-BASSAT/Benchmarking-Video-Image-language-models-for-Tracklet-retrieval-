#!/usr/bin/env python3
"""Rank PE blocks by how much val Rank-1 drops when each one is skipped.

Uses the public fine-tune val split only (never Alexandria / GroOT). For each
tower it then drops the least important blocks one by one, without retraining,
to show how much depth can go before recovery fine-tuning is needed.

Example::

    python scripts/prune_scan.py --checkpoint results/finetune/pe_b16_run_a/best.pt \\
        --val finetune_data/rstpreid/val.jsonl
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.finetune.checkpoint import load_finetuned_pe_state  # noqa: E402
from shawaf_vlm.finetune.data import merge_sources  # noqa: E402
from shawaf_vlm.finetune.prune import SkipBlocks, tower_blocks  # noqa: E402
from shawaf_vlm.finetune.train import BASE_CHECKPOINTS  # noqa: E402
from shawaf_vlm.finetune.val_retrieval import (  # noqa: E402
    encode_val_gallery,
    encode_val_queries,
    score_retrieval,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--val", nargs="+", type=Path, required=True)
    parser.add_argument("--base-key", default="pe_core_b16")
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--fit", default="native", help="native = stretched crops (best for fine-tuned PE-B)")
    parser.add_argument("--max-drop", type=int, default=8, help="Greedy depth cut per tower")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "prune" / "pe_b16_ft_scan.json")
    args = parser.parse_args()

    import open_clip

    from shawaf_vlm.models.frame_encoders import rebuild_preprocess

    base = BASE_CHECKPOINTS[args.base_key]
    model, preprocess = open_clip.create_model_from_pretrained(base)
    tokenizer = open_clip.get_tokenizer(base)
    preprocess = rebuild_preprocess(preprocess, args.image_size, args.fit)
    meta = load_finetuned_pe_state(args.checkpoint, model, strict=True)
    model = model.to(args.device).eval()
    samples = merge_sources(args.val)
    image_root = args.val[0].parent.parent
    print(f"checkpoint epoch {meta.get('epoch')} | val rows {len(samples)}", flush=True)

    def gallery():
        return encode_val_gallery(
            model, samples, image_root=image_root, preprocess=preprocess,
            device=args.device, batch_size=128, num_workers=0,
        )

    def queries():
        return encode_val_queries(model, tokenizer, samples, device=args.device, batch_size=128)

    g_base, g_pids = gallery()
    q_base, q_pids = queries()
    base_metrics = score_retrieval(q_base, q_pids, g_base, g_pids)
    print(f"full model: R1 {base_metrics['val_r1']:.2f} mAP {base_metrics['val_map']:.2f}", flush=True)

    report: dict = {"checkpoint": str(args.checkpoint), "fit": args.fit, "full": base_metrics, "towers": {}}
    for tower in ("vision", "text"):
        n = len(tower_blocks(model, tower))
        single = []
        for i in range(n):
            with SkipBlocks(model, tower, [i]):
                m = _score(tower, gallery, queries, g_base, g_pids, q_base, q_pids)
            single.append({"block": i, "r1": m["val_r1"], "map": m["val_map"],
                           "r1_drop": base_metrics["val_r1"] - m["val_r1"]})
            print(f"{tower} skip {i:2d}: R1 {m['val_r1']:6.2f} (drop {single[-1]['r1_drop']:+.2f})", flush=True)

        order = [row["block"] for row in sorted(single, key=lambda r: r["r1_drop"])]
        greedy = []
        for k in range(1, min(args.max_drop, n - 1) + 1):
            dropped = sorted(order[:k])
            with SkipBlocks(model, tower, dropped):
                m = _score(tower, gallery, queries, g_base, g_pids, q_base, q_pids)
                ms = _latency_ms(model, tokenizer, tower, args.device, args.image_size)
            greedy.append({"k": k, "dropped": dropped, "r1": m["val_r1"], "map": m["val_map"], "latency_ms": ms})
            print(f"{tower} drop {k} {dropped}: R1 {m['val_r1']:6.2f} mAP {m['val_map']:6.2f} | {ms:.2f} ms", flush=True)
        report["towers"][tower] = {
            "blocks": n,
            "full_latency_ms": _latency_ms(model, tokenizer, tower, args.device, args.image_size),
            "single_skip": single,
            "least_important_first": order,
            "greedy": greedy,
        }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"wrote {args.out}", flush=True)


def _score(tower, gallery, queries, g_base, g_pids, q_base, q_pids):
    if tower == "vision":
        g, _ = gallery()
        return score_retrieval(q_base, q_pids, g, g_pids)
    q, _ = queries()
    return score_retrieval(q, q_pids, g_base, g_pids)


@torch.no_grad()
def _latency_ms(model, tokenizer, tower: str, device: str, image_size: int, runs: int = 30) -> float:
    """Vision: ms per frame at batch 64. Text: ms per single query."""

    use_cuda = device.startswith("cuda")
    if tower == "vision":
        x = torch.randn(64, 3, image_size, image_size, device=device)
        fn = lambda: model.encode_image(x)  # noqa: E731
        per = 64
    else:
        tokens = tokenizer(["a woman in a black coat carrying a white cup"]).to(device)
        fn = lambda: model.encode_text(tokens)  # noqa: E731
        per = 1
    with torch.autocast("cuda", enabled=use_cuda):
        for _ in range(5):
            fn()
        if use_cuda:
            torch.cuda.synchronize()
        start = time.perf_counter()
        for _ in range(runs):
            fn()
        if use_cuda:
            torch.cuda.synchronize()
    return 1000.0 * (time.perf_counter() - start) / (runs * per)


if __name__ == "__main__":
    main()

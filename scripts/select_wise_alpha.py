#!/usr/bin/env python3
"""Pick the WiSE-FT alpha on validation only (protocol rule), for any fine-tuned family.

For every alpha in the protocol grid (``configs/protocol.json`` -> ``wise_ft.alphas``)
the zero-shot weights are blended with the fine-tuned checkpoint
(``base + alpha * (ft - base)``) and scored on the held-out val splits of the
fine-tune sources (RSTPReid val + TVPReid val, the val used for checkpoint
selection). Selection metric: mean of the per-source val Rank-1; ties -> larger
alpha. The full curve and the selected alpha are written to ``--out`` (JSON).
Test sets are never looked at here.

Example (existing PE-B A2)::

    python scripts/select_wise_alpha.py --family pe_core_b16 \\
        --checkpoint results/finetune/pe_b16_run_a2/best.pt \\
        --val finetune_data/rstpreid/val.jsonl finetune_data/tvpreid/val.jsonl \\
        --out results/finetune/wise_select_a2.json
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import protocol  # noqa: E402


def package_tvpreid_val(dest: Path) -> Path:
    """Download + package TVPReid *val* exactly as the fine-tune data prep does."""

    sys.path.insert(0, str(ROOT / "scripts"))
    import build_finetune_dataset as bfd

    jsonl = dest / "val.jsonl"
    if jsonl.is_file():
        return jsonl
    images = dest / "images"
    images.mkdir(parents=True, exist_ok=True)
    _, val_rows = bfd._package_tvpreid(images, bfd.TARGET_HEIGHT, None, splits=("val",))
    jsonl.write_text("".join(json.dumps(r) + "\n" for r in val_rows), encoding="utf-8")
    return jsonl


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--family", required=True, help="pe_core_b16 | mobileclip2_b | internvideo2")
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--val", nargs="+", type=Path, required=True, help="val.jsonl files (one per source)")
    parser.add_argument("--image-root", type=Path, default=None)
    parser.add_argument("--fit", default=None, help="default: the checkpoint's training fit, else the protocol's")
    parser.add_argument("--val-max-identities", type=int, default=1500)
    parser.add_argument("--alphas", type=float, nargs="*", default=None)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    import torch

    from shawaf_vlm.finetune import families
    from shawaf_vlm.finetune.checkpoint import load_finetuned_pe_state
    from shawaf_vlm.finetune.data import merge_sources
    from shawaf_vlm.finetune.train import FinetuneConfig, _build_base, clip_frames, resolve_family
    from shawaf_vlm.finetune.val_retrieval import subsample_val, val_retrieval_metrics

    payload = torch.load(args.checkpoint, map_location="cpu", weights_only=False)
    extra = payload.get("extra") or {}
    fit = args.fit or extra.get("fit") or protocol.load_protocol()["fit"]["mode"]
    config = FinetuneConfig(family=args.family, fit=fit, num_frames=extra.get("num_frames"))
    resolve_family(config)
    model, preprocess, tokenizer = _build_base(config)
    if extra.get("input_hw"):
        from shawaf_vlm.models.frame_encoders import enable_dynamic_img_size, rect_preprocess

        enable_dynamic_img_size(model)
        preprocess = rect_preprocess(preprocess, tuple(extra["input_hw"]))
    base_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
    device = args.device if torch.cuda.is_available() or not args.device.startswith("cuda") else "cpu"
    frames = clip_frames(config)

    sources = []
    for path in args.val:
        rows = subsample_val(merge_sources([path]), args.val_max_identities, seed=0)
        sources.append((path.parent.name, rows, args.image_root or path.parent))
    alphas = args.alphas or protocol.wise_alphas()
    curve = []
    for alpha in alphas:
        model.load_state_dict(base_state)
        load_finetuned_pe_state(args.checkpoint, model, strict=False, alpha=alpha)
        if not families.is_open_clip(config.base_key):
            families.attach_clip_api(model, frames)
        model.to(device).eval()
        row = {"alpha": alpha}
        t0 = time.perf_counter()
        for name, rows, root in sources:
            m = val_retrieval_metrics(model, tokenizer, rows, image_root=root, preprocess=preprocess, device=device,
                                      batch_size=args.batch_size, num_workers=0, num_frames=frames)
            row[f"{name}_val_r1"] = round(m["val_r1"], 3)
            row[f"{name}_val_map"] = round(m["val_map"], 3)
        row["mean_val_r1"] = round(sum(row[f"{n}_val_r1"] for n, _, _ in sources) / len(sources), 3)
        row["seconds"] = round(time.perf_counter() - t0, 1)
        curve.append(row)
        model.to("cpu")
        print(json.dumps(row), flush=True)
    selected = protocol.select_wise_alpha({r["alpha"]: r["mean_val_r1"] for r in curve})
    out = protocol.stamp({
        "family": config.base_key,
        "checkpoint": str(args.checkpoint),
        "fit": fit,
        "val_sources": [n for n, _, _ in sources],
        "val_identities": {n: len({r.person_id for r in rows}) for n, rows, _ in sources},
        "rule": protocol.load_protocol()["wise_ft"]["selection"],
        "curve": curve,
        "selected_alpha": selected,
    })
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"selected alpha = {selected} (mean val R1 {max(r['mean_val_r1'] for r in curve):.2f}) -> {args.out}")


if __name__ == "__main__":
    main()

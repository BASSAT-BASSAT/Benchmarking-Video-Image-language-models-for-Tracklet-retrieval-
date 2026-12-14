#!/usr/bin/env python3
"""Train a temporal head on frozen fine-tuned PE-B frame embeddings (TVPReid only).

Controlled test of temporal modelling: the backbone, frames, windows and text tower are
those of ``pe_core_b16_ft`` at the shipped WiSE alpha; only a small transformer over the
frames of each window is trained. The head starts as mean pooling (gate = 0), so the
untrained head equals the protocol baseline.

    python scripts/train_temporal_head.py --train data/tvpreid/train.jsonl \\
        --val data/tvpreid/val.jsonl --checkpoint best.pt --out results/temporal
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import torch  # noqa: E402

from shawaf_vlm import protocol  # noqa: E402
from shawaf_vlm.finetune.data import load_jsonl  # noqa: E402
from shawaf_vlm.temporal_head import (  # noqa: E402
    TemporalHead,
    multi_positive_nce,
    pad_windows,
    retrieval_r1,
    save_head,
    sequence_windows,
    set_seed,
)


def encode_split(encoder, jsonl: Path, window: int, stride: int, cache: Path):
    rows = [r for r in load_jsonl(jsonl) if r.source == "tvpreid"]
    if not rows:
        raise SystemExit(f"no TVPReid rows in {jsonl}")
    videos = sequence_windows(rows, window=window, stride=stride)
    if cache.is_file():
        blob = torch.load(cache, map_location="cpu", weights_only=False)
        print(f"features from cache {cache}", flush=True)
        return videos, blob["feats"], blob["frame_index"], blob["text"], blob["cap_index"]
    paths, keys = [], []
    for name, v in videos.items():
        for i, rel in enumerate(v["frames"]):
            paths.append(Path(v["base_dir"]) / rel)
            keys.append((name, i))
    unique, feats = encoder.encode_frames(paths)
    pos = {str(p): j for j, p in enumerate(unique)}
    frame_index = {k: pos[str(p)] for k, p in zip(keys, paths)}
    caps = sorted({c for v in videos.values() for c in v["captions"]})
    text = torch.from_numpy(encoder.encode_texts(caps, batch_size=256)).float()
    cap_index = {c: i for i, c in enumerate(caps)}
    feats = feats.float().cpu()
    torch.save({"feats": feats, "frame_index": frame_index, "text": text, "cap_index": cap_index}, cache)
    return videos, feats, frame_index, text, cap_index


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--train", type=Path, required=True)
    p.add_argument("--val", type=Path, required=True)
    p.add_argument("--checkpoint", type=Path, required=True, help="fine-tuned PE-B best.pt")
    p.add_argument("--alpha", type=float, default=None, help="WiSE alpha (default: protocol shipped alpha)")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--epochs", type=int, default=30)
    p.add_argument("--batch", type=int, default=256)
    p.add_argument("--lr", type=float, default=1e-4)
    p.add_argument("--weight-decay", type=float, default=0.05)
    p.add_argument("--layers", type=int, default=2)
    p.add_argument("--heads", type=int, default=8)
    p.add_argument("--patience", type=int, default=5)
    p.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--max-steps", type=int, default=None, help="smoke runs")
    args = p.parse_args()

    proto = protocol.load_protocol()
    gal = proto["gallery"]
    window, stride = int(gal["window"]), int(gal["stride"])
    alpha = args.alpha if args.alpha is not None else protocol.shipped_alpha()
    set_seed(args.seed)
    args.out.mkdir(parents=True, exist_ok=True)

    os.environ["SHAWAF_PE_B16_FT"] = str(args.checkpoint)
    os.environ["SHAWAF_FT_ALPHA"] = str(alpha)
    from shawaf_vlm.models.registry import build_encoder

    encoder = build_encoder("pe_core_b16_ft", device=args.device, fit=proto["fit"]["mode"])
    scale = float(encoder.model.logit_scale.exp().item())
    t0 = time.time()
    tr = encode_split(encoder, args.train, window, stride, args.out / "_cache_train.pt")
    va = encode_split(encoder, args.val, window, stride, args.out / "_cache_val.pt")
    encode_s = time.time() - t0
    del encoder
    if args.device.startswith("cuda"):
        torch.cuda.empty_cache()

    videos, feats, findex, text, cindex = tr
    dim = feats.shape[1]
    head = TemporalHead(dim, layers=args.layers, heads=args.heads, max_len=max(16, window)).to(args.device)
    items = [(name, w) for name, v in videos.items() for w in range(len(v["windows"]))]
    steps_per_epoch = math.ceil(len(items) / args.batch)
    total = args.epochs * steps_per_epoch if args.max_steps is None else min(args.max_steps, args.epochs * steps_per_epoch)
    # the scalar gate gets 10x the lr and no decay: it starts at 0 and decides how much temporal signal is used
    gate = [head.gate]
    rest = [p for n, p in head.named_parameters() if n != "gate"]
    opt = torch.optim.AdamW([{"params": rest, "weight_decay": args.weight_decay},
                             {"params": gate, "weight_decay": 0.0, "lr": 10 * args.lr}], lr=args.lr)
    warm = min(100, max(1, total // 10))
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: (s + 1) / warm if s < warm else 0.5 * (1 + math.cos(math.pi * min(1.0, (s - warm) / max(1, total - warm)))))

    def val(shuffle=False):
        head.eval()
        r = retrieval_r1(head, va[0], va[1], va[2], va[3], va[4], args.device, shuffle=shuffle, seed=args.seed)
        head.train()
        return r

    baseline = val()  # gate = 0: identical to mean pooling
    print(f"train videos {len(videos)} windows {len(items)} | val videos {len(va[0])} | dim {dim} | scale {scale:.1f}", flush=True)
    print(f"val R1 mean pooling (untrained head) = {baseline:.2f}", flush=True)
    rng = random.Random(args.seed)
    curve, best, best_epoch, bad, step = [], baseline, -1, 0, 0
    best_path = args.out / "temporal_head.pt"
    t1 = time.time()
    for epoch in range(args.epochs):
        rng.shuffle(items)
        run = 0.0
        for b in range(0, len(items), args.batch):
            chunk = items[b : b + args.batch]
            rows = [[findex[(n, i)] for i in videos[n]["windows"][w]] for n, w in chunk]
            x, m = pad_windows(rows, feats, args.device)
            caps = [rng.choice(videos[n]["captions"]) for n, _ in chunk]
            t = text[[cindex[c] for c in caps]].to(args.device)
            loss = multi_positive_nce(head(x, m), t, [n for n, _ in chunk], scale)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            sched.step()
            run += loss.item()
            step += 1
            if step >= total:
                break
        r1 = val()
        rec = {"epoch": epoch, "loss": round(run / max(1, steps_per_epoch), 4), "val_r1": round(r1, 2),
               "gate": round(float(head.gate), 4)}
        curve.append(rec)
        print(json.dumps(rec), flush=True)
        if r1 > best:
            best, best_epoch, bad = r1, epoch, 0
            save_head(head, best_path, val_r1=r1, epoch=epoch, alpha=alpha, backbone="pe_core_b16_ft")
        else:
            bad += 1
            if bad >= args.patience:
                break
        if step >= total:
            break
    if not best_path.is_file():  # never beat mean pooling: ship the untrained (= mean pooling) head
        save_head(TemporalHead(dim, layers=args.layers, heads=args.heads, max_len=max(16, window)), best_path,
                  val_r1=baseline, epoch=-1, alpha=alpha, backbone="pe_core_b16_ft")
    from shawaf_vlm.temporal_head import load_head

    head = load_head(best_path, device=args.device)
    report = {
        "kind": "temporal_head", "protocol_version": proto["version"], "backbone": "pe_core_b16_ft", "alpha": alpha,
        "window": window, "stride": stride, "train": "tvpreid train", "val": "tvpreid val",
        "config": {k: (str(v) if isinstance(v, Path) else v) for k, v in vars(args).items()},
        "train_videos": len(videos), "train_windows": len(items), "val_videos": len(va[0]),
        "val_r1_mean_pooling": round(baseline, 2), "val_r1_best": round(best, 2), "best_epoch": best_epoch,
        "val_r1_best_frames_shuffled": round(val(shuffle=True), 2), "gate": round(float(head.gate), 4),
        "curve": curve, "encode_s": round(encode_s, 1), "train_s": round(time.time() - t1, 1),
        "note": "best_epoch -1 = the head never beat mean pooling on val; the shipped head is then mean pooling",
    }
    (args.out / "temporal_training.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("val_r1_mean_pooling", "val_r1_best", "best_epoch",
                                            "val_r1_best_frames_shuffled", "gate")}), flush=True)


if __name__ == "__main__":
    main()

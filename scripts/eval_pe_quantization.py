#!/usr/bin/env python3
"""Quality gate: PE family FP16 vs INT8-PTQ on Alexandria + GroOT.

Uses ModelOpt fake-quant on the **vision** tower only (text stays FP16).
Calibration tensors from ``scripts/prepare_pe_calibration.py``.

Example::

    python scripts/eval_pe_quantization.py --models pe_core_b16 --datasets alexandria:all \\
      --precisions fp16,int8 --device cuda
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.eval_loop import evaluate_text_to_tracklet, evaluate_text_to_tracklet_windows  # noqa: E402
from shawaf_vlm.models.registry import build_encoder  # noqa: E402
from shawaf_vlm.optim.gpu_guard import assert_gpu_idle, wait_until_gpu_idle  # noqa: E402
from shawaf_vlm.optim.quantize import quantize_ptq  # noqa: E402
from shawaf_vlm.retrieval.datasets import load_splits  # noqa: E402
from shawaf_vlm.metrics import format_metrics  # noqa: E402

NATIVE_SIZE = {
    "pe_core_t16": 384,
    "pe_core_s16": 384,
    "pe_core_b16": 224,
    "pe_core_l14": 336,
}


def _calib_loader(calib_dir: Path, image_size: int, device: str, dtype: torch.dtype, limit: int = 500):
    tensor_dir = calib_dir / "tensors" / str(image_size)
    if not tensor_dir.is_dir():
        raise FileNotFoundError(f"missing calib tensors: {tensor_dir}")
    files = sorted(tensor_dir.glob("*.pt"))[:limit]

    def loader():
        for path in files:
            blob = torch.load(path, map_location="cpu", weights_only=False)
            yield blob["image"].unsqueeze(0).to(device=device, dtype=dtype)

    return loader()


def _apply_vision_ptq(encoder, *, precision: str, calib_dir: Path, image_size: int, device: str):
    print(f"  PTQ {precision} on vision ({image_size}px, calib={calib_dir})", flush=True)
    visual = encoder.model.visual
    visual.to(device)
    dtype = next(visual.parameters()).dtype
    quantized = quantize_ptq(
        visual,
        _calib_loader(calib_dir, image_size, device, dtype),
        precision=precision,
    )
    encoder.model.visual = quantized
    return encoder


def _eval_one(encoder, dataset: str, *, max_frames: int, batch_size: int, text_batch: int, device: str):
    splits = load_splits(dataset, download=False)
    # Locked protocol: 16-frame budget, sliding window 8/4 @ 8 fps, query_max.
    scored = evaluate_text_to_tracklet_windows(
        encoder=encoder,
        splits=splits,
        num_frames=8,
        stride=4,
        sample_fps=8.0,
        max_frames=max_frames,
        pools=("query_max",),
        batch_size=batch_size,
        text_batch_size=text_batch,
        junk_same_camera=False,
        hybrid_alpha=0.5,
        select="uniform",
        query_modes=("raw",),
    )
    metrics = scored["query_max"]
    return {
        "dataset": dataset,
        "n_query": len(splits.query),
        "n_gallery": len(splits.gallery),
        **{k: float(v) if isinstance(v, (int, float)) else v for k, v in metrics.items()},
    }


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--models", default="pe_core_b16")
    parser.add_argument("--precisions", default="fp16,int8")
    parser.add_argument("--datasets", default="alexandria:all,groot:combined")
    parser.add_argument("--calib", type=Path, default=ROOT / "results" / "optimization" / "calib")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "optimization" / "quality")
    parser.add_argument("--max-frames", type=int, default=16)
    parser.add_argument("--batch-size", type=int, default=4)
    parser.add_argument("--text-batch-size", type=int, default=32)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--fit", default="native")
    parser.add_argument("--wait-gpu", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--poll-seconds", type=float, default=30.0)
    args = parser.parse_args(argv)

    if str(args.device).startswith("cuda"):
        if args.wait_gpu:
            wait_until_gpu_idle(poll_seconds=args.poll_seconds)
        else:
            assert_gpu_idle()

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    precisions = [p.strip().lower() for p in args.precisions.split(",") if p.strip()]
    datasets = [d.strip() for d in args.datasets.split(",") if d.strip()]
    args.out.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    for model_key in models:
        image_size = NATIVE_SIZE.get(model_key, 224)
        for precision in precisions:
            print(f"==> {model_key} {precision}", flush=True)
            t0 = time.perf_counter()
            encoder = build_encoder(model_key, device=args.device, image_size=image_size, fit=args.fit)
            if precision in {"int8", "fp8"}:
                encoder = _apply_vision_ptq(
                    encoder,
                    precision=precision,
                    calib_dir=args.calib,
                    image_size=image_size,
                    device=args.device,
                )
            for dataset in datasets:
                print(f"  eval {dataset}", flush=True)
                try:
                    metrics = _eval_one(
                        encoder,
                        dataset,
                        max_frames=args.max_frames,
                        batch_size=args.batch_size,
                        text_batch=args.text_batch_size,
                        device=args.device,
                    )
                except Exception as exc:  # noqa: BLE001
                    metrics = {"dataset": dataset, "error": f"{type(exc).__name__}: {exc}"}
                    print(f"  FAILED {dataset}: {metrics['error']}", flush=True)
                row = {
                    "model_key": model_key,
                    "precision": precision,
                    "image_size": image_size,
                    "fit": args.fit,
                    "max_frames": args.max_frames,
                    "generated_at": datetime.now(timezone.utc).isoformat(),
                    "wall_s": round(time.perf_counter() - t0, 1),
                    **metrics,
                }
                rows.append(row)
                tag = f"{model_key}_{precision}_{dataset.replace(':', '_')}"
                (args.out / f"{tag}.json").write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")
                if "Rank-1" in metrics:
                    print(
                        f"  {dataset}: Rank-1={metrics.get('Rank-1')} mAP={metrics.get('mAP')}",
                        flush=True,
                    )
                    try:
                        print(format_metrics(metrics), flush=True)
                    except Exception:
                        pass
            del encoder
            if str(args.device).startswith("cuda"):
                torch.cuda.empty_cache()

    csv_path = args.out / "quality_summary.csv"
    if rows:
        keys = sorted({k for row in rows for k in row})
        with csv_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows)
    (args.out / "quality_summary.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {csv_path} n={len(rows)}", flush=True)


if __name__ == "__main__":
    main()

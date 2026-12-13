#!/usr/bin/env python3
"""Quality + deploy microbench for PE optimization artifacts.

Waits for an idle GPU by default. Writes CSV/JSON under ``--out``.

This script prefers TensorRT engines when ``vision.plan`` exists; otherwise it
falls back to the PyTorch registry encoder for the ``model_key`` in meta.json.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.models.registry import build_encoder  # noqa: E402
from shawaf_vlm.optim.gpu_guard import assert_gpu_idle, wait_until_gpu_idle  # noqa: E402

DEFAULT_DATASETS = (
    ("ood", "alexandria:all"),
    ("ood", "groot:combined"),
    ("in_domain", "rstpreid:test"),
)


def _nvml_power_watts() -> float | None:
    try:
        import pynvml

        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        return pynvml.nvmlDeviceGetPowerUsage(handle) / 1000.0
    except Exception:
        return None


def _microbench_vision(encoder, image_size: int, batches=(1, 16, 64), reps: int = 5) -> dict:
    import torch

    device = getattr(encoder, "device", "cuda")
    results = {}
    if hasattr(encoder, "vision"):
        forward = encoder.vision
    elif hasattr(encoder, "model"):
        def forward(x):
            return encoder.model.encode_image(x)
    else:
        return {"error": "no vision forward"}

    dtype = torch.float16 if str(device).startswith("cuda") else torch.float32
    try:
        param = next(encoder.model.parameters())
        dtype = param.dtype
        device = param.device
    except Exception:
        pass
    if str(device).startswith("cuda"):
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
    # Large native res (PE-L 336) OOMs at batch 64 on 8 GB laptops.
    if image_size >= 336:
        batches = tuple(b for b in batches if b <= 16) or (1, 8, 16)
    for batch in batches:
        try:
            x = torch.randn(batch, 3, image_size, image_size, device=device, dtype=dtype)
            for _ in range(2):
                _ = forward(x)
            if str(device).startswith("cuda"):
                torch.cuda.synchronize()
            times = []
            powers = []
            for _ in range(reps):
                if str(device).startswith("cuda"):
                    torch.cuda.synchronize()
                t0 = time.perf_counter()
                _ = forward(x)
                if str(device).startswith("cuda"):
                    torch.cuda.synchronize()
                times.append((time.perf_counter() - t0) * 1000.0 / batch)
                p = _nvml_power_watts()
                if p is not None:
                    powers.append(p)
            del x
            arr = np.asarray(times, dtype=np.float64)
            results[f"ms_per_frame_b{batch}_p50"] = float(np.percentile(arr, 50))
            results[f"ms_per_frame_b{batch}_p95"] = float(np.percentile(arr, 95))
            if powers:
                results[f"power_w_b{batch}_mean"] = float(np.mean(powers))
        except RuntimeError as exc:
            if "out of memory" in str(exc).lower():
                results[f"ms_per_frame_b{batch}_oom"] = True
                if str(device).startswith("cuda"):
                    torch.cuda.empty_cache()
                continue
            raise
    if str(device).startswith("cuda"):
        results["peak_allocated_mb"] = float(torch.cuda.max_memory_allocated() / (1024**2))
        results["peak_reserved_mb"] = float(torch.cuda.max_memory_reserved() / (1024**2))
        torch.cuda.empty_cache()
    return results


def _load_encoder(artifact: Path, device: str, wait_for_idle: bool):
    meta = json.loads((artifact / "meta.json").read_text(encoding="utf-8"))
    plan = artifact / "vision.plan"
    if plan.is_file():
        from shawaf_vlm.optim.trt_encoder import build_trt_encoder_from_artifact_dir

        enc = build_trt_encoder_from_artifact_dir(artifact, device=device, wait_for_idle=wait_for_idle)
        return enc, meta
    enc = build_encoder(meta["model_key"], device=device, image_size=int(meta.get("image_size") or 224))
    return enc, meta


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, default=ROOT / "results" / "optimization" / "artifacts")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "optimization" / "bench")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--reps", type=int, default=5)
    parser.add_argument("--skip-quality", action="store_true", help="Deploy microbench only")
    parser.add_argument("--wait-gpu", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--poll-seconds", type=float, default=30.0)
    parser.add_argument("--only", default="", help="Comma substring filter on artifact folder names")
    args = parser.parse_args(argv)

    if str(args.device).startswith("cuda"):
        if args.wait_gpu:
            wait_until_gpu_idle(poll_seconds=args.poll_seconds)
        else:
            assert_gpu_idle()

    args.out.mkdir(parents=True, exist_ok=True)
    filters = [f.strip() for f in args.only.split(",") if f.strip()]
    rows: list[dict] = []
    dirs = sorted(p for p in args.artifacts.iterdir() if p.is_dir() and (p / "meta.json").is_file())
    if filters:
        dirs = [d for d in dirs if any(f in d.name for f in filters)]

    for artifact in dirs:
        print(f"==> bench {artifact.name}", flush=True)
        encoder, meta = _load_encoder(artifact, args.device, wait_for_idle=False)
        image_size = int(meta.get("image_size", 224))
        try:
            deploy = _microbench_vision(encoder, image_size, reps=args.reps)
        finally:
            del encoder
            import gc

            gc.collect()
            try:
                import torch

                if str(args.device).startswith("cuda"):
                    torch.cuda.empty_cache()
            except Exception:
                pass
        row = {
            "artifact": artifact.name,
            "model_key": meta.get("model_key"),
            "precision": meta.get("precision"),
            "image_size": image_size,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            **deploy,
        }
        if not args.skip_quality:
            row["quality_note"] = (
                "run scripts/eval_finetuned.py / shawaf-vlm-eval with this encoder "
                "for full ID/OOD tables; wire-up left to registry once engines land"
            )
        rows.append(row)
        (args.out / f"{artifact.name}.json").write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")

    csv_path = args.out / "bench_summary.csv"
    if rows:
        keys = sorted({k for row in rows for k in row})
        with csv_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows)
    (args.out / "bench_summary.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {csv_path} n={len(rows)}", flush=True)


if __name__ == "__main__":
    main()

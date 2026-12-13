#!/usr/bin/env python3
"""Paired FP16 vs vision-INT8 deploy cost for official Run A2.

Same clip path as ``bench_deploy_cost.py`` (16 JPEG frames → encode_videos).
INT8 is ModelOpt SmoothQuant fake-quant on the vision tower only; text stays
FP16. This is not a TensorRT engine timing.
"""

from __future__ import annotations

import argparse
import gc
import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.models.registry import build_encoder  # noqa: E402
from shawaf_vlm.optim.quantize import quantize_ptq  # noqa: E402


def _calib(calib_dir: Path, image_size: int, device: str, dtype: torch.dtype, limit: int = 64):
    files = sorted((calib_dir / "tensors" / str(image_size)).glob("*.pt"))[:limit]
    if not files:
        raise FileNotFoundError(f"no calib tensors under {calib_dir / 'tensors' / str(image_size)}")

    def loader():
        for path in files:
            blob = torch.load(path, map_location="cpu", weights_only=False)
            yield blob["image"].unsqueeze(0).to(device=device, dtype=dtype)

    return loader()


def _weights_mb(encoder) -> float:
    model = encoder.model
    nbytes = sum(p.numel() * p.element_size() for p in model.parameters())
    return round(nbytes / (1024**2), 1)


def _bench(encoder, *, device: str, frames: int, reps: int, label: str, precision: str) -> dict:
    if device.startswith("cuda"):
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.synchronize()

    row = {
        "label": label,
        "precision": precision,
        "model": "pe_core_b16_ft",
        "fit": "native",
        "frames": frames,
        "reps": reps,
        "weights_mb": _weights_mb(encoder),
        "note": "ModelOpt fake-quant on vision; not TensorRT",
    }

    with tempfile.TemporaryDirectory(prefix="shawaf_a2q_") as tmp:
        root = Path(tmp)
        paths = []
        for i in range(frames):
            path = root / f"f{i:02d}.jpg"
            Image.fromarray(np.random.randint(0, 255, (256, 128, 3), dtype=np.uint8)).save(path, quality=90)
            paths.append(path)
        for _ in range(3):
            encoder.encode_videos([paths], batch_size=1)
        if device.startswith("cuda"):
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
        t0 = time.perf_counter()
        for _ in range(reps):
            encoder.encode_videos([paths], batch_size=1)
        if device.startswith("cuda"):
            torch.cuda.synchronize()
        elapsed = time.perf_counter() - t0

    row["ms_per_frame"] = round(1000 * elapsed / (reps * frames), 3)
    row["s_per_person"] = round(elapsed / reps, 4)
    if device.startswith("cuda"):
        row["peak_mb"] = round(torch.cuda.max_memory_allocated() / (1024**2), 1)
        row["reserved_mb"] = round(torch.cuda.max_memory_reserved() / (1024**2), 1)

    for _ in range(5):
        encoder.encode_texts(["a person in a black jacket walking left"], batch_size=1)
    if device.startswith("cuda"):
        torch.cuda.synchronize()
    t1 = time.perf_counter()
    n = 30
    for _ in range(n):
        encoder.encode_texts(["a person in a black jacket walking left"], batch_size=1)
    if device.startswith("cuda"):
        torch.cuda.synchronize()
    row["text_query_ms"] = round(1000 * (time.perf_counter() - t1) / n, 3)

    model = encoder.model
    if hasattr(model, "encode_image") and device.startswith("cuda"):
        dtype = next(model.parameters()).dtype
        size = 224
        for batch in (1, 16, 64):
            try:
                x = torch.randn(batch, 3, size, size, device=device, dtype=dtype)
                for _ in range(3):
                    model.encode_image(x)
                torch.cuda.synchronize()
                times = []
                for _ in range(reps):
                    torch.cuda.synchronize()
                    t2 = time.perf_counter()
                    model.encode_image(x)
                    torch.cuda.synchronize()
                    times.append((time.perf_counter() - t2) * 1000.0 / batch)
                row[f"gpu_ms_frame_b{batch}"] = round(float(np.median(times)), 3)
                del x
                torch.cuda.empty_cache()
            except RuntimeError as exc:
                if "out of memory" in str(exc).lower():
                    row[f"gpu_ms_frame_b{batch}"] = "oom"
                    torch.cuda.empty_cache()
                else:
                    raise
        row["peak_mb_after_batches"] = round(torch.cuda.max_memory_allocated() / (1024**2), 1)

    return row


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--frames", type=int, default=16)
    parser.add_argument("--reps", type=int, default=8)
    parser.add_argument(
        "--calib",
        type=Path,
        default=ROOT / "results" / "optimization" / "calib",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "results" / "optimization" / "quality" / "a2" / "quant_cost.json",
    )
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for precision in ("fp16", "int8"):
        print(f"==> A2 {precision}", flush=True)
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()
            torch.cuda.reset_peak_memory_stats()
        encoder = build_encoder("pe_core_b16_ft", device=args.device, fit="native")
        if precision == "int8":
            visual = encoder.model.visual
            visual.to(args.device)
            dtype = next(visual.parameters()).dtype
            print("  applying vision INT8 PTQ (64 calib crops)...", flush=True)
            encoder.model.visual = quantize_ptq(
                visual,
                _calib(args.calib, 224, args.device, dtype, limit=64),
                precision="int8",
            )
        row = _bench(
            encoder,
            device=args.device,
            frames=args.frames,
            reps=args.reps,
            label=f"PE-B Run A2 {precision.upper()}",
            precision=precision,
        )
        print(json.dumps(row), flush=True)
        rows.append(row)
        del encoder
        gc.collect()
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()

    payload = {
        "protocol": "encode_videos 16 JPEG 256x128, native fit, ModelOpt vision INT8 fake-quant",
        "rows": rows,
    }
    if len(rows) == 2:
        fp16, int8 = rows[0], rows[1]
        payload["delta"] = {
            "ms_per_frame": round(int8["ms_per_frame"] - fp16["ms_per_frame"], 3),
            "s_per_person": round(int8["s_per_person"] - fp16["s_per_person"], 4),
            "peak_mb": round(int8["peak_mb"] - fp16["peak_mb"], 1),
            "text_query_ms": round(int8["text_query_ms"] - fp16["text_query_ms"], 3),
            "gpu_ms_frame_b1": round(
                float(int8.get("gpu_ms_frame_b1", 0)) - float(fp16.get("gpu_ms_frame_b1", 0)), 3
            ),
            "gpu_ms_frame_b64": round(
                float(int8.get("gpu_ms_frame_b64", 0)) - float(fp16.get("gpu_ms_frame_b64", 0)), 3
            ),
        }
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.out}", flush=True)


if __name__ == "__main__":
    main()

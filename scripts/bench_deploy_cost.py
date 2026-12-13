#!/usr/bin/env python3
"""Peak VRAM and inference cost for the paper encoders, one model at a time.

Writes ``results/finetune/eval/deploy_cost.jsonl`` as each model finishes.
Fine-tuned PE-B rows read ``SHAWAF_PE_B16_FT`` from the job list, not the shell.
"""

from __future__ import annotations

import argparse
import gc
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# Paper models plus the PE sizes and the PE-B checkpoints we actually have.
JOBS = (
    {"key": "pe_core_t16", "label": "PE-T/16"},
    {"key": "pe_core_s16", "label": "PE-S/16"},
    {"key": "pe_core_b16", "label": "PE-B/16 frozen"},
    {"key": "pe_core_l14", "label": "PE-L/14 frozen"},
    {"key": "siglip2", "label": "SigLIP 2 So400m"},
    {"key": "internvideo2", "label": "InternVideo2 CLIP-S"},
    {"key": "irra", "label": "IRRA"},
    {"key": "embeddinggemma2", "label": "EmbeddingGemma 2", "optional": True},
    {
        "key": "pe_core_b16_ft",
        "label": "PE-B fine-tuned",
        "ckpt": "results/finetune/pe_b16_run_a2/best.pt",
    },
)


def _image_size(encoder) -> int:
    size = getattr(encoder, "image_size", None)
    if isinstance(size, (tuple, list)):
        return int(max(size))
    if isinstance(size, int) and size > 0:
        return size
    model = getattr(encoder, "model", None)
    visual = getattr(model, "visual", None)
    for obj in (visual, model):
        if obj is None:
            continue
        value = getattr(obj, "image_size", None)
        if isinstance(value, (tuple, list)):
            return int(max(value))
        if isinstance(value, int) and value > 0:
            return value
    return 224


def _weights_mb(encoder) -> float | None:
    model = getattr(encoder, "model", None)
    if model is None:
        return None
    nbytes = 0
    for param in model.parameters():
        nbytes += param.numel() * param.element_size()
    return round(nbytes / (1024**2), 1)


def _bench_one(job: dict, *, device: str, fit: str, frames: int, reps: int) -> dict:
    import numpy as np
    import torch
    from PIL import Image

    from shawaf_vlm.models.registry import build_encoder

    ckpt = job.get("ckpt")
    if ckpt:
        path = ROOT / ckpt
        if not path.is_file():
            if job.get("optional"):
                return {"label": job["label"], "model": job["key"], "skipped": "checkpoint missing"}
            raise FileNotFoundError(path)
        os.environ["SHAWAF_PE_B16_FT"] = str(path.resolve())

    if device.startswith("cuda"):
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()
    t_load = time.perf_counter()
    # fit=native only for PE / MobileCLIP; other towers break on pos-embed resize.
    key = job["key"]
    use_fit = key.startswith("pe_core") or key.startswith("mobileclip")
    encoder = build_encoder(key, device=device, fit=fit) if use_fit else build_encoder(key, device=device)
    if device.startswith("cuda"):
        torch.cuda.synchronize()
    load_s = round(time.perf_counter() - t_load, 2)
    image_size = _image_size(encoder)
    row = {
        "label": job["label"],
        "model": job["key"],
        "checkpoint": os.environ.get("SHAWAF_PE_B16_FT") if ckpt else None,
        "fit": fit,
        "image_size": image_size,
        "load_s": load_s,
        "weights_mb": _weights_mb(encoder),
    }

    # Real ingestion path: decode + preprocess + encode one 16-frame tracklet.
    import tempfile

    with tempfile.TemporaryDirectory(prefix="shawaf_cost_") as tmp:
        root = Path(tmp)
        paths = []
        for i in range(frames):
            path = root / f"f{i:02d}.jpg"
            Image.fromarray(np.random.randint(0, 255, (256, 128, 3), dtype=np.uint8)).save(path, quality=90)
            paths.append(path)
        for _ in range(2):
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

    # Text query, batch 1. Some video models have no text tower here.
    try:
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
    except Exception as exc:  # noqa: BLE001
        row["text_query_ms"] = None
        row["text_error"] = f"{type(exc).__name__}: {exc}"

    # Pure vision forward when the module exposes encode_image (no JPEG decode).
    model = getattr(encoder, "model", None)
    if model is not None and hasattr(model, "encode_image") and device.startswith("cuda"):
        dtype = next(model.parameters()).dtype
        batches = (1, 16) if image_size >= 336 else (1, 16, 64)
        for batch in batches:
            try:
                x = torch.randn(batch, 3, image_size, image_size, device=device, dtype=dtype)
                for _ in range(2):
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
            except RuntimeError as exc:
                if "out of memory" in str(exc).lower():
                    row[f"gpu_ms_frame_b{batch}"] = "oom"
                    torch.cuda.empty_cache()
                    continue
                raise
        row["peak_mb_after_batches"] = round(torch.cuda.max_memory_allocated() / (1024**2), 1)

    del encoder
    gc.collect()
    if device.startswith("cuda"):
        torch.cuda.empty_cache()
    return row


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--fit", default="native")
    parser.add_argument("--frames", type=int, default=16)
    parser.add_argument("--reps", type=int, default=5)
    parser.add_argument("--only", default="", help="Comma-separated label substrings")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "finetune" / "eval" / "deploy_cost.jsonl")
    args = parser.parse_args()
    filters = [part.strip().lower() for part in args.only.split(",") if part.strip()]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    jobs = [job for job in JOBS if not filters or any(f in job["label"].lower() for f in filters)]
    for job in jobs:
        print(f"==> {job['label']}", flush=True)
        try:
            row = _bench_one(job, device=args.device, fit=args.fit, frames=args.frames, reps=args.reps)
        except Exception as exc:  # noqa: BLE001
            row = {"label": job["label"], "model": job["key"], "error": f"{type(exc).__name__}: {exc}"}
            print(f"  FAILED {row['error']}", flush=True)
        print(json.dumps(row), flush=True)
        with args.out.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    main()

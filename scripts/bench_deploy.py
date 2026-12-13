#!/usr/bin/env python3
"""Deployment benchmark of the retrieval subsystem, one JSON per model.

Two scenarios (see docs/analysis/deployment.md):

* indexed footage search: text encode (batch 1) + vector search vs gallery size;
* live ingestion: visual encoding latency and throughput (clips/s, frames/s,
  tracklets/s under the protocol windowing).

Detection and tracking are not measured.

Example::

    python scripts/bench_deploy.py --models pe_core_s16 mobileclip2_b --device cuda --precision fp16

Writes ``results_public/analysis/deploy/<gpu_slug>/<model>.json``; then run
``scripts/summarize_deploy.py`` for the Markdown tables.
"""

from __future__ import annotations

import argparse
import gc
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

os.environ.setdefault("TQDM_DISABLE", "1")  # per-call progress bars would swamp the log and the timings

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import deploy_bench as db  # noqa: E402
from shawaf_vlm import protocol  # noqa: E402


def _ints(text: str) -> list[int]:
    return [int(float(x)) for x in text.split(",") if x.strip()]


def _git_commit() -> str | None:
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:  # noqa: BLE001
        return None


def _apply_precision(encoder, precision: str) -> dict:
    """fp16 is the encoders' default on CUDA. fp32 casts the weights (best effort)."""

    import torch

    model = getattr(encoder, "model", None)
    note = "encoder default (fp16 weights on CUDA)"
    if precision == "fp32" and isinstance(model, torch.nn.Module):
        model.float()
        note = ("weights cast to float32; encoders that wrap the forward in torch.autocast(fp16) "
                "still run matmuls in fp16, so fp32 is a best-effort upper bound on cost")
    dtype = None
    if isinstance(model, torch.nn.Module):
        try:
            dtype = str(next(model.parameters()).dtype).replace("torch.", "")
        except StopIteration:
            pass
    return {"requested": precision, "param_dtype": dtype, "note": note}


def _weights_mb(encoder) -> float | None:
    model = getattr(encoder, "model", None)
    if model is None or not hasattr(model, "parameters"):
        return None
    return round(sum(p.numel() * p.element_size() for p in model.parameters()) / 2**20, 1)


def bench_model(key: str, args, groups, windowing: dict, frames_source: str, hw: dict, search_cache: dict) -> dict:
    import numpy as np
    import torch

    from shawaf_vlm.models.registry import all_specs, build_encoder

    spec = all_specs().get(key)
    payload: dict = {
        "schema": db.SCHEMA,
        "model": key,
        "label": spec.label if spec else key,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "git_commit": _git_commit(),
        "protocol_version": protocol.protocol_version(),
        "gpu_slug": db.gpu_slug(hw.get("gpu")),
        "hardware": hw,
        "settings": {
            "precision": args.precision,
            "device": args.device,
            "frames_source": frames_source,
            "latency_warmup": args.warmup,
            "latency_reps": args.reps,
            "throughput_warmup": args.tput_warmup,
            "throughput_reps": args.tput_reps,
            "visual_batches_clips": args.batches,
            "text_batches": args.text_batches,
            "search_sizes": args.search_sizes,
            "search_queries": args.search_queries,
            "timing_method": db.TIMING_METHOD,
            "visual_path": "encoder.encode_videos on protocol windows of pre-letterboxed frames (file read + preprocess + forward + window pooling); letterbox padding done once before timing, as in the protocol",
            "batch_definition": "clips (8-frame windows) per encode_videos call, taken in protocol order so overlapping windows of one tracklet share decoded frames; frame-encoder microbatch set to batch x window frames",
        },
        "windowing": windowing,
        "errors": [],
    }

    db.reset_peak(args.device)
    t0 = time.perf_counter()
    encoder = build_encoder(key, device=args.device)  # native preprocessing; frames are pre-padded (protocol)
    if args.device.startswith("cuda"):
        torch.cuda.synchronize()
    load_s = time.perf_counter() - t0
    prec = _apply_precision(encoder, args.precision)
    payload["model_info"] = {
        "load_s": load_s,
        "load_note": "build_encoder wall time with weights already in the local cache when available",
        "weights_mb": _weights_mb(encoder),
        "precision": prec,
        "peak_vram_after_load": db.peak_mb(args.device),
    }
    print(f"  loaded in {load_s:.1f}s ({prec['param_dtype']})", flush=True)

    dim = None
    with torch.inference_mode():
        try:
            vec = encoder.encode_videos([list(groups[0][0])], batch_size=1)
            dim = int(np.asarray(vec).shape[-1])
        except Exception as exc:  # noqa: BLE001
            payload["errors"].append(f"visual: {type(exc).__name__}: {exc}"[:300])
        if dim is not None:
            try:
                payload["visual"] = db.bench_visual(
                    encoder, groups, device=args.device, batches=args.batches, warmup=args.warmup, reps=args.reps,
                    tput_warmup=args.tput_warmup, tput_reps=args.tput_reps,
                    windows_per_tracklet=windowing["mean_windows_per_tracklet"],
                )
            except Exception as exc:  # noqa: BLE001
                payload["errors"].append(f"visual bench: {type(exc).__name__}: {exc}"[:300])
        try:
            queries = db.synthetic_queries(256, seed=0)
            tdim = int(np.asarray(encoder.encode_texts(queries[:1], batch_size=1)).shape[-1])
            dim = dim or tdim
            payload["text"] = db.bench_text(encoder, queries, device=args.device, batches=args.text_batches, warmup=args.warmup, reps=args.reps, tput_reps=args.tput_reps)
            payload["text"]["queries"] = "synthetic templated person descriptions (no protocol instruction prefix)"
        except Exception as exc:  # noqa: BLE001
            payload["errors"].append(f"text: {type(exc).__name__}: {exc}"[:300])
    payload["model_info"]["embed_dim"] = dim

    del encoder
    gc.collect()
    if args.device.startswith("cuda"):
        torch.cuda.empty_cache()

    if dim:
        payload["storage"] = db.storage_table(dim, windowing["mean_windows_per_tracklet"])
        if args.search_sizes:
            if dim not in search_cache:
                search_cache[dim] = db.bench_search(
                    dim, args.search_sizes, device=args.device, precision=args.precision,
                    n_queries=args.search_queries, warmup=args.search_warmup,
                    ann_max_n=args.ann_max_n, qdrant_url=args.qdrant_url,
                    hnsw_ef_search=args.ef_search,
                )
            payload["search"] = search_cache[dim]
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--models", nargs="+", required=True)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--precision", choices=("fp16", "fp32"), default="fp16")
    parser.add_argument("--out", default="results_public/analysis/deploy/{gpu}/{model}.json",
                        help="Output path template; {gpu} and {model} are filled in")
    parser.add_argument("--frames", choices=("auto", "alexandria", "synthetic"), default="auto",
                        help="auto = real Alexandria crops when prepared, else synthetic letterboxed frames")
    parser.add_argument("--n-tracklets", type=int, default=48, help="Tracklets in the frame pool for visual timing")
    parser.add_argument("--batches", type=_ints, default=[1, 8, 32, 64], help="Visual batch sizes in clips")
    parser.add_argument("--text-batches", type=_ints, default=[1, 8, 64])
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--reps", type=int, default=30)
    parser.add_argument("--tput-warmup", type=int, default=2)
    parser.add_argument("--tput-reps", type=int, default=5)
    parser.add_argument("--search-sizes", type=_ints, default=[1000, 10000, 100000, 1000000])
    parser.add_argument("--search-queries", type=int, default=100)
    parser.add_argument("--search-warmup", type=int, default=5)
    parser.add_argument("--ann-max-n", type=int, default=1_000_000, help="Largest N for HNSW builds")
    parser.add_argument("--ef-search", type=int, default=64)
    parser.add_argument("--qdrant-url", default=os.environ.get("QDRANT_URL"),
                        help="Qdrant server for real HNSW timings (default $QDRANT_URL); local mode is exact only")
    args = parser.parse_args()

    import torch

    if args.device.startswith("cuda") and not torch.cuda.is_available():
        sys.exit("CUDA requested but not available")
    hw = db.hardware_info(args.device)
    settings = protocol.gallery_settings()

    pad_root = Path(tempfile.mkdtemp(prefix="shawaf_deploy_"))
    real = db.alexandria_tracklets() if args.frames in ("auto", "alexandria") else None
    if args.frames == "alexandria" and real is None:
        sys.exit("Alexandria is not prepared (scripts/prepare_alexandria.py)")
    if real is not None:
        crops, lengths = real
        windowing = db.windowing_stats(lengths, settings)
        pool = crops[: args.n_tracklets]
        frames_source = f"alexandria ({len(pool)} real tracklets, letterboxed)"
    else:
        windowing = db.windowing_stats(None, settings)
        pool = db.synthetic_tracklets(pad_root / "crops", args.n_tracklets, int(settings["max_frames"]))
        frames_source = f"synthetic ({len(pool)} tracklets of {settings['max_frames']} 256x128 JPEG crops, letterboxed)"
    groups = db.protocol_window_groups(pool, settings, pad_root / "pad")
    print(f"frames: {frames_source}; windows/tracklet = {windowing['mean_windows_per_tracklet']:.2f} ({windowing['source']})", flush=True)

    search_cache: dict = {}
    for key in args.models:
        print(f"==> {key}", flush=True)
        try:
            payload = bench_model(key, args, groups, windowing, frames_source, hw, search_cache)
        except Exception as exc:  # noqa: BLE001
            print(f"  FAILED {type(exc).__name__}: {exc}", flush=True)
            payload = {
                "schema": db.SCHEMA, "model": key, "gpu_slug": db.gpu_slug(hw.get("gpu")), "hardware": hw,
                "settings": {"precision": args.precision, "frames_source": frames_source},
                "windowing": windowing, "failed": f"{type(exc).__name__}: {exc}"[:500],
                "errors": [f"load/run failed: {type(exc).__name__}: {exc}"[:300]],
            }
            gc.collect()
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
        out = ROOT / args.out.format(gpu=payload["gpu_slug"], model=key)
        if args.precision != "fp16" and "{precision}" not in args.out:
            out = out.with_name(f"{out.stem}_{args.precision}{out.suffix}")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(payload, indent=1, default=str), encoding="utf-8")
        print(f"  wrote {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}", flush=True)


if __name__ == "__main__":
    main()

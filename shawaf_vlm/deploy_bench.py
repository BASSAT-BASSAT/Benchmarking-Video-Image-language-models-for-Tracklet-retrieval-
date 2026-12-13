"""Deployment cost of the retrieval subsystem, split into two scenarios.

* **Indexed footage search**: the gallery was encoded offline. A query costs one
  text encode plus a vector search over the gallery.
* **Live ingestion**: visual encoding throughput (clips/s, frames/s, tracklets/s)
  bounds how many tracked people can be indexed. Detection and tracking are not
  measured here.

The pure helpers (windowing math, storage math, latency statistics, recall and
the Markdown summary) need no GPU and are unit-tested. The measuring helpers
import torch / faiss / qdrant lazily. ``scripts/bench_deploy.py`` drives them.
"""

from __future__ import annotations

import math
import platform
import re
import time
from collections.abc import Callable, Iterable, Sequence
from pathlib import Path
from typing import Any

import numpy as np

SCHEMA = "shawaf-deploy-bench-1"
DTYPE_BYTES = {"fp32": 4, "fp16": 2, "int8": 1}
TIMING_METHOD = (
    "time.perf_counter around each call, torch.cuda.synchronize() before and after "
    "(CUDA devices); warm-up calls are discarded; statistics over the timed repetitions"
)

# ---------------------------------------------------------------------------
# Pure helpers
# ---------------------------------------------------------------------------


def gpu_slug(name: str | None) -> str:
    """``"NVIDIA GeForce RTX 5070 Laptop GPU"`` -> ``"rtx-5070-laptop"``; ``"Tesla T4"`` -> ``"tesla-t4"``."""

    if not name:
        return "cpu"
    text = re.sub(r"\b(nvidia|geforce|gpu)\b", " ", name.lower())
    slug = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return slug or "gpu"


def protocol_windows(n_frames: int, window: int, stride: int, max_frames: int) -> tuple[int, int]:
    """``(windows, unique_frames)`` the protocol encodes for a tracklet of ``n_frames`` crops.

    Uses the real ``sliding_windows`` on dummy paths, so it cannot drift from the
    evaluation code. Crop folders longer than ``max_frames`` are uniformly
    subsampled to ``max_frames`` first (``resolve_dense_frame_paths``).
    """

    from shawaf_vlm.sampling import sliding_windows

    if n_frames < 1:
        return 0, 0
    kept = min(int(n_frames), int(max_frames))
    paths = [Path(f"f{i:04d}.png") for i in range(kept)]
    windows = sliding_windows(paths, window=window, stride=stride)
    unique = len({str(p) for w in windows for p in w})
    return len(windows), unique


def windowing_stats(lengths: Iterable[int] | None, settings: dict[str, Any]) -> dict[str, Any]:
    """Windows and unique frames per tracklet under the protocol gallery settings.

    ``lengths`` are tracklet lengths in crops (real dataset). With ``None`` every
    tracklet is assumed to reach ``max_frames`` (the protocol's full-length case).
    """

    window, stride, max_frames = int(settings["window"]), int(settings["stride"]), int(settings["max_frames"])
    full_w, full_f = protocol_windows(max_frames, window, stride, max_frames)
    out: dict[str, Any] = {
        "window": window,
        "stride": stride,
        "max_frames": max_frames,
        "sample_fps": settings.get("sample_fps"),
        "full_length_windows": full_w,
        "full_length_frames": full_f,
    }
    lengths = [int(n) for n in (lengths or []) if int(n) > 0]
    if lengths:
        pairs = [protocol_windows(n, window, stride, max_frames) for n in lengths]
        out["source"] = "dataset"
        out["tracklets"] = len(lengths)
        out["mean_windows_per_tracklet"] = float(np.mean([p[0] for p in pairs]))
        out["mean_frames_per_tracklet"] = float(np.mean([p[1] for p in pairs]))
        out["mean_crops_per_tracklet"] = float(np.mean(lengths))
    else:
        out["source"] = "protocol_full_length"
        out["tracklets"] = None
        out["mean_windows_per_tracklet"] = float(full_w)
        out["mean_frames_per_tracklet"] = float(full_f)
    return out


def storage_table(dim: int, windows_per_tracklet: float) -> dict[str, Any]:
    """Bytes per tracklet and GB per 1M tracklets, per stored dtype.

    The protocol pool (query_max) keeps every window vector, so a tracklet costs
    ``dim x windows`` values. ``pooled`` is the one-vector-per-tracklet layout for
    comparison. Raw vectors only: index overhead (HNSW graph, ids, payload) is extra.
    """

    out: dict[str, Any] = {"dim": int(dim), "windows_per_tracklet": float(windows_per_tracklet), "per_window": {}, "pooled": {}}
    for name, nbytes in DTYPE_BYTES.items():
        per_window = float(dim) * float(windows_per_tracklet) * nbytes
        pooled = float(dim) * nbytes
        out["per_window"][name] = {"bytes_per_tracklet": per_window, "gb_per_1m_tracklets": per_window * 1e6 / 1e9}
        out["pooled"][name] = {"bytes_per_tracklet": pooled, "gb_per_1m_tracklets": pooled * 1e6 / 1e9}
    return out


def latency_stats(ms: Sequence[float]) -> dict[str, Any]:
    arr = np.asarray(list(ms), dtype=np.float64)
    if arr.size == 0:
        return {"n": 0}
    return {
        "n": int(arr.size),
        "median_ms": float(np.median(arr)),
        "p90_ms": float(np.percentile(arr, 90)),
        "mean_ms": float(arr.mean()),
        "min_ms": float(arr.min()),
    }


def recall_at_k(approx: np.ndarray, exact: np.ndarray, k: int = 10) -> float:
    """Mean fraction of the exact top-``k`` ids found in the approximate top-``k``."""

    approx = np.asarray(approx)[:, :k]
    exact = np.asarray(exact)[:, :k]
    hits = [len(set(a.tolist()) & set(e.tolist())) / float(k) for a, e in zip(approx, exact)]
    return float(np.mean(hits)) if hits else float("nan")


def clustered_embeddings(n: int, dim: int, seed: int = 0, centers: np.ndarray | None = None, chunk: int = 100_000) -> tuple[np.ndarray, np.ndarray]:
    """L2-normalised float32 vectors drawn around random cluster centres.

    Real embeddings are clustered, not uniform on the sphere; uniform data is the
    worst case for HNSW. Each vector is ``centre + noise`` with ``||noise|| ~ 1``
    (intra-cluster cosine ~0.7). Returns ``(vectors, centers)``.
    """

    rng = np.random.default_rng(seed)
    if centers is None:
        n_centers = max(16, n // 100)
        centers = rng.standard_normal((n_centers, dim)).astype(np.float32)
        centers /= np.linalg.norm(centers, axis=1, keepdims=True)
    out = np.empty((n, dim), dtype=np.float32)
    for start in range(0, n, chunk):
        end = min(n, start + chunk)
        idx = rng.integers(0, centers.shape[0], size=end - start)
        block = centers[idx] + rng.standard_normal((end - start, dim)).astype(np.float32) / math.sqrt(dim)
        block /= np.linalg.norm(block, axis=1, keepdims=True)
        out[start:end] = block
    return out, centers


def exact_topk_numpy(gallery: np.ndarray, queries: np.ndarray, k: int, chunk: int = 200_000) -> np.ndarray:
    """Exact inner-product top-k ids (sorted), chunked over the gallery to bound memory."""

    best_s = np.full((queries.shape[0], 0), -np.inf, dtype=np.float32)
    best_i = np.zeros((queries.shape[0], 0), dtype=np.int64)
    for start in range(0, gallery.shape[0], chunk):
        scores = queries @ gallery[start : start + chunk].T
        kk = min(k, scores.shape[1])
        part = np.argpartition(-scores, kk - 1, axis=1)[:, :kk]
        best_s = np.concatenate([best_s, np.take_along_axis(scores, part, axis=1)], axis=1)
        best_i = np.concatenate([best_i, part + start], axis=1)
        if best_s.shape[1] > k:
            keep = np.argpartition(-best_s, k - 1, axis=1)[:, :k]
            best_s = np.take_along_axis(best_s, keep, axis=1)
            best_i = np.take_along_axis(best_i, keep, axis=1)
    order = np.argsort(-best_s, axis=1)
    return np.take_along_axis(best_i, order, axis=1)


# ---------------------------------------------------------------------------
# Summary (pure)
# ---------------------------------------------------------------------------


def _fmt(value: Any, digits: int = 2) -> str:
    if value is None:
        return "-"
    if isinstance(value, str):
        return value
    if isinstance(value, float):
        if math.isnan(value):
            return "-"
        if abs(value) >= 1000:
            return f"{value:,.0f}"
        return f"{value:.{digits}f}"
    return str(value)


def _get(d: Any, *keys: str) -> Any:
    for key in keys:
        if not isinstance(d, dict) or key not in d:
            return None
        d = d[key]
    return d


def best_throughput(visual: dict[str, Any] | None) -> dict[str, Any] | None:
    rows = [r for r in (visual or {}).get("throughput", []) if r.get("status") == "ok"]
    if not rows:
        return None
    return max(rows, key=lambda r: r.get("clips_per_s") or 0.0)


def search_row(payload: dict[str, Any], n_vectors: int) -> dict[str, Any] | None:
    for row in _get(payload, "search", "gallery_sizes") or []:
        if int(row.get("n_vectors", -1)) == int(n_vectors):
            return row
    return None


def online_query_ms(payload: dict[str, Any], n_vectors: int, method: str) -> float | None:
    text = _get(payload, "text", "latency_b1", "median_ms")
    row = search_row(payload, n_vectors)
    search = _get(row, "methods", method, "latency", "median_ms") if row else None
    if text is None or search is None:
        return None
    return float(text) + float(search)


SEARCH_METHODS = (
    ("torch_exact", "exact GPU"),
    ("numpy_exact", "exact CPU"),
    ("faiss_hnsw", "HNSW"),
    ("faiss_hnsw_sq8", "HNSW+SQ8"),
    ("qdrant_hnsw", "Qdrant HNSW"),
    ("qdrant_hnsw_int8", "Qdrant HNSW+int8"),
    ("qdrant_local_memory", "Qdrant local (exact)"),
)


def build_summary(payloads: Sequence[dict[str, Any]]) -> str:
    """Markdown: one section per scenario (indexed search, live ingestion) plus storage."""

    payloads = sorted(payloads, key=lambda p: (str(p.get("gpu_slug")), str(p.get("model"))))
    lines: list[str] = ["# Deployment cost of the retrieval subsystem", ""]
    lines.append(
        "Generated by `scripts/summarize_deploy.py` from `results_public/analysis/deploy/<gpu>/<model>.json`. "
        "Detection and tracking are not measured; all numbers cover the retrieval subsystem only. "
        "See `docs/analysis/deployment.md`."
    )
    lines.append("")

    # Scenario A ----------------------------------------------------------------
    lines += ["## Scenario A: indexed footage search (online cost per query)", ""]
    lines.append(
        "Gallery vectors were encoded offline. Online cost = text encode (batch 1) + vector search. "
        "Search columns use N = 1e5 gallery vectors (window embeddings); `-` = not run."
    )
    lines.append("")
    lines.append("| GPU | Model | Precision | Dim | Text b1 p50 / p90 (ms) | Text q/s (best batch) | Exact GPU @1e5 (ms) | HNSW @1e5 (ms, R@10) | Online total @1e5 (ms) |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for p in payloads:
        lat = _get(p, "text", "latency_b1") or {}
        tput = [r for r in (_get(p, "text", "throughput") or []) if r.get("status") == "ok"]
        best_q = max((r.get("queries_per_s") or 0.0) for r in tput) if tput else None
        row = search_row(p, 100_000)
        gpu_ms = _get(row, "methods", "torch_exact", "latency", "median_ms") if row else None
        hnsw = _get(row, "methods", "faiss_hnsw") if row else None
        hnsw_txt = "-"
        if isinstance(hnsw, dict) and hnsw.get("status") == "ok":
            hnsw_txt = f"{_fmt(_get(hnsw, 'latency', 'median_ms'), 3)} ({_fmt(hnsw.get('recall_at_10'), 3)})"
        total = online_query_ms(p, 100_000, "torch_exact")
        lines.append(
            f"| {p.get('gpu_slug')} | {p.get('model')} | {_get(p, 'settings', 'precision')} | {_get(p, 'model_info', 'embed_dim')} "
            f"| {_fmt(lat.get('median_ms'))} / {_fmt(lat.get('p90_ms'))} | {_fmt(best_q, 1)} | {_fmt(gpu_ms, 3)} | {hnsw_txt} | {_fmt(total)} |"
        )
    lines.append("")

    # Search vs gallery size, one table per (gpu, dim): search cost depends only on dim.
    seen: set[tuple[str, int]] = set()
    for p in payloads:
        dim = _get(p, "model_info", "embed_dim")
        key = (str(p.get("gpu_slug")), int(dim or 0))
        if not dim or key in seen or not _get(p, "search", "gallery_sizes"):
            continue
        seen.add(key)
        lines.append(f"### Search latency vs gallery size ({key[0]}, dim {key[1]}, batch-1 query)")
        lines.append("")
        lines.append("Median ms per query; recall@10 vs exact search in brackets. N counts stored vectors; "
                     f"tracklets = N / {_fmt(_get(p, 'windowing', 'mean_windows_per_tracklet'))} windows per tracklet.")
        lines.append("")
        header = "| N vectors | " + " | ".join(label for _, label in SEARCH_METHODS) + " |"
        lines.append(header)
        lines.append("|---|" + "---|" * len(SEARCH_METHODS))
        for row in _get(p, "search", "gallery_sizes"):
            if row.get("status") != "ok":
                lines.append(f"| {int(row['n_vectors']):,} | " + " | ".join(["skipped"] * len(SEARCH_METHODS)) + " |")
                continue
            cells = []
            for method, _ in SEARCH_METHODS:
                m = _get(row, "methods", method)
                if not isinstance(m, dict) or m.get("status") != "ok":
                    cells.append("-")
                    continue
                txt = _fmt(_get(m, "latency", "median_ms"), 3)
                if m.get("recall_at_10") is not None and method not in ("numpy_exact",):
                    txt += f" ({_fmt(m['recall_at_10'], 3)})"
                cells.append(txt)
            lines.append(f"| {int(row['n_vectors']):,} | " + " | ".join(cells) + " |")
        lines.append("")

    lines += ["### Storage per tracklet (raw vectors, no index overhead)", ""]
    lines.append("| Model | Dim | Windows / tracklet | fp32 B | fp16 B | int8 B | GB / 1M tracklets fp32 / fp16 / int8 | Pooled (1 vec) GB / 1M fp16 |")
    lines.append("|---|---|---|---|---|---|---|---|")
    done: set[str] = set()
    for p in payloads:
        st = p.get("storage")
        if not st or p.get("model") in done:
            continue
        done.add(str(p.get("model")))
        pw = st["per_window"]
        lines.append(
            f"| {p.get('model')} | {st['dim']} | {_fmt(st['windows_per_tracklet'])} | {_fmt(pw['fp32']['bytes_per_tracklet'], 0)} "
            f"| {_fmt(pw['fp16']['bytes_per_tracklet'], 0)} | {_fmt(pw['int8']['bytes_per_tracklet'], 0)} "
            f"| {_fmt(pw['fp32']['gb_per_1m_tracklets'])} / {_fmt(pw['fp16']['gb_per_1m_tracklets'])} / {_fmt(pw['int8']['gb_per_1m_tracklets'])} "
            f"| {_fmt(st['pooled']['fp16']['gb_per_1m_tracklets'])} |"
        )
    lines.append("")

    # Scenario B ----------------------------------------------------------------
    lines += ["## Scenario B: live ingestion (visual encoding throughput)", ""]
    lines.append(
        "End-to-end visual path per call: read pre-letterboxed frames, preprocess, forward, window pooling. "
        "Tracklets/s = clips/s / windows per tracklet. Persons @ fps = frames/s / protocol sample_fps "
        "(an upper bound on concurrently tracked people, excluding detection and tracking)."
    )
    lines.append("")
    lines.append("| GPU | Model | Precision | Frames | Load (s) | Clip b1 p50 / p90 (ms) | Best batch | Clips/s | Frames/s | Tracklets/s | Persons @ fps | Peak VRAM (MB) | OOM batches |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for p in payloads:
        vis = p.get("visual") or {}
        lat = vis.get("clip_latency_b1") or {}
        best = best_throughput(vis) or {}
        oom = [str(r["batch"]) for r in vis.get("throughput", []) if r.get("status") == "oom"]
        fps = _get(p, "windowing", "sample_fps")
        persons = (best.get("frames_per_s") / float(fps)) if best.get("frames_per_s") and fps else None
        peaks = [r.get("peak_vram_mb") for r in vis.get("throughput", []) if r.get("peak_vram_mb")]
        lines.append(
            f"| {p.get('gpu_slug')} | {p.get('model')} | {_get(p, 'settings', 'precision')} | {_get(p, 'settings', 'frames_source')} "
            f"| {_fmt(_get(p, 'model_info', 'load_s'))} | {_fmt(lat.get('median_ms'))} / {_fmt(lat.get('p90_ms'))} "
            f"| {best.get('batch', '-')} | {_fmt(best.get('clips_per_s'), 1)} | {_fmt(best.get('frames_per_s'), 1)} "
            f"| {_fmt(best.get('tracklets_per_s'), 1)} | {_fmt(persons, 1)} | {_fmt(max(peaks) if peaks else None, 0)} | {', '.join(oom) or '-'} |"
        )
    lines.append("")
    errors = [(p.get("model"), e) for p in payloads for e in p.get("errors", [])]
    if errors:
        lines += ["## Errors and skips", ""]
        for model, err in errors:
            lines.append(f"- `{model}`: {err}")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Measurement helpers (lazy heavy imports)
# ---------------------------------------------------------------------------


def _sync_fn(device: str) -> Callable[[], None]:
    from shawaf_vlm.profiling import cuda_sync_for

    return cuda_sync_for(device) or (lambda: None)


def time_calls(fn: Callable[[int], Any], *, warmup: int, reps: int, sync: Callable[[], None]) -> list[float]:
    """Run ``fn(i)`` ``warmup`` times untimed, then ``reps`` times; return ms per call."""

    for i in range(warmup):
        fn(i)
    sync()
    out = []
    for i in range(reps):
        sync()
        t0 = time.perf_counter()
        fn(warmup + i)
        sync()
        out.append((time.perf_counter() - t0) * 1000.0)
    return out


def is_oom(exc: BaseException) -> bool:
    text = f"{type(exc).__name__}: {exc}".lower()
    return "out of memory" in text or "outofmemory" in text


def reset_peak(device: str) -> None:
    if str(device).startswith("cuda"):
        import torch

        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()


def peak_mb(device: str) -> dict[str, float] | None:
    if not str(device).startswith("cuda"):
        return None
    import torch

    return {
        "allocated_mb": round(torch.cuda.max_memory_allocated() / 2**20, 1),
        "reserved_mb": round(torch.cuda.max_memory_reserved() / 2**20, 1),
    }


def hardware_info(device: str) -> dict[str, Any]:
    info: dict[str, Any] = {
        "device": str(device),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu": platform.processor() or platform.machine(),
    }
    try:
        import psutil

        info["cpu_count_logical"] = psutil.cpu_count()
        info["ram_total_gb"] = round(psutil.virtual_memory().total / 1e9, 1)
    except ImportError:
        pass
    try:
        import torch

        info["torch"] = torch.__version__
        info["cuda_runtime"] = torch.version.cuda
        if str(device).startswith("cuda") and torch.cuda.is_available():
            idx = torch.device(device).index or 0
            props = torch.cuda.get_device_properties(idx)
            info["gpu"] = props.name
            info["gpu_total_mb"] = round(props.total_memory / 2**20)
            info["gpu_count_visible"] = torch.cuda.device_count()
            info["cudnn"] = torch.backends.cudnn.version()
    except ImportError:
        pass
    for mod in ("faiss", "qdrant_client", "open_clip", "transformers"):
        try:
            from importlib.metadata import version

            info[f"{mod}_version"] = version(mod.replace("_", "-") if mod != "faiss" else "faiss-cpu")
        except Exception:  # noqa: BLE001
            try:
                m = __import__(mod)
                info[f"{mod}_version"] = getattr(m, "__version__", "installed")
            except Exception:  # noqa: BLE001
                info[f"{mod}_version"] = None
    return info


def available_ram_bytes() -> int | None:
    try:
        import psutil

        return int(psutil.virtual_memory().available)
    except ImportError:
        return None


# ---- frames ---------------------------------------------------------------


def synthetic_tracklets(root: Path, n_tracklets: int, n_frames: int, size: tuple[int, int] = (256, 128), seed: int = 0) -> list[list[Path]]:
    """JPEG person-shaped crops (H x W = 256 x 128) with smooth structure plus noise."""

    from PIL import Image

    rng = np.random.default_rng(seed)
    h, w = size
    yy, xx = np.mgrid[0:h, 0:w]
    out = []
    for t in range(n_tracklets):
        base = rng.integers(0, 255, size=3)
        folder = root / f"track_{t:04d}"
        folder.mkdir(parents=True, exist_ok=True)
        paths = []
        for f in range(n_frames):
            img = np.empty((h, w, 3), dtype=np.float32)
            for c in range(3):
                img[..., c] = base[c] + 60 * np.sin((yy + 3 * f) / (9 + c)) + 40 * np.cos(xx / (7 + c))
            img += rng.normal(0, 12, size=img.shape)
            path = folder / f"crop_{f:06d}.jpg"
            Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path, quality=90)
            paths.append(path)
        out.append(paths)
    return out


def alexandria_tracklets() -> tuple[list[list[Path]], list[int]] | None:
    """Real Alexandria gallery crop lists and their lengths, or ``None`` when not prepared."""

    try:
        from shawaf_vlm.data.alexandria import alexandria_status, load_alexandria
    except ImportError:
        return None
    if alexandria_status() != "ready":
        return None
    splits = load_alexandria("all")
    crops = [[Path(p) for p in g.crop_paths] for g in splits.gallery if g.crop_paths]
    return crops, [len(c) for c in crops]


def protocol_window_groups(tracklets: Sequence[Sequence[Path]], settings: dict[str, Any], pad_cache: Path) -> list[list[list[Path]]]:
    """Per-tracklet protocol windows of pre-letterboxed frames (the evaluation path)."""

    from shawaf_vlm import protocol
    from shawaf_vlm.sampling import resolve_dense_frame_paths, sliding_windows

    groups = []
    for crops in tracklets:
        dense = resolve_dense_frame_paths(
            crops,
            sample_fps=float(settings.get("sample_fps", 8.0)),
            max_frames=int(settings["max_frames"]),
            select=str(settings.get("select", "uniform")),
        )
        windows = sliding_windows(dense, window=int(settings["window"]), stride=int(settings["stride"]))
        if windows:
            groups.append(protocol.apply_fit_to_windows(windows, pad_cache))
    return groups


# ---- visual / text ----------------------------------------------------------


def _set_microbatch(encoder: Any, frames: int) -> int | None:
    if hasattr(encoder, "frame_microbatch"):
        old = encoder.frame_microbatch
        encoder.frame_microbatch = max(int(frames), 1)
        return old
    return None


def bench_visual(
    encoder: Any,
    groups: Sequence[Sequence[Sequence[Path]]],
    *,
    device: str,
    batches: Sequence[int],
    warmup: int,
    reps: int,
    tput_warmup: int,
    tput_reps: int,
    windows_per_tracklet: float,
) -> dict[str, Any]:
    from shawaf_vlm.profiling import StageTimer

    sync = _sync_fn(device)
    clips = [list(w) for g in groups for w in g]  # protocol order: whole tracklets, overlapping windows
    # Batch-1 latency: one 8-frame clip per call, cycling the first window of each tracklet.
    singles = [list(g[0]) for g in groups]
    out: dict[str, Any] = {"clips_available": len(clips), "frames_per_clip": len(clips[0]) if clips else 0}
    old_mb = _set_microbatch(encoder, len(singles[0]))
    reset_peak(device)
    ms = time_calls(lambda i: encoder.encode_videos([singles[i % len(singles)]], batch_size=1), warmup=warmup, reps=reps, sync=sync)
    out["clip_latency_b1"] = {**latency_stats(ms), "peak_vram": peak_mb(device)}
    out["clip_latency_b1"]["ms_per_frame_median"] = out["clip_latency_b1"]["median_ms"] / max(len(singles[0]), 1)

    rows = []
    stop = False
    for b in batches:
        if stop:
            rows.append({"batch": int(b), "status": "skipped_after_oom"})
            continue
        if b > len(clips):
            rows.append({"batch": int(b), "status": "skipped_not_enough_clips"})
            continue
        # Several distinct call inputs so repeated calls do not reuse the same files.
        starts = list(range(0, max(len(clips) - b, 0) + 1, b)) or [0]
        calls = [clips[s : s + b] for s in starts]
        frames_per_call = [len({str(p) for c in call for p in c}) for call in calls]
        _set_microbatch(encoder, b * len(clips[0]))
        reset_peak(device)
        try:
            timer = StageTimer(sync=sync if str(device).startswith("cuda") else None)
            ms = time_calls(lambda i: encoder.encode_videos(calls[i % len(calls)], batch_size=b), warmup=tput_warmup, reps=0, sync=sync)
            encoder.stage_timer = timer
            timed: list[float] = []
            frames_done = 0
            for i in range(tput_reps):
                call = calls[i % len(calls)]
                sync()
                t0 = time.perf_counter()
                encoder.encode_videos(call, batch_size=b)
                sync()
                timed.append((time.perf_counter() - t0) * 1000.0)
                frames_done += frames_per_call[i % len(calls)]
            encoder.stage_timer = None
            total_s = sum(timed) / 1000.0
            clips_per_s = b * tput_reps / total_s
            stages = {k: round(v, 4) for k, v in timer.totals.items() if v > 0}
            rows.append({
                "batch": int(b),
                "status": "ok",
                "call_latency": latency_stats(timed),
                "unique_frames_per_call_mean": float(np.mean(frames_per_call)),
                "clips_per_s": clips_per_s,
                "frames_per_s": frames_done / total_s,
                "tracklets_per_s": clips_per_s / float(windows_per_tracklet),
                "ms_per_clip": 1000.0 / clips_per_s,
                "peak_vram_mb": (peak_mb(device) or {}).get("allocated_mb"),
                "peak_vram": peak_mb(device),
                "stages_s": stages,
            })
            del ms
        except Exception as exc:  # noqa: BLE001
            encoder.stage_timer = None
            if not is_oom(exc):
                rows.append({"batch": int(b), "status": "error", "error": f"{type(exc).__name__}: {exc}"[:300]})
                continue
            rows.append({"batch": int(b), "status": "oom"})
            reset_peak(device)
            stop = True
    if old_mb is not None:
        encoder.frame_microbatch = old_mb
    out["throughput"] = rows
    return out


QUERY_TEMPLATES = (
    "a {a} {g} wearing a {c1} {top} and {c2} {bottom}, walking {d}",
    "{g} in a {c1} {top} carrying a {bag}, moving {d}",
    "the {a} {g} with {c2} {bottom} and a {c1} {top} who is {act}",
)


def synthetic_queries(n: int, seed: int = 0) -> list[str]:
    rng = np.random.default_rng(seed)
    pick = lambda xs: xs[int(rng.integers(0, len(xs)))]  # noqa: E731
    words = {
        "a": ("young", "tall", "short", "older", "slim"),
        "g": ("man", "woman", "person", "boy", "girl"),
        "c1": ("black", "white", "red", "blue", "green", "grey", "yellow"),
        "c2": ("dark", "light", "black", "blue", "beige"),
        "top": ("jacket", "t-shirt", "hoodie", "coat", "shirt"),
        "bottom": ("jeans", "trousers", "skirt", "shorts"),
        "d": ("left", "right", "towards the camera", "away from the camera"),
        "bag": ("backpack", "handbag", "shopping bag", "suitcase"),
        "act": ("talking on the phone", "standing still", "running", "looking around"),
    }
    return [pick(QUERY_TEMPLATES).format(**{k: pick(v) for k, v in words.items()}) for _ in range(n)]


def bench_text(encoder: Any, queries: Sequence[str], *, device: str, batches: Sequence[int], warmup: int, reps: int, tput_reps: int) -> dict[str, Any]:
    sync = _sync_fn(device)
    out: dict[str, Any] = {}
    reset_peak(device)
    ms = time_calls(lambda i: encoder.encode_texts([queries[i % len(queries)]], batch_size=1), warmup=warmup, reps=reps, sync=sync)
    out["latency_b1"] = {**latency_stats(ms), "peak_vram": peak_mb(device)}
    rows = []
    for b in batches:
        reset_peak(device)
        batch = [queries[i % len(queries)] for i in range(b)]
        try:
            ms = time_calls(lambda i: encoder.encode_texts(batch, batch_size=b), warmup=2, reps=tput_reps, sync=sync)
            st = latency_stats(ms)
            rows.append({"batch": int(b), "status": "ok", "call_latency": st, "queries_per_s": b * 1000.0 / st["median_ms"], "peak_vram_mb": (peak_mb(device) or {}).get("allocated_mb")})
        except Exception as exc:  # noqa: BLE001
            rows.append({"batch": int(b), "status": "oom" if is_oom(exc) else "error", "error": f"{type(exc).__name__}: {exc}"[:300]})
            reset_peak(device)
    out["throughput"] = rows
    return out


# ---- search -------------------------------------------------------------------


def _qdrant_server(url: str | None) -> Any:
    if not url:
        return None
    try:
        from qdrant_client import QdrantClient

        client = QdrantClient(url=url, timeout=5)
        client.get_collections()
        return client
    except Exception:  # noqa: BLE001
        return None


def bench_search(
    dim: int,
    sizes: Sequence[int],
    *,
    device: str,
    precision: str,
    n_queries: int,
    warmup: int,
    k: int = 10,
    hnsw_m: int = 32,
    hnsw_ef_construction: int = 100,
    hnsw_ef_search: int = 64,
    ann_max_n: int = 1_000_000,
    qdrant_local_max_n: int = 10_000,
    qdrant_url: str | None = None,
    ram_factor: float = 3.0,
    seed: int = 0,
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    """Batch-1 query latency vs gallery size for exact and approximate search.

    Ground truth = exact fp32 inner product. Recall@k of every other method is
    measured against it on the same queries.
    """

    out: dict[str, Any] = {
        "dim": int(dim),
        "k": int(k),
        "n_queries": int(n_queries),
        "warmup": int(warmup),
        "data": "synthetic clustered L2-normalised vectors (centre + noise, ~0.7 intra-cluster cosine); queries drawn fresh from the same clusters",
        "hnsw": {"M": hnsw_m, "ef_construction": hnsw_ef_construction, "ef_search": hnsw_ef_search, "ann_max_n": ann_max_n},
        "gallery_sizes": [],
        "notes": [],
    }
    sync = _sync_fn(device)
    server = _qdrant_server(qdrant_url)
    if qdrant_url and server is None:
        out["notes"].append(f"Qdrant server at {qdrant_url} unreachable; Qdrant HNSW not measured.")
    for n in sizes:
        n = int(n)
        need = n * dim * 4
        avail = available_ram_bytes()
        row: dict[str, Any] = {"n_vectors": n, "methods": {}}
        if avail is not None and need * ram_factor > avail:
            row.update(status="skipped_ram", reason=f"needs ~{need * ram_factor / 1e9:.1f} GB free RAM ({ram_factor}x the {need / 1e9:.2f} GB matrix), {avail / 1e9:.1f} GB available")
            out["gallery_sizes"].append(row)
            log(f"  search N={n}: {row['reason']}")
            continue
        log(f"  search N={n:,} dim={dim}")
        gallery, centers = clustered_embeddings(n, dim, seed=seed)
        queries, _ = clustered_embeddings(n_queries, dim, seed=seed + 1, centers=centers)
        exact = exact_topk_numpy(gallery, queries, k)
        row["status"] = "ok"

        def numpy_one(i: int) -> None:
            q = queries[i % n_queries]
            s = gallery @ q
            np.argpartition(-s, k - 1)[:k]

        ms = time_calls(numpy_one, warmup=warmup, reps=n_queries, sync=lambda: None)
        row["methods"]["numpy_exact"] = {"status": "ok", "latency": latency_stats(ms), "recall_at_10": 1.0}

        if str(device).startswith("cuda"):
            import torch

            try:
                tdtype = torch.float16 if precision == "fp16" else torch.float32
                g = torch.from_numpy(gallery).to(device=device, dtype=tdtype)
                qs = torch.from_numpy(queries).to(device=device, dtype=tdtype)
                ids: list[np.ndarray] = [None] * n_queries  # type: ignore[list-item]

                def torch_one(i: int) -> None:
                    j = i % n_queries
                    top = torch.topk(g @ qs[j], k).indices
                    ids[j] = top.cpu().numpy()  # includes device->host copy, as a real query would

                ms = time_calls(torch_one, warmup=warmup, reps=n_queries, sync=sync)
                row["methods"]["torch_exact"] = {"status": "ok", "dtype": str(tdtype).replace("torch.", ""), "latency": latency_stats(ms), "recall_at_10": recall_at_k(np.stack(ids), exact, k)}
                del g, qs
                torch.cuda.empty_cache()
            except Exception as exc:  # noqa: BLE001
                row["methods"]["torch_exact"] = {"status": "oom" if is_oom(exc) else "error", "error": f"{type(exc).__name__}: {exc}"[:300]}

        # FAISS HNSW (in-process ANN, same algorithm family as Qdrant's index).
        if n > ann_max_n:
            row["methods"]["faiss_hnsw"] = {"status": "skipped", "reason": f"n > ann_max_n={ann_max_n}"}
        else:
            try:
                import faiss

                for name, make in (
                    ("faiss_hnsw", lambda: faiss.IndexHNSWFlat(dim, hnsw_m, faiss.METRIC_INNER_PRODUCT)),
                    ("faiss_hnsw_sq8", lambda: faiss.IndexHNSWSQ(dim, faiss.ScalarQuantizer.QT_8bit, hnsw_m, faiss.METRIC_INNER_PRODUCT)),
                ):
                    index = make()
                    index.hnsw.efConstruction = hnsw_ef_construction
                    t0 = time.perf_counter()
                    if not index.is_trained:
                        index.train(gallery[: min(n, 100_000)])
                    index.add(gallery)
                    build_s = time.perf_counter() - t0
                    index.hnsw.efSearch = hnsw_ef_search
                    found = np.zeros((n_queries, k), dtype=np.int64)

                    def faiss_one(i: int, index=index, found=found) -> None:
                        j = i % n_queries
                        _, I = index.search(queries[j : j + 1], k)
                        found[j] = I[0]

                    ms = time_calls(faiss_one, warmup=warmup, reps=n_queries, sync=lambda: None)
                    row["methods"][name] = {"status": "ok", "build_s": build_s, "latency": latency_stats(ms), "recall_at_10": recall_at_k(found, exact, k)}
                    del index
            except ImportError:
                row["methods"]["faiss_hnsw"] = {"status": "unavailable", "reason": "faiss not installed (pip install faiss-cpu)"}
            except Exception as exc:  # noqa: BLE001
                row["methods"]["faiss_hnsw"] = {"status": "error", "error": f"{type(exc).__name__}: {exc}"[:300]}

        # Qdrant: server = real HNSW (+ int8). Local in-memory mode is client-side numpy (exact).
        if server is not None and n <= ann_max_n:
            for name, quant in (("qdrant_hnsw", False), ("qdrant_hnsw_int8", True)):
                row["methods"][name] = _qdrant_bench(server, gallery, queries, exact, k=k, quant=quant, m=hnsw_m, ef_c=hnsw_ef_construction, ef=hnsw_ef_search, warmup=warmup)
        if n <= qdrant_local_max_n:
            row["methods"]["qdrant_local_memory"] = _qdrant_bench(None, gallery, queries, exact, k=k, quant=True, m=hnsw_m, ef_c=hnsw_ef_construction, ef=hnsw_ef_search, warmup=warmup)
        out["gallery_sizes"].append(row)
        del gallery, queries
    return out


def _qdrant_bench(server: Any, gallery: np.ndarray, queries: np.ndarray, exact: np.ndarray, *, k: int, quant: bool, m: int, ef_c: int, ef: int, warmup: int) -> dict[str, Any]:
    try:
        from qdrant_client import QdrantClient
        from qdrant_client.http import models as qm
    except ImportError:
        return {"status": "unavailable", "reason": "qdrant_client not installed"}
    try:
        client = server if server is not None else QdrantClient(location=":memory:")
        name = f"shawaf_deploy_bench_{gallery.shape[1]}_{'q' if quant else 'f'}"
        if client.collection_exists(name):
            client.delete_collection(name)
        qconf = qm.ScalarQuantization(scalar=qm.ScalarQuantizationConfig(type=qm.ScalarType.INT8, quantile=0.99, always_ram=True)) if quant else None
        client.create_collection(
            collection_name=name,
            vectors_config=qm.VectorParams(size=gallery.shape[1], distance=qm.Distance.DOT),
            hnsw_config=qm.HnswConfigDiff(m=m, ef_construct=ef_c),
            quantization_config=qconf,
        )
        t0 = time.perf_counter()
        step = 2048
        for s in range(0, gallery.shape[0], step):
            client.upsert(name, points=qm.Batch(ids=list(range(s, min(s + step, gallery.shape[0]))), vectors=gallery[s : s + step].tolist()), wait=True)
        if server is not None:  # wait for the optimizer to finish the HNSW graph
            while client.get_collection(name).status != qm.CollectionStatus.GREEN:
                time.sleep(0.5)
        build_s = time.perf_counter() - t0
        params = qm.SearchParams(hnsw_ef=ef, quantization=qm.QuantizationSearchParams(rescore=True, oversampling=2.0) if quant else None)
        n_q = queries.shape[0]
        found = np.zeros((n_q, k), dtype=np.int64)

        def one(i: int) -> None:
            j = i % n_q
            res = client.query_points(name, query=queries[j].tolist(), limit=k, search_params=params)
            ids = [int(p.id) for p in res.points]
            found[j, : len(ids)] = ids

        ms = time_calls(one, warmup=warmup, reps=n_q, sync=lambda: None)
        client.delete_collection(name)
        out = {"status": "ok", "build_s": build_s, "latency": latency_stats(ms), "recall_at_10": recall_at_k(found, exact, k), "quantization": "int8" if quant else None}
        if server is None:
            out["mode"] = "local :memory: (client-side exact numpy search; HNSW and quantization are not applied in local mode)"
        else:
            out["mode"] = "server (HNSW)"
        return out
    except Exception as exc:  # noqa: BLE001
        return {"status": "error", "error": f"{type(exc).__name__}: {exc}"[:300]}

#!/usr/bin/env python3
"""Evaluate one model on datasets under the frozen protocol (configs/protocol.json).

Zero-shot and fine-tuned models (and every WiSE-FT alpha) go through this same
script, so their numbers are comparable. Per dataset it writes one JSON with the
protocol version, the model / run identity, cost (ms/frame, peak MB, GPU name) and
metrics for every pool (``query_max`` is the protocol's; ``global_local`` and
``mean`` are labelled ablations):

- Alexandria: audited captions (caption_v2 only; ``data/alexandria/captions.csv``
  or ``--captions-file`` / ``$SHAWAF_ALEX_CAPTIONS``), tracklet- and person-level,
  plus the action-gap query sets ``v2_appearance`` / ``v2_action``.
- Every other set: ``tracklet`` = the standard protocol (positives = all gallery
  items with the query's person_id).

Next to each result JSON, ``<name>.ranks.json`` holds the per-query rank of the
first positive (protocol pool) for paired bootstrap / McNemar tests in
``scripts/build_leaderboard.py``. Existing result files are skipped (resumable)
unless ``--rerun``.

Examples::

    python scripts/eval_protocol.py --model pe_core_b16 --datasets alexandria:all groot:combined \\
        --out results_public/zero_shot/pe_core_b16
    SHAWAF_PE_B16_FT=best.pt python scripts/eval_protocol.py --model pe_core_b16_ft --alpha 0.5 \\
        --datasets alexandria:all --out results_public/pe_core_b16/run_a2
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import protocol  # noqa: E402
from shawaf_vlm.metrics import chunked_multi_positive_metrics, l2_normalize  # noqa: E402

# Text/video batch per model (memory only; results do not depend on it).
MODEL_BATCH = {"qwen3_vl_embed_2b": 1, "gme_qwen2_vl_2b": 1, "jina_clip_v2": 1, "embeddinggemma2": 1,
               "internvideo2": 2, "internvideo2_ft": 2, "internvideo2_s2_1b": 1, "internvideo2_clip_1b": 1}
FT_FAMILY = {"pe_core_b16_ft": "pe_core_b16", "pe_core_l14_ft": "pe_core_l14",
             "mobileclip2_b_ft": "mobileclip2_b", "internvideo2_ft": "internvideo2",
             "siglip2_b16_ft": "siglip2_b16", "pe_core_b16_ft_temporal": "pe_core_b16"}


def safe_name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", text).strip("_")


def result_path(out: Path, dataset: str, alpha: float | None, fit_label: str, variant: str = "") -> Path:
    name = safe_name(dataset)
    if alpha is not None:
        name += f"__a{alpha:.2f}"
    if fit_label != "protocol":
        name += f"__{fit_label}"
    if variant:
        name += f"__{safe_name(variant)}"
    return out / f"{name}.json"


def apply_compression(encoder, args) -> dict:
    """Depth pruning (drop blocks) and/or INT8 fake-quant of the vision tower, in place."""

    info: dict = {}
    if args.drop_vision or args.drop_text:
        from shawaf_vlm.finetune.prune import drop_blocks

        for tower, idx in (("vision", args.drop_vision), ("text", args.drop_text)):
            if idx:
                info[f"dropped_{tower}_blocks"] = drop_blocks(encoder.model, tower, idx)
    if args.quant_state:
        from shawaf_vlm.optim.quantize import restore_quant_state

        meta = restore_quant_state(encoder.model.visual, args.quant_state)
        info["quant"] = {**meta, "source": str(args.quant_state),
                         "note": "ModelOpt fake-quant vision tower restored from a QAT state (text FP16); accuracy only"}
    elif args.int8_fakequant:
        import torch

        from shawaf_vlm.optim.quantize import quantize_vision

        sys.path.insert(0, str(ROOT / "scripts"))
        from deploy_compress import calibration_batches

        batches = calibration_batches(args.int8_fakequant, encoder.preprocess, 256, 32)
        device = next(encoder.model.parameters()).device
        visual = encoder.model.visual
        dtype = next(visual.parameters()).dtype
        tensors = [torch.from_numpy(b).to(device=device, dtype=dtype) for b in batches]
        summary = quantize_vision(visual, args.quant_format, tensors)
        info["quant"] = {**summary, "source": "ptq", "calibration_images": int(sum(len(b) for b in batches))}
        if args.quant_format == "int8_sq":
            info["int8"] = ("ModelOpt INT8 fake-quant of the vision tower (text FP16), calibrated on fine-tune val "
                            "crops; accuracy only, its timing is NOT deploy speed")
    if args.ort_vision:
        from shawaf_vlm.optim.ort_vision import attach

        info["ort"] = attach(encoder, args.ort_vision, args.ort_precision, cache_dir=args.ort_cache)
    return info


def ranks_path(result: Path) -> Path:
    return result.with_name(result.stem + ".ranks.json")


def action_gap_sets(splits, version_splits):
    """Appearance-only and action-only query variants of the v2 captions (protocol action_gap)."""

    from dataclasses import replace

    from shawaf_vlm.action_split import action_query, split_caption
    from shawaf_vlm.data.tv_mars import TVMarsSplits

    app, act = [], []
    for q in version_splits.query:
        parts = split_caption(q.text)
        app.append(replace(q, text=parts.appearance or q.text))
        if parts.action:
            act.append(replace(q, text=action_query(parts.action)))
    return {
        "v2_appearance": TVMarsSplits(query=app, gallery=splits.gallery, source=f"{splits.source}#v2_appearance"),
        "v2_action": TVMarsSplits(query=act, gallery=splits.gallery, source=f"{splits.source}#v2_action"),
    }


def split_type(dataset: str) -> str:
    sets = protocol.load_protocol()["datasets"]
    for kind in ("ood", "in_domain", "general_video"):
        if dataset in sets.get(kind, []):
            return kind
    return "other"


def protocol_windows(gallery, pad_cache, fit: str = "protocol", max_frames: int | None = None,
                     select: str | None = None):
    """Protocol gallery: decode, sliding windows and fit for every tracklet.

    Returns ``(flat_windows, counts, gallery_pids)``; ``counts[i]`` = windows of tracklet ``i``.
    ``max_frames`` overrides the protocol cap and ``select`` the frame-picking strategy
    (uniform / quality / diverse; analysis ablations only; None = protocol).
    """

    from shawaf_vlm.eval_loop import _prepare_window_gallery

    g = protocol.load_protocol()["gallery"]
    groups, gpids, _ = _prepare_window_gallery(
        gallery, window=int(g["window"]), stride=int(g["stride"]), sample_fps=float(g["sample_fps"]),
        max_frames=int(g["max_frames"]) if max_frames is None else int(max_frames), select=str(g["select"]) if select is None else str(select),
    )
    flat, counts = [], []
    for windows in groups:
        counts.append(len(windows))
        flat.extend(windows)
    flat = protocol.apply_fit_to_windows(flat, pad_cache, None if fit == "protocol" else fit)
    return flat, counts, gpids


def query_sets(dataset: str, splits, captions_file=None):
    """Protocol query sets of one dataset -> ``(caption_sets, alexandria_caption_table_or_None)``.

    Alexandria: audited captions (``v2``) + action-gap sets; every other set: ``default``.
    """

    proto = protocol.load_protocol()
    caption_sets: dict[str, object] = {}
    table = None
    if dataset.startswith("alexandria"):
        from shawaf_vlm.data.alexandria_captions import apply_captions, load_caption_table

        table = load_caption_table(captions_file)
        for version in proto["alexandria_captions"]:
            caption_sets[version] = apply_captions(splits, table, version)
        if "v2" in caption_sets and proto.get("action_gap", {}).get("alexandria"):
            caption_sets.update(action_gap_sets(splits, caption_sets["v2"]))
    else:
        caption_sets["default"] = splits
    return caption_sets, table


def positive_levels(q_tracks, qpids, g_tracks, gpids, table):
    """Protocol positives per query -> ``(levels, keep)``.

    Alexandria (``table`` given): ``tracklet`` (own tracklet) and ``person`` (same real person).
    Otherwise ``tracklet`` = every gallery item with the query's person_id; queries without
    any gallery positive are dropped and ``keep`` lists the surviving query indices
    (``keep`` is None when nothing was dropped).
    """

    if table is not None:
        from shawaf_vlm.data.alexandria_captions import tracklet_and_person_positives

        return dict(zip(("tracklet", "person"), tracklet_and_person_positives(q_tracks, g_tracks, table))), None
    index: dict[int, set[int]] = {}
    for j, pid in enumerate(gpids):
        index.setdefault(int(pid), set()).add(j)
    levels = {"tracklet": [index.get(int(p), set()) for p in qpids]}
    keep = [i for i, pos in enumerate(levels["tracklet"]) if pos]
    if len(keep) == len(qpids):
        return levels, None
    return {"tracklet": [levels["tracklet"][i] for i in keep]}, keep


class _Grouped:
    """Window features of every gallery tracklet as one matrix + owner offsets."""

    def __init__(self, feats: np.ndarray, counts: list[int]) -> None:
        self.clips = l2_normalize(np.asarray(feats, dtype=np.float32))
        self.starts = np.concatenate([[0], np.cumsum(counts)[:-1]]).astype(np.int64)
        self.means = l2_normalize(np.stack([
            self.clips[s:s + c].mean(axis=0) for s, c in zip(self.starts, counts, strict=True)
        ]))

    def scores(self, text: np.ndarray, pool: str, alpha: float) -> np.ndarray:
        local = np.maximum.reduceat(text @ self.clips.T, self.starts, axis=1)
        if pool == "query_max":
            return local
        glob = text @ self.means.T
        if pool == "mean":
            return glob
        if pool == "global_local":
            return alpha * glob + (1.0 - alpha) * local
        raise ValueError(pool)


def _sync() -> None:
    try:
        import torch

        if torch.cuda.is_available():
            torch.cuda.synchronize()
    except Exception:
        pass


def _gpu() -> dict:
    try:
        import torch

        if torch.cuda.is_available():
            return {"gpu": torch.cuda.get_device_name(0), "torch": torch.__version__,
                    "cuda": torch.version.cuda, "gpu_count": torch.cuda.device_count()}
        return {"gpu": "cpu", "torch": torch.__version__}
    except Exception:
        return {"gpu": "unknown"}


def evaluate_dataset(encoder, model_key: str, dataset: str, args, run: dict) -> dict:
    import torch

    from shawaf_vlm.query_text import encode_queries
    from shawaf_vlm.retrieval.datasets import load_splits

    proto = protocol.load_protocol()
    splits = load_splits(dataset, download=args.download)
    t0 = time.perf_counter()
    flat, counts, gpids = protocol_windows(splits.gallery, args.pad_cache, args.fit)
    decode_s = time.perf_counter() - t0
    frames = len({str(p) for w in flat for p in w})
    batch = MODEL_BATCH.get(model_key, 8)
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()
    _sync()
    t1 = time.perf_counter()
    feats = np.asarray(encoder.encode_videos(flat, batch_size=batch), dtype=np.float32)
    _sync()
    encode_s = time.perf_counter() - t1
    peak = round(torch.cuda.max_memory_allocated() / 2**20, 1) if torch.cuda.is_available() else None
    grouped = _Grouped(feats, counts)
    g_tracks = [t.track_id for t in splits.gallery]
    if len(g_tracks) != len(counts):
        raise RuntimeError(f"{len(g_tracks) - len(counts)} gallery tracklets produced no frames")
    gpids = np.asarray(gpids)

    caption_sets, table = query_sets(dataset, splits, args.captions_file)

    pools = [proto["pool"], *proto.get("ablation_pools", [])]
    alpha_gl = float(proto.get("global_local_alpha", 0.5))
    boot = proto.get("bootstrap", {})
    n_boot, boot_seed = int(boot.get("resamples", 2000)), int(boot.get("seed", 0))
    results: dict[str, dict] = {}
    ranks: dict[str, dict] = {}
    text_s = 0.0
    for name, sp in caption_sets.items():
        texts = [q.text for q in sp.query]
        t2 = time.perf_counter()
        text = l2_normalize(np.asarray(
            encode_queries(encoder, texts, proto["query_mode"], batch_size=max(batch, 32) if batch > 1 else 1),
            dtype=np.float32))
        _sync()
        text_s += time.perf_counter() - t2
        q_tracks = [q.track_id for q in sp.query]
        qids = [f"{i}:{t}" for i, t in enumerate(q_tracks)]
        qpids = np.asarray([int(q.person_id) for q in sp.query])
        levels, keep = positive_levels(q_tracks, qpids, g_tracks, gpids, table)
        if keep is not None:
            print(f"{dataset}: {len(qpids) - len(keep)} queries without a gallery positive dropped", flush=True)
            text = text[keep]
            qids = [qids[i] for i in keep]
        per_pool = {}
        for pool in pools:
            per_pool[pool] = {}
            for level, positives in levels.items():
                if pool == proto["pool"]:
                    summary, first = chunked_multi_positive_metrics(
                        lambda a, b, pool=pool: grouped.scores(text[a:b], pool, alpha_gl), positives,
                        bootstrap=n_boot, seed=boot_seed, return_first=True,
                    )
                    ranks.setdefault(name, {"query_ids": qids})[level] = first.tolist()
                else:
                    summary = chunked_multi_positive_metrics(
                        lambda a, b, pool=pool: grouped.scores(text[a:b], pool, alpha_gl), positives)
                per_pool[pool][level] = summary
        results[name] = per_pool

    out = {
        **run,
        "dataset": dataset,
        "split_type": split_type(dataset),
        "fit_applied": "letterbox (pre-padded frames)" if args.fit == "protocol" else f"{args.fit} (ablation)",
        "num_queries": {k: len(v.query) for k, v in caption_sets.items()},
        "num_gallery": len(g_tracks),
        "num_clips": len(flat),
        "s_per_tracklet": round(encode_s / max(len(g_tracks), 1), 4),
        "frames": frames,
        "decode_s": round(decode_s, 2),
        "encode_s": round(encode_s, 2),
        "text_s": round(text_s, 2),
        "text_ms_per_query": round(1000.0 * text_s / max(sum(len(v.query) for v in caption_sets.values()), 1), 3),
        "ms_per_frame": round(1000.0 * encode_s / max(frames, 1), 3),
        "peak_mem_mb": peak,
        **_gpu(),
        "host": platform.node(),
        "results": results,
        "_ranks": ranks,
    }
    return protocol.stamp(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True)
    parser.add_argument("--datasets", nargs="+", default=None,
                        help="default: protocol OOD + in-domain sets (general_video only when listed)")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--alpha", type=float, default=None, help="WiSE-FT alpha for *_ft models (sets SHAWAF_FT_ALPHA)")
    parser.add_argument("--run-id", default=None, help="fine-tune run id recorded in the JSON")
    parser.add_argument("--fit", default="protocol", choices=("protocol", "native"),
                        help="protocol = letterbox pre-padded frames; native = labelled ablation")
    parser.add_argument("--pad-cache", type=Path, default=None, help="where padded frames go (default: <out>/../_pad_cache)")
    parser.add_argument("--captions-file", default=None, help="Alexandria captions.csv path or URL")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--download", action="store_true", help="let loaders download missing public sets")
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--variant", default="", help="label for compressed variants (file suffix), e.g. int8fq, prune")
    parser.add_argument("--drop-vision", type=int, nargs="*", default=[], help="vision blocks to drop (open_clip)")
    parser.add_argument("--drop-text", type=int, nargs="*", default=[], help="text blocks to drop (open_clip)")
    parser.add_argument("--int8-fakequant", type=Path, nargs="*", default=[],
                        help="val jsonl(s) for calibration; enables ModelOpt fake-quant PTQ (accuracy only)")
    parser.add_argument("--quant-format", default="int8_sq",
                        choices=("int8_sq", "int4", "int4_awq", "w4a8_awq"),
                        help="ModelOpt format for --int8-fakequant (default int8_sq, the original int8fq setting)")
    parser.add_argument("--quant-state", type=Path, default=None,
                        help="restore a quantized vision tower saved by scripts/qat_vision.py (QAT result)")
    parser.add_argument("--ort-vision", type=Path, default=None,
                        help="ONNX vision graph to run through ONNX Runtime instead of PyTorch (deployed-engine accuracy)")
    parser.add_argument("--ort-precision", default="trt_int8", choices=("trt_fp16", "trt_int8", "cuda_fp32", "cpu_fp32"))
    parser.add_argument("--ort-cache", type=Path, default=None, help="TensorRT engine cache directory")
    args = parser.parse_args()

    proto = protocol.load_protocol()
    datasets = args.datasets or [*proto["datasets"]["ood"], *proto["datasets"]["in_domain"]]
    args.out.mkdir(parents=True, exist_ok=True)
    if args.pad_cache is None:
        args.pad_cache = Path(os.environ.get("SHAWAF_PAD_CACHE", "") or (args.out.parent / "_pad_cache"))
    is_ft = args.model in FT_FAMILY
    if args.alpha is not None:
        if not is_ft:
            raise SystemExit("--alpha only applies to fine-tuned (*_ft) models")
        os.environ["SHAWAF_FT_ALPHA"] = str(args.alpha)
    alpha = (args.alpha if args.alpha is not None else 1.0) if is_ft else None
    fit_label = "protocol" if args.fit == "protocol" else args.fit
    todo = [d for d in datasets
            if args.rerun or not result_path(args.out, d, alpha, fit_label, args.variant).is_file()]
    if not todo:
        print(f"{args.model}: all {len(datasets)} results present in {args.out}", flush=True)
        return

    import torch

    from shawaf_vlm.models.registry import all_specs, build_encoder

    torch.manual_seed(int(proto.get("seed", 0)))
    spec = all_specs()[args.model]
    t0 = time.perf_counter()
    encoder = build_encoder(args.model, device=args.device)  # native preprocessing; frames are pre-padded
    load_s = time.perf_counter() - t0
    compression = apply_compression(encoder, args)
    run = {
        "model": args.model,
        "label": spec.label,
        "checkpoint": spec.checkpoint,
        "kind": "finetuned" if is_ft else "zero_shot",
        "family": FT_FAMILY.get(args.model, args.model),
        "alpha": alpha,
        "run_id": args.run_id,
        "ft_checkpoint": getattr(encoder, "ft_checkpoint", None),
        "model_load_s": round(load_s, 2),
        "variant": args.variant or None,
        "compression": compression or None,
    }
    failures = 0
    for dataset in todo:
        path = result_path(args.out, dataset, alpha, fit_label, args.variant)
        print(f"== {args.model} alpha={alpha} on {dataset}", flush=True)
        try:
            payload = evaluate_dataset(encoder, args.model, dataset, args, run)
        except Exception as exc:  # keep going: one missing dataset must not lose the others
            failures += 1
            print(f"FAILED {args.model} on {dataset}: {type(exc).__name__}: {exc}", flush=True)
            (args.out / f"{path.stem}.error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
            continue
        rank_payload = {"model": args.model, "dataset": dataset, "alpha": alpha, "pool": proto["pool"],
                        "protocol_version": payload["protocol_version"], "gpu": payload.get("gpu"),
                        "first_rank": payload.pop("_ranks")}
        ranks_path(path).write_text(json.dumps(rank_payload), encoding="utf-8")
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        head = next(iter(payload["results"].values()))[proto["pool"]]["tracklet"]
        print(f"   R1 {head['R1']:.2f}  mAP {head['mAP']:.2f}  mINP {head['mINP']:.2f}  "
              f"{payload['ms_per_frame']} ms/frame  peak {payload['peak_mem_mb']} MB -> {path}", flush=True)
    if failures:
        raise SystemExit(f"{failures} dataset(s) failed for {args.model}")


if __name__ == "__main__":
    main()

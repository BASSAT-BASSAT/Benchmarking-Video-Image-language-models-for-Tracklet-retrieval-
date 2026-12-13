#!/usr/bin/env python3
"""Timed encode + hard and meaning-based scoring for one encoder config.

Hard scoring: only the labelled person counts (Rank-1/5/10, mAP).
Meaning-based scoring (labels from ``scripts/build_semantic_labels.py``):

- ``sem_r1`` / ``sem_r5``: a valid match is in the top 1 / top 5;
- ``map_at_r``: mAP@R (Chun et al., ECCV Caption 2022), R = number of valid matches;
- ``ndcg5``: nDCG@5 with graded relevance (Wray et al., CVPR 2021): the true person
  scores 1, an automatic or human "yes" scores 1, a "maybe" scores its share of
  matched attributes, a human "no" scores 0.

A person counts as a valid match if it is the true person, or ``human == yes``,
or (``human`` empty and ``auto == yes``). Queries use the reviewed captions
(``caption_fixed`` in ``datasets/alexandria/actions.csv``).

Caption sets (Alexandria): ``--captions v2`` (default: the audited captions, the
only set the protocol reports) or ``v1`` (original = ``caption_fixed``; debugging
only), read from ``data/alexandria/captions.csv`` or
``--captions-file`` (path or URL, e.g. GitHub raw on Kaggle). Every pool also gets
``full`` metrics at tracklet level (own tracklet only) and person level (any tracklet
of the same ``person_id``): R1/R5/R10/R20, mAP, mINP, MRR, nDCG@5/10.

Similarity matrices are cached in ``results/rescore/sims/``; ``--from-cache``
re-scores without the GPU after the labels change.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.eval_loop import _group_clip_features, _prepare_window_gallery  # noqa: E402
from shawaf_vlm.data.alexandria_captions import (  # noqa: E402
    caption_text,
    load_caption_table,
    tracklet_and_person_positives,
)
from shawaf_vlm.metrics import evaluate_from_distmat, tracklet_person_metrics  # noqa: E402
from shawaf_vlm.pooling import (  # noqa: E402
    global_mean_similarity,
    hybrid_global_local_similarity,
    query_max_similarity,
)
from shawaf_vlm.retrieval.datasets import load_splits  # noqa: E402

POOLS = ("query_max", "global_local", "mean")
OUT = ROOT / "results" / "rescore"


def gallery_tag(args) -> str:
    tag = f"{args.model}:{args.fit or 'native'}/n{args.max_frames}"
    tag += f"+{args.select}" if args.select != "uniform" else ""
    hw = os.environ.get("SHAWAF_PE_HW", "").strip()
    tag += f"@{hw}" if hw else ""
    alpha = os.environ.get("SHAWAF_FT_ALPHA", "").strip()
    tag += f"~wise{float(alpha):g}" if alpha and args.model.endswith("_ft") else ""
    return tag if args.dataset == "alexandria:all" else f"{args.dataset}|{tag}"


def tag_of(args) -> str:
    tag = gallery_tag(args)
    if getattr(args, "captions", "v2") == "v1":
        tag += "|cap=v1"
    if args.query_mode != "full":
        tag += f"|q={args.query_mode}@{args.action_weight:g}"
    return tag


def query_texts(mode: str, weight: float, tracks, caps, fallback, table=None, version="v2") -> list[tuple[float, list[str]]]:
    """Weighted text sets whose similarities are summed: [(weight, texts), ...].

    With a caption ``table`` (``data/alexandria/captions.csv``) the full caption is its
    ``caption_<version>``; otherwise ``caption_fixed`` from actions.csv (== v1).
    """

    from shawaf_vlm.action_split import action_query

    if table:
        full = [(caption_text(table[t], version) if t in table else "") or fallback[t] for t in tracks]
    else:
        full = [caps.get(t, {}).get("caption_fixed") or fallback[t] for t in tracks]
    if mode != "full" and version != "v1":
        raise ValueError("--query-mode other than 'full' splits the v1 caption; use --captions v1")
    if mode == "full":
        return [(1.0, full)]
    app = [caps[t]["appearance"] or full[i] for i, t in enumerate(tracks)]
    act = [action_query(caps[t]["action"]) or full[i] for i, t in enumerate(tracks)]
    if mode == "full+action":
        return [(1.0, full), (weight, act)]
    if mode == "app+action":
        return [(1.0 - weight, app), (weight, act)]
    raise ValueError(mode)


def safe(tag: str) -> str:
    """File-system safe on Windows (no | : / + @ in names)."""

    return re.sub(r"[^A-Za-z0-9._-]+", "_", tag)


def load_labels(actions: Path, pairs: Path):
    caps: dict[str, dict] = {}
    if actions.is_file():
        with actions.open(encoding="utf-8", newline="") as handle:
            caps = {r["track_id"]: r for r in csv.DictReader(handle)}
    binary: dict[str, set[str]] = {}
    graded: dict[tuple[str, str], float] = {}
    if pairs.is_file():
        with pairs.open(encoding="utf-8", newline="") as handle:
            for r in csv.DictReader(handle):
                h, a, score = r["human"].strip().lower(), r["auto"], float(r["score"])
                valid = h == "yes" or (h == "" and a == "yes")
                if valid:
                    binary.setdefault(r["query"], set()).add(r["candidate"])
                graded[(r["query"], r["candidate"])] = 0.0 if h == "no" else (1.0 if valid else score)
    return caps, binary, graded


def semantic_metrics(sim, q_tracks, g_tracks, binary, graded) -> dict[str, float]:
    r1, r5, apr, ndcg = [], [], [], []
    discounts = 1.0 / np.log2(np.arange(2, 7))
    for i, q in enumerate(q_tracks):
        order = np.argsort(-sim[i], kind="stable")
        ranked = [g_tracks[j] for j in order]
        valid = {q} | binary.get(q, set())
        rel = np.array([1.0 if t in valid else 0.0 for t in ranked])
        r1.append(rel[0])
        r5.append(rel[:5].max())
        R = int(len(valid))
        hits = rel[:R]
        prec = np.cumsum(hits) / np.arange(1, R + 1)
        apr.append(float((prec * hits).sum() / R))
        gains = np.array([1.0 if t == q else graded.get((q, t), 0.0) for t in ranked])
        dcg = float((gains[:5] * discounts).sum())
        ideal = float((np.sort(gains)[::-1][:5] * discounts).sum())
        ndcg.append(dcg / ideal if ideal > 0 else 0.0)
    pct = lambda x: round(100 * float(np.mean(x)), 2)  # noqa: E731
    return {"sem_r1": pct(r1), "sem_r5": pct(r5), "map_at_r": pct(apr), "ndcg5": pct(ndcg),
            "mean_valid_per_query": round(float(np.mean([1 + len(binary.get(q, ())) for q in q_tracks])), 2)}


def score_all(sims, q_tracks, g_tracks, qpids, gpids, binary, graded, table=None) -> dict[str, dict]:
    out = {}
    positives = tracklet_and_person_positives(list(q_tracks), list(g_tracks), table) if table else None
    for pool, sim in sims.items():
        hard = evaluate_from_distmat(
            distmat=(1.0 - sim).astype(np.float32), query_pids=qpids, gallery_pids=gpids,
            query_camids=np.zeros_like(qpids), gallery_camids=np.ones_like(gpids), junk_same_camera=False,
        )
        out[pool] = {
            "r1": round(float(hard["Rank-1"]), 2), "r5": round(float(hard["Rank-5"]), 2),
            "r10": round(float(hard["Rank-10"]), 2), "map": round(float(hard["mAP"]), 2),
            **semantic_metrics(sim, q_tracks, g_tracks, binary, graded),
        }
        if positives is not None:
            out[pool]["full"] = tracklet_person_metrics(sim, *positives, bootstrap=2000)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True)
    parser.add_argument("--fit", default=None)
    parser.add_argument("--max-frames", type=int, default=64)
    parser.add_argument("--select", default="uniform")
    parser.add_argument("--dataset", default="alexandria:all")
    parser.add_argument("--actions", type=Path, default=ROOT / "datasets" / "alexandria" / "actions.csv")
    parser.add_argument("--pairs", type=Path, default=ROOT / "datasets" / "alexandria" / "semantic_pairs.csv")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--from-cache", action="store_true", help="Re-score cached similarities (no GPU)")
    parser.add_argument(
        "--query-mode",
        choices=("full", "full+action", "app+action"),
        default="full",
        help="full caption; full + w*action; (1-w)*appearance + w*action (Alexandria only)",
    )
    parser.add_argument("--action-weight", type=float, default=0.5)
    parser.add_argument("--captions", choices=("v1", "v2"), default="v2",
                        help="Alexandria caption set: v2 audited (default, the only protocol set); v1 = original, debugging only")
    parser.add_argument("--captions-file", default=None,
                        help="captions.csv path or URL (default: $SHAWAF_ALEX_CAPTIONS, then data/alexandria/captions.csv)")
    parser.add_argument(
        "--from-gallery",
        action="store_true",
        help="Reuse the cached gallery embeddings of this config; only encode the queries",
    )
    args = parser.parse_args()

    tag = tag_of(args)
    for sub in ("sims", "gallery"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)
    cache = OUT / "sims" / f"{safe(tag)}.npz"
    gallery_cache = OUT / "gallery" / f"{safe(gallery_tag(args))}.npz"
    table = None
    if args.dataset.startswith("alexandria"):
        caps, binary, graded = load_labels(args.actions, args.pairs)
        table = load_caption_table(args.captions_file)
    else:
        caps, binary, graded = {}, {}, {}
    if args.query_mode != "full" and not caps:
        raise SystemExit("--query-mode needs the reviewed Alexandria captions (actions.csv)")
    timing: dict[str, object] = {}

    if args.from_cache:
        data = np.load(cache, allow_pickle=True)
        q_tracks, g_tracks = list(data["q_tracks"]), list(data["g_tracks"])
        qpids, gpids = data["qpids"], data["gpids"]
        sims = {p: data[p] for p in POOLS if p in data}
        prev = OUT / f"{safe(tag)}.json"
        if prev.is_file():
            timing = json.loads(prev.read_text(encoding="utf-8")).get("timing", {})
    else:
        import torch

        from shawaf_vlm.models.registry import build_encoder

        splits = load_splits(args.dataset, download=False)
        sync = torch.cuda.synchronize if args.device.startswith("cuda") and torch.cuda.is_available() else (lambda: None)
        t0 = time.perf_counter()
        encoder = build_encoder(args.model, device=args.device, fit=args.fit)
        sync()
        t1 = time.perf_counter()
        g_tracks = [g.track_id for g in splits.gallery]
        if args.from_gallery:
            data = np.load(gallery_cache)
            flat_feats, counts = data["feats"].astype(np.float32), data["counts"]
            grouped = np.split(flat_feats, np.cumsum(counts)[:-1])
            gpids = data["gpids"]
            base = OUT / f"{safe(gallery_tag(args))}.json"
            prior = json.loads(base.read_text(encoding="utf-8")).get("timing", {}) if base.is_file() else {}
            t2 = time.perf_counter()
            frames = prior.get("frames", 0)
        else:
            groups, gpids, _ = _prepare_window_gallery(
                splits.gallery, window=8, stride=4, sample_fps=8.0, max_frames=args.max_frames, select=args.select
            )
            flat, owners = [], []
            for index, windows in enumerate(groups):
                for window in windows:
                    flat.append(window)
                    owners.append(index)
            frames = len({str(p) for w in flat for p in w})
            feats = encoder.encode_videos(flat, batch_size=8)
            sync()
            t2 = time.perf_counter()
            grouped = _group_clip_features(feats, owners, len(groups))
            gpids = np.asarray(gpids)
            # Plain float arrays (an object array of equal-shaped groups loads back as objects).
            np.savez(
                gallery_cache,
                feats=np.concatenate([np.asarray(g, dtype=np.float32) for g in grouped], axis=0),
                counts=np.array([len(g) for g in grouped]),
                gpids=gpids,
            )
        queries = [q for q in splits.query if not caps or q.track_id in caps or (table and q.track_id in table)]
        q_tracks = [q.track_id for q in queries]
        qpids = np.array([int(q.person_id) for q in queries])
        fallback = {q.track_id: q.text for q in queries}
        sets = query_texts(args.query_mode, args.action_weight, q_tracks, caps, fallback, table, args.captions)
        encoded = [(w, np.asarray(encoder.encode_texts(texts), dtype=np.float32)) for w, texts in sets]
        sync()
        t3 = time.perf_counter()
        sims = {}
        for pool, fn in (
            ("query_max", query_max_similarity),
            ("global_local", lambda t, g: hybrid_global_local_similarity(t, g, alpha=0.5)),
            ("mean", global_mean_similarity),
        ):
            sims[pool] = sum(w * fn(text, grouped) for w, text in encoded)
        np.savez(cache, q_tracks=np.array(q_tracks), g_tracks=np.array(g_tracks), qpids=qpids, gpids=gpids, **sims)
        if args.from_gallery:
            timing = {**prior, "text_s": round(t3 - t2, 2), "text_encodes_per_query": len(sets)}
        else:
            timing = {
                "model_load_s": round(t1 - t0, 2), "encode_s": round(t2 - t1, 2), "text_s": round(t3 - t2, 2),
                "people": len(g_tracks), "frames": frames,
                "s_per_person": round((t2 - t1) / len(g_tracks), 4),
                "ms_per_frame": round(1000 * (t2 - t1) / max(frames, 1), 2),
                "text_encodes_per_query": len(sets),
                "peak_mem_mb": round(torch.cuda.max_memory_allocated() / 2**20, 1) if torch.cuda.is_available() else None,
            }

    scores = score_all(sims, q_tracks, g_tracks, qpids, gpids, binary, graded, table)
    labelled = sum(1 for (q, _), v in graded.items() if v in (0.0, 1.0))
    result = {"tag": tag, "captions": args.captions if table else None, "queries": len(q_tracks), "gallery": len(g_tracks), "timing": timing,
              "labels": {"pairs": len(graded), "queries_with_extra_matches": sum(1 for q in q_tracks if binary.get(q))},
              "scores": scores}
    (OUT / f"{safe(tag)}.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    best = scores["query_max"]
    row = {"tag": tag, **{f"{k}": best[k] for k in ("r1", "r5", "r10", "map", "sem_r1", "sem_r5", "map_at_r", "ndcg5")},
           "gl_r1": scores["global_local"]["r1"], "gl_sem_r1": scores["global_local"]["sem_r1"],
           **({f"{lvl}_{m}": round(best["full"][lvl][m], 2) for lvl in ("tracklet", "person")
               for m in ("R1", "R5", "R10", "R20", "mAP", "mINP", "MRR", "nDCG5", "nDCG10")} if "full" in best else {}),
           **{k: timing.get(k) for k in ("encode_s", "s_per_person", "ms_per_frame", "frames", "model_load_s", "peak_mem_mb")}}
    summary = OUT / "summary.csv"
    rows = []
    if summary.is_file():
        with summary.open(encoding="utf-8", newline="") as handle:
            rows = [r for r in csv.DictReader(handle) if r["tag"] != tag]
    rows.append(row)
    tmp = summary.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        fields = list(row) + [k for r in rows for k in r if k not in row]
        fields = list(dict.fromkeys(fields))
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(summary)
    print(json.dumps(row, indent=2))


if __name__ == "__main__":
    main()

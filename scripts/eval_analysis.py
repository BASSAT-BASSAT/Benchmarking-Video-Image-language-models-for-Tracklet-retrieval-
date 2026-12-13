#!/usr/bin/env python3
"""Analysis experiments for one model (labelled ablations, NOT headline numbers).

Headline numbers come only from ``scripts/eval_protocol.py``. This script reuses its
internals (protocol windows, query sets, positives, ``_Grouped`` scoring, metrics) and
varies one thing at a time. Every result records ``protocol_version`` and the analysis
version (``shawaf-analysis-1.0``, ``configs/analysis.json``).

Experiments (``--experiments``):

- ``temporal``: one 8-frame clip per tracklet sampled uniformly over the tracklet, as
  ``single`` (middle frame), ``repeat8`` (middle frame x8), ``ordered8``, ``shuffled8``
  (seeded per tracklet), ``reversed8``; ``protocol`` (frozen windows) for reference.
  Crossed with every query set of the dataset (Alexandria ``v2`` / ``v2_appearance`` /
  ``v2_action``; GroOT appearance / action / combined; TVPReid default captions).
  Action queries are also split by ``needs_motion`` (``data/analysis/action_motion_labels.csv``,
  rule v1). Automatic sanity check: frame-averaging image encoders must give identical
  features / Rank-1 for ordered8, shuffled8 and reversed8 (and single vs repeat8).
- ``frame_select``: protocol windowing at a fixed frame budget (4 / 8 / 16) with three ways to pick
  which frames to keep: ``uniform`` (evenly spaced, the protocol), ``quality`` (sharpest, largest crops),
  ``diverse`` (most different-looking crops); answers "is uniform sampling the right choice?";
- ``frame_budget``: protocol windowing with max frames per tracklet in {1, 2, 4, 8, 16};
  ms/frame and s/tracklet as in eval_protocol -> accuracy-vs-visual-cost points.
- ``native``: ``--fit native`` (no letterbox) and, for video encoders, one uniform clip of
  the model's native frame count over the tracklet, vs the protocol.
- ``specificity``: queries of increasing detail (``shawaf_vlm.specificity``), scored with the
  protocol pool on the cached protocol gallery (and the temporal ``single`` / ``ordered8``
  galleries when cached).

Gallery features are cached as ``.npz`` under ``--cache`` (features, window counts, track ids,
condition, model, protocol hash) so text-side experiments never re-encode a gallery.
Outputs: ``<out>/<experiment>/<model>/<dataset>.json`` + ``<dataset>.ranks.json`` (per-query
rank of the first positive per condition and query set, for ``scripts/paired_stats.py``).
Existing outputs are skipped unless ``--rerun``.

Examples::

    python scripts/eval_analysis.py --model pe_core_s16 --datasets alexandria:all \\
        --experiments temporal frame_budget
    python scripts/eval_analysis.py --model internvideo2 --experiments specificity temporal --download
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT, ROOT / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import eval_protocol as ep  # noqa: E402

from shawaf_vlm import analysis_conditions as ac  # noqa: E402
from shawaf_vlm import protocol  # noqa: E402
from shawaf_vlm.metrics import chunked_multi_positive_metrics  # noqa: E402

EXPERIMENTS = ("temporal", "frame_budget", "frame_select", "native", "specificity")
GALLERY_SHARED = {"groot:appearance": "groot", "groot:action": "groot", "groot:combined": "groot",
                  "groot:all": "groot"}


class Ctx:
    """Everything one model run shares: encoder, args, protocol, run identity, caches."""

    def __init__(self, args, cfg: dict) -> None:
        self.args = args
        self.cfg = cfg
        self.model = args.model
        self.proto = protocol.load_protocol()
        self.phash = ac.protocol_hash(self.proto)
        self.is_ft = args.model in ep.FT_FAMILY
        self.alpha = (args.alpha if args.alpha is not None else 1.0) if self.is_ft else None
        self.model_tag = self.model + (f"__a{self.alpha:.2f}" if self.alpha is not None else "")
        self.cache = args.cache
        self.frame_cache = args.cache / "_frames"
        self.pool = self.proto["pool"]
        self.alpha_gl = float(self.proto.get("global_local_alpha", 0.5))
        boot = self.proto.get("bootstrap", {})
        self.n_boot, self.boot_seed = int(boot.get("resamples", 2000)), int(boot.get("seed", 0))
        self.batch = ep.MODEL_BATCH.get(self.model, 8)
        self.encoder = None
        self.run: dict = {}
        self.warmed = False
        self._splits: dict[str, object] = {}
        self._queries: dict[str, tuple[dict, object]] = {}

    # ------------------------------------------------------------------ model / data

    def build(self) -> None:
        if self.encoder is not None:
            return
        import torch

        from shawaf_vlm.models.registry import all_specs, build_encoder

        torch.manual_seed(int(self.proto.get("seed", 0)))
        spec = all_specs()[self.model]
        t0 = time.perf_counter()
        self.encoder = build_encoder(self.model, device=self.args.device)
        load_s = time.perf_counter() - t0
        self.run = {
            "model": self.model, "label": spec.label, "checkpoint": spec.checkpoint,
            "kind": "finetuned" if self.is_ft else "zero_shot", "family": ep.FT_FAMILY.get(self.model, self.model),
            "alpha": self.alpha, "ft_checkpoint": getattr(self.encoder, "ft_checkpoint", None),
            "model_load_s": round(load_s, 2), "video_model": ac.is_video_model(self.model),
        }

    def splits(self, dataset: str):
        if dataset not in self._splits:
            from shawaf_vlm.retrieval.datasets import load_splits

            self._splits[dataset] = load_splits(dataset, download=self.args.download)
        return self._splits[dataset]

    def encode_text(self, texts: list[str]) -> np.ndarray:
        from shawaf_vlm.metrics import l2_normalize
        from shawaf_vlm.query_text import encode_queries

        self.build()
        uniq = sorted(set(texts))
        b = max(self.batch, 32) if self.batch > 1 else 1
        feats = l2_normalize(np.asarray(encode_queries(self.encoder, uniq, self.proto["query_mode"], batch_size=b),
                                        dtype=np.float32))
        row = {t: i for i, t in enumerate(uniq)}
        return feats[[row[t] for t in texts]]

    def queries(self, dataset: str):
        """Protocol query sets of ``dataset`` with text features and positives (memoised)."""

        if dataset in self._queries:
            return self._queries[dataset]
        splits = self.splits(dataset)
        caption_sets, table = ep.query_sets(dataset, splits, self.args.captions_file)
        g_tracks = [t.track_id for t in splits.gallery]
        gpids = np.asarray([int(t.person_id) for t in splits.gallery])
        out = {}
        for name, sp in caption_sets.items():
            queries = list(sp.query)
            q_tracks = [q.track_id for q in queries]
            qids = [f"{i}:{t}" for i, t in enumerate(q_tracks)]
            qpids = np.asarray([int(q.person_id) for q in queries])
            levels, keep = ep.positive_levels(q_tracks, qpids, g_tracks, gpids, table)
            if keep is not None:
                print(f"{dataset}/{name}: {len(queries) - len(keep)} queries without a gallery positive dropped")
                queries = [queries[i] for i in keep]
                qids = [qids[i] for i in keep]
            out[name] = {"text": self.encode_text([q.text for q in queries]), "qids": qids, "levels": levels,
                         "queries": queries}
        self._queries[dataset] = (out, table)
        return self._queries[dataset]

    # ------------------------------------------------------------------ gallery

    def _clips(self, splits, condition: str):
        """(clips, counts) for one gallery condition (letterbox unless the condition says native)."""

        gallery = splits.gallery
        pad = self.args.pad_cache
        if condition == "protocol":
            flat, counts, _ = ep.protocol_windows(gallery, pad, "protocol")
            return flat, counts
        if condition.startswith("fs_"):
            _, strategy, k = condition.split("_")
            flat, counts, _ = ep.protocol_windows(gallery, pad, "protocol", max_frames=int(k), select=strategy)
            return flat, counts
        if condition.startswith("fb"):
            flat, counts, _ = ep.protocol_windows(gallery, pad, "protocol", max_frames=int(condition[2:]))
            return flat, counts
        if condition == "native_fit":
            flat, counts, _ = ep.protocol_windows(gallery, pad, "native")
            return flat, counts
        if condition in ac.TEMPORAL_CONDITIONS:
            clips = ac.temporal_clips(gallery, condition, self.frame_cache, int(self.cfg.get("temporal", {})
                                                                                .get("shuffle_seed", 0)))
            return protocol.apply_fit_to_windows(clips, pad, None), [1] * len(clips)
        if condition in ("native_clip", "native_clip_native_fit"):
            n = ac.native_frames(self.model)
            if n is None:
                raise ValueError(f"{condition} applies to video encoders only, not {self.model}")
            clips = [ac.uniform_clip(t.crop_paths, n, self.frame_cache) for t in gallery]
            if any(not c for c in clips):
                raise RuntimeError("tracklets without frames in the native clip gallery")
            fit = "native" if condition.endswith("native_fit") else None
            return protocol.apply_fit_to_windows(clips, pad, fit), [1] * len(clips)
        raise ValueError(f"unknown gallery condition {condition!r}")

    def gallery(self, dataset: str, condition: str, *, encode: bool = True) -> dict | None:
        """Gallery features for (dataset, condition): from the .npz cache, else encoded and cached."""

        if condition.startswith("fs_uniform_"):  # uniform picking = the frame_budget gallery: share its cache
            condition = "fb" + condition.rsplit("_", 1)[1]
        if condition == "fb" + str(int(self.proto["gallery"]["max_frames"])):
            condition = "protocol"  # the protocol cap: same windows, same cache
        splits = self.splits(dataset)
        track_ids = [t.track_id for t in splits.gallery]
        path = ac.cache_file(self.cache, self.model_tag, GALLERY_SHARED.get(dataset, dataset), condition)
        expect = {"model": self.model, "alpha": self.alpha, "protocol_hash": self.phash, "condition": condition}
        hit = None if self.args.rerun_cache else ac.load_feature_cache(path, expect, track_ids)
        if hit is not None:
            hit["meta"]["source"] = "cache"
            return hit
        if not encode:
            return None
        self.build()
        import torch

        t0 = time.perf_counter()
        clips, counts = self._clips(splits, condition)
        decode_s = time.perf_counter() - t0
        if len(counts) != len(track_ids):
            raise RuntimeError(f"{len(track_ids) - len(counts)} gallery tracklets produced no frames")
        if not self.warmed:  # one untimed batch so CUDA init / autotune is not charged to the first condition
            self.encoder.encode_videos(clips[: max(1, min(self.batch, len(clips)))], batch_size=self.batch)
            self.warmed = True
        frames = len({str(p) for c in clips for p in c})
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats()
        ep._sync()
        t1 = time.perf_counter()
        feats = np.asarray(self.encoder.encode_videos(clips, batch_size=self.batch), dtype=np.float32)
        ep._sync()
        encode_s = time.perf_counter() - t1
        peak = round(torch.cuda.max_memory_allocated() / 2**20, 1) if torch.cuda.is_available() else None
        meta = {
            **expect, "analysis_version": ac.ANALYSIS_VERSION, "protocol_version": self.proto["version"],
            "dataset": dataset, "gallery_key": GALLERY_SHARED.get(dataset, dataset),
            "fit": "native" if "native_fit" in condition else "letterbox",
            "num_gallery": len(track_ids), "num_clips": len(clips), "frames": frames,
            "frames_per_clip": round(float(np.mean([len(c) for c in clips])), 3),
            "decode_s": round(decode_s, 2), "encode_s": round(encode_s, 3),
            "ms_per_frame": round(1000.0 * encode_s / max(frames, 1), 3),
            "s_per_tracklet": round(encode_s / max(len(track_ids), 1), 4),
            "peak_mem_mb": peak, "gpu": ep._gpu().get("gpu"),
        }
        ac.save_feature_cache(path, feats, counts, track_ids, meta)
        print(f"   {condition:22s} {len(clips):6d} clips {frames:7d} frames  {meta['ms_per_frame']:8.3f} ms/frame"
              f"  {meta['s_per_tracklet']:.4f} s/trk", flush=True)
        return {"feats": feats, "counts": list(counts), "track_ids": track_ids, "meta": {**meta, "source": "encoded"}}

    # ------------------------------------------------------------------ scoring

    def score(self, grouped, text: np.ndarray, levels: dict, bootstrap: bool = True):
        per_level, ranks = {}, {}
        for level, positives in levels.items():
            summary, first = chunked_multi_positive_metrics(
                lambda a, b: grouped.scores(text[a:b], self.pool, self.alpha_gl), positives,
                bootstrap=self.n_boot if bootstrap else 0, seed=self.boot_seed, return_first=True)
            per_level[level] = summary
            ranks[level] = first.tolist()
        return per_level, ranks

    def score_query_sets(self, dataset: str, g: dict, only: list[str] | None = None):
        qsets, _ = self.queries(dataset)
        grouped = ep._Grouped(g["feats"], g["counts"])
        results, ranks = {}, {}
        for name, q in qsets.items():
            if only and name not in only:
                continue
            per_level, first = self.score(grouped, q["text"], q["levels"])
            results[name] = {self.pool: per_level}
            ranks[name] = {"query_ids": q["qids"], **first}
        return results, ranks, grouped

    def payload(self, experiment: str, dataset: str, body: dict) -> dict:
        out = {
            **self.run, "experiment": experiment, "analysis_version": ac.ANALYSIS_VERSION,
            "labelled_ablation": True, "headline": False, "protocol_hash": self.phash,
            "dataset": dataset, "split_type": ep.split_type(dataset), "pool": self.pool,
            **ep._gpu(), "host": platform.node(), **body,
        }
        return protocol.stamp(out)


def cost_of(meta: dict) -> dict:
    keys = ("source", "fit", "num_clips", "frames", "frames_per_clip", "decode_s", "encode_s", "ms_per_frame",
            "s_per_tracklet", "peak_mem_mb", "gpu")
    return {k: meta.get(k) for k in keys}


# --------------------------------------------------------------------------- experiments


def motion_split(ctx: Ctx, dataset: str, qset: str, grouped, table) -> dict:
    """Metrics of one action query set split by needs_motion (and, for dynamic actions, single_frame_cue)."""

    labels_path = Path(ctx.cfg.get("temporal", {}).get("motion_labels") or ac.MOTION_LABELS_PATH)
    if not labels_path.is_absolute():
        labels_path = ROOT / labels_path
    labels = ac.load_motion_labels(labels_path)
    rows = ac.load_motion_rows(labels_path)
    qsets, _ = ctx.queries(dataset)
    q = qsets[qset]
    tags, cues = [], []
    for query in q["queries"]:
        if dataset.startswith("alexandria"):
            key = ("alexandria", ac.action_key((table.get(query.track_id) or {}).get("action_class", "")))
        else:
            key = ("groot", ac.action_key(query.text))
        tags.append(labels.get(key, "unlabelled"))
        cues.append((rows.get(key) or {}).get("single_frame_cue", "") if tags[-1] == "yes" else "")
    statuses = sorted({(r.get("status") or "").strip() for r in rows.values()})
    out = {"labels_file": labels_path.name, "labels_status": "+".join(statuses) or "missing", "n_labels": len(labels)}
    tags = [*tags]
    extra = [f"yes_cue_{c}" for c in ("strong", "partial", "weak")]
    for tag in (*ac.MOTION_VALUES, "unlabelled", *extra):
        if tag.startswith("yes_cue_"):
            idx = [i for i, (t, c) in enumerate(zip(tags, cues)) if t == "yes" and c == tag[len("yes_cue_"):]]
        else:
            idx = [i for i, t in enumerate(tags) if t == tag]
        if not idx:
            continue
        text = q["text"][idx]
        levels = {lv: [pos[i] for i in idx] for lv, pos in q["levels"].items()}
        per_level, _ = ctx.score(grouped, text, levels)
        out[tag] = {"n": len(idx), ctx.pool: per_level}
    return out


def run_temporal(ctx: Ctx, dataset: str) -> tuple[dict, dict]:
    tcfg = ctx.cfg.get("temporal", {})
    conditions = tcfg.get("conditions", ["protocol", *ac.TEMPORAL_CONDITIONS])
    split_sets = tcfg.get("motion_split_sets", {"alexandria:all": "v2_action", "groot:action": "default"})
    _, table = ctx.queries(dataset)
    results, ranks, costs, motion, feats, r1 = {}, {}, {}, {}, {}, {}
    for cond in conditions:
        g = ctx.gallery(dataset, cond)
        res, rk, grouped = ctx.score_query_sets(dataset, g)
        results[cond], ranks[cond], costs[cond] = res, rk, cost_of(g["meta"])
        r1[cond] = {name: v[ctx.pool]["tracklet"]["R1"] for name, v in res.items()}
        if cond != "protocol":
            feats[cond] = g["feats"]
        if dataset in split_sets:
            motion[cond] = {split_sets[dataset]: motion_split(ctx, dataset, split_sets[dataset], grouped, table)}
    sanity = ac.order_invariance_check(ctx.model, feats, r1)
    head = {c: r1[c] for c in conditions}
    print(f"   R1 by condition: {json.dumps(head)}", flush=True)
    print(f"   order-invariance sanity: expected={sanity['order_invariant_expected']} passed={sanity['passed']}",
          flush=True)
    body = {"conditions": costs, "results": results, "motion_split": motion or None, "sanity": sanity,
            "clip_frames": ac.CLIP_LEN, "shuffle_seed": int(tcfg.get("shuffle_seed", 0))}
    return body, ranks


def run_frame_budget(ctx: Ctx, dataset: str) -> tuple[dict, dict]:
    budgets = [int(b) for b in ctx.cfg.get("frame_budget", {}).get("max_frames", [1, 2, 4, 8, 16])]
    results, ranks, costs = {}, {}, {}
    for b in budgets:
        g = ctx.gallery(dataset, f"fb{b}")
        res, rk, _ = ctx.score_query_sets(dataset, g)
        key = str(b)
        results[key], ranks[key], costs[key] = res, rk, cost_of(g["meta"])
        head = next(iter(res.values()))[ctx.pool]["tracklet"]
        print(f"   max_frames={b:2d}  R1 {head['R1']:.2f}  mAP {head['mAP']:.2f}  "
              f"{costs[key]['ms_per_frame']} ms/frame  {costs[key]['s_per_tracklet']} s/trk", flush=True)
    return {"budgets": costs, "results": results, "protocol_max_frames": int(ctx.proto["gallery"]["max_frames"])}, ranks


def frame_select_conditions(cfg: dict) -> list[str]:
    """Condition keys ``<strategy>_<budget>`` of the frame_select experiment (budget-major order)."""

    fs = cfg.get("frame_select", {})
    strategies = fs.get("strategies", ["uniform", "quality", "diverse"])
    return [f"{s}_{int(k)}" for k in fs.get("max_frames", [4, 8, 16]) for s in strategies]


def run_frame_select(ctx: Ctx, dataset: str) -> tuple[dict, dict]:
    from shawaf_vlm.frame_select import STRATEGIES

    results, ranks, costs = {}, {}, {}
    for key in frame_select_conditions(ctx.cfg):
        strategy = key.rsplit("_", 1)[0]
        if strategy not in STRATEGIES:
            raise ValueError(f"unknown frame_select strategy {strategy!r}; use one of {STRATEGIES}")
        g = ctx.gallery(dataset, f"fs_{key}")
        res, rk, _ = ctx.score_query_sets(dataset, g)
        results[key], ranks[key], costs[key] = res, rk, cost_of(g["meta"])
        head = next(iter(res.values()))[ctx.pool]["tracklet"]
        print(f"   {key:12s} R1 {head['R1']:.2f}  mAP {head['mAP']:.2f}  "
              f"{costs[key]['ms_per_frame']} ms/frame  decode {costs[key].get('decode_s')} s", flush=True)
    return {"conditions": costs, "results": results,
            "note": "uniform_<k> reuses the frame_budget gallery of the same k (identical frames); quality and "
                    "diverse previews are charged to decode time"}, ranks


def run_native(ctx: Ctx, dataset: str) -> tuple[dict, dict]:
    conds = list(ctx.cfg.get("native", {}).get("conditions", ["protocol", "native_fit", "native_clip",
                                                                 "native_clip_native_fit"]))
    if not ac.is_video_model(ctx.model):
        conds = [c for c in conds if not c.startswith("native_clip")]
    results, ranks, costs = {}, {}, {}
    for cond in conds:
        g = ctx.gallery(dataset, cond)
        res, rk, _ = ctx.score_query_sets(dataset, g)
        results[cond], ranks[cond], costs[cond] = res, rk, cost_of(g["meta"])
        head = next(iter(res.values()))[ctx.pool]["tracklet"]
        print(f"   {cond:24s} R1 {head['R1']:.2f}  mAP {head['mAP']:.2f}", flush=True)
    body = {"conditions": costs, "results": results, "native_frames": ac.native_frames(ctx.model),
            "note": "native_clip* only for video encoders (one uniform clip of the native frame count)"}
    return body, ranks


def _import_specificity():
    try:
        from shawaf_vlm.specificity import build_specificity, specificity_metrics
    except ImportError as exc:
        raise RuntimeError(
            "the specificity experiment needs shawaf_vlm/specificity.py with build_specificity() and "
            f"specificity_metrics() (not importable: {exc}); run the other experiments, add the module, "
            "then re-run with --experiments specificity") from exc
    return build_specificity, specificity_metrics


def run_specificity(ctx: Ctx, dataset: str) -> tuple[dict, dict]:
    build_specificity, specificity_metrics = _import_specificity()
    splits = ctx.splits(dataset)
    queries, positives = build_specificity(dataset, splits=splits)
    if not queries:
        raise RuntimeError(f"build_specificity returned no queries for {dataset}")
    g_tracks = [t.track_id for t in splits.gallery]
    gidx = {t: i for i, t in enumerate(g_tracks)}
    dropped = sum(q.target_track not in gidx for q in queries)
    if dropped:
        print(f"   {dropped} specificity queries whose target is not in the gallery dropped", flush=True)
        queries = [q for q in queries if q.target_track in gidx]
    if dataset.startswith("alexandria"):
        from shawaf_vlm.data.alexandria_captions import load_caption_table, person_of

        persons = person_of(load_caption_table(ctx.args.captions_file), g_tracks)
    else:
        persons = [str(int(t.person_id)) for t in splits.gallery]
    by_person: dict[str, set[int]] = {}
    for i, p in enumerate(persons):
        by_person.setdefault(p, set()).add(i)
    target_sets = [set(by_person[persons[gidx[q.target_track]]]) for q in queries]
    target_tracks = {q.uid: sorted(g_tracks[i] for i in s) for q, s in zip(queries, target_sets, strict=True)}
    own = [{gidx[q.target_track]} for q in queries]
    rule_sets = {rule: [({gidx[t] for t in pos.get(q.uid, []) if t in gidx} or own[k]) for k, q in enumerate(queries)]
                 for rule, pos in positives.items()}

    text = ctx.encode_text([q.text for q in queries])
    groups: dict[str, list[int]] = {}
    for k, q in enumerate(queries):
        groups.setdefault(f"{q.scheme}:{q.level}", []).append(k)

    conds = ctx.cfg.get("specificity", {}).get("gallery_conditions", ["protocol", "single", "ordered8"])
    metrics, ranks, costs, target_metrics = {}, {}, {}, {}
    for cond in conds:
        g = ctx.gallery(dataset, cond, encode=(cond == "protocol"))
        if g is None:
            print(f"   gallery {cond}: not cached (run --experiments temporal first); skipped", flush=True)
            continue
        grouped = ep._Grouped(g["feats"], g["counts"])
        scores = np.concatenate([grouped.scores(text[a:a + 1024], ctx.pool, ctx.alpha_gl)
                                 for a in range(0, len(queries), 1024)])
        metrics[cond] = specificity_metrics(scores, queries, positives, g_tracks, target_tracks)
        costs[cond] = cost_of(g["meta"])
        ranks[cond], target_metrics[cond] = {}, {}
        for key, idx in groups.items():
            sets = {"target_tracklet": [own[i] for i in idx], "target_person": [target_sets[i] for i in idx],
                    **{rule: [s[i] for i in idx] for rule, s in rule_sets.items()}}
            rec = {"query_ids": [queries[i].uid for i in idx]}
            target_metrics[cond][key] = {}
            for name, pos in sets.items():
                summary, first = chunked_multi_positive_metrics(lambda a, b, idx=idx: scores[idx[a:b]], pos,
                                                                return_first=True)
                rec[name] = first.tolist()
                if name.startswith("target"):
                    target_metrics[cond][key][name] = summary
            ranks[cond][key] = rec
        lv = target_metrics[cond]
        print(f"   gallery {cond}: {len(queries)} queries, {len(groups)} (scheme, level) sets; "
              + ", ".join(f"{k} R1 {v['target_person']['R1']:.1f}" for k, v in list(lv.items())[:8]), flush=True)
    if not metrics:
        raise RuntimeError("no gallery condition available for specificity")
    body = {"gallery_conditions": costs, "num_queries": len(queries), "rules": sorted(positives),
            "specificity_metrics": metrics, "target_metrics": target_metrics,
            "target_positives": "own tracklet + every tracklet of the same person"}
    return body, ranks


RUNNERS = {"temporal": run_temporal, "frame_budget": run_frame_budget, "frame_select": run_frame_select,
           "native": run_native,
           "specificity": run_specificity}


# --------------------------------------------------------------------------- CLI


def ft_checkpoint_missing(model: str) -> str | None:
    """Message when a fine-tuned model's checkpoint is unavailable (None = available / not fine-tuned)."""

    if model not in ep.FT_FAMILY:
        return None
    from shawaf_vlm.finetune.families import family_info

    env = family_info(ep.FT_FAMILY[model]).ft_env
    path = os.environ.get(env, "").strip()
    if not path or not Path(path).is_file():
        return f"{model}: fine-tuned checkpoint unavailable (set {env} to best.pt); skipped"
    return None


def draft_motion_labels(args) -> None:
    import csv

    from shawaf_vlm.data.alexandria_captions import load_caption_table
    from shawaf_vlm.retrieval.datasets import load_splits

    groot = [q.text for q in load_splits("groot:action", download=args.download).query]
    table = load_caption_table(args.captions_file)
    rows = ac.gather_action_phrases(groot, [r.get("action_class", "") for r in table.values()])
    path = ac.write_motion_labels(rows, overwrite=args.rerun)
    with path.open(encoding="utf-8") as fh:
        print(f"wrote {path} ({sum(1 for _ in csv.DictReader(fh))} rows, rule v1)")


PAIRED_REFERENCE = {"temporal": "ordered8", "frame_budget": "16", "frame_select": "uniform_8",
                    "native": "protocol"}


def export_paired_view(analysis_root: Path, view_root: Path) -> dict[str, dict[str, list[str]]]:
    """Re-shape analysis ranks into ``scripts/paired_stats.py --root`` layout.

    ``<view>/<experiment>/zero_shot/<model>@<condition>/<dataset>.json|.ranks.json`` with
    ``first_rank[query_set][level]`` and ``results[query_set][pool][level]``, so every condition
    is a pseudo-model. Returns ``{experiment: {model: [pseudo-model names]}}``.
    """

    made: dict[str, dict[str, list[str]]] = {}
    for experiment in PAIRED_REFERENCE:
        for rp in sorted((analysis_root / experiment).glob("*/*.ranks.json")):
            model = rp.parent.name
            res_path = rp.with_name(rp.name.replace(".ranks.json", ".json"))
            if not res_path.is_file():
                continue
            ranks = json.loads(rp.read_text(encoding="utf-8"))
            res = json.loads(res_path.read_text(encoding="utf-8"))
            costs = res.get("conditions") or res.get("budgets") or {}
            stem = res["dataset"].replace(":", "_")  # paired_stats naming (drops any __a<alpha> suffix)
            for cond, fr in ranks["first_rank"].items():
                name = f"{model}@{cond}"
                d = view_root / experiment / "zero_shot" / name
                d.mkdir(parents=True, exist_ok=True)
                (d / f"{stem}.ranks.json").write_text(json.dumps({**ranks, "model": name, "first_rank": fr}), encoding="utf-8")
                (d / f"{stem}.json").write_text(json.dumps({
                    "model": name, "label": name, "dataset": res["dataset"], "results": res["results"][cond],
                    "protocol_version": res["protocol_version"], "analysis_version": res.get("analysis_version"),
                    "ms_per_frame": (costs.get(cond) or {}).get("ms_per_frame")}), encoding="utf-8")
                names = made.setdefault(experiment, {}).setdefault(model, [])
                if name not in names:
                    names.append(name)
    return made


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", help="registry key (zero-shot or *_ft)")
    parser.add_argument("--experiments", nargs="+", default=list(EXPERIMENTS), choices=EXPERIMENTS)
    parser.add_argument("--datasets", nargs="+", default=None,
                        help="override every experiment's dataset list (default: configs/analysis.json)")
    parser.add_argument("--out", type=Path, default=ROOT / "results_public" / "analysis",
                        help="root; files go to <out>/<experiment>/<model>/")
    parser.add_argument("--cache", type=Path, default=None, help="gallery feature cache (default <out>/_cache)")
    parser.add_argument("--config", type=Path, default=ac.ANALYSIS_CONFIG_PATH)
    parser.add_argument("--alpha", type=float, default=None, help="WiSE-FT alpha for *_ft models")
    parser.add_argument("--pad-cache", type=Path, default=None, help="letterboxed frames (default $SHAWAF_PAD_CACHE)")
    parser.add_argument("--captions-file", default=None, help="Alexandria captions.csv path or URL")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--download", action="store_true", help="let loaders download missing public sets")
    parser.add_argument("--rerun", action="store_true", help="recompute result files that exist")
    parser.add_argument("--rerun-cache", action="store_true", help="ignore cached gallery features")
    parser.add_argument("--draft-motion-labels", action="store_true",
                        help="write data/analysis/action_motion_labels.csv (rule v1; --rerun overwrites) and exit")
    parser.add_argument("--export-paired-view", type=Path, default=None, metavar="VIEW_DIR",
                        help="write the paired_stats.py view of the results under --out to VIEW_DIR and exit")
    args = parser.parse_args()
    if args.export_paired_view:
        made = export_paired_view(args.out, args.export_paired_view)
        print(json.dumps(made, indent=1))
        return
    if args.draft_motion_labels:
        draft_motion_labels(args)
        return
    if not args.model:
        parser.error("--model is required")
    cfg = ac.load_analysis_config(args.config)
    if args.cache is None:
        args.cache = args.out / "_cache"
    if args.pad_cache is None:
        args.pad_cache = Path(os.environ.get("SHAWAF_PAD_CACHE", "") or (args.out / "_pad_cache"))
    missing = ft_checkpoint_missing(args.model)
    if missing:
        print(missing, flush=True)
        return
    if args.alpha is not None:
        if args.model not in ep.FT_FAMILY:
            raise SystemExit("--alpha only applies to fine-tuned (*_ft) models")
        os.environ["SHAWAF_FT_ALPHA"] = str(args.alpha)

    ctx = Ctx(args, cfg)
    order = [e for e in EXPERIMENTS if e in args.experiments]
    if "specificity" in order:
        try:
            _import_specificity()
        except RuntimeError as exc:
            print(f"SKIPPED specificity: {exc}", flush=True)
            order.remove("specificity")
            ctx.spec_missing = True
    failures = int(getattr(ctx, "spec_missing", False))
    for experiment in order:
        datasets = args.datasets or cfg.get(experiment, {}).get("datasets") or ["alexandria:all"]
        out_dir = args.out / experiment / args.model
        out_dir.mkdir(parents=True, exist_ok=True)
        for dataset in datasets:
            path = ep.result_path(out_dir, dataset, ctx.alpha, "protocol")
            if path.is_file() and not args.rerun:
                print(f"{experiment}/{args.model}/{dataset}: present, skipped", flush=True)
                continue
            print(f"== {experiment} {args.model} alpha={ctx.alpha} on {dataset}", flush=True)
            try:
                body, ranks = RUNNERS[experiment](ctx, dataset)
                payload = ctx.payload(experiment, dataset, body)
            except Exception as exc:  # one dataset must not lose the others
                failures += 1
                print(f"FAILED {experiment} {args.model} on {dataset}: {type(exc).__name__}: {exc}", flush=True)
                (out_dir / f"{path.stem}.error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
                continue
            rank_payload = {"model": args.model, "dataset": dataset, "alpha": ctx.alpha, "pool": ctx.pool,
                            "experiment": experiment, "protocol_version": payload["protocol_version"],
                            "analysis_version": ac.ANALYSIS_VERSION, "gpu": payload.get("gpu"),
                            "layout": "first_rank[condition][query_set] = {query_ids, <level>: ranks}",
                            "first_rank": ranks}
            ep.ranks_path(path).write_text(json.dumps(rank_payload), encoding="utf-8")
            path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
            err = out_dir / f"{path.stem}.error.txt"
            if err.is_file():
                err.unlink()
            print(f"   -> {path}", flush=True)
    if failures:
        raise SystemExit(f"{failures} analysis job(s) failed for {args.model}")


if __name__ == "__main__":
    main()

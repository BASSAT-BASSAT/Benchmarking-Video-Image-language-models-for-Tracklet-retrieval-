"""Helpers for the analysis experiments (``scripts/eval_analysis.py``); labelled ablations only.

Nothing here changes the frozen protocol. It provides:

- the visual conditions of the ``temporal`` experiment (one clip per tracklet:
  ``single`` / ``repeat8`` / ``ordered8`` / ``shuffled8`` / ``reversed8``) and the
  ``native`` clip (one uniform clip of a video model's native frame count);
- the gallery feature cache (``.npz``) so text-side experiments never re-encode;
- the rule-v1 action -> needs_motion labels (``data/analysis/action_motion_labels.csv``);
- order-invariance sanity checks for frame-averaging image encoders.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import uuid
import zlib
from pathlib import Path
from typing import Sequence

import numpy as np

ANALYSIS_VERSION = "shawaf-analysis-1.0"
ROOT = Path(__file__).resolve().parents[1]
MOTION_LABELS_PATH = ROOT / "data" / "analysis" / "action_motion_labels.csv"
ANALYSIS_CONFIG_PATH = ROOT / "configs" / "analysis.json"

TEMPORAL_CONDITIONS: tuple[str, ...] = ("single", "repeat8", "ordered8", "shuffled8", "reversed8")
CLIP_LEN = 8

# Video encoders (temporal modelling inside the tower) and their native clip length.
# Every other registry model encodes frames independently and averages them inside a clip,
# so it is order-invariant by construction.
VIDEO_MODELS: dict[str, int] = {
    "internvideo2": 8,
    "internvideo2_ft": 8,
    "internvideo2_s2_1b": 4,
    "internvideo2_clip_1b": 8,
    "xclip": 8,
    "languagebind": 8,
}

MOTION_FIELDS = ("dataset", "action", "needs_motion", "single_frame_cue", "reason", "n_queries", "status")
MOTION_VALUES = ("yes", "no", "unclear")


def is_video_model(model: str) -> bool:
    return model in VIDEO_MODELS


def native_frames(model: str) -> int | None:
    return VIDEO_MODELS.get(model)


def load_analysis_config(path: Path | None = None) -> dict:
    p = Path(path) if path else ANALYSIS_CONFIG_PATH
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}


# --------------------------------------------------------------------------- frame conditions


def _is_video(paths: Sequence[Path]) -> bool:
    from shawaf_vlm.sampling import is_video_file

    return len(paths) == 1 and is_video_file(paths[0])


def uniform_clip(crop_paths: Sequence[Path], k: int = CLIP_LEN, frame_cache: Path | None = None) -> list[Path]:
    """``k`` frames uniformly over the whole tracklet, in temporal order.

    Crop folders: ``shawaf_vlm.sampling.sample_frame_paths`` (short tracklets repeat their last
    crop). A single video file: ``k`` uniformly decoded frames (cached as JPEGs).
    """

    from shawaf_vlm.sampling import sample_frame_paths, sample_video_frame_paths

    paths = [Path(p) for p in crop_paths]
    if not paths:
        return []
    if _is_video(paths):
        cache = None if frame_cache is None else Path(frame_cache) / f"uniform{k}"
        return sample_video_frame_paths(paths[0], num_frames=k, cache_dir=cache, sample="uniform")
    return sample_frame_paths(paths, num_frames=k)


def middle_frame(crop_paths: Sequence[Path], frame_cache: Path | None = None) -> Path | None:
    """The temporal middle frame of a tracklet (crop ``(n - 1) // 2``; video: middle-sampled frame)."""

    from shawaf_vlm.sampling import sample_video_frame_paths

    paths = [Path(p) for p in crop_paths]
    if not paths:
        return None
    if _is_video(paths):
        cache = None if frame_cache is None else Path(frame_cache) / "middle1"
        got = sample_video_frame_paths(paths[0], num_frames=1, cache_dir=cache, sample="middle")
        return got[0] if got else None
    return paths[(len(paths) - 1) // 2]


def shuffle_seed(track_id: str, seed: int = 0) -> int:
    """Stable per-tracklet seed (independent of PYTHONHASHSEED)."""

    return (zlib.crc32(str(track_id).encode("utf-8")) ^ (int(seed) * 0x9E3779B1)) & 0xFFFFFFFF


def shuffled(frames: Sequence[Path], track_id: str, seed: int = 0) -> list[Path]:
    """Seeded permutation of a clip; never the identity when the clip has >1 position."""

    frames = list(frames)
    n = len(frames)
    if n < 2:
        return frames
    perm = np.random.default_rng(shuffle_seed(track_id, seed)).permutation(n)
    if np.array_equal(perm, np.arange(n)):
        perm = np.roll(perm, 1)
    return [frames[int(i)] for i in perm]


def condition_clip(condition: str, ordered: Sequence[Path], middle: Path, track_id: str,
                   seed: int = 0) -> list[Path]:
    """One clip for a temporal condition from the tracklet's ordered clip and middle frame."""

    ordered = list(ordered)
    if condition == "single":
        return [middle]
    if condition == "repeat8":
        return [middle] * CLIP_LEN
    if condition == "ordered8":
        return ordered
    if condition == "shuffled8":
        return shuffled(ordered, track_id, seed)
    if condition == "reversed8":
        return ordered[::-1]
    raise ValueError(f"unknown temporal condition {condition!r}; choose from {TEMPORAL_CONDITIONS}")


def temporal_clips(gallery, condition: str, frame_cache: Path | None = None, seed: int = 0) -> list[list[Path]]:
    """One clip per gallery tracklet for ``condition`` (tracklets without frames raise)."""

    clips = []
    for t in gallery:
        ordered = uniform_clip(t.crop_paths, CLIP_LEN, frame_cache)
        middle = middle_frame(t.crop_paths, frame_cache)
        if not ordered or middle is None:
            raise RuntimeError(f"tracklet {t.track_id} has no frames")
        clips.append(condition_clip(condition, ordered, middle, t.track_id, seed))
    return clips


# --------------------------------------------------------------------------- feature cache


def protocol_hash(proto: dict | None = None) -> str:
    """sha1 (16 hex) of the canonical protocol JSON (description excluded)."""

    if proto is None:
        from shawaf_vlm.protocol import load_protocol

        proto = load_protocol()
    body = {k: v for k, v in proto.items() if k != "description"}
    return hashlib.sha1(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def cache_file(cache_root: Path, model_tag: str, gallery_key: str, condition: str) -> Path:
    safe = lambda s: re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")  # noqa: E731
    return Path(cache_root) / safe(model_tag) / safe(gallery_key) / f"{safe(condition)}.npz"


def save_feature_cache(path: Path, feats: np.ndarray, counts: Sequence[int], track_ids: Sequence[str],
                       meta: dict) -> Path:
    """Write gallery window features + counts + track ids + JSON meta atomically."""

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.stem}.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp.npz")
    np.savez(tmp, feats=np.asarray(feats, dtype=np.float32), counts=np.asarray(counts, dtype=np.int64),
             track_ids=np.asarray([str(t) for t in track_ids]), meta=np.asarray(json.dumps(meta, sort_keys=True)))
    os.replace(tmp, path)
    return path


def load_feature_cache(path: Path, expect: dict | None = None,
                       track_ids: Sequence[str] | None = None) -> dict | None:
    """Load a cache file; None if absent or if any ``expect`` meta key / the track ids differ."""

    path = Path(path)
    if not path.is_file():
        return None
    with np.load(path, allow_pickle=False) as z:
        meta = json.loads(str(z["meta"]))
        out = {"feats": z["feats"].astype(np.float32), "counts": z["counts"].astype(np.int64).tolist(),
               "track_ids": [str(t) for t in z["track_ids"]], "meta": meta}
    for key, value in (expect or {}).items():
        if meta.get(key) != value:
            return None
    if track_ids is not None and list(map(str, track_ids)) != out["track_ids"]:
        return None
    return out


# --------------------------------------------------------------------------- motion labels


_SUBJECT = re.compile(r"^(?:a |an |the )?(?:young |little |old )?(?:person|man|woman|boy|girl|people)\b\s*")


def action_key(text: str) -> str:
    """Normalised action phrase used as the motion-label key (lowercase, single spaces)."""

    return " ".join(str(text).lower().replace("_", " ").split()).strip(" .,")


MOTION_RULE_VERSION = "RULE_V1"

# Rule v1, fixed before any temporal result was seen; decided from the action phrase alone.
#   needs_motion = yes : the verb denotes body movement over time -- locomotion (walk, cross, wander,
#                        pace, ride, push/pull while moving), gesture activities (fight, dance, play,
#                        talk, present/teach) or posture transitions (fall, sit down, stand up).
#                        A compound phrase with any dynamic verb is dynamic.
#   needs_motion = no  : a posture or an object state (stand, sit, look, watch, wait, hold, phone,
#                        laptop/read, drink, eat, take photos). A phone call is an object state.
#   needs_motion = unclear : no action stated; excluded from the split.
#   single_frame_cue (strong / partial / weak): how much one frame usually reveals the action; used
#   only to interpret results (e.g. walking is dynamic but mid-stride gait shows in one frame).
_DYNAMIC = (
    (("sitting down", "standing up"), "weak", "posture transition; one frame cannot tell its direction"),
    (("fall", "faint"), "weak", "transition between postures; one frame shows only a pose"),
    (("crossing",), "weak", "crossing is a trajectory across the scene"),
    (("wandering", "pacing"), "weak", "back-and-forth path, only visible over time"),
    (("talk", "chatting"), "weak", "speech and gestures; one frame shows at most people facing each other"),
    (("danc",), "strong", "dancing is a movement pattern; one frame shows a pose"),
    (("fight",), "partial", "an interaction made of strikes and grappling; a contact pose may show in one frame"),
    (("playing",), "partial", "a game activity made of movements"),
    (("presenting", "teaching"), "partial",
     "speaking and gesturing to others; standing at a board is visible in one frame"),
    (("pushing", "pulling"), "strong", "locomotion with an object (stroller / luggage) visible in one frame"),
    (("riding",), "strong", "locomotion on a bicycle; the bicycle is visible in one frame"),
    (("walk",), "strong", "locomotion; mid-stride gait usually visible in one frame"),
)
_STATIC = (
    (("talking on", "talking to his cell", "talking to her cell", "phone", "texting", "laptop", "reading"),
     "strong", "object state: phone, laptop or book"),
    (("drinking",), "strong", "object state: bottle/cup at the mouth"),
    (("eating",), "strong", "object state: food at the mouth / in hand"),
    (("holding", "taking photos"), "strong", "object state"),
    (("watching",), "partial", "posture of an onlooker; the watched event is context"),
    (("standing", "sitting", "looking", "waiting", "in the background"), "strong", "posture"),
)


# Phrases that look dynamic but are static object states / onlooker postures. They are removed
# before the dynamic rules run, so the rest of a compound phrase still counts
# ("walking ... while talking on cell phone" stays dynamic; "watching fight" is static).
_STATIC_OVERRIDES = (
    r"\btalking (?:on|to) (?:his |her |a |the )?(?:cell )?phone\b",
    r"\bwatching (?:the )?\w+",
)


def motion_label(action: str) -> tuple[str, str, str]:
    """Rule v1 for one action phrase -> (needs_motion, single_frame_cue, reason)."""

    a = action_key(action)
    rest = a
    for pat in _STATIC_OVERRIDES:
        rest = re.sub(pat, " ", rest)
    for keys, cue, reason in _DYNAMIC:
        if any(re.search(r"\b" + re.escape(k), rest) for k in keys):
            return "yes", cue, reason
    for keys, cue, reason in _STATIC:
        if any(re.search(r"\b" + re.escape(k), a) for k in keys):
            return "no", cue, reason
    return "unclear", "", "no action stated; excluded from the split"


def draft_motion_label(action: str) -> tuple[str, str]:
    """Back-compat: (needs_motion, reason) under rule v1."""

    label, _cue, reason = motion_label(action)
    return label, reason


def gather_action_phrases(groot_action_texts: Sequence[str], alexandria_classes: Sequence[str]) -> list[dict]:
    """Rows (dataset, action, n_queries) for the motion-label CSV from loader texts / classes."""

    from collections import Counter

    rows = []
    for name, counter in (("alexandria", Counter(action_key(c) for c in alexandria_classes if c)),
                          ("groot", Counter(action_key(t) for t in groot_action_texts if t))):
        for action, n in sorted(counter.items()):
            if action in ("none", "other", ""):
                continue
            rows.append({"dataset": name, "action": action, "n_queries": n})
    return rows


def write_motion_labels(rows: list[dict], path: Path = MOTION_LABELS_PATH, overwrite: bool = False) -> Path:
    """Write the rule-v1 CSV (never overwrites an existing, possibly human-edited, file by default)."""

    path = Path(path)
    if path.exists() and not overwrite:
        raise FileExistsError(f"{path} exists (human edits are kept); pass overwrite=True to replace it")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MOTION_FIELDS)
        w.writeheader()
        for r in rows:
            label, cue, reason = motion_label(r["action"])
            w.writerow({"dataset": r["dataset"], "action": r["action"], "needs_motion": label,
                        "single_frame_cue": cue, "reason": reason, "n_queries": r.get("n_queries", ""),
                        "status": MOTION_RULE_VERSION})
    return path


def load_motion_rows(path: Path = MOTION_LABELS_PATH) -> dict[tuple[str, str], dict]:
    """``(dataset, action_key) -> CSV row`` (needs_motion, single_frame_cue, status, ...)."""

    path = Path(path)
    if not path.is_file():
        return {}
    with path.open(encoding="utf-8", newline="") as fh:
        return {(r["dataset"].strip(), action_key(r["action"])): r for r in csv.DictReader(fh)}


def load_motion_labels(path: Path = MOTION_LABELS_PATH) -> dict[tuple[str, str], str]:
    """``(dataset, action_key) -> yes/no/unclear``; empty dict if the CSV is missing."""

    path = Path(path)
    if not path.is_file():
        return {}
    out = {}
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            label = (r.get("needs_motion") or "").strip().lower()
            if label not in MOTION_VALUES:
                raise ValueError(f"{path}: needs_motion must be one of {MOTION_VALUES}, got {label!r} ({r})")
            out[(r["dataset"].strip(), action_key(r["action"]))] = label
    return out


# --------------------------------------------------------------------------- sanity checks


def max_feature_diff(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    a = a / np.linalg.norm(a, axis=1, keepdims=True).clip(min=1e-12)
    b = b / np.linalg.norm(b, axis=1, keepdims=True).clip(min=1e-12)
    return float(np.abs(a - b).max()) if a.size else 0.0


def order_invariance_check(model: str, feats: dict[str, np.ndarray], metrics: dict[str, dict] | None = None,
                           tol: float = 1e-3) -> dict:
    """ordered8 vs shuffled8 / reversed8 (and single vs repeat8) feature and Rank-1 agreement.

    For frame-averaging image encoders the result must be invariant: ``passed`` is True/False.
    For video encoders the differences are reported and ``passed`` is None (not expected).
    """

    expected = not is_video_model(model)
    pairs = [("ordered8", "shuffled8"), ("ordered8", "reversed8"), ("single", "repeat8")]
    out: dict = {"model": model, "order_invariant_expected": expected, "tolerance": tol, "pairs": {}}
    ok = True
    for a, b in pairs:
        if a not in feats or b not in feats:
            continue
        diff = max_feature_diff(feats[a], feats[b])
        rec = {"max_abs_feature_diff": round(diff, 6)}
        if metrics and a in metrics and b in metrics:
            r1 = {q: (metrics[a][q], metrics[b][q]) for q in metrics[a] if q in metrics[b]}
            rec["r1_delta"] = {q: round(float(y) - float(x), 4) for q, (x, y) in r1.items()}
            same = all(abs(float(y) - float(x)) < 1e-6 for x, y in r1.values())
        else:
            same = True
        rec["equal"] = bool(diff <= tol and same)
        ok = ok and rec["equal"]
        out["pairs"][f"{a}_vs_{b}"] = rec
    out["passed"] = (ok if out["pairs"] else None) if expected else None
    return out

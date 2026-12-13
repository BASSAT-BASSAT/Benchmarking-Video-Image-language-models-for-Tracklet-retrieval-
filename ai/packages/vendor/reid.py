"""Phase 1 re-identification boundary.

Matching is cosine between a query vector and indexed track vectors.
``identity_reference`` is always null. Person ids are removed from anything
returned to the backend, including search hits and event detections.
"""

from __future__ import annotations

import numpy as np

_DROPPED_KEYS = frozenset(
    {"person_id", "personId", "pid", "identity", "identity_id", "identityId"}
)


def cosine_scores(query: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    if matrix.size == 0:
        return np.zeros((0,), dtype=np.float32)
    return (matrix @ query.reshape(-1)).astype(np.float32)


def sanitize(value):
    """Drop person-id fields. Force ``identity_reference`` to null."""

    if isinstance(value, dict):
        cleaned = {}
        for key, item in value.items():
            if key in _DROPPED_KEYS:
                continue
            if key == "identity_reference":
                cleaned[key] = None
                continue
            cleaned[key] = sanitize(item)
        return cleaned
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    if isinstance(value, tuple):
        return [sanitize(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.floating):
        return float(value)
    if isinstance(value, np.integer):
        return int(value)
    return value


def public_hit(track: dict, score: float) -> dict:
    hit = {
        "track_id": track["track_id"],
        "camera_id": track["camera_id"],
        "video_id": track["video_id"],
        "score": float(score),
        "captions": list(track.get("captions") or []),
        "t_start": track.get("t_start"),
        "t_end": track.get("t_end"),
    }
    return sanitize(hit)

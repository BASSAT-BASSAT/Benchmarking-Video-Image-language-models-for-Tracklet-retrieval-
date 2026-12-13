"""``detect_events``: score live frames for the five labels.

Does not track people, does not read the index, and does not apply a cooldown.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from ai.packages.vendor.encoder import load_encoder
from ai.packages.vendor.events_runtime import score_events
from ai.packages.vendor.frames import materialize_frames
from ai.packages.vendor.manifest import (
    EVENT_LABELS,
    LABEL_VERSION,
    PACKAGE_NAME,
    PACKAGE_VERSION,
)
from ai.packages.vendor.reid import sanitize


def detect_events(
    camera_id: str,
    frames,
    *,
    model_key: str = "pe_core_b16_ft",
    threshold: float = 0.20,
    encoder=None,
    work_dir: str | Path | None = None,
) -> dict:
    """Score ``frames`` for fight, fall, crowd_formation, fire, and running.

    ``frames`` is a list of image paths, HxWx3 arrays, or one video path.
    Every frame at or above ``threshold`` is returned. Nothing is suppressed
    for repeating the same label.
    """

    if not camera_id:
        raise ValueError("camera_id is required")
    if work_dir is None:
        with tempfile.TemporaryDirectory(prefix="shawaf-events-") as temporary:
            return _score(camera_id, frames, model_key, threshold, encoder, Path(temporary))
    return _score(camera_id, frames, model_key, threshold, encoder, Path(work_dir))


def _score(camera_id, frames, model_key, threshold, encoder, root: Path) -> dict:
    _video_id, materialized = materialize_frames(frames, root / "_events_src", num_frames=16)
    enc = encoder if encoder is not None else load_encoder(model_key)
    scored = score_events(enc, [frame.path for frame in materialized], threshold=threshold)
    return sanitize(
        {
            "package": PACKAGE_NAME,
            "package_version": PACKAGE_VERSION,
            "camera_id": camera_id,
            "label_version": LABEL_VERSION,
            "labels": list(EVENT_LABELS),
            "cooldown_applied": False,
            "identity_reference": None,
            "label_scores": scored["label_scores"],
            "detections": scored["detections"],
        }
    )

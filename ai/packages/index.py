"""``index_video``: detect regions, link tracks, embed, write captions.

Tracking stays in this pipeline. Event detection does not call it.
``identity_reference`` on every track is null.
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

import numpy as np

from ai.packages.vendor.captions import caption_track
from ai.packages.vendor.detection import person_regions
from ai.packages.vendor.encoder import load_encoder
from ai.packages.vendor.frames import materialize_frames
from ai.packages.vendor.manifest import (
    METRIC,
    MODELS,
    NORMALIZED,
    PACKAGE_NAME,
    PACKAGE_VERSION,
    POOLING,
    config_sha256,
)
from ai.packages.vendor.reid import sanitize
from ai.packages.vendor.store import save_index
from ai.packages.vendor.tracking import link_tracks
from ai.packages.vendor.vectors import l2_rows


def index_video(
    video,
    *,
    camera_id: str,
    index_dir: str | Path,
    boxes: Sequence | None = None,
    vocabulary: Sequence[str] | None = None,
    video_id: str | None = None,
    model_key: str = "pe_core_b16_ft",
    num_frames: int = 16,
    fps: float = 1.0,
    timestamps: Sequence[float] | None = None,
    caption_threshold: float = 0.15,
    encoder=None,
) -> dict:
    """Index one clip into ``index_dir``.

    ``boxes`` is optional output from the SCRUM-39 person detector: one list
    of ``{"xyxy": [x1, y1, x2, y2]}`` per frame. Person-id fields on a box are
    dropped. Omit ``boxes`` to embed each frame as a single full-frame track.
    """

    if not camera_id:
        raise ValueError("camera_id is required")
    root = Path(index_dir)
    derived_id, frames = materialize_frames(video, root / "_src", num_frames=num_frames)
    video_name = video_id or derived_id
    regions = person_regions(frames, boxes)
    linked = link_tracks(regions, camera_id=camera_id)
    enc = encoder if encoder is not None else load_encoder(model_key)
    by_index = {frame.index: frame for frame in frames}

    if linked:
        clips = [[by_index[index].path for index in track.frame_indices] for track in linked]
        matrix = l2_rows(np.asarray(enc.encode_videos(clips), dtype=np.float32))
    else:
        width = int(MODELS.get(model_key, {}).get("expected_dim") or 0)
        matrix = np.zeros((0, width), dtype=np.float32)

    public_tracks = []
    for row, track in enumerate(linked):
        t_start, t_end = _times(track.frame_indices, timestamps, fps)
        public_tracks.append(
            {
                "track_id": track.track_id,
                "camera_id": camera_id,
                "video_id": video_name,
                "t_start": t_start,
                "t_end": t_end,
                "frame_indices": list(track.frame_indices),
                "boxes": track.boxes,
                "embedding_ref": f"vectors.npz#{track.track_id}",
                "captions": caption_track(
                    enc,
                    matrix[row],
                    vocabulary,
                    threshold=caption_threshold,
                ),
                "identity_reference": None,
            }
        )

    dim = int(matrix.shape[1]) if matrix.ndim == 2 else 0
    card = MODELS.get(model_key, {})
    manifest = {
        "package": PACKAGE_NAME,
        "package_version": PACKAGE_VERSION,
        "config_sha256": config_sha256(),
        "camera_id": camera_id,
        "video_id": video_name,
        "model": {
            "key": model_key,
            "label": card.get("label", model_key),
            "checkpoint": card.get("checkpoint", model_key),
            "version": card.get("checkpoint", model_key),
        },
        "embedding_space": {
            "dim": dim,
            "metric": METRIC,
            "normalized": NORMALIZED,
            "pooling": POOLING,
            "space_id": f"{model_key}:{dim}",
        },
        "identity_reference": None,
        "tracks": public_tracks,
    }
    return sanitize(save_index(root, manifest=manifest, tracks=public_tracks, vectors=matrix))


def _times(frame_indices: list[int], timestamps: Sequence[float] | None, fps: float) -> tuple[float, float]:
    if not frame_indices:
        return 0.0, 0.0
    if timestamps is not None:
        return float(timestamps[frame_indices[0]]), float(timestamps[frame_indices[-1]])
    if fps <= 0:
        raise ValueError("fps must be > 0")
    return frame_indices[0] / fps, frame_indices[-1] / fps

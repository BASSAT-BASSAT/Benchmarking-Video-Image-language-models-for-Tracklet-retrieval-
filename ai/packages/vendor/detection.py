"""Person regions for ``index_video``.

This repo does not ship the SCRUM-39 detector. Pass that detector's boxes in.
With no boxes, each frame is one full-frame region so the clip still gets an
embedding. ``detect_events`` does not call this module.
"""

from __future__ import annotations

from dataclasses import dataclass

from ai.packages.vendor.frames import Frame

_DROPPED_BOX_KEYS = ("person_id", "personId", "pid", "identity", "identity_id")


@dataclass(frozen=True)
class Region:
    frame_index: int
    xyxy: tuple[float, float, float, float]
    space: str
    source: str


def person_regions(frames: list[Frame], boxes) -> list[list[Region]]:
    if boxes is None:
        return [[_full_frame(frame)] for frame in frames]
    if len(boxes) != len(frames):
        raise ValueError(
            f"boxes must have one list per frame ({len(frames)} frames, {len(boxes)} lists)"
        )
    regions: list[list[Region]] = []
    for frame, frame_boxes in zip(frames, boxes, strict=True):
        row: list[Region] = []
        for raw in frame_boxes:
            if not isinstance(raw, dict):
                raise TypeError("each box must be a dict with xyxy")
            for key in _DROPPED_BOX_KEYS:
                if key in raw:
                    raw = {k: v for k, v in raw.items() if k not in _DROPPED_BOX_KEYS}
            xyxy = tuple(float(value) for value in raw["xyxy"])
            if len(xyxy) != 4:
                raise ValueError("xyxy must have 4 numbers")
            space = str(raw.get("space") or "pixels")
            source = str(raw.get("source") or "provided")
            row.append(Region(frame.index, xyxy, space, source))
        regions.append(row)
    return regions


def _full_frame(frame: Frame) -> Region:
    if frame.width and frame.height:
        box = (0.0, 0.0, float(frame.width), float(frame.height))
        space = "pixels"
    else:
        box = (0.0, 0.0, 1.0, 1.0)
        space = "normalized"
    return Region(frame.index, box, space, "full_frame")

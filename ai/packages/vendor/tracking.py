"""Frame-to-frame tracks inside ``index_video`` only.

A box links to a track from the previous frame when IoU is at least 0.3.
This is trajectory bookkeeping for embeddings. It is not a person identity,
and ``detect_events`` does not import this module.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ai.packages.vendor.detection import Region


@dataclass
class Track:
    track_id: str
    frame_indices: list[int] = field(default_factory=list)
    boxes: list[dict] = field(default_factory=list)

    @property
    def last_xyxy(self) -> tuple[float, float, float, float]:
        xyxy = self.boxes[-1]["xyxy"]
        return (float(xyxy[0]), float(xyxy[1]), float(xyxy[2]), float(xyxy[3]))


def link_tracks(
    regions: list[list[Region]],
    *,
    camera_id: str,
    iou_min: float = 0.3,
) -> list[Track]:
    active: list[Track] = []
    finished: list[Track] = []
    counter = 0

    for frame_regions in regions:
        used: set[int] = set()
        still_active: list[Track] = []
        for track in active:
            best_index = None
            best_iou = iou_min
            for index, region in enumerate(frame_regions):
                if index in used:
                    continue
                score = _iou(track.last_xyxy, region.xyxy)
                if score >= best_iou:
                    best_iou = score
                    best_index = index
            if best_index is None:
                finished.append(track)
                continue
            used.add(best_index)
            _append(track, frame_regions[best_index])
            still_active.append(track)
        for index, region in enumerate(frame_regions):
            if index in used:
                continue
            track = Track(track_id=f"{camera_id}-t{counter:04d}")
            counter += 1
            _append(track, region)
            still_active.append(track)
        active = still_active
    finished.extend(active)
    return finished


def _append(track: Track, region: Region) -> None:
    track.frame_indices.append(region.frame_index)
    track.boxes.append(
        {
            "frame_index": region.frame_index,
            "xyxy": [float(value) for value in region.xyxy],
            "space": region.space,
            "source": region.source,
        }
    )


def _iou(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    ix1 = max(a[0], b[0])
    iy1 = max(a[1], b[1])
    ix2 = min(a[2], b[2])
    iy2 = min(a[3], b[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    if inter <= 0.0:
        return 0.0
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    union = area_a + area_b - inter
    if union <= 0.0:
        return 0.0
    return inter / union

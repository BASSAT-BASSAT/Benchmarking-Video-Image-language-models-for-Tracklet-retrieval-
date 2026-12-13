"""Turn a video path, a directory, or in-memory frames into image paths."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import numpy as np

from shawaf_vlm.sampling import is_video_file

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".ppm"}


@dataclass(frozen=True)
class Frame:
    index: int
    path: Path
    width: int | None
    height: int | None


def materialize_frames(source, dest: Path, *, num_frames: int = 16) -> tuple[str, list[Frame]]:
    """Return ``(video_id, frames)``.

    A video file is sampled to ``num_frames``. An explicit list of frames is
    kept as given: the caller already chose which frames to index.
    """

    dest.mkdir(parents=True, exist_ok=True)
    if isinstance(source, (str, Path)):
        return _from_path(Path(source), dest, num_frames=num_frames)
    if isinstance(source, Sequence) and not isinstance(source, (str, bytes)):
        return _from_sequence(source, dest)
    raise TypeError("video must be a path or a sequence of paths or HxWx3 arrays")


def _from_path(path: Path, dest: Path, *, num_frames: int) -> tuple[str, list[Frame]]:
    if path.is_dir():
        files = sorted(item for item in path.iterdir() if item.suffix.lower() in IMAGE_SUFFIXES)
        if not files:
            raise ValueError(f"No images in {path}")
        return path.name, [_frame_from_path(index, item) for index, item in enumerate(files)]
    if is_video_file(path):
        from shawaf_vlm.sampling import sample_video_frame_paths

        sampled = sample_video_frame_paths(
            path,
            num_frames=num_frames,
            cache_dir=dest / "_video_frames",
        )
        if not sampled:
            raise ValueError(f"Could not read frames from {path}")
        return path.stem, [_frame_from_path(index, item) for index, item in enumerate(sampled)]
    if path.suffix.lower() in IMAGE_SUFFIXES:
        return path.stem, [_frame_from_path(0, path)]
    raise ValueError(f"Not a video, image, or frame directory: {path}")


def _from_sequence(source: Sequence, dest: Path) -> tuple[str, list[Frame]]:
    frames: list[Frame] = []
    for index, item in enumerate(source):
        if isinstance(item, (str, Path)):
            frames.append(_frame_from_path(index, Path(item)))
            continue
        array = np.asarray(item)
        if array.ndim != 3 or array.shape[2] != 3:
            raise ValueError("each frame array must be HxWx3 RGB")
        out = dest / "_frames" / f"frame_{index:04d}.ppm"
        out.parent.mkdir(parents=True, exist_ok=True)
        _write_ppm(out, array)
        height, width = int(array.shape[0]), int(array.shape[1])
        frames.append(Frame(index, out, width, height))
    if not frames:
        raise ValueError("no frames")
    return "frames", frames


def _frame_from_path(index: int, path: Path) -> Frame:
    if not path.is_file():
        raise FileNotFoundError(path)
    return Frame(index, path, None, None)


def _write_ppm(path: Path, array: np.ndarray) -> None:
    image = np.ascontiguousarray(array, dtype=np.uint8)
    height, width = image.shape[:2]
    header = f"P6\n{width} {height}\n255\n".encode("ascii")
    path.write_bytes(header + image.tobytes())

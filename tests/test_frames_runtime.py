from pathlib import Path

import numpy as np
import pytest
from PIL import Image

torch = pytest.importorskip("torch")

from shawaf_vlm.models.runtime import frames_to_uint8_tchw


def _write(tmp_path: Path, name: str, side: int, value: int) -> Path:
    path = tmp_path / name
    Image.fromarray(np.full((side, side, 3), value, dtype=np.uint8)).save(path)
    return path


def test_same_size_frames_are_not_resized(tmp_path):
    paths = [_write(tmp_path, f"{i}.png", 100, 10 * i) for i in range(3)]
    out = frames_to_uint8_tchw(paths, size=224)
    assert tuple(out.shape) == (3, 3, 100, 100)
    assert out.dtype == torch.uint8


def test_mixed_size_letterboxed_frames_stack_at_model_size(tmp_path):
    # Alexandria letterboxed crops: square, but a different side per frame.
    paths = [_write(tmp_path, "a.png", 484, 50), _write(tmp_path, "b.png", 536, 200)]
    out = frames_to_uint8_tchw(paths, size=224)
    assert tuple(out.shape) == (2, 3, 224, 224)
    assert int(out[0].float().mean()) == 50 and int(out[1].float().mean()) == 200


def test_mixed_size_without_target_still_fails_loudly(tmp_path):
    paths = [_write(tmp_path, "a.png", 32, 0), _write(tmp_path, "b.png", 48, 0)]
    with pytest.raises(RuntimeError):
        frames_to_uint8_tchw(paths)

"""Frame-input fixes for qwen3_vl_embed_2b (mixed sizes) and internvideo2_s2_1b (4-frame tower)."""

from pathlib import Path

import numpy as np
from PIL import Image

from shawaf_vlm.models.qwen3_vl_embedding import _common_frame_size


def _img(path: Path, side: int) -> Path:
    Image.new("RGB", (side, side)).save(path)
    return path


def test_common_frame_size_none_when_equal(tmp_path: Path) -> None:
    paths = [_img(tmp_path / f"{i}.png", 64) for i in range(3)]
    assert _common_frame_size(paths) is None


def test_common_frame_size_smallest_when_mixed(tmp_path: Path) -> None:
    paths = [_img(tmp_path / "a.png", 512), _img(tmp_path / "b.png", 576)]
    assert _common_frame_size(paths) == (512, 512)


def test_internvideo2_s2_samples_four_frames(monkeypatch, tmp_path: Path) -> None:
    import torch

    import shawaf_vlm.models.internvideo2_s2 as mod

    seen = {}

    def fake(paths, size=None):
        seen["paths"] = list(paths)
        return torch.zeros(len(paths), 3, 224, 224, dtype=torch.uint8)

    monkeypatch.setattr(mod, "frames_to_uint8_tchw", fake)
    enc = object.__new__(mod.InternVideo2S2Encoder) if hasattr(mod, "InternVideo2S2Encoder") else None
    if enc is None:
        cls = next(v for v in vars(mod).values() if isinstance(v, type) and hasattr(v, "_frames_to_model"))
        enc = object.__new__(cls)
    paths = [tmp_path / f"{i}.png" for i in range(8)]
    out = enc._frames_to_model(paths)
    assert len(seen["paths"]) == mod.NUM_FRAMES == 4
    assert seen["paths"][0] == paths[0] and seen["paths"][-1] == paths[-1]
    assert out.shape[0] == 4
    assert np.all(np.diff([int(p.stem) for p in seen["paths"]]) > 0)

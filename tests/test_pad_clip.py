"""Fixed-length video models get short clips padded with the last frame (temporal 'single' condition)."""

import pytest

from shawaf_vlm.models.runtime import pad_clip


def test_single_frame_becomes_repeat():
    assert pad_clip(["a"], 8) == ["a"] * 8


def test_short_clip_repeats_last_and_full_clip_unchanged():
    assert pad_clip(["a", "b"], 4) == ["a", "b", "b", "b"]
    clip = [str(i) for i in range(8)]
    assert pad_clip(clip, 8) == clip
    assert pad_clip(clip + ["x"], 8) == clip + ["x"]


def test_empty_clip_raises():
    with pytest.raises(ValueError):
        pad_clip([], 8)

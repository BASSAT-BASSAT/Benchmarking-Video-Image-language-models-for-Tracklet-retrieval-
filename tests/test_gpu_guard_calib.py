"""GPU idle guard and calibration manifest helpers (CPU-only)."""

from __future__ import annotations

from pathlib import Path

import pytest

from shawaf_vlm.finetune.data import FinetuneSample
from shawaf_vlm.optim.gpu_guard import GpuStatus, assert_gpu_idle, query_gpu


def test_gpu_status_idle_when_low_util_no_pids() -> None:
    status = GpuStatus(
        utilization=0.0,
        memory_used_mb=100.0,
        memory_total_mb=8000.0,
        compute_pids=(),
        compute_names=(),
        raw="0, 100, 8000",
    )
    assert status.idle is True


def test_gpu_status_busy_with_compute_pid() -> None:
    status = GpuStatus(
        utilization=0.0,
        memory_used_mb=100.0,
        memory_total_mb=8000.0,
        compute_pids=(12345,),
        compute_names=("python.exe",),
        raw="0, 100, 8000",
    )
    assert status.idle is False


def test_assert_gpu_idle_raises_when_busy(monkeypatch) -> None:
    busy = GpuStatus(99.0, 7000.0, 8000.0, (1,), ("python.exe",), "99, 7000, 8000")
    monkeypatch.setattr("shawaf_vlm.optim.gpu_guard.query_gpu", lambda index=0: busy)
    with pytest.raises(RuntimeError, match="GPU is busy"):
        assert_gpu_idle()


def test_prepare_calib_identity_balance(tmp_path: Path) -> None:
    import importlib.util

    path = Path(__file__).resolve().parents[1] / "scripts" / "prepare_pe_calibration.py"
    spec = importlib.util.spec_from_file_location("prepare_pe_calibration", path)
    assert spec is not None and spec.loader is not None
    calib = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(calib)

    rows = [
        FinetuneSample(f"a{i}.jpg", "pid_a", ("cap a",), "train", "rstpreid", base_dir=str(tmp_path))
        for i in range(10)
    ] + [
        FinetuneSample(f"b{i}.jpg", "pid_b", ("cap b",), "train", "rstpreid", base_dir=str(tmp_path))
        for i in range(2)
    ]
    picked = calib._identity_balanced_sample(rows, n=6, seed=0)
    assert len(picked) == 6
    counts = {}
    for sample in picked:
        counts[sample.person_id] = counts.get(sample.person_id, 0) + 1
    assert counts["pid_b"] == 2
    assert counts["pid_a"] == 4


def test_query_gpu_smoke() -> None:
    """Live nvidia-smi if present; skip otherwise."""
    try:
        status = query_gpu()
    except RuntimeError as exc:
        pytest.skip(str(exc))
    assert status.utilization is not None or status.raw

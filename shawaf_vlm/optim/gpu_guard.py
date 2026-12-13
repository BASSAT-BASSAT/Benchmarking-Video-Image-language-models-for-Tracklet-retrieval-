"""Refuse CUDA work while another compute job owns the GPU.

Usage::

    from shawaf_vlm.optim.gpu_guard import assert_gpu_idle, wait_until_gpu_idle
    wait_until_gpu_idle()  # blocks until idle

CLI::

    python -m shawaf_vlm.optim.gpu_guard --wait
    python -m shawaf_vlm.optim.gpu_guard --check
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from dataclasses import dataclass

# WDDM always lists the desktop / IDE. These are not training jobs.
_IGNORE_NAME_SUBSTR = (
    "cursor.exe",
    "code.exe",
    "devenv.exe",
    "dwm.exe",
    "explorer.exe",
    "system",
    "nvidia overlay",
    "textinputhost.exe",
    "shellexperiencehost.exe",
    "applicationframehost.exe",
)


@dataclass(frozen=True)
class GpuStatus:
    utilization: float | None
    memory_used_mb: float | None
    memory_total_mb: float | None
    compute_pids: tuple[int, ...]
    compute_names: tuple[str, ...]
    raw: str

    @property
    def idle(self) -> bool:
        # Foreign compute jobs always mean busy.
        if self.compute_pids:
            return False
        # No listed compute apps: treat as idle unless a large CUDA context remains.
        # Desktop / IDE can spike utilization.gpu without owning real VRAM.
        if (
            self.memory_used_mb is not None
            and self.memory_total_mb is not None
            and self.memory_total_mb > 0
            and (self.memory_used_mb / self.memory_total_mb) > 0.40
        ):
            return False
        return True


def _run_nvidia_smi(query: str) -> str:
    return subprocess.check_output(
        ["nvidia-smi", f"--query-gpu={query}", "--format=csv,noheader,nounits"],
        text=True,
        stderr=subprocess.STDOUT,
    ).strip()


def _ignored_name(name: str) -> bool:
    lower = name.lower()
    return any(token in lower for token in _IGNORE_NAME_SUBSTR)


def _compute_apps() -> tuple[tuple[int, ...], tuple[str, ...]]:
    try:
        text = subprocess.check_output(
            ["nvidia-smi", "--query-compute-apps=pid,process_name", "--format=csv,noheader"],
            text=True,
            stderr=subprocess.STDOUT,
        ).strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return (), ()
    pids: list[int] = []
    names: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.upper() == "N/A":
            continue
        parts = [p.strip() for p in line.split(",")]
        if not parts:
            continue
        try:
            pid = int(parts[0])
        except ValueError:
            continue
        if pid == os.getpid():
            continue
        name = parts[1] if len(parts) > 1 else ""
        if _ignored_name(name):
            continue
        pids.append(pid)
        names.append(name)
    return tuple(pids), tuple(names)


def query_gpu(index: int = 0) -> GpuStatus:
    """Return utilization / memory / compute PIDs for one GPU."""

    try:
        util_line = _run_nvidia_smi("utilization.gpu,memory.used,memory.total")
    except FileNotFoundError as exc:
        raise RuntimeError("nvidia-smi not found; cannot guard the GPU") from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"nvidia-smi failed: {exc.output}") from exc

    lines = [ln.strip() for ln in util_line.splitlines() if ln.strip()]
    if not lines:
        raise RuntimeError("nvidia-smi returned no GPU rows")
    if index >= len(lines):
        raise IndexError(f"GPU index {index} out of range (found {len(lines)})")
    parts = [p.strip() for p in lines[index].split(",")]
    util = mem_used = mem_total = None
    try:
        util = float(parts[0])
        mem_used = float(parts[1])
        mem_total = float(parts[2])
    except (IndexError, ValueError):
        pass
    pids, names = _compute_apps()
    return GpuStatus(
        utilization=util,
        memory_used_mb=mem_used,
        memory_total_mb=mem_total,
        compute_pids=pids,
        compute_names=names,
        raw=lines[index],
    )


def assert_gpu_idle(*, index: int = 0) -> GpuStatus:
    status = query_gpu(index=index)
    if not status.idle:
        raise RuntimeError(
            "GPU is busy — refuse CUDA work. "
            f"util={status.utilization}% mem={status.memory_used_mb}/{status.memory_total_mb} MiB "
            f"compute_pids={list(status.compute_pids)} names={list(status.compute_names)}. "
            "Wait or stop the other job first."
        )
    return status


def wait_until_gpu_idle(
    *,
    index: int = 0,
    poll_seconds: float = 30.0,
    timeout_seconds: float | None = None,
    log=print,
) -> GpuStatus:
    """Block until the GPU looks idle. Never launches CUDA itself."""

    started = time.monotonic()
    while True:
        status = query_gpu(index=index)
        if status.idle:
            log(
                f"[gpu_guard] idle: util={status.utilization}% "
                f"mem={status.memory_used_mb}/{status.memory_total_mb} MiB"
            )
            return status
        elapsed = time.monotonic() - started
        if timeout_seconds is not None and elapsed >= timeout_seconds:
            raise TimeoutError(
                f"GPU still busy after {timeout_seconds:.0f}s "
                f"(util={status.utilization}%, pids={list(status.compute_pids)}, "
                f"names={list(status.compute_names)})"
            )
        log(
            f"[gpu_guard] busy (util={status.utilization}%, "
            f"mem={status.memory_used_mb}/{status.memory_total_mb} MiB, "
            f"pids={list(status.compute_pids)}, names={list(status.compute_names)}); "
            f"sleeping {poll_seconds:.0f}s"
        )
        time.sleep(poll_seconds)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check / wait for an idle NVIDIA GPU.")
    parser.add_argument("--index", type=int, default=0)
    parser.add_argument("--check", action="store_true", help="Exit 0 if idle, 1 if busy.")
    parser.add_argument("--wait", action="store_true", help="Block until idle.")
    parser.add_argument("--poll-seconds", type=float, default=30.0)
    parser.add_argument("--timeout-seconds", type=float, default=None)
    args = parser.parse_args(argv)
    if args.wait:
        wait_until_gpu_idle(
            index=args.index,
            poll_seconds=args.poll_seconds,
            timeout_seconds=args.timeout_seconds,
        )
        return 0
    status = query_gpu(index=args.index)
    print(
        f"util={status.utilization}% mem={status.memory_used_mb}/{status.memory_total_mb} MiB "
        f"pids={list(status.compute_pids)} names={list(status.compute_names)} idle={status.idle}"
    )
    return 0 if status.idle else 1


if __name__ == "__main__":
    sys.exit(main())

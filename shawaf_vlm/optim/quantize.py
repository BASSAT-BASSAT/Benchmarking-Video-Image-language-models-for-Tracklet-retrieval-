"""NVIDIA ModelOpt INT8 / FP8 PTQ and QAT-with-distillation wrappers.

Importing this module does not import ModelOpt. The helpers raise a clear
``ImportError`` until ``pip install -e ".[optim]"`` (or requirements-optim.txt)
is available.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from torch import nn

Precision = str  # "int8" | "fp8"


def _load_modelopt():
    try:
        import modelopt.torch.distill as mtd
        import modelopt.torch.quantization as mtq
    except ImportError as exc:
        raise ImportError(
            'NVIDIA ModelOpt is required. Install with: pip install -e ".[optim]" '
            "or pip install -r requirements-optim.txt (WSL2)."
        ) from exc
    return mtq, mtd


def _batch_images(batch):
    if isinstance(batch, (tuple, list)):
        return batch[0]
    if isinstance(batch, dict):
        for key in ("image", "images", "pixel_values"):
            if key in batch:
                return batch[key]
    return batch


def _config_for(mtq: Any, precision: Precision) -> Any:
    precision = precision.lower()
    if precision == "int8":
        for name in ("INT8_SMOOTHQUANT_CFG", "INT8_DEFAULT_CFG"):
            if hasattr(mtq, name):
                return getattr(mtq, name)
        return {"quant_algo": "int8"}
    if precision == "fp8":
        for name in ("FP8_DEFAULT_CFG", "FP8_CFG"):
            if hasattr(mtq, name):
                return getattr(mtq, name)
        return {"quant_algo": "fp8"}
    raise ValueError(f"unsupported PTQ precision {precision!r}; use int8 or fp8")


def quantize_ptq(
    model: nn.Module,
    calib_loader: Iterable,
    *,
    precision: Precision = "int8",
) -> nn.Module:
    """Post-training quantization. ``calib_loader`` yields image batches."""

    mtq, _ = _load_modelopt()
    config = _config_for(mtq, precision)

    def forward_loop(module: nn.Module) -> None:
        for batch in calib_loader:
            module(_batch_images(batch))

    return mtq.quantize(model, config, forward_loop)


def int8_ptq(model: nn.Module, calib_loader: Iterable) -> nn.Module:
    """Post-training INT8 quantization (SmoothQuant when ModelOpt provides it)."""

    return quantize_ptq(model, calib_loader, precision="int8")


def fp8_ptq(model: nn.Module, calib_loader: Iterable) -> nn.Module:
    """Post-training FP8 quantization (Ada / Blackwell GPUs such as RTX 5070)."""

    return quantize_ptq(model, calib_loader, precision="fp8")


def qat_kd(student: nn.Module, teacher: nn.Module, loader: Iterable, steps: int) -> nn.Module:
    """Quantization-aware training with the fp16 teacher, as in the ModelOpt distill guide."""

    if steps < 0:
        raise ValueError("steps must be >= 0")
    _, mtd = _load_modelopt()
    converted = mtd.convert(student, mode={"teacher_model": teacher})
    if steps == 0:
        return converted
    stream = iter(loader)
    for _ in range(steps):
        try:
            batch = next(stream)
        except StopIteration:
            break
        converted(_batch_images(batch))
    return converted

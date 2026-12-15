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


# Formats for the vision tower. ``deploy`` = how a real (not fake-quant) model of this format is exported:
# "onnx_qdq" (INT8 QuantizeLinear/DequantizeLinear, runs in ONNX Runtime), "onnx_nbits" (4-bit MatMulNBits,
# runs in ONNX Runtime) or None (accuracy only: needs TensorRT, which we do not ship).
FORMATS = {
    "int8_sq": {"cfg": "INT8_SMOOTHQUANT_CFG", "label": "INT8 W8A8 (SmoothQuant)", "deploy": "onnx_qdq"},
    "int4": {"cfg": "INT4_BLOCKWISE_WEIGHT_ONLY_CFG", "label": "INT4 weight-only, block 128", "deploy": "onnx_nbits"},
    "int4_awq": {"cfg": "INT4_AWQ_CFG", "label": "INT4 weight-only, AWQ", "deploy": None},
    "w4a8_awq": {"cfg": "W4A8_AWQ_BETA_CFG", "label": "INT4 weights + FP8 activations, AWQ (ModelOpt W4A8)", "deploy": None},
}
# The 16x16 patch-embedding conv is tiny and its kernel rows (16) are shorter than a 4-bit block (128).
_KEEP_FP = {"int4": ["*patch_embed*"], "int4_awq": ["*patch_embed*"], "w4a8_awq": ["*patch_embed*"]}


def format_config(fmt: str) -> dict:
    """A deep copy of ModelOpt's config for ``fmt`` with our extra full-precision layers appended."""

    import copy

    if fmt not in FORMATS:
        raise ValueError(f"unknown quant format {fmt!r}; choose one of {sorted(FORMATS)}")
    mtq, _ = _load_modelopt()
    cfg = copy.deepcopy(getattr(mtq, FORMATS[fmt]["cfg"]))
    rules = cfg["quant_cfg"]
    for pattern in _KEEP_FP.get(fmt, []):
        if isinstance(rules, list):  # ModelOpt >= 0.4x: ordered list of rules, later ones win
            rules.append({"quantizer_name": pattern, "enable": False})
        else:
            rules[pattern] = {"enable": False}
    return cfg


def quant_summary(module: nn.Module) -> dict:
    """Count enabled weight / activation quantizers (guards against a config that quantizes nothing)."""

    weights = acts = 0
    for name, sub in module.named_modules():
        if not getattr(sub, "is_enabled", False):
            continue
        if name.endswith("weight_quantizer"):
            weights += 1
        elif name.endswith("input_quantizer"):
            acts += 1
    return {"weight_quantizers": weights, "input_quantizers": acts}


def quantize_vision(module: nn.Module, fmt: str, batches) -> dict:
    """Fake-quantize ``module`` in place with ModelOpt (``batches``: re-iterable image tensors for calibration).

    Raises if no weight quantizer ended up enabled: ModelOpt's stock configs switch off modules whose name
    contains ``visual`` or ``vision_tower`` (they target LLMs), so quantizing from the wrong root silently does
    nothing.
    """

    mtq, _ = _load_modelopt()
    batches = list(batches)

    def forward_loop(m: nn.Module) -> None:
        for batch in batches:
            m(_batch_images(batch))

    mtq.quantize(module, format_config(fmt), forward_loop)
    summary = quant_summary(module)
    if summary["weight_quantizers"] == 0:
        raise RuntimeError(f"ModelOpt {fmt}: no weight quantizer enabled; the model was not quantized")
    return {"format": fmt, **FORMATS[fmt], **summary}


def save_quant_state(module: nn.Module, path, meta: dict | None = None) -> None:
    """ModelOpt state + weights (incl. quantizer scales), restorable onto a freshly built model."""

    import modelopt.torch.opt as mto
    import torch

    torch.save({"modelopt_state": mto.modelopt_state(module), "state_dict": module.state_dict(),
                "meta": meta or {}}, path)


def restore_quant_state(module: nn.Module, path) -> dict:
    """Inverse of ``save_quant_state``; returns the saved meta. ``module`` keeps its device and dtype."""

    import modelopt.torch.opt as mto
    import torch

    ckpt = torch.load(path, map_location="cpu", weights_only=False)
    ref = next(module.parameters())
    mto.restore_from_modelopt_state(module, ckpt["modelopt_state"])
    module.load_state_dict(ckpt["state_dict"])
    module.to(device=ref.device)
    for p in module.parameters():
        p.data = p.data.to(ref.dtype)
    # QAT trains in fp32, so its scales (amax, SmoothQuant pre_quant_scale) are fp32; in an fp16 model a fp32
    # pre_quant_scale would turn the activations fp32 ("mat1 and mat2 must have the same dtype")
    for sub in module.modules():
        for name, buf in list(sub.named_buffers(recurse=False)):
            if buf is not None and buf.is_floating_point() and buf.dtype != ref.dtype:
                setattr(sub, name, buf.to(ref.dtype))
    summary = quant_summary(module)
    if summary["weight_quantizers"] == 0:
        raise RuntimeError(f"{path}: restored model has no enabled weight quantizer")
    return {**ckpt.get("meta", {}), **summary}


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

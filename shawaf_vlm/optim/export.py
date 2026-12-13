"""Export a vision module to ONNX. TensorRT itself is not invoked here."""

from __future__ import annotations

from pathlib import Path

import torch
from torch import nn

Precision = str  # "fp16" | "fp8" | "int8"


def trtexec_command(
    onnx_path: Path | str,
    image_size: int,
    *,
    precision: Precision = "fp16",
    engine_path: Path | str | None = None,
    min_batch: int = 1,
    opt_batch: int = 16,
    max_batch: int = 64,
    workspace_mib: int = 4096,
) -> str:
    """Return a ``trtexec`` command string (never executed)."""

    path = Path(onnx_path)
    engine = Path(engine_path) if engine_path is not None else path.with_suffix(".plan")
    shape = f"3x{image_size}x{image_size}"
    flags = [f"--onnx={path}", f"--saveEngine={engine}", f"--memPoolSize=workspace:{workspace_mib}"]
    precision = precision.lower()
    if precision == "fp16":
        flags.append("--fp16")
    elif precision == "fp8":
        flags.extend(["--fp8", "--fp16"])
    elif precision == "int8":
        flags.extend(["--int8", "--fp16"])
    else:
        raise ValueError(f"unsupported precision {precision!r}; use fp16, fp8, or int8")
    flags.append(f"--minShapes=images:{min_batch}x{shape}")
    flags.append(f"--optShapes=images:{opt_batch}x{shape}")
    flags.append(f"--maxShapes=images:{max_batch}x{shape}")
    return "trtexec " + " ".join(flags)


def export_module_onnx(
    module: nn.Module,
    path: Path | str,
    image_size: int,
    opset: int = 17,
    *,
    device: str = "cpu",
) -> Path:
    """Export ``module(images)`` with a dynamic batch axis. ``images`` is NCHW."""

    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    dummy = torch.zeros(1, 3, image_size, image_size, device=device)
    module.eval()
    module.to(device)
    try:
        torch.onnx.export(
            module,
            dummy,
            str(destination),
            input_names=["images"],
            output_names=["embeddings"],
            dynamic_axes={"images": {0: "batch"}, "embeddings": {0: "batch"}},
            opset_version=opset,
            dynamo=False,
        )
    except TypeError:
        torch.onnx.export(
            module,
            dummy,
            str(destination),
            input_names=["images"],
            output_names=["embeddings"],
            dynamic_axes={"images": {0: "batch"}, "embeddings": {0: "batch"}},
            opset_version=opset,
        )
    return destination


def export_text_module_onnx(
    module: nn.Module,
    path: Path | str,
    seq_len: int,
    opset: int = 17,
    *,
    device: str = "cpu",
) -> Path:
    """Export ``module(tokens)`` with dynamic batch. ``tokens`` is (N, L) int64."""

    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    dummy = torch.zeros(1, seq_len, dtype=torch.long, device=device)
    module.eval()
    module.to(device)
    try:
        torch.onnx.export(
            module,
            dummy,
            str(destination),
            input_names=["tokens"],
            output_names=["embeddings"],
            dynamic_axes={"tokens": {0: "batch"}, "embeddings": {0: "batch"}},
            opset_version=opset,
            dynamo=False,
        )
    except TypeError:
        torch.onnx.export(
            module,
            dummy,
            str(destination),
            input_names=["tokens"],
            output_names=["embeddings"],
            dynamic_axes={"tokens": {0: "batch"}, "embeddings": {0: "batch"}},
            opset_version=opset,
        )
    return destination

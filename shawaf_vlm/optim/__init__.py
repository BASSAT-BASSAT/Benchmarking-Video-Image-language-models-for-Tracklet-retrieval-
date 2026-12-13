"""Optional ONNX / ModelOpt / TensorRT deployment helpers.

EXPERIMENTAL: full speedups need the WSL2 TensorRT stack
(``scripts/setup_modelopt_wsl.sh``). Always call ``gpu_guard`` before CUDA.
"""

from shawaf_vlm.optim.export import export_module_onnx, export_text_module_onnx, trtexec_command
from shawaf_vlm.optim.quantize import fp8_ptq, int8_ptq, qat_kd, quantize_ptq

# gpu_guard is imported lazily so ``python -m shawaf_vlm.optim.gpu_guard`` is clean.


def __getattr__(name: str):
    if name in {"assert_gpu_idle", "query_gpu", "wait_until_gpu_idle"}:
        from shawaf_vlm.optim import gpu_guard

        return getattr(gpu_guard, name)
    raise AttributeError(name)


__all__ = [
    "assert_gpu_idle",
    "export_module_onnx",
    "export_text_module_onnx",
    "fp8_ptq",
    "int8_ptq",
    "qat_kd",
    "quantize_ptq",
    "query_gpu",
    "trtexec_command",
    "wait_until_gpu_idle",
]

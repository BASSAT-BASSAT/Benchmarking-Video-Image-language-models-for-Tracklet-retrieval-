"""Run a registry encoder's vision tower through ONNX Runtime (TensorRT EP) instead of PyTorch.

Used by ``scripts/eval_protocol.py --ort-vision`` so the accuracy of a deployed engine (TensorRT FP16, or
TensorRT INT8 from the QDQ graph ``scripts/deploy_compress.py`` times) is measured under the frozen
protocol: same frames, letterbox, pooling and metrics; only the image forward pass changes. The text
tower stays in PyTorch FP16.
"""

from __future__ import annotations

from pathlib import Path

PRECISIONS = ("trt_fp16", "trt_int8", "cuda_fp32", "cpu_fp32")  # cpu_fp32: local debugging only

# INT8 QDQ settings TensorRT can build: symmetric scales (TensorRT rejects non-zero zero points), only the
# matrix multiplications quantized (not LayerNorm or bias vectors), biases left in float.
TRT_QDQ_OP_TYPES = ["MatMul", "Gemm", "Conv"]
TRT_QDQ_EXTRA = {"ActivationSymmetric": True, "WeightSymmetric": True, "QuantizeBias": False}
# Bump when the engine setup changes: notebook 8 re-runs accuracy files written under another spec.
ENGINE_SPEC = "trt-strict-symqdq-v1"


def strict_session(onnx_path: Path | str, provider: str, opts: dict, *, strict: bool = True):
    """Session whose every node runs on ``provider``.

    By default ONNX Runtime gives the nodes an execution provider cannot handle to the CPU and still reports
    that provider first, so a "TensorRT" timing could be a TensorRT/CPU mix. For TensorRT, CPU fallback is
    disabled: the session either runs fully on TensorRT or fails.
    """

    import onnxruntime as ort

    so = ort.SessionOptions()
    if strict and provider == "TensorrtExecutionProvider":
        # (the CUDA provider keeps a few shape ops on the CPU by design, so strict mode is TensorRT only)
        so.add_session_config_entry("session.disable_cpu_ep_fallback", "1")
    sess = ort.InferenceSession(str(onnx_path), sess_options=so, providers=[(provider, opts), "CPUExecutionProvider"])
    if sess.get_providers()[0] != provider:
        raise RuntimeError(f"{provider} not active: {sess.get_providers()}")
    return sess


def make_session(onnx_path: Path | str, precision: str, *, image_size: int, max_batch: int,
                 cache_dir: Path | str | None = None):
    """(session, partial): partial is None when every node runs on the provider, else the strict-mode error."""

    import onnxruntime as ort

    if precision not in PRECISIONS:
        raise ValueError(f"precision must be one of {PRECISIONS}, got {precision!r}")
    if hasattr(ort, "preload_dlls"):
        ort.preload_dlls()
    if precision == "cuda_fp32":
        provider, opts = "CUDAExecutionProvider", {}
    elif precision == "cpu_fp32":
        provider, opts = "CPUExecutionProvider", {}
    else:
        shape = f"3x{image_size}x{image_size}"
        provider = "TensorrtExecutionProvider"
        opts = {
            "trt_fp16_enable": True,
            "trt_int8_enable": precision == "trt_int8",
            # one engine for every batch the evaluation sends (it is chunked to <= max_batch)
            "trt_profile_min_shapes": f"images:1x{shape}",
            "trt_profile_opt_shapes": f"images:{max_batch}x{shape}",
            "trt_profile_max_shapes": f"images:{max_batch}x{shape}",
        }
        if cache_dir is not None:
            Path(cache_dir).mkdir(parents=True, exist_ok=True)
            opts.update(trt_engine_cache_enable=True, trt_engine_cache_path=str(cache_dir))
    try:
        sess = strict_session(onnx_path, provider, opts)
        if provider == "CUDAExecutionProvider":
            # a kernel that fails on the first real batch (e.g. a cuDNN mismatch) makes ONNX Runtime re-create
            # the whole session on the CPU without raising: run one batch now and check again
            import numpy as np

            sess.run(None, {sess.get_inputs()[0].name: np.zeros((1, 3, image_size, image_size), np.float32)})
            if sess.get_providers()[0] != provider:
                raise RuntimeError(f"CUDA provider dropped after the first run: {sess.get_providers()}")
        return sess, None
    except Exception as exc:  # some nodes are not TensorRT-capable: run anyway, flagged in the result file
        if provider != "TensorrtExecutionProvider":
            raise
        return strict_session(onnx_path, provider, opts, strict=False), f"{type(exc).__name__}: {str(exc)[:300]}"


class OrtVision:
    """Callable with the signature of open_clip ``model.encode_image``: NCHW tensor in, features out."""

    def __init__(self, session, *, max_batch: int, device: str) -> None:
        self.session = session
        self.max_batch = max_batch
        self.device = device
        self.input_name = session.get_inputs()[0].name

    def __call__(self, images, normalize: bool = False):
        import numpy as np
        import torch

        x = images.detach().float().cpu().numpy()
        outs = [self.session.run(None, {self.input_name: np.ascontiguousarray(x[i:i + self.max_batch])})[0]
                for i in range(0, len(x), self.max_batch)]
        feats = torch.from_numpy(np.concatenate(outs, axis=0)).to(self.device)
        return torch.nn.functional.normalize(feats, dim=-1) if normalize else feats


def attach(encoder, onnx_path: Path | str, precision: str, *, image_size: int = 224, max_batch: int = 32,
           cache_dir: Path | str | None = None) -> dict:
    """Replace ``encoder.model.encode_image`` with the ORT session. Returns provenance for the result file."""

    sess, partial = make_session(onnx_path, precision, image_size=image_size, max_batch=max_batch, cache_dir=cache_dir)
    encoder.model.encode_image = OrtVision(sess, max_batch=max_batch, device=encoder.device)
    encoder._compile_pending = False  # never fall back to a compiled PyTorch tower
    import onnxruntime as ort

    return {
        "vision_backend": f"onnxruntime {ort.__version__} {sess.get_providers()[0]} ({precision})",
        "onnx": Path(onnx_path).name,
        "text_backend": "PyTorch FP16 (unchanged)",
        "spec": ENGINE_SPEC,
        # None = every node on the provider; else why strict mode failed and some nodes ran on the CPU
        "partial_cpu_fallback": partial,
        "note": "accuracy of the deployed engine; the same graph deploy_compress.py times",
    }

"""TensorRT vision runtime paired with a PyTorch text tower.

Requires ``tensorrt`` + a matching CUDA stack (WSL2 paper path). Importing this
module does not load TensorRT until an engine is constructed.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image

from shawaf_vlm.models.protocol import VideoTextEncoder


def _load_tensorrt():
    try:
        import tensorrt as trt
    except ImportError as exc:
        raise ImportError(
            "tensorrt is required for TensorRTVideoTextEncoder. "
            "Use the WSL2 stack from scripts/setup_modelopt_wsl.sh."
        ) from exc
    return trt


class _TrtVisionEngine:
    """Minimal TRT engine wrapper: input ``images`` NCHW float, output embeddings."""

    def __init__(self, engine_path: Path | str, device_index: int = 0) -> None:
        import torch

        trt = _load_tensorrt()
        self.path = Path(engine_path)
        self.device_index = device_index
        self.logger = trt.Logger(trt.Logger.WARNING)
        runtime = trt.Runtime(self.logger)
        blob = self.path.read_bytes()
        engine = runtime.deserialize_cuda_engine(blob)
        if engine is None:
            raise RuntimeError(f"failed to deserialize TensorRT engine: {self.path}")
        self.engine = engine
        self.context = engine.create_execution_context()
        self.torch = torch
        self._stream = torch.cuda.Stream(device=device_index)

    def __call__(self, images) -> Any:
        """``images``: torch float tensor (N,3,H,W) on CUDA."""

        torch = self.torch
        if not images.is_cuda:
            images = images.cuda(self.device_index, non_blocking=True)
        images = images.contiguous()
        batch = int(images.shape[0])
        # TensorRT 10 API: set input shape then allocate / bind
        input_name = "images"
        output_name = "embeddings"
        if hasattr(self.context, "set_input_shape"):
            self.context.set_input_shape(input_name, tuple(images.shape))
            out_shape = tuple(self.context.get_tensor_shape(output_name))
            output = torch.empty(out_shape, device=images.device, dtype=torch.float32)
            self.context.set_tensor_address(input_name, images.data_ptr())
            self.context.set_tensor_address(output_name, output.data_ptr())
            with torch.cuda.stream(self._stream):
                ok = self.context.execute_async_v3(self._stream.cuda_stream)
            self._stream.synchronize()
            if not ok:
                raise RuntimeError("TensorRT execute_async_v3 failed")
            return output
        # Legacy binding path
        output = torch.empty((batch, self.engine.get_binding_shape(1)[1]), device=images.device, dtype=torch.float32)
        bindings = [images.data_ptr(), output.data_ptr()]
        self.context.execute_async_v2(bindings, self._stream.cuda_stream)
        self._stream.synchronize()
        return output


class TensorRTVideoTextEncoder:
    """Vision from a ``.plan`` engine; text from a registry PyTorch PE encoder."""

    name = "pe_trt"

    def __init__(
        self,
        *,
        engine_path: Path | str,
        text_encoder_key: str = "pe_core_b16",
        image_size: int = 224,
        device: str = "cuda",
        meta_path: Path | str | None = None,
        wait_for_idle: bool = True,
    ) -> None:
        from shawaf_vlm.models.registry import build_encoder
        from shawaf_vlm.optim.gpu_guard import wait_until_gpu_idle

        if wait_for_idle and str(device).startswith("cuda"):
            wait_until_gpu_idle()
        self.engine_path = Path(engine_path)
        self.image_size = int(image_size)
        self.device = device
        self.meta = {}
        if meta_path is not None and Path(meta_path).is_file():
            self.meta = json.loads(Path(meta_path).read_text(encoding="utf-8"))
            self.image_size = int(self.meta.get("image_size", self.image_size))
            self.name = str(self.meta.get("name", self.name))
        device_index = 0
        if ":" in str(device):
            device_index = int(str(device).split(":")[1])
        self.vision = _TrtVisionEngine(self.engine_path, device_index=device_index)
        self.text_encoder = build_encoder(text_encoder_key, device=device)
        self.name = f"{text_encoder_key}_trt"

    def encode_texts(self, texts: list[str], batch_size: int = 32) -> np.ndarray:
        return self.text_encoder.encode_texts(texts, batch_size=batch_size)

    def encode_videos(self, videos: list[list[Path]], batch_size: int = 4) -> np.ndarray:
        import torch
        import torch.nn.functional as F

        from shawaf_vlm.models.frame_encoders import _load_frames

        embs: list[np.ndarray] = []
        for clip in videos:
            frames = _load_frames([Path(p) for p in clip])
            if not frames:
                raise ValueError("empty video clip")
            pixels = self._preprocess(frames).to(self.device)
            parts: list[Any] = []
            for start in range(0, pixels.shape[0], batch_size):
                chunk = pixels[start : start + batch_size]
                out = self.vision(chunk)
                parts.append(out)
            frame_emb = torch.cat(parts, dim=0)
            frame_emb = F.normalize(frame_emb.float(), dim=-1)
            video_emb = F.normalize(frame_emb.mean(dim=0, keepdim=True), dim=-1)
            embs.append(video_emb.detach().cpu().numpy())
        return np.concatenate(embs, axis=0)

    def _preprocess(self, frames: list[Image.Image]):
        import torch
        from torchvision import transforms

        tfm = transforms.Compose(
            [
                transforms.Resize(
                    (self.image_size, self.image_size),
                    interpolation=transforms.InterpolationMode.BICUBIC,
                ),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=(0.48145466, 0.4578275, 0.40821073),
                    std=(0.26862954, 0.26130258, 0.27577711),
                ),
            ]
        )
        return torch.stack([tfm(im.convert("RGB")) for im in frames], dim=0)


def build_trt_encoder_from_artifact_dir(
    artifact_dir: Path | str,
    *,
    device: str = "cuda",
    wait_for_idle: bool = True,
) -> VideoTextEncoder:
    """Load ``engine.plan`` + ``meta.json`` written by ``optimize_pe_family``."""

    root = Path(artifact_dir)
    meta_path = root / "meta.json"
    engine = root / "vision.plan"
    if not engine.is_file():
        raise FileNotFoundError(f"missing {engine}")
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
    return TensorRTVideoTextEncoder(
        engine_path=engine,
        text_encoder_key=str(meta.get("text_encoder_key", meta.get("model_key", "pe_core_b16"))),
        image_size=int(meta.get("image_size", 224)),
        device=device,
        meta_path=meta_path if meta_path.is_file() else None,
        wait_for_idle=wait_for_idle,
    )

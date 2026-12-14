"""Eval-time wrappers that load a fine-tuned PE open_clip state dict."""

from __future__ import annotations

import os
from pathlib import Path

from shawaf_vlm.finetune.checkpoint import load_finetuned_pe_state, wise_ft_alpha_from_env
from shawaf_vlm.models.frame_encoders import MobileClip2BEncoder, PeCoreB16Encoder, PerceptionEncoder, Siglip2B16Encoder
from shawaf_vlm.models.internvideo2 import InternVideo2Encoder


# Shipped fine-tuned PE-B when SHAWAF_PE_B16_FT is unset.
OFFICIAL_PE_B16_FT = (
    Path(__file__).resolve().parents[2] / "results" / "finetune" / "pe_b16_run_a2" / "best.pt"
)


def _checkpoint_from_env(
    env_name: str,
    explicit: str | Path | None,
    *,
    default: Path | None = None,
) -> Path:
    if explicit is not None:
        path = Path(explicit)
    else:
        raw = os.environ.get(env_name, "").strip()
        if raw:
            path = Path(raw)
        elif default is not None:
            path = Path(default)
        else:
            path = Path()
    if not path.is_file():
        hint = f"{env_name} or {default}" if default is not None else env_name
        raise FileNotFoundError(
            f"Fine-tuned weights not found ({hint}; got path={path!r}). "
            "Pull the final PE-B checkpoint with scripts/pull_finetuned_from_hub.py or set the env var to best.pt."
        )
    return path


class FinetunedPeCoreB16Encoder(PeCoreB16Encoder):
    """PE-B/16 fine-tuned. Defaults to the shipped checkpoint when ``SHAWAF_PE_B16_FT`` is unset."""

    name = "pe_core_b16_ft"

    def __init__(
        self,
        device: str = "cuda",
        image_size: int | None = None,
        fit: str | None = None,
        checkpoint: str | Path | None = None,
        frame_microbatch: int | None = None,
        num_workers: int | None = None,
    ) -> None:
        # Build the base PE-B first, then overwrite weights.
        super().__init__(
            device=device,
            image_size=image_size,
            fit=fit,
            frame_microbatch=frame_microbatch,
            num_workers=num_workers,
        )
        path = _checkpoint_from_env("SHAWAF_PE_B16_FT", checkpoint, default=OFFICIAL_PE_B16_FT)
        meta = load_finetuned_pe_state(path, self.model, strict=False, alpha=wise_ft_alpha_from_env())
        self.ft_checkpoint = str(path)
        _apply_trained_input_hw(self, meta)


class TemporalPeCoreB16Encoder(FinetunedPeCoreB16Encoder):
    """Fine-tuned PE-B (frozen) + a trained temporal head over the frames of each window.

    Head weights from ``SHAWAF_TEMPORAL_HEAD``. Text tower unchanged. With the head's gate at 0
    this is exactly the protocol's mean pooling of ``pe_core_b16_ft``.
    """

    name = "pe_core_b16_ft_temporal"

    def __init__(self, *args, head_path: str | Path | None = None, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        from shawaf_vlm.temporal_head import load_head

        path = _checkpoint_from_env("SHAWAF_TEMPORAL_HEAD", head_path)
        self.temporal_head = load_head(path, device=self.device)
        self.temporal_head_path = str(path)

    def encode_videos(self, videos, batch_size: int = 1):
        import numpy as np
        import torch

        from shawaf_vlm.models.frame_encoders import path_key
        from shawaf_vlm.temporal_head import pad_windows

        if not videos:
            raise ValueError("No clips to encode.")
        unique, feats = self.encode_frames([p for clip in videos for p in clip])
        feats = feats.float().cpu()
        index = {path_key(p): i for i, p in enumerate(unique)}
        out = []
        step = 256
        with torch.no_grad():
            for start in range(0, len(videos), step):
                rows = [[index[path_key(p)] for p in clip] for clip in videos[start : start + step]]
                x, m = pad_windows(rows, feats, self.device)
                out.append(self.temporal_head(x, m).float().cpu().numpy())
        return np.concatenate(out, axis=0)


class FinetunedPeCoreL14Encoder(PerceptionEncoder):
    """PE-L/14 with weights from ``SHAWAF_PE_L14_FT`` or ``checkpoint=``."""

    name = "pe_core_l14_ft"

    def __init__(
        self,
        device: str = "cuda",
        image_size: int | None = None,
        fit: str | None = None,
        checkpoint: str | Path | None = None,
        frame_microbatch: int | None = None,
        num_workers: int | None = None,
    ) -> None:
        super().__init__(
            device=device,
            image_size=image_size,
            fit=fit,
            frame_microbatch=frame_microbatch,
            num_workers=num_workers,
        )
        path = _checkpoint_from_env("SHAWAF_PE_L14_FT", checkpoint)
        meta = load_finetuned_pe_state(path, self.model, strict=False, alpha=wise_ft_alpha_from_env())
        self.ft_checkpoint = str(path)
        _apply_trained_input_hw(self, meta)


class FinetunedMobileClip2BEncoder(MobileClip2BEncoder):
    """MobileCLIP2-B with weights from ``SHAWAF_MOBILECLIP2_B_FT`` (WiSE via ``SHAWAF_FT_ALPHA``)."""

    name = "mobileclip2_b_ft"

    def __init__(
        self,
        device: str = "cuda",
        image_size: int | None = None,
        fit: str | None = None,
        checkpoint: str | Path | None = None,
        frame_microbatch: int | None = None,
        num_workers: int | None = None,
    ) -> None:
        super().__init__(
            device=device,
            image_size=image_size,
            fit=fit,
            frame_microbatch=frame_microbatch,
            num_workers=num_workers,
        )
        path = _checkpoint_from_env("SHAWAF_MOBILECLIP2_B_FT", checkpoint)
        meta = load_finetuned_pe_state(path, self.model, strict=False, alpha=wise_ft_alpha_from_env())
        self.ft_checkpoint = str(path)
        self.wise_ft_alpha = meta["wise_ft_alpha"]
        _apply_trained_input_hw(self, meta)


class FinetunedSiglip2B16Encoder(Siglip2B16Encoder):
    """SigLIP 2 B/16 with weights from ``SHAWAF_SIGLIP2_B16_FT`` (WiSE via ``SHAWAF_FT_ALPHA``)."""

    name = "siglip2_b16_ft"

    def __init__(
        self,
        device: str = "cuda",
        image_size: int | None = None,
        fit: str | None = None,
        checkpoint: str | Path | None = None,
        frame_microbatch: int | None = None,
        num_workers: int | None = None,
    ) -> None:
        super().__init__(
            device=device,
            image_size=image_size,
            fit=fit,
            frame_microbatch=frame_microbatch,
            num_workers=num_workers,
        )
        path = _checkpoint_from_env("SHAWAF_SIGLIP2_B16_FT", checkpoint)
        meta = load_finetuned_pe_state(path, self.model, strict=False, alpha=wise_ft_alpha_from_env())
        self.ft_checkpoint = str(path)
        self.wise_ft_alpha = meta["wise_ft_alpha"]
        _apply_trained_input_hw(self, meta)


class FinetunedInternVideo2Encoder(InternVideo2Encoder):
    """InternVideo2 CLIP-S with weights from ``SHAWAF_INTERNVIDEO2_FT`` (WiSE via ``SHAWAF_FT_ALPHA``)."""

    def __init__(self, device: str = "cuda", checkpoint: str | Path | None = None) -> None:
        super().__init__(device=device, name="internvideo2_ft")
        path = _checkpoint_from_env("SHAWAF_INTERNVIDEO2_FT", checkpoint)
        meta = load_finetuned_pe_state(path, self.model, strict=False, alpha=wise_ft_alpha_from_env())
        self.ft_checkpoint = str(path)
        self.wise_ft_alpha = meta["wise_ft_alpha"]


def _apply_trained_input_hw(encoder: PerceptionEncoder, meta: dict) -> None:
    """Use the H x W the checkpoint was trained at, unless SHAWAF_PE_HW overrides it."""

    if encoder.input_hw is not None:
        return
    hw = (meta.get("extra") or {}).get("input_hw")
    if hw:
        encoder.use_rect_input((int(hw[0]), int(hw[1])))
        print(f"input {hw[0]}x{hw[1]} (from checkpoint)", flush=True)

"""Model families the fine-tune loop supports (one loss / sampler / LoRA / DDP / checkpoint path).

The paper fine-tunes three families: PE-Core-B/16 and MobileCLIP2-B (open_clip,
image towers) and InternVideo2 CLIP-S (Hugging Face remote code, a video tower).
Everything family-specific lives here: how to build the model, what one
training "pixel" item is (an image, or a clip of ``num_frames`` frames), which
Linears get LoRA, which head parameters may be trained, and how the
temperature is exposed.

Clip construction for the video family (InternVideo2): TVPReid train tracklets
are the only true frame sequences, so a TVPReid item is a window of consecutive
frames of that one video. Every other source (CUHK-PEDES, ICFG-PEDES, RSTPReid,
SYNTH-PEDES: single person crops released without temporal neighbours; HICO-DET:
true stills; AVA: movie keyframe crops) is one crop repeated across the clip
length. A clip is never assembled from different images of the same identity:
those come from different times or cameras.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass

import torch

OPEN_CLIP_BASES = {
    "pe_core_b16": "hf-hub:timm/PE-Core-B-16",
    "pe_core_l14": "hf-hub:timm/PE-Core-L-14-336",
    "mobileclip2_b": "hf-hub:timm/MobileCLIP2-B-OpenCLIP",
    "siglip2_b16": "hf-hub:timm/ViT-B-16-SigLIP2",
}
INTERNVIDEO2_CHECKPOINT = "OpenGVLab/InternVideo2_CLIP_S"


@dataclass(frozen=True)
class FamilyInfo:
    key: str
    base_checkpoint: str
    ft_registry_key: str
    ft_env: str
    hub_repo_name: str
    num_frames: int  # 1 = image tower
    vision_prefix: str
    text_prefix: str
    head_prefixes: tuple[str, ...]
    temperature_names: tuple[str, ...]


FAMILIES: dict[str, FamilyInfo] = {
    "pe_core_b16": FamilyInfo(
        key="pe_core_b16",
        base_checkpoint=OPEN_CLIP_BASES["pe_core_b16"],
        ft_registry_key="pe_core_b16_ft",
        ft_env="SHAWAF_PE_B16_FT",
        hub_repo_name="pe-core-b16-person-text-retrieval",
        num_frames=1,
        vision_prefix="visual.",
        text_prefix="text.",
        head_prefixes=("visual.trunk.attn_pool", "visual.trunk.head"),
        temperature_names=("logit_scale",),
    ),
    "pe_core_l14": FamilyInfo(
        key="pe_core_l14",
        base_checkpoint=OPEN_CLIP_BASES["pe_core_l14"],
        ft_registry_key="pe_core_l14_ft",
        ft_env="SHAWAF_PE_L14_FT",
        hub_repo_name="pe-core-l14-person-text-retrieval",
        num_frames=1,
        vision_prefix="visual.",
        text_prefix="text.",
        head_prefixes=("visual.trunk.attn_pool", "visual.trunk.head"),
        temperature_names=("logit_scale",),
    ),
    "mobileclip2_b": FamilyInfo(
        key="mobileclip2_b",
        base_checkpoint=OPEN_CLIP_BASES["mobileclip2_b"],
        ft_registry_key="mobileclip2_b_ft",
        ft_env="SHAWAF_MOBILECLIP2_B_FT",
        hub_repo_name="mobileclip2-b-person-text-retrieval",
        num_frames=1,
        vision_prefix="visual.",
        text_prefix="text.",
        # vit_base_mci_224: token pool, then trunk.head Linear(768 -> 512).
        head_prefixes=("visual.trunk.head", "visual.head"),
        temperature_names=("logit_scale",),
    ),
    "siglip2_b16": FamilyInfo(
        key="siglip2_b16",
        base_checkpoint=OPEN_CLIP_BASES["siglip2_b16"],
        ft_registry_key="siglip2_b16_ft",
        ft_env="SHAWAF_SIGLIP2_B16_FT",
        hub_repo_name="siglip2-b16-person-text-retrieval",
        num_frames=1,
        vision_prefix="visual.",
        text_prefix="text.",
        # timm ViT with a MAP head (attn_pool); no separate trunk.head.
        head_prefixes=("visual.trunk.attn_pool",),
        # logit_bias belongs to SigLIP's sigmoid loss; our softmax losses do not use it, keep it frozen.
        temperature_names=("logit_scale", "logit_bias"),
    ),
    "internvideo2": FamilyInfo(
        key="internvideo2",
        base_checkpoint=INTERNVIDEO2_CHECKPOINT,
        ft_registry_key="internvideo2_ft",
        ft_env="SHAWAF_INTERNVIDEO2_FT",
        hub_repo_name="internvideo2-clip-s-person-text-retrieval",
        num_frames=8,
        vision_prefix="vision_encoder.",
        text_prefix="text_encoder.",
        head_prefixes=("vision_encoder.clip_projector", "vision_align"),
        temperature_names=("temp",),
    ),
}

# The three families of the paper's fine-tuning study (notebook FAMILY options).
PAPER_FAMILIES = ("pe_core_b16", "mobileclip2_b", "siglip2_b16")


def family_info(key: str) -> FamilyInfo:
    if key not in FAMILIES:
        raise KeyError(f"Unknown fine-tune family {key!r}; choose one of {sorted(FAMILIES)}")
    return FAMILIES[key]


def is_open_clip(key: str) -> bool:
    return key in OPEN_CLIP_BASES


def is_temperature_param(key: str, name: str) -> bool:
    names = family_info(key).temperature_names if key in FAMILIES else ("logit_scale",)
    leaf = name.rsplit(".", 1)[-1]
    return "logit_scale" in name or leaf in names


def logit_scale_of(model: torch.nn.Module, device) -> torch.Tensor:
    """log(1/T) as the loss functions expect (they call ``.exp()``).

    open_clip stores ``logit_scale`` = log(1/T); InternVideo2 stores ``temp`` = T.
    """

    scale = getattr(model, "logit_scale", None)
    if isinstance(scale, torch.Tensor):
        return scale
    temp = getattr(model, "temp", None)
    if isinstance(temp, torch.Tensor):
        return torch.log(1.0 / temp.float().clamp_min(1e-4))
    return torch.tensor(math.log(100.0), device=device)


# --------------------------------------------------------------------------- InternVideo2

_IV2_VISION_LORA = re.compile(r"^vision_encoder\.blocks\.\d+\.(attn\.(qkv|proj)|mlp\.(fc1|fc2))$")
_IV2_TEXT_ATTN_LORA = re.compile(r"^text_encoder\.transformer\.\d+\.pre_norm_mha\.\d+\.(qkv_proj|out_proj)$")
_IV2_TEXT_MLP_LORA = re.compile(r"^text_encoder\.transformer\.\d+\.pre_norm_ffn\.\d+$")


def internvideo2_lora_targets(model: torch.nn.Module, *, on_text: bool, mlp: bool) -> list[str]:
    """Attention (+ MLP) Linears of the InternVideo2 vision tower and MobileCLIP text tower."""

    out: list[str] = []
    for name, module in model.named_modules():
        if not isinstance(module, torch.nn.Linear):
            continue
        match = _IV2_VISION_LORA.match(name)
        if match:
            if match.group(1).startswith("mlp") and not mlp:
                continue
            out.append(name)
        elif on_text and _IV2_TEXT_ATTN_LORA.match(name):
            out.append(name)
        elif on_text and mlp and _IV2_TEXT_MLP_LORA.match(name):
            out.append(name)
    return out


def attach_clip_api(model: torch.nn.Module, num_frames: int) -> torch.nn.Module:
    """Give an InternVideo2 model the ``encode_image`` / ``encode_text`` calls the loop uses.

    ``encode_image`` takes (B, T, C, H, W) clips; a (B, C, H, W) batch is one crop
    per item and is repeated across the ``num_frames`` the position table expects.
    """

    def encode_image(pixels: torch.Tensor) -> torch.Tensor:
        if pixels.ndim == 4:
            pixels = pixels.unsqueeze(1).expand(-1, num_frames, -1, -1, -1)
        return model.encode_vision(pixels)

    model.encode_image = encode_image  # type: ignore[assignment]
    model.clip_num_frames = num_frames
    return model


def enable_internvideo2_grad_checkpoint(model: torch.nn.Module) -> int:
    """Turn on InternVideo2's own per-block checkpointing.

    Its blocks use reentrant ``torch.utils.checkpoint``: with a frozen patch
    embedding the block input does not require grad and LoRA inside would get no
    gradient, so the patch-embed output is marked as requiring grad.
    """

    vision = getattr(model, "vision_encoder", None)
    blocks = getattr(vision, "blocks", None) or []
    for block in blocks:
        block.with_cp = True
    patch = getattr(vision, "patch_embed", None)
    if patch is not None and not getattr(patch, "_shawaf_grad_hook", False):
        def _require_grad(_module, _inputs, output):
            if isinstance(output, torch.Tensor) and not output.requires_grad and torch.is_grad_enabled():
                output.requires_grad_(True)
            return output

        patch.register_forward_hook(_require_grad)
        patch._shawaf_grad_hook = True
    return len(blocks)


def internvideo2_train_preprocess(fit: str = "letterbox", image_size: int = 224):
    """PIL -> normalised tensor matching InternVideo2's own transform (bicubic, ImageNet stats).

    With ``fit='letterbox'`` the crop is padded to a square first, as in the protocol.
    """

    from torchvision import transforms as T

    from shawaf_vlm.models.frame_encoders import make_prefit

    steps = []
    prefit = make_prefit(fit if fit in ("letterbox", "pad2") else None)
    if prefit is not None:
        steps.append(prefit)
    steps += [
        T.Resize((image_size, image_size), interpolation=T.InterpolationMode.BICUBIC, antialias=True),
        T.ToTensor(),
        T.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225)),
    ]
    return T.Compose(steps)


def build_internvideo2(checkpoint: str = INTERNVIDEO2_CHECKPOINT) -> torch.nn.Module:
    """fp32 InternVideo2 CLIP-S on CPU from the Hub (remote code, no local clone needed)."""

    from transformers import AutoConfig

    from shawaf_vlm.models.internvideo2 import (
        _build_internvideo2_model,
        _force_naive_attention,
        _purge_broken_flash_attn,
        install_flash_attn_stub,
    )

    _purge_broken_flash_attn()
    install_flash_attn_stub()
    config = AutoConfig.from_pretrained(checkpoint, trust_remote_code=True)
    _force_naive_attention(config)
    return _build_internvideo2_model(checkpoint, config, None)

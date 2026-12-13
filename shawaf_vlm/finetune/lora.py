"""Lightweight LoRA for open_clip / timm PE towers (no bitsandbytes / QLoRA).

QLoRA = 4-bit base + LoRA. PE-B fits in fp16 on a T4; we only need LoRA adapters
on attention Linears so the base stays frozen and checkpoints stay mergeable.

OpenCLIP's text tower uses ``nn.MultiheadAttention`` with a fused
``in_proj_weight`` (not ``nn.Linear``). Without a dedicated adapter there,
``on_text=True`` only trains ``out_proj`` (+ optional MLP). This module also
injects a low-rank delta onto that fused QKV projection.
"""

from __future__ import annotations

import math
import re
from typing import Iterable

import torch
import torch.nn as nn
import torch.nn.functional as F


class LoRALinear(nn.Module):
    """Drop-in ``nn.Linear`` with frozen base weights + trainable low-rank update."""

    def __init__(self, base: nn.Linear, rank: int = 8, alpha: float = 16.0) -> None:
        super().__init__()
        if not isinstance(base, nn.Linear):
            raise TypeError(f"LoRALinear expects nn.Linear, got {type(base)}")
        self.base = base
        self.rank = int(rank)
        self.alpha = float(alpha)
        self.scaling = self.alpha / max(self.rank, 1)
        device = base.weight.device
        dtype = base.weight.dtype
        self.lora_A = nn.Parameter(torch.zeros(self.rank, base.in_features, device=device, dtype=dtype))
        self.lora_B = nn.Parameter(torch.zeros(base.out_features, self.rank, device=device, dtype=dtype))
        nn.init.kaiming_uniform_(self.lora_A, a=math.sqrt(5))
        nn.init.zeros_(self.lora_B)
        self.base.weight.requires_grad_(False)
        if self.base.bias is not None:
            self.base.bias.requires_grad_(False)
        self._merged = False

    # Callers that bypass forward() read ``.weight`` directly: torch's
    # nn.MultiheadAttention passes ``out_proj.weight`` to F.multi_head_attention_forward
    # (open_clip text tower), and open_clip reads ``mlp.c_fc.weight.dtype``. Return the
    # LoRA-updated weight so those adapters still train instead of silently doing nothing.
    @property
    def weight(self) -> torch.Tensor:
        if self._merged or self.rank == 0:
            return self.base.weight
        delta = (self.lora_B @ self.lora_A) * self.scaling
        return self.base.weight + delta.to(dtype=self.base.weight.dtype)

    @property
    def bias(self) -> torch.Tensor | None:
        return self.base.bias

    @property
    def in_features(self) -> int:
        return self.base.in_features

    @property
    def out_features(self) -> int:
        return self.base.out_features

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        result = self.base(x)
        if self._merged or self.rank == 0:
            return result
        # x @ A^T @ B^T * scale  (A: r×in, B: out×r)
        update = F.linear(F.linear(x, self.lora_A), self.lora_B) * self.scaling
        return result + update

    @torch.no_grad()
    def merge(self) -> None:
        if self._merged or self.rank == 0:
            return
        delta = (self.lora_B @ self.lora_A) * self.scaling
        self.base.weight.add_(delta.to(dtype=self.base.weight.dtype))
        self._merged = True

    @torch.no_grad()
    def unmerge(self) -> None:
        if not self._merged or self.rank == 0:
            return
        delta = (self.lora_B @ self.lora_A) * self.scaling
        self.base.weight.sub_(delta.to(dtype=self.base.weight.dtype))
        self._merged = False


class LoRAInProj(nn.Module):
    """Low-rank update for ``nn.MultiheadAttention.in_proj_weight`` (shape 3E×E).

    Torch's fused QKV is a Parameter, not an ``nn.Linear``, so ``LoRALinear``
    cannot wrap it. This module stores A/B and patches ``forward`` to pass
    ``base + B@A*scale`` into ``F.multi_head_attention_forward``.
    """

    def __init__(self, attn: nn.MultiheadAttention, rank: int = 8, alpha: float = 16.0) -> None:
        super().__init__()
        if not isinstance(attn, nn.MultiheadAttention):
            raise TypeError(f"LoRAInProj expects MultiheadAttention, got {type(attn)}")
        if attn.in_proj_weight is None:
            raise ValueError("MultiheadAttention has no fused in_proj_weight (separate q/k/v)")
        self.rank = int(rank)
        self.alpha = float(alpha)
        self.scaling = self.alpha / max(self.rank, 1)
        weight = attn.in_proj_weight
        out_features, in_features = weight.shape
        device, dtype = weight.device, weight.dtype
        self.lora_A = nn.Parameter(torch.zeros(self.rank, in_features, device=device, dtype=dtype))
        self.lora_B = nn.Parameter(torch.zeros(out_features, self.rank, device=device, dtype=dtype))
        nn.init.kaiming_uniform_(self.lora_A, a=math.sqrt(5))
        nn.init.zeros_(self.lora_B)
        weight.requires_grad_(False)
        if attn.in_proj_bias is not None:
            attn.in_proj_bias.requires_grad_(False)
        self._merged = False

    def delta(self) -> torch.Tensor:
        return (self.lora_B @ self.lora_A) * self.scaling

    def effective_weight(self, base: torch.Tensor) -> torch.Tensor:
        if self._merged or self.rank == 0:
            return base
        return base + self.delta().to(dtype=base.dtype)

    @torch.no_grad()
    def merge(self, attn: nn.MultiheadAttention) -> None:
        if self._merged or self.rank == 0:
            return
        attn.in_proj_weight.add_(self.delta().to(dtype=attn.in_proj_weight.dtype))
        self._merged = True

    @torch.no_grad()
    def unmerge(self, attn: nn.MultiheadAttention) -> None:
        if not self._merged or self.rank == 0:
            return
        attn.in_proj_weight.sub_(self.delta().to(dtype=attn.in_proj_weight.dtype))
        self._merged = False


def _patch_mha_forward(attn: nn.MultiheadAttention, adapter: LoRAInProj) -> None:
    """Replace ``attn.forward`` so fused QKV uses the LoRA-updated weight."""

    def forward(
        query: torch.Tensor,
        key: torch.Tensor,
        value: torch.Tensor,
        key_padding_mask: torch.Tensor | None = None,
        need_weights: bool = True,
        attn_mask: torch.Tensor | None = None,
        average_attn_weights: bool = True,
        is_causal: bool = False,
    ):
        w = adapter.effective_weight(attn.in_proj_weight)
        is_batched = query.dim() == 3
        # Older torch builds lack batch_first= on the functional API; transpose
        # like nn.MultiheadAttention.forward does when batch_first=True.
        if attn.batch_first and is_batched:
            query, key, value = (t.transpose(0, 1) for t in (query, key, value))
        out = F.multi_head_attention_forward(
            query,
            key,
            value,
            attn.embed_dim,
            attn.num_heads,
            w,
            attn.in_proj_bias,
            attn.bias_k,
            attn.bias_v,
            attn.add_zero_attn,
            attn.dropout,
            attn.out_proj.weight,
            attn.out_proj.bias,
            training=attn.training,
            key_padding_mask=key_padding_mask,
            need_weights=need_weights,
            attn_mask=attn_mask,
            average_attn_weights=average_attn_weights,
            is_causal=is_causal,
        )
        attn_out, weights = out[0], out[1] if need_weights else None
        if attn.batch_first and is_batched:
            attn_out = attn_out.transpose(0, 1)
        if need_weights:
            return attn_out, weights
        return attn_out, None

    attn.forward = forward  # type: ignore[method-assign]


_ATTN_LEAF = re.compile(r"(?:^|\.)(qkv|q_proj|k_proj|v_proj|out_proj)$")


def _is_vision_attn_linear(name: str) -> bool:
    n = name.replace("-", "_").lower()
    if not (n.startswith("visual") or ".visual." in f".{n}."):
        return False
    if _ATTN_LEAF.search(n):
        return True
    # timm Attention: ...attn.proj / ...attn.qkv
    return n.endswith(".attn.proj") or n.endswith(".attn.qkv")


def _is_text_attn_linear(name: str) -> bool:
    """Text-tower attention only (not MLP c_fc/c_proj)."""

    n = name.replace("-", "_").lower()
    if n.startswith("visual") or ".visual." in f".{n}.":
        return False
    if ".attn." not in n and not n.endswith(".attn"):
        return False
    return bool(_ATTN_LEAF.search(n)) or n.endswith(".attn.proj")


_MLP_LEAF = re.compile(r"\.mlp\.(fc1|fc2|c_fc|c_proj)$")


def _is_mlp_linear(name: str, *, on_text: bool) -> bool:
    n = name.replace("-", "_").lower()
    if not _MLP_LEAF.search(n) or "attn_pool" in n:
        return False
    is_vision = n.startswith("visual") or ".visual." in f".{n}."
    return is_vision or on_text


def _is_text_mha(name: str, module: nn.Module) -> bool:
    if not isinstance(module, nn.MultiheadAttention):
        return False
    n = name.replace("-", "_").lower()
    if n.startswith("visual") or ".visual." in f".{n}.":
        return False
    return module.in_proj_weight is not None


def discover_lora_targets(model: nn.Module, *, on_text: bool, mlp: bool = False) -> list[str]:
    names: list[str] = []
    for name, module in model.named_modules():
        if not isinstance(module, nn.Linear):
            continue
        if _is_vision_attn_linear(name) or (on_text and _is_text_attn_linear(name)):
            names.append(name)
        elif mlp and _is_mlp_linear(name, on_text=on_text):
            names.append(name)
    return names


def discover_mha_in_proj_targets(model: nn.Module, *, on_text: bool) -> list[str]:
    if not on_text:
        return []
    return [name for name, module in model.named_modules() if _is_text_mha(name, module)]


def apply_lora(
    model: nn.Module,
    *,
    rank: int = 8,
    alpha: float | None = None,
    on_text: bool = False,
    mlp: bool = False,
    targets: list[str] | None = None,
    mha_targets: list[str] | None = None,
) -> list[str]:
    """Freeze the tower and wrap attention (and optionally MLP) Linears with LoRA.

    When ``on_text=True``, also inject LoRA onto each text-tower
    ``MultiheadAttention.in_proj_weight`` (fused QKV).

    ``targets`` / ``mha_targets`` override the open_clip name heuristics (model
    families with other module names, e.g. InternVideo2, pass their own lists).
    """

    alpha_v = float(alpha if alpha is not None else rank * 2)
    if targets is None:
        targets = discover_lora_targets(model, on_text=on_text, mlp=mlp)
    if mha_targets is None:
        mha_targets = discover_mha_in_proj_targets(model, on_text=on_text)
    if not targets and not mha_targets:
        raise RuntimeError(
            "No attention Linear / MultiheadAttention modules matched for LoRA "
            f"(on_text={on_text}). Inspect named_modules() for qkv/out_proj/MHA."
        )

    for param in model.parameters():
        param.requires_grad = False

    wrapped: list[str] = []
    for name in targets:
        parent_name, _, leaf = name.rpartition(".")
        parent = model.get_submodule(parent_name) if parent_name else model
        child = getattr(parent, leaf)
        if isinstance(child, LoRALinear):
            wrapped.append(name)
            continue
        if not isinstance(child, nn.Linear):
            continue
        setattr(parent, leaf, LoRALinear(child, rank=rank, alpha=alpha_v))
        wrapped.append(name)

    # Attach in_proj adapters as children of each MHA so they appear in state_dict
    # and get optimizer params via named_parameters().
    for name in mha_targets:
        attn = model.get_submodule(name)
        assert isinstance(attn, nn.MultiheadAttention)
        existing = getattr(attn, "in_proj_lora", None)
        if isinstance(existing, LoRAInProj):
            wrapped.append(f"{name}.in_proj_lora")
            continue
        adapter = LoRAInProj(attn, rank=rank, alpha=alpha_v)
        attn.add_module("in_proj_lora", adapter)
        _patch_mha_forward(attn, adapter)
        wrapped.append(f"{name}.in_proj_lora")

    # Keep logit_scale frozen unless the train loop unfreezes it.
    for name, param in model.named_parameters():
        if "lora_" in name:
            param.requires_grad = True
    return wrapped


def iter_lora_modules(model: nn.Module) -> Iterable[LoRALinear]:
    for module in model.modules():
        if isinstance(module, LoRALinear):
            yield module


def iter_in_proj_adapters(model: nn.Module) -> Iterable[tuple[nn.MultiheadAttention, LoRAInProj]]:
    for module in model.modules():
        if isinstance(module, nn.MultiheadAttention):
            adapter = getattr(module, "in_proj_lora", None)
            if isinstance(adapter, LoRAInProj):
                yield module, adapter


def merge_lora_(model: nn.Module) -> int:
    """Absorb adapters into base weights (for eval-compatible checkpoints)."""

    n = 0
    for module in iter_lora_modules(model):
        module.merge()
        n += 1
    for attn, adapter in iter_in_proj_adapters(model):
        adapter.merge(attn)
        n += 1
    return n


def unmerge_lora_(model: nn.Module) -> int:
    n = 0
    for module in iter_lora_modules(model):
        module.unmerge()
        n += 1
    for attn, adapter in iter_in_proj_adapters(model):
        adapter.unmerge(attn)
        n += 1
    return n


def lora_export_state_dict(model: nn.Module) -> dict[str, torch.Tensor]:
    """Return a plain PE ``state_dict`` with LoRA merged (model left unmerged)."""

    merge_lora_(model)
    try:
        # Strip LoRA wrapper keys: only base.* leaves matter after merge.
        raw = model.state_dict()
        out: dict[str, torch.Tensor] = {}
        for key, value in raw.items():
            if ".lora_A" in key or ".lora_B" in key:
                continue
            if ".in_proj_lora." in key:
                continue
            # LoRALinear stores base under ``...base.weight``; remap to original Linear keys.
            if ".base.weight" in key:
                out[key.replace(".base.weight", ".weight")] = value.detach().cpu().clone().contiguous()
            elif ".base.bias" in key:
                out[key.replace(".base.bias", ".bias")] = value.detach().cpu().clone().contiguous()
            elif "lora_" in key:
                continue
            else:
                out[key] = value.detach().cpu().clone().contiguous()
        return out
    finally:
        unmerge_lora_(model)

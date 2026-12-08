"""Depth pruning for open_clip PE: drop whole transformer blocks from either tower.

PE-B/16 has 12 vision blocks (ingestion cost) and 24 text blocks (354 M params,
query cost). Removed indices are stored in the checkpoint (``extra.pruned``) so
``load_finetuned_pe_state`` rebuilds the same shallower model before loading.
"""

from __future__ import annotations

from typing import Iterable

import torch.nn as nn

TOWERS = ("vision", "text")


def tower_blocks(model: nn.Module, tower: str) -> nn.ModuleList:
    if tower == "vision":
        trunk = model.visual.trunk
        if getattr(trunk, "rope_mixed", False):
            raise NotImplementedError("Depth-dependent (mixed) RoPE cannot be depth-pruned")
        return trunk.blocks
    if tower == "text":
        text = getattr(model, "text", model)
        return text.transformer.resblocks
    raise ValueError(f"tower must be one of {TOWERS}, got {tower!r}")


def drop_blocks(model: nn.Module, tower: str, indices: Iterable[int]) -> list[int]:
    """Remove ``indices`` (original numbering) from ``tower`` in place."""

    blocks = tower_blocks(model, tower)
    drop = sorted({int(i) for i in indices})
    if not drop:
        return []
    if drop[0] < 0 or drop[-1] >= len(blocks):
        raise IndexError(f"{tower} has {len(blocks)} blocks; cannot drop {drop}")
    if len(drop) >= len(blocks):
        raise ValueError(f"Refusing to drop every {tower} block")
    kept = [block for i, block in enumerate(blocks) if i not in drop]
    parent = model.visual.trunk if tower == "vision" else getattr(model, "text", model).transformer
    attr = "blocks" if tower == "vision" else "resblocks"
    setattr(parent, attr, nn.ModuleList(kept))
    return drop


def apply_pruning(model: nn.Module, pruned: dict[str, list[int]] | None) -> None:
    for tower, indices in (pruned or {}).items():
        drop_blocks(model, tower, indices)


class SkipBlocks:
    """Context manager: temporarily bypass blocks without changing the module tree."""

    def __init__(self, model: nn.Module, tower: str, indices: Iterable[int]) -> None:
        self.blocks = tower_blocks(model, tower)
        self.indices = sorted(set(indices))
        self._saved: dict[int, nn.Module] = {}

    def __enter__(self):
        for i in self.indices:
            self._saved[i] = self.blocks[i]
            self.blocks[i] = _Identity(self.blocks[i])
        return self

    def __exit__(self, *exc) -> None:
        for i, block in self._saved.items():
            self.blocks[i] = block


class _Identity(nn.Module):
    def __init__(self, original: nn.Module) -> None:
        super().__init__()
        # Plain attribute so the skipped block's params are not registered twice.
        object.__setattr__(self, "_original", original)

    def forward(self, x, *args, **kwargs):
        return x

    def get_weight_dtype(self):
        # open_clip's text Transformer reads the cast dtype from resblocks[0].
        return self._original.get_weight_dtype()

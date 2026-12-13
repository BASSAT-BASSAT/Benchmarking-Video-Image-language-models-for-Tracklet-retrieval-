"""Lazy encoder load. Importing the packages does not import torch."""

from __future__ import annotations


def load_encoder(model_key: str):
    import torch

    from shawaf_vlm.models.registry import build_encoder

    device = "cuda" if torch.cuda.is_available() else "cpu"
    fit = "native" if str(model_key).startswith("pe_core") or str(model_key).startswith("mobileclip") else None
    if fit is None:
        return build_encoder(model_key, device=device)
    return build_encoder(model_key, device=device, fit=fit)

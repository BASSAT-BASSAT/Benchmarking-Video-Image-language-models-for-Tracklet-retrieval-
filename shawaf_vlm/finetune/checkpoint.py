"""Save / load fine-tuned open_clip PE checkpoints."""

from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Any

import torch


CHECKPOINT_VERSION = 1


def free_disk_gb(path: Path | str) -> float | None:
    """Return free space in GiB for the filesystem containing ``path``, or None."""

    try:
        usage = shutil.disk_usage(Path(path))
        return usage.free / (1024**3)
    except OSError:
        return None


def save_finetune_checkpoint(
    path: Path | str,
    model: torch.nn.Module,
    *,
    base_key: str,
    base_checkpoint: str,
    epoch: int,
    metrics: dict[str, float] | None = None,
    optimizer: torch.optim.Optimizer | None = None,
    extra: dict[str, Any] | None = None,
    state_dict: dict[str, Any] | None = None,
) -> None:
    """Write a file that ``FinetunedPerceptionEncoder`` / registry loaders accept.

    Writes atomically via a ``.tmp`` sibling so a failed save does not leave a
    half-written ``.pt``. Optimizer state roughly doubles size — omit it on
    disk-constrained hosts (Kaggle ``/kaggle/working``).

    Pass ``state_dict`` when the live module wraps LoRA (merged plain PE weights).
    """

    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    free = free_disk_gb(destination.parent)
    if free is not None and free < 2.0:
        raise OSError(
            f"Only {free:.1f} GiB free under {destination.parent}; "
            "delete old epoch_*.pt / unused datasets before saving again."
        )

    weights = state_dict
    if weights is None:
        weights = {k: v.detach().cpu().contiguous() for k, v in model.state_dict().items()}

    payload: dict[str, Any] = {
        "version": CHECKPOINT_VERSION,
        "base_key": base_key,
        "base_checkpoint": base_checkpoint,
        "epoch": int(epoch),
        "state_dict": weights,
        "metrics": dict(metrics or {}),
    }
    if optimizer is not None:
        payload["optimizer"] = optimizer.state_dict()
    if extra:
        payload["extra"] = extra

    tmp = destination.with_suffix(destination.suffix + ".tmp")
    if tmp.exists():
        tmp.unlink()
    try:
        torch.save(payload, tmp)
        os.replace(tmp, destination)
    except Exception:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass
        free_after = free_disk_gb(destination.parent)
        hint = ""
        if free_after is not None:
            hint = f" Free space now: {free_after:.1f} GiB."
        raise OSError(
            f"Failed to write checkpoint {destination}.{hint} "
            "On Kaggle, remove epoch_*.pt and large download caches, then resume."
        ) from None


def load_finetuned_pe_state(
    path: Path | str,
    model: torch.nn.Module,
    *,
    strict: bool = False,
    alpha: float = 1.0,
) -> dict[str, Any]:
    """Load ``state_dict`` into an already-built PE open_clip model. Returns meta.

    ``alpha`` < 1 applies WiSE-FT (Wortsman et al., CVPR 2022): every floating
    weight becomes ``base + alpha * (ft - base)``, where ``base`` is what the
    model holds before loading (the zero-shot weights). Checkpoints store merged
    LoRA weights, so this scales the LoRA delta and interpolates any other
    trained parameter (heads, projections) the same way. ``alpha=0`` keeps the
    base model; ``alpha=1`` is the plain fine-tune.
    """

    payload = torch.load(path, map_location="cpu", weights_only=False)
    if not isinstance(payload, dict) or "state_dict" not in payload:
        raise ValueError(f"{path} is not a SHAWAF fine-tune checkpoint")
    pruned = (payload.get("extra") or {}).get("pruned")
    if pruned:
        from shawaf_vlm.finetune.prune import apply_pruning

        apply_pruning(model, pruned)
    weights = payload["state_dict"]
    if alpha != 1.0:
        weights = wise_ft_blend(model.state_dict(), weights, alpha)
    missing, unexpected = model.load_state_dict(weights, strict=strict)
    meta = {k: v for k, v in payload.items() if k != "state_dict" and k != "optimizer"}
    meta["wise_ft_alpha"] = float(alpha)
    meta["missing_keys"] = list(missing)
    meta["unexpected_keys"] = list(unexpected)
    return meta


def wise_ft_blend(
    base: dict[str, torch.Tensor],
    finetuned: dict[str, Any],
    alpha: float,
) -> dict[str, Any]:
    """Return ``base + alpha * (finetuned - base)`` for floating tensors present in both.

    Keys only in ``finetuned``, integer buffers and shape mismatches are taken
    from ``finetuned`` unchanged.
    """

    if not 0.0 <= alpha <= 1.0:
        raise ValueError(f"WiSE-FT alpha must be in [0, 1], got {alpha}")
    out: dict[str, Any] = {}
    for key, ft in finetuned.items():
        ref = base.get(key)
        if (
            isinstance(ft, torch.Tensor)
            and isinstance(ref, torch.Tensor)
            and ft.is_floating_point()
            and ft.shape == ref.shape
        ):
            ref = ref.detach().to(device=ft.device, dtype=torch.float32)
            out[key] = (ref + alpha * (ft.to(torch.float32) - ref)).to(ft.dtype)
        else:
            out[key] = ft
    return out


def wise_ft_alpha_from_env(name: str = "SHAWAF_FT_ALPHA") -> float:
    """WiSE-FT alpha for eval loaders; 1.0 (plain fine-tune) when unset."""

    raw = os.environ.get(name, "").strip()
    return float(raw) if raw else 1.0


def resolve_finetune_path(env_or_path: str | None, default_name: str) -> Path | None:
    """Resolve ``SHAWAF_PE_*_FT`` env var or an explicit path."""

    import os as _os

    raw = env_or_path or _os.environ.get(default_name)
    if not raw:
        return None
    path = Path(raw)
    return path if path.is_file() else None

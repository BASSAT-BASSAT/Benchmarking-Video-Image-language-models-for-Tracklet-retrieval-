"""Train / resume Perception Encoder fine-tuning (Kaggle T4 or local GPU)."""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

import torch
from torch.utils.data import DataLoader

try:
    from torch.amp import GradScaler, autocast
except ImportError:  # pragma: no cover
    from torch.cuda.amp import GradScaler, autocast

from shawaf_vlm.finetune.checkpoint import load_finetuned_pe_state, save_finetune_checkpoint
from shawaf_vlm.finetune.data import (
    IdentityBalancedSampler,
    PersonCaptionDataset,
    collate_batch,
    load_jsonl,
    merge_sources,
)
from shawaf_vlm.finetune.lora import apply_lora, lora_export_state_dict
from shawaf_vlm.finetune.losses import distill_loss, identity_infonce
from shawaf_vlm.finetune.prune import drop_blocks, tower_blocks
from shawaf_vlm.finetune.val_retrieval import subsample_val, val_retrieval_metrics


@dataclass
class FinetuneConfig:
    base_key: str = "pe_core_b16"  # Run A; use pe_core_l14 for Run B
    train_jsonl: list[str] = field(default_factory=list)
    val_jsonl: list[str] = field(default_factory=list)
    image_root: str = "."
    output_dir: str = "results/finetune/pe_b16"
    epochs: int = 10
    batch_size: int = 32
    lr: float = 5e-6
    weight_decay: float = 0.01
    warmup_steps: int = 100
    num_workers: int = 2
    fit: str = "letterbox"
    image_size: int | None = None  # None = model default (224 for B, 336 for L)
    device: str = "cuda"
    seed: int = 0
    resume: str | None = None
    # Used only when use_lora=False. None = full FT (overfits fast on PEDES).
    unfreeze_last_blocks: int | None = 6
    # LoRA on vision attention Linears (qkv/out_proj). Not QLoRA (no 4-bit).
    use_lora: bool = True
    lora_rank: int = 8
    lora_on_text: bool = True  # also wrap text-tower attention Linears
    grad_checkpoint: bool = False
    # Keep CLIP temperature fixed — letting it grow sharpens logits and accelerates overfit.
    freeze_logit_scale: bool = True
    max_steps: int | None = None  # smoke / CI
    log_every: int = 20
    # Kaggle /kaggle/working is tight: keep only last.pt + best.pt (no optimizer).
    save_every_epoch: bool = False
    save_optimizer: bool = False
    # Stop when the selection metric has not improved for this many epochs (None = run all).
    early_stop_patience: int | None = 2
    # "val_r1" / "val_map" (retrieval on val, higher is better) or "val_loss".
    select_metric: str = "val_r1"
    # Rows drawn per person_id each epoch (None = plain shuffle over all rows).
    samples_per_identity: int | None = 2
    # Cap val identities so per-epoch retrieval eval stays a few minutes.
    val_max_identities: int | None = 1500
    # Start from these weights (e.g. a fine-tuned best.pt) instead of the stock model.
    init_checkpoint: str | None = None
    # Depth pruning: block indices (in the init model's numbering) to remove before training.
    prune_vision_blocks: list[int] = field(default_factory=list)
    prune_text_blocks: list[int] = field(default_factory=list)
    # Towers left untouched ("vision" keeps gallery embeddings identical to init_checkpoint).
    freeze_towers: list[str] = field(default_factory=list)
    # >0: distil from the unpruned init_checkpoint (embedding cosine + similarity KL).
    distill_weight: float = 0.0


BASE_CHECKPOINTS = {
    "pe_core_b16": "hf-hub:timm/PE-Core-B-16",
    "pe_core_l14": "hf-hub:timm/PE-Core-L-14-336",
}


def train_pe(config: FinetuneConfig) -> Path:
    """Run fine-tuning and return the best checkpoint path."""

    torch.manual_seed(config.seed)
    output = Path(config.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "config.json").write_text(json.dumps(asdict(config), indent=2), encoding="utf-8")

    device = _resolve_device(config.device)
    model, preprocess, tokenizer, base_ckpt, start_epoch, pruned = _build_trainable_pe(config, device)
    teacher = _build_teacher(config, device) if config.distill_weight > 0 else None
    ckpt_extra = {"use_lora": config.use_lora, "lora_rank": config.lora_rank}
    if pruned:
        ckpt_extra["pruned"] = pruned
    train_rows = merge_sources([Path(p) for p in config.train_jsonl])
    if not train_rows:
        raise ValueError("No training rows — pass at least one train jsonl")
    train_ds = PersonCaptionDataset(
        train_rows,
        image_root=config.image_root,
        preprocess=preprocess,
        augment=True,
        seed=config.seed,
    )
    sampler = (
        IdentityBalancedSampler(train_rows, config.samples_per_identity, seed=config.seed)
        if config.samples_per_identity
        else None
    )
    train_loader = DataLoader(
        train_ds,
        batch_size=config.batch_size,
        shuffle=sampler is None,
        sampler=sampler,
        num_workers=config.num_workers,
        collate_fn=collate_batch,
        pin_memory=device.startswith("cuda"),
        drop_last=True,
    )
    print(
        f"train rows {len(train_rows):,} identities "
        f"{len({r.person_id for r in train_rows}):,} steps/epoch {len(train_loader)}",
        flush=True,
    )

    val_loader = None
    val_rows: list = []
    if config.val_jsonl:
        val_rows = subsample_val(
            merge_sources([Path(p) for p in config.val_jsonl]),
            config.val_max_identities,
            seed=config.seed,
        )
        if val_rows:
            val_ds = PersonCaptionDataset(
                val_rows,
                image_root=config.image_root,
                preprocess=preprocess,
                augment=False,
                seed=config.seed + 1,
            )
            val_loader = DataLoader(
                val_ds,
                batch_size=config.batch_size,
                shuffle=False,
                num_workers=config.num_workers,
                collate_fn=collate_batch,
            )

    params = [p for p in model.parameters() if p.requires_grad]
    optimizer = torch.optim.AdamW(params, lr=config.lr, weight_decay=config.weight_decay)
    total_steps = max(1, config.epochs * max(1, len(train_loader)))
    if config.max_steps:
        total_steps = min(total_steps, config.max_steps)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=total_steps)
    use_cuda = device.startswith("cuda")
    try:
        scaler = GradScaler("cuda", enabled=use_cuda)
    except TypeError:  # older torch.cuda.amp.GradScaler
        scaler = GradScaler(enabled=use_cuda)

    higher_better = config.select_metric != "val_loss"
    best_score = float("-inf") if higher_better else float("inf")
    best_path = output / "best.pt"
    epochs_without_improve = 0

    def evaluate() -> dict[str, float]:
        out: dict[str, float] = {}
        if val_loader is not None:
            out["val_loss"] = _eval_loss(model, tokenizer, val_loader, device)
        if val_rows and config.select_metric != "val_loss":
            out.update(
                val_retrieval_metrics(
                    model,
                    tokenizer,
                    val_rows,
                    image_root=config.image_root,
                    preprocess=preprocess,
                    device=device,
                    batch_size=max(config.batch_size, 64),
                    num_workers=config.num_workers,
                )
            )
        return out

    if val_rows and teacher is not None:
        target = val_retrieval_metrics(
            teacher, tokenizer, val_rows, image_root=config.image_root, preprocess=preprocess,
            device=device, batch_size=max(config.batch_size, 64), num_workers=config.num_workers,
        )
        print(json.dumps({"teacher_unpruned": True, **target}), flush=True)

    if val_rows and start_epoch == 0:
        baseline = evaluate()
        print(json.dumps({"epoch": -1, "zero_shot": True, **baseline}), flush=True)
        if config.select_metric in baseline:
            best_score = baseline[config.select_metric]
            print(
                f"zero-shot {config.select_metric}={best_score:.2f} — "
                "best.pt is only written when fine-tuning beats this",
                flush=True,
            )

    global_step = 0
    history: list[dict] = []
    for epoch in range(start_epoch, config.epochs):
        model.train()
        running = 0.0
        n_batches = 0
        t0 = time.perf_counter()
        for pixels, captions, person_ids in train_loader:
            pixels = pixels.to(device, non_blocking=True)
            person_ids = person_ids.to(device)
            tokens = tokenizer(captions)
            if hasattr(tokens, "to"):
                tokens = tokens.to(device)
            optimizer.zero_grad(set_to_none=True)
            try:
                amp_ctx = autocast("cuda", enabled=use_cuda)
            except TypeError:
                amp_ctx = autocast(enabled=use_cuda)
            with amp_ctx:
                image_feat = model.encode_image(pixels)
                text_feat = model.encode_text(tokens)
                logit_scale = getattr(model, "logit_scale", torch.tensor(4.6052, device=device))
                loss = identity_infonce(image_feat, text_feat, person_ids, logit_scale=logit_scale)
                if teacher is not None:
                    with torch.no_grad():
                        t_image = teacher.encode_image(pixels)
                        t_text = teacher.encode_text(tokens)
                    loss = loss + config.distill_weight * distill_loss(
                        image_feat, text_feat, t_image, t_text, logit_scale=logit_scale
                    )
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            if global_step >= config.warmup_steps:
                scheduler.step()
            running += float(loss.detach())
            n_batches += 1
            global_step += 1
            if config.log_every and global_step % config.log_every == 0:
                print(
                    f"epoch {epoch} step {global_step} loss {running / n_batches:.4f}",
                    flush=True,
                )
            if config.max_steps and global_step >= config.max_steps:
                break
        train_loss = running / max(n_batches, 1)
        metrics = {"train_loss": train_loss, **evaluate()}
        metrics.setdefault("val_loss", train_loss)
        score = metrics.get(config.select_metric, metrics["val_loss"])
        row = {
            "epoch": epoch,
            **metrics,
            "seconds": time.perf_counter() - t0,
            "step": global_step,
        }
        history.append(row)
        print(json.dumps(row), flush=True)
        opt = optimizer if config.save_optimizer else None
        export_sd = (
            lora_export_state_dict(model)
            if config.use_lora
            else None
        )
        last_path = output / "last.pt"
        save_finetune_checkpoint(
            last_path,
            model,
            base_key=config.base_key,
            base_checkpoint=base_ckpt,
            epoch=epoch,
            metrics=metrics,
            optimizer=opt,
            state_dict=export_sd,
            extra=ckpt_extra,
        )
        if config.save_every_epoch:
            save_finetune_checkpoint(
                output / f"epoch_{epoch:03d}.pt",
                model,
                base_key=config.base_key,
                base_checkpoint=base_ckpt,
                epoch=epoch,
                metrics=metrics,
                optimizer=opt,
                state_dict=export_sd,
                extra=ckpt_extra,
            )
        improved = score > best_score if higher_better else score <= best_score
        if improved:
            best_score = score
            epochs_without_improve = 0
            save_finetune_checkpoint(
                best_path,
                model,
                base_key=config.base_key,
                base_checkpoint=base_ckpt,
                epoch=epoch,
                metrics=metrics,
                state_dict=export_sd,
                extra=ckpt_extra,
            )
            print(f"new best {config.select_metric}={score:.4f} → {best_path}", flush=True)
        else:
            epochs_without_improve += 1
            print(
                f"no {config.select_metric} improve ({epochs_without_improve}"
                f"{'' if config.early_stop_patience is None else f'/{config.early_stop_patience}'})"
                f" best={best_score:.4f}",
                flush=True,
            )
        (output / "history.json").write_text(json.dumps(history, indent=2), encoding="utf-8")
        if config.max_steps and global_step >= config.max_steps:
            break
        if (
            config.early_stop_patience is not None
            and epochs_without_improve >= config.early_stop_patience
        ):
            print(
                f"early stop at epoch {epoch}: no val improve for "
                f"{config.early_stop_patience} epoch(s); best={best_path}",
                flush=True,
            )
            break

    if not best_path.is_file():
        last = output / "last.pt"
        if not last.is_file():
            raise FileNotFoundError(f"No checkpoint written under {output}")
        if val_rows:
            print(
                f"WARNING: no epoch beat zero-shot {config.select_metric}={best_score:.2f}; "
                "best.pt is a copy of last.pt — expect no gain over the frozen model.",
                flush=True,
            )
        best_path.write_bytes(last.read_bytes())
    return best_path


def _resolve_device(requested: str) -> str:
    if requested.startswith("cuda") and not torch.cuda.is_available():
        print("CUDA unavailable; training on CPU", flush=True)
        return "cpu"
    return requested


def _build_trainable_pe(config: FinetuneConfig, device: str):
    import open_clip

    from shawaf_vlm.models.frame_encoders import rebuild_preprocess

    base_ckpt = BASE_CHECKPOINTS[config.base_key]
    model, preprocess = open_clip.create_model_from_pretrained(base_ckpt)
    tokenizer = open_clip.get_tokenizer(base_ckpt)
    preprocess = rebuild_preprocess(preprocess, config.image_size, config.fit)

    # Checkpoints hold merged plain PE weights, so load before LoRA wraps the Linears.
    start_epoch = 0
    pruned: dict[str, list[int]] = {}
    if config.resume:
        meta = load_finetuned_pe_state(config.resume, model, strict=False)
        start_epoch = int(meta.get("epoch", 0)) + 1
        pruned = dict((meta.get("extra") or {}).get("pruned") or {})
        print(
            f"resumed from {config.resume} at epoch {start_epoch} "
            f"(missing={len(meta['missing_keys'])} unexpected={len(meta['unexpected_keys'])})",
            flush=True,
        )
    else:
        if config.init_checkpoint:
            meta = load_finetuned_pe_state(config.init_checkpoint, model, strict=True)
            pruned = dict((meta.get("extra") or {}).get("pruned") or {})
            print(f"initialised from {config.init_checkpoint} (epoch {meta.get('epoch')})", flush=True)
        requested = {"vision": config.prune_vision_blocks, "text": config.prune_text_blocks}
        requested = {tower: list(ix) for tower, ix in requested.items() if ix}
        if requested:
            if pruned:
                raise ValueError("init_checkpoint is already pruned; prune from the unpruned model instead")
            for tower, indices in requested.items():
                before = len(tower_blocks(model, tower))
                drop_blocks(model, tower, indices)
                print(f"pruned {tower}: dropped {sorted(indices)} → {before - len(indices)}/{before} blocks", flush=True)
            pruned = requested

    if config.grad_checkpoint and hasattr(model, "visual"):
        visual = model.visual
        if hasattr(visual, "set_grad_checkpointing"):
            visual.set_grad_checkpointing(True)
        elif hasattr(visual, "grad_checkpointing"):
            visual.grad_checkpointing = True

    if config.use_lora:
        wrapped = apply_lora(
            model,
            rank=config.lora_rank,
            on_text=config.lora_on_text,
        )
        print(
            f"LoRA on {len(wrapped)} attention Linear(s) "
            f"(vision{' + text' if config.lora_on_text else ' only'}, rank={config.lora_rank})",
            flush=True,
        )
        for name in wrapped[:8]:
            print(f"  lora ← {name}", flush=True)
        if len(wrapped) > 8:
            print(f"  … +{len(wrapped) - 8} more", flush=True)
    elif config.unfreeze_last_blocks is not None:
        _freeze_except_last_blocks(model, config.unfreeze_last_blocks)

    if config.freeze_logit_scale:
        for name, param in model.named_parameters():
            if "logit_scale" in name:
                param.requires_grad = False
    for tower in config.freeze_towers:
        prefix = "visual." if tower == "vision" else "text."
        for name, param in model.named_parameters():
            if name.startswith(prefix):
                param.requires_grad = False

    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total = sum(p.numel() for p in model.parameters())
    print(
        f"trainable params {trainable:,} / {total:,}"
        f" ({100.0 * trainable / max(total, 1):.1f}%)"
        f" unfreeze_last_blocks={config.unfreeze_last_blocks}"
        f" lora={config.use_lora} lora_on_text={config.lora_on_text}"
        f" freeze_logit_scale={config.freeze_logit_scale}",
        flush=True,
    )

    model = model.to(device)
    model.train()
    return model, preprocess, tokenizer, base_ckpt, start_epoch, pruned


def _build_teacher(config: FinetuneConfig, device: str) -> torch.nn.Module:
    import open_clip

    if not config.init_checkpoint:
        raise ValueError("distill_weight > 0 needs init_checkpoint (the unpruned teacher)")
    teacher, _ = open_clip.create_model_from_pretrained(BASE_CHECKPOINTS[config.base_key])
    load_finetuned_pe_state(config.init_checkpoint, teacher, strict=True)
    teacher = teacher.to(device).eval()
    if device.startswith("cuda"):
        teacher = teacher.half()
    for param in teacher.parameters():
        param.requires_grad = False
    return teacher


def _freeze_except_last_blocks(model: torch.nn.Module, last_n: int) -> None:
    for param in model.parameters():
        param.requires_grad = False
    # Train text tower; logit_scale handled separately via freeze_logit_scale.
    for name, param in model.named_parameters():
        if "text" in name.lower() or "logit_scale" in name:
            param.requires_grad = True
    visual = getattr(model, "visual", None)
    blocks = None
    if visual is not None:
        for attr in ("transformer", "trunk", "blocks"):
            candidate = getattr(visual, attr, None)
            if candidate is None:
                continue
            if hasattr(candidate, "resblocks"):
                blocks = list(candidate.resblocks)
                break
            if hasattr(candidate, "blocks"):
                blocks = list(candidate.blocks)
                break
            if isinstance(candidate, torch.nn.ModuleList):
                blocks = list(candidate)
                break
    if not blocks:
        # Fall back to full fine-tune of visual if structure is unknown.
        for param in model.visual.parameters():
            param.requires_grad = True
        return
    for block in blocks[-max(1, last_n) :]:
        for param in block.parameters():
            param.requires_grad = True
    # Projection / head
    for name, param in model.named_parameters():
        if any(key in name for key in ("proj", "head", "ln_post", "attn_pool")):
            param.requires_grad = True


@torch.no_grad()
def _eval_loss(model, tokenizer, loader, device: str) -> float:
    if loader is None:
        return float("nan")
    model.eval()
    total = 0.0
    n = 0
    for pixels, captions, person_ids in loader:
        pixels = pixels.to(device)
        person_ids = person_ids.to(device)
        tokens = tokenizer(captions)
        if hasattr(tokens, "to"):
            tokens = tokens.to(device)
        image_feat = model.encode_image(pixels)
        text_feat = model.encode_text(tokens)
        logit_scale = getattr(model, "logit_scale", torch.tensor(4.6052, device=device))
        loss = identity_infonce(image_feat, text_feat, person_ids, logit_scale=logit_scale)
        total += float(loss)
        n += 1
    model.train()
    return total / max(n, 1)

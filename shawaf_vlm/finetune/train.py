"""Train / resume Perception Encoder fine-tuning (Kaggle T4 or local GPU)."""

from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, dataclass, field
from datetime import timedelta
from pathlib import Path

import torch
import torch.distributed as dist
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
from shawaf_vlm.finetune.losses import IdentityHead, distill_loss, identity_infonce, sdm_loss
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
    # >0: distil from init_checkpoint (embedding cosine + similarity KL).
    # A pruned init is self-distillation: same blocks, so inference cost does not change.
    distill_weight: float = 0.0
    # Train (and later serve) at H x W instead of a square: person crops are ~1:2.
    # [256, 128] = 128 tokens (~1.8x faster ingestion than 224x224), [224, 112] = 98 (~2.5x).
    # Stored in the checkpoint; the eval encoder picks it up automatically.
    input_hw: list[int] | None = None
    # LoRA also on MLP fc1/fc2 (vision) and c_fc/c_proj (text): ~3x the adapter capacity.
    lora_mlp: bool = False
    # Fully train the vision attention-pool + projection head (~7 M params, no ingestion cost).
    train_vision_head: bool = False
    # Loss mix: identity-aware InfoNCE (itc) + IRRA SDM + shared identity classifier.
    itc_weight: float = 1.0
    sdm_weight: float = 0.0
    id_weight: float = 0.0
    # Keep each identity's K rows together in a batch (P x K) so batches hold positives.
    pk_batches: bool = True
    # Multi-GPU (torchrun): contrast against the other GPUs' samples too (global batch).
    gather_features: bool = True
    # Probability of training on just the first sentence(s) of a caption (eval queries are short).
    short_caption_prob: float = 0.0


BASE_CHECKPOINTS = {
    "pe_core_b16": "hf-hub:timm/PE-Core-B-16",
    "pe_core_l14": "hf-hub:timm/PE-Core-L-14-336",
}


def _dist_setup(config: FinetuneConfig) -> tuple[bool, int, int, str]:
    """torchrun sets WORLD_SIZE/RANK/LOCAL_RANK; otherwise single process."""

    world = int(os.environ.get("WORLD_SIZE", "1"))
    if world <= 1:
        return False, 0, 1, _resolve_device(config.device)
    use_gpu = config.device.startswith("cuda") and torch.cuda.is_available()
    if not dist.is_initialized():
        # gloo on CPU is only for testing the multi-process logic.
        dist.init_process_group("nccl" if use_gpu else "gloo", timeout=timedelta(hours=2))
    local_rank = int(os.environ.get("LOCAL_RANK", "0"))
    if not use_gpu:
        return True, dist.get_rank(), world, "cpu"
    torch.cuda.set_device(local_rank)
    return True, dist.get_rank(), world, f"cuda:{local_rank}"


class _TrainStep(torch.nn.Module):
    """One module for DDP: both towers + the optional identity head run in forward()."""

    def __init__(self, model: torch.nn.Module, id_head: torch.nn.Module | None) -> None:
        super().__init__()
        self.model = model
        self.id_head = id_head

    def forward(self, pixels, tokens):
        image_feat = self.model.encode_image(pixels)
        text_feat = self.model.encode_text(tokens)
        return image_feat, text_feat


def _gather(t: torch.Tensor, with_grad: bool) -> torch.Tensor:
    if with_grad:
        from torch.distributed.nn.functional import all_gather

        return torch.cat(all_gather(t), dim=0)
    parts = [torch.empty_like(t) for _ in range(dist.get_world_size())]
    dist.all_gather(parts, t.contiguous())
    return torch.cat(parts, dim=0)


def train_pe(config: FinetuneConfig) -> Path:
    """Run fine-tuning and return the best checkpoint path (multi-GPU under torchrun)."""

    distributed, rank, world, device = _dist_setup(config)
    is_main = rank == 0
    log = print if is_main else (lambda *a, **k: None)
    torch.manual_seed(config.seed)
    output = Path(config.output_dir)
    if is_main:
        output.mkdir(parents=True, exist_ok=True)
        (output / "config.json").write_text(json.dumps(asdict(config), indent=2), encoding="utf-8")

    model, preprocess, tokenizer, base_ckpt, start_epoch, pruned = _build_trainable_pe(config, device, log=log)
    teacher = _build_teacher(config, device) if config.distill_weight > 0 else None
    ckpt_extra = {
        "use_lora": config.use_lora,
        "lora_rank": config.lora_rank,
        "lora_mlp": config.lora_mlp,
        "losses": {"itc": config.itc_weight, "sdm": config.sdm_weight, "id": config.id_weight},
    }
    if pruned:
        ckpt_extra["pruned"] = pruned
    if config.input_hw:
        ckpt_extra["input_hw"] = [int(config.input_hw[0]), int(config.input_hw[1])]
    train_rows = merge_sources([Path(p) for p in config.train_jsonl])
    if not train_rows:
        raise ValueError("No training rows — pass at least one train jsonl")
    train_ds = PersonCaptionDataset(
        train_rows,
        image_root=config.image_root,
        preprocess=preprocess,
        augment=True,
        seed=config.seed + rank,
        short_caption_prob=config.short_caption_prob,
    )
    if distributed and not config.samples_per_identity:
        raise ValueError("multi-GPU training needs samples_per_identity (identity-balanced sampler)")
    sampler = (
        IdentityBalancedSampler(
            train_rows,
            config.samples_per_identity,
            seed=config.seed,
            contiguous=config.pk_batches,
            batch_size=config.batch_size,
            rank=rank,
            world_size=world,
        )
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
        persistent_workers=config.num_workers > 0,
    )
    n_ids = len(train_ds._pid_to_int)
    log(
        f"train rows {len(train_rows):,} identities {n_ids:,} steps/epoch {len(train_loader)} "
        f"batch {config.batch_size} x {world} GPU(s) = {config.batch_size * world} global",
        flush=True,
    )

    val_loader = None
    val_rows: list = []
    if config.val_jsonl and is_main:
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

    id_head = None
    if config.id_weight > 0:
        with torch.no_grad():
            probe = model.encode_text(tokenizer(["a person"]).to(device))
        dim = int(probe.shape[-1])
        id_head = IdentityHead(dim, n_ids).to(device)
        log(f"identity head: {dim} -> {n_ids} classes", flush=True)
    step_module = _TrainStep(model, id_head)
    if distributed:
        from torch.nn.parallel import DistributedDataParallel as DDP

        ids = [torch.cuda.current_device()] if device.startswith("cuda") else None
        runner = DDP(step_module, device_ids=ids, find_unused_parameters=False)
    else:
        runner = step_module

    params = [p for p in step_module.parameters() if p.requires_grad]
    optimizer = torch.optim.AdamW(params, lr=config.lr, weight_decay=config.weight_decay)
    total_steps = max(1, config.epochs * max(1, len(train_loader)))
    if config.max_steps:
        total_steps = min(total_steps, config.max_steps)
    warmup = max(0, int(config.warmup_steps))

    def lr_lambda(step: int) -> float:
        if step < warmup:
            return (step + 1) / max(1, warmup)
        progress = (step - warmup) / max(1, total_steps - warmup)
        return 0.5 * (1.0 + __import__("math").cos(__import__("math").pi * min(1.0, progress)))

    scheduler = torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda)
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
        if not is_main:
            return out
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

    def barrier() -> None:
        if distributed:
            dist.barrier()

    if val_rows and teacher is not None:
        target = val_retrieval_metrics(
            teacher, tokenizer, val_rows, image_root=config.image_root, preprocess=preprocess,
            device=device, batch_size=max(config.batch_size, 64), num_workers=config.num_workers,
        )
        log(json.dumps({"teacher": True, "pruned": pruned or None, **target}), flush=True)

    if start_epoch == 0 and config.val_jsonl:
        baseline = evaluate()
        if is_main and baseline:
            log(json.dumps({"epoch": -1, "zero_shot": True, **baseline}), flush=True)
            if config.select_metric in baseline:
                best_score = baseline[config.select_metric]
                log(
                    f"zero-shot {config.select_metric}={best_score:.2f} — "
                    "best.pt is only written when fine-tuning beats this",
                    flush=True,
                )
        barrier()

    global_step = 0
    history: list[dict] = []
    for epoch in range(start_epoch, config.epochs):
        runner.train()
        running = 0.0
        parts_running: dict[str, float] = {}
        n_batches = 0
        t0 = time.perf_counter()
        for pixels, captions, person_ids, groups in train_loader:
            pixels = pixels.to(device, non_blocking=True)
            person_ids = person_ids.to(device)
            groups = groups.to(device)
            tokens = tokenizer(captions)
            if hasattr(tokens, "to"):
                tokens = tokens.to(device)
            optimizer.zero_grad(set_to_none=True)
            try:
                amp_ctx = autocast("cuda", enabled=use_cuda)
            except TypeError:
                amp_ctx = autocast(enabled=use_cuda)
            with amp_ctx:
                image_feat, text_feat = runner(pixels, tokens)
            logit_scale = getattr(model, "logit_scale", torch.tensor(4.6052, device=device))
            if distributed and config.gather_features:
                all_image = _gather(image_feat.float(), with_grad=True)
                all_text = _gather(text_feat.float(), with_grad=True)
                all_ids = _gather(person_ids, with_grad=False)
                all_groups = _gather(groups, with_grad=False)
            else:
                all_image, all_text, all_ids, all_groups = image_feat.float(), text_feat.float(), person_ids, groups
            parts: dict[str, torch.Tensor] = {}
            if config.itc_weight > 0:
                parts["itc"] = config.itc_weight * identity_infonce(
                    all_image, all_text, all_ids, logit_scale=logit_scale, groups=all_groups
                )
            if config.sdm_weight > 0:
                parts["sdm"] = config.sdm_weight * sdm_loss(
                    all_image, all_text, all_ids, logit_scale=logit_scale, groups=all_groups
                )
            if id_head is not None:
                parts["id"] = config.id_weight * id_head(image_feat, text_feat, person_ids)
            if teacher is not None:
                with torch.no_grad(), amp_ctx:
                    t_image = teacher.encode_image(pixels)
                    t_text = teacher.encode_text(tokens)
                parts["distill"] = config.distill_weight * distill_loss(
                    image_feat, text_feat, t_image, t_text, logit_scale=logit_scale
                )
            loss = sum(parts.values())
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            scheduler.step()
            running += float(loss.detach())
            for key, value in parts.items():
                parts_running[key] = parts_running.get(key, 0.0) + float(value.detach())
            n_batches += 1
            global_step += 1
            if config.log_every and global_step % config.log_every == 0:
                detail = " ".join(f"{k} {v / n_batches:.3f}" for k, v in parts_running.items())
                log(
                    f"epoch {epoch} step {global_step} loss {running / n_batches:.4f} ({detail}) "
                    f"lr {scheduler.get_last_lr()[0]:.2e} {(time.perf_counter() - t0) / n_batches:.2f}s/step",
                    flush=True,
                )
            if config.max_steps and global_step >= config.max_steps:
                break
        train_loss = running / max(n_batches, 1)
        barrier()
        stop = False
        if is_main:
            metrics = {"train_loss": train_loss, **evaluate()}
            metrics.setdefault("val_loss", train_loss)
            score = metrics.get(config.select_metric, metrics["val_loss"])
            row = {"epoch": epoch, **metrics, "seconds": time.perf_counter() - t0, "step": global_step}
            history.append(row)
            log(json.dumps(row), flush=True)
            opt = optimizer if config.save_optimizer else None
            export_sd = lora_export_state_dict(model) if config.use_lora else None
            save_kwargs = dict(
                base_key=config.base_key,
                base_checkpoint=base_ckpt,
                epoch=epoch,
                metrics=metrics,
                state_dict=export_sd,
                extra=ckpt_extra,
            )
            save_finetune_checkpoint(output / "last.pt", model, optimizer=opt, **save_kwargs)
            if config.save_every_epoch:
                save_finetune_checkpoint(output / f"epoch_{epoch:03d}.pt", model, optimizer=opt, **save_kwargs)
            improved = score > best_score if higher_better else score <= best_score
            if improved:
                best_score = score
                epochs_without_improve = 0
                save_finetune_checkpoint(best_path, model, **save_kwargs)
                log(f"new best {config.select_metric}={score:.4f} → {best_path}", flush=True)
            else:
                epochs_without_improve += 1
                log(
                    f"no {config.select_metric} improve ({epochs_without_improve}"
                    f"{'' if config.early_stop_patience is None else f'/{config.early_stop_patience}'})"
                    f" best={best_score:.4f}",
                    flush=True,
                )
            (output / "history.json").write_text(json.dumps(history, indent=2), encoding="utf-8")
            if config.max_steps and global_step >= config.max_steps:
                stop = True
            if config.early_stop_patience is not None and epochs_without_improve >= config.early_stop_patience:
                log(
                    f"early stop at epoch {epoch}: no val improve for "
                    f"{config.early_stop_patience} epoch(s); best={best_path}",
                    flush=True,
                )
                stop = True
        if distributed:
            flag = torch.tensor([1 if stop else 0], device=device)
            dist.broadcast(flag, src=0)
            stop = bool(flag.item())
        if stop:
            break

    if is_main and not best_path.is_file():
        last = output / "last.pt"
        if not last.is_file():
            raise FileNotFoundError(f"No checkpoint written under {output}")
        if val_rows:
            log(
                f"WARNING: no epoch beat zero-shot {config.select_metric}={best_score:.2f}; "
                "best.pt is a copy of last.pt — expect no gain over the frozen model.",
                flush=True,
            )
        best_path.write_bytes(last.read_bytes())
    barrier()
    if distributed:
        dist.destroy_process_group()
    return best_path


def _resolve_device(requested: str) -> str:
    if requested.startswith("cuda") and not torch.cuda.is_available():
        print("CUDA unavailable; training on CPU", flush=True)
        return "cpu"
    return requested


def _build_trainable_pe(config: FinetuneConfig, device: str, log=print):
    import open_clip

    from shawaf_vlm.models.frame_encoders import enable_dynamic_img_size, rebuild_preprocess, rect_preprocess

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
        log(
            f"resumed from {config.resume} at epoch {start_epoch} "
            f"(missing={len(meta['missing_keys'])} unexpected={len(meta['unexpected_keys'])})",
            flush=True,
        )
    else:
        if config.init_checkpoint:
            meta = load_finetuned_pe_state(config.init_checkpoint, model, strict=True)
            pruned = dict((meta.get("extra") or {}).get("pruned") or {})
            log(f"initialised from {config.init_checkpoint} (epoch {meta.get('epoch')})", flush=True)
        requested = {"vision": config.prune_vision_blocks, "text": config.prune_text_blocks}
        requested = {tower: list(ix) for tower, ix in requested.items() if ix}
        if requested:
            if pruned:
                raise ValueError("init_checkpoint is already pruned; prune from the unpruned model instead")
            for tower, indices in requested.items():
                before = len(tower_blocks(model, tower))
                drop_blocks(model, tower, indices)
                log(f"pruned {tower}: dropped {sorted(indices)} → {before - len(indices)}/{before} blocks", flush=True)
            pruned = requested

    if config.input_hw:
        hw = (int(config.input_hw[0]), int(config.input_hw[1]))
        if not enable_dynamic_img_size(model):
            raise ValueError(f"{config.base_key} has no timm trunk; input_hw is not supported")
        preprocess = rect_preprocess(preprocess, hw)
        log(f"input {hw[0]}x{hw[1]} ({(hw[0] // 16) * (hw[1] // 16)} tokens at patch 16)", flush=True)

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
            mlp=config.lora_mlp,
        )
        log(
            f"LoRA on {len(wrapped)} Linear(s) "
            f"({'attn+mlp' if config.lora_mlp else 'attn'}, vision{' + text' if config.lora_on_text else ' only'}, "
            f"rank={config.lora_rank})",
            flush=True,
        )
    elif config.unfreeze_last_blocks is not None:
        _freeze_except_last_blocks(model, config.unfreeze_last_blocks)

    if config.train_vision_head:
        for name, param in model.named_parameters():
            if name.startswith("visual.trunk.attn_pool") or name.startswith("visual.trunk.head"):
                if "lora_" not in name:
                    param.requires_grad = True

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
    log(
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
        raise ValueError("distill_weight > 0 needs init_checkpoint (the frozen teacher)")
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
    for pixels, captions, person_ids, groups in loader:
        pixels = pixels.to(device)
        person_ids = person_ids.to(device)
        groups = groups.to(device)
        tokens = tokenizer(captions)
        if hasattr(tokens, "to"):
            tokens = tokens.to(device)
        image_feat = model.encode_image(pixels)
        text_feat = model.encode_text(tokens)
        logit_scale = getattr(model, "logit_scale", torch.tensor(4.6052, device=device))
        loss = identity_infonce(image_feat, text_feat, person_ids, logit_scale=logit_scale, groups=groups)
        total += float(loss)
        n += 1
    model.train()
    return total / max(n, 1)

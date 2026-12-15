#!/usr/bin/env python3
"""Quantization-aware training (QAT) of a shipped model's vision tower with NVIDIA ModelOpt.

Starts from the exact model the protocol evaluates (fine-tuned checkpoint at the shipped WiSE alpha),
fake-quantizes its vision tower (PTQ calibration on val crops), then trains that quantized tower to match
a frozen full-precision copy of itself (quantization-aware distillation): embedding cosine + in-batch
text->image ranking KL against the teacher. The text tower is frozen, so text embeddings do not change.
With ``--itc-weight > 0`` the identity contrastive loss on the train captions is added as well.

The PTQ starting point is scored on val first and counts as a candidate, so the saved state is never
worse than PTQ on val. Output (``--out``): ``qat_state.pt`` (restore with
``eval_protocol.py --quant-state``), ``qat_history.json``.

    python scripts/qat_vision.py --model pe_core_b16_ft --alpha 0.5 --format int4 \\
        --train finetune_data/rstpreid/train.jsonl --val finetune_data/rstpreid/val.jsonl --out qat_int4
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

os.environ.setdefault("SHAWAF_COMPILE", "0")  # QAT needs the eager graph


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", default="pe_core_b16_ft")
    parser.add_argument("--alpha", type=float, required=True, help="shipped WiSE-FT alpha")
    parser.add_argument("--format", required=True, choices=("int8_sq", "int4", "int4_awq", "w4a8_awq"))
    parser.add_argument("--train", type=Path, nargs="+", required=True)
    parser.add_argument("--val", type=Path, nargs="+", required=True, help="val jsonl: calibration + model selection")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--epochs", type=int, default=2)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--lr", type=float, default=1e-5)
    parser.add_argument("--weight-decay", type=float, default=0.0)
    parser.add_argument("--warmup-steps", type=int, default=50)
    parser.add_argument("--kd-weight", type=float, default=1.0)
    parser.add_argument("--itc-weight", type=float, default=0.0)
    parser.add_argument("--calib-images", type=int, default=256)
    parser.add_argument("--val-max-identities", type=int, default=1000)
    parser.add_argument("--num-workers", type=int, default=2)
    parser.add_argument("--max-steps", type=int, default=None, help="smoke cap")
    parser.add_argument("--log-every", type=int, default=25)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    os.environ["SHAWAF_FT_ALPHA"] = str(args.alpha)
    import torch
    from torch.utils.data import DataLoader

    from deploy_compress import calibration_batches
    from shawaf_vlm.finetune import families
    from shawaf_vlm.finetune.data import IdentityBalancedSampler, PersonCaptionDataset, collate_batch, merge_sources
    from shawaf_vlm.finetune.losses import distill_loss, identity_infonce
    from shawaf_vlm.finetune.val_retrieval import subsample_val, val_retrieval_metrics
    from shawaf_vlm.models.frame_encoders import rebuild_preprocess
    from shawaf_vlm.models.registry import build_encoder
    from shawaf_vlm.optim.quantize import quantize_vision, save_quant_state

    torch.manual_seed(args.seed)
    args.out.mkdir(parents=True, exist_ok=True)
    device = args.device
    encoder = build_encoder(args.model, device=device)  # the evaluated model, native preprocessing
    model = encoder.model.float()  # fp32 master weights; forward under fp16 autocast
    tokenizer = encoder.tokenizer
    for p in model.parameters():
        p.requires_grad_(False)
    teacher = copy.deepcopy(model.visual).eval()
    train_pre = rebuild_preprocess(encoder.preprocess, None, "letterbox")  # = protocol letterbox crops

    val_rows = subsample_val(merge_sources(args.val), args.val_max_identities, seed=args.seed)
    image_root = args.val[0].parent

    def val_r1() -> dict:
        m = val_retrieval_metrics(model, tokenizer, val_rows, image_root=image_root, preprocess=train_pre,
                                  device=device, batch_size=128, num_workers=args.num_workers)
        return {k: round(float(v), 3) for k, v in m.items()}

    t0 = time.perf_counter()
    teacher_val = val_r1()
    print(json.dumps({"teacher_fp": teacher_val}), flush=True)

    calib = calibration_batches(args.val, encoder.preprocess, args.calib_images, 32)
    calib = [torch.from_numpy(b).to(device=device, dtype=torch.float32) for b in calib]
    with torch.no_grad():
        summary = quantize_vision(model.visual, args.format, calib)
    print(json.dumps({"quantized": summary}), flush=True)
    for p in model.visual.parameters():
        p.requires_grad_(True)

    meta = {"format": args.format, "model": args.model, "alpha": args.alpha,
            "ft_checkpoint": getattr(encoder, "ft_checkpoint", None), "kd_weight": args.kd_weight,
            "itc_weight": args.itc_weight, "lr": args.lr, "batch_size": args.batch_size,
            "train": [str(p) for p in args.train], "calibration_images": int(sum(len(b) for b in calib))}
    state_path = args.out / "qat_state.pt"
    history = [{"epoch": -1, "stage": "ptq", **val_r1()}]
    print(json.dumps(history[-1]), flush=True)
    best = history[-1].get("val_r1", -1.0)
    save_quant_state(model.visual, state_path, {**meta, "selected": "ptq (epoch -1)", "teacher_val": teacher_val})

    rows = merge_sources(args.train)
    ds = PersonCaptionDataset(rows, image_root=args.train[0].parent, preprocess=train_pre, augment=True,
                              seed=args.seed)
    sampler = IdentityBalancedSampler(rows, 2, seed=args.seed, contiguous=True, batch_size=args.batch_size)
    loader = DataLoader(ds, batch_size=args.batch_size, sampler=sampler, num_workers=args.num_workers,
                        collate_fn=collate_batch, pin_memory=device.startswith("cuda"), drop_last=True,
                        persistent_workers=args.num_workers > 0)
    params = [p for p in model.visual.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=args.lr, weight_decay=args.weight_decay)
    total = args.epochs * len(loader)
    if args.max_steps:
        total = min(total, args.max_steps)

    def lr_at(step: int) -> float:
        if step < args.warmup_steps:
            return (step + 1) / max(1, args.warmup_steps)
        return 0.5 * (1 + math.cos(math.pi * min(1.0, (step - args.warmup_steps) / max(1, total - args.warmup_steps))))

    sched = torch.optim.lr_scheduler.LambdaLR(opt, lr_at)
    use_cuda = device.startswith("cuda")
    scaler = torch.amp.GradScaler("cuda", enabled=use_cuda)
    scale = families.logit_scale_of(model, device)
    step = 0
    print(f"train rows {len(rows):,} steps/epoch {len(loader)} total {total}", flush=True)
    for epoch in range(args.epochs):
        model.visual.train()
        run_loss, n, te = 0.0, 0, time.perf_counter()
        for pixels, captions, pids, groups in loader:
            pixels = pixels.to(device, non_blocking=True)
            tokens = tokenizer(captions).to(device)
            with torch.autocast("cuda", dtype=torch.float16, enabled=use_cuda):
                with torch.no_grad():
                    t_img = teacher(pixels)
                    txt = model.encode_text(tokens)
                s_img = model.visual(pixels)
            loss = args.kd_weight * distill_loss(s_img, txt, t_img, txt, logit_scale=scale)
            if args.itc_weight > 0:
                loss = loss + args.itc_weight * identity_infonce(
                    s_img.float(), txt.float(), pids.to(device), logit_scale=scale, groups=groups.to(device))
            opt.zero_grad(set_to_none=True)
            scaler.scale(loss).backward()
            scaler.unscale_(opt)
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            scaler.step(opt)
            scaler.update()
            sched.step()
            run_loss += float(loss.detach())
            n += 1
            step += 1
            if args.log_every and step % args.log_every == 0:
                print(f"epoch {epoch} step {step}/{total} loss {run_loss / n:.4f} "
                      f"lr {sched.get_last_lr()[0]:.2e} {(time.perf_counter() - te) / n:.2f}s/step", flush=True)
            if not math.isfinite(float(loss.detach())):
                raise RuntimeError(f"non-finite loss at step {step}")
            if args.max_steps and step >= args.max_steps:
                break
        row = {"epoch": epoch, "stage": "qat", "train_loss": round(run_loss / max(n, 1), 5), "steps": step,
               "seconds": round(time.perf_counter() - te, 1), **val_r1()}
        history.append(row)
        print(json.dumps(row), flush=True)
        if row.get("val_r1", -1.0) > best:
            best = row["val_r1"]
            save_quant_state(model.visual, state_path, {**meta, "selected": f"qat epoch {epoch}",
                                                        "teacher_val": teacher_val})
            print(f"new best val_r1 {best} -> {state_path}", flush=True)
        if args.max_steps and step >= args.max_steps:
            break
    out = {**meta, "teacher_val": teacher_val, "history": history, "best_val_r1": best,
           "seconds": round(time.perf_counter() - t0, 1), "state": str(state_path)}
    (args.out / "qat_history.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({"best_val_r1": best, "ptq_val_r1": history[0].get("val_r1"),
                      "teacher_val_r1": teacher_val.get("val_r1")}), flush=True)


if __name__ == "__main__":
    main()

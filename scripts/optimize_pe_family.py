#!/usr/bin/env python3
"""Export PE family vision towers to ONNX (+ optional TensorRT engines).

GPU work is gated by ``shawaf_vlm.optim.gpu_guard``: if the GPU is busy, this
script waits (``--wait-gpu``, default) or refuses (``--no-wait-gpu``).

Examples::

    # CPU ONNX only (safe while another job owns the GPU)
    python scripts/optimize_pe_family.py --models pe_core_b16 --precisions fp16 \\
      --out results/optimization/artifacts --device cpu --skip-trt

    # Full WSL2 path after idle
    python scripts/optimize_pe_family.py --models pe_core_t16,pe_core_s16,pe_core_b16,pe_core_l14 \\
      --precisions fp16,fp8,int8 --out results/optimization/artifacts
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.models.registry import build_encoder  # noqa: E402
from shawaf_vlm.optim.export import export_module_onnx, trtexec_command  # noqa: E402
from shawaf_vlm.optim.gpu_guard import assert_gpu_idle, wait_until_gpu_idle  # noqa: E402

NATIVE_SIZE = {
    "pe_core_t16": 384,
    "pe_core_s16": 384,
    "pe_core_b16": 224,
    "pe_core_b16_ft": 224,
    "pe_core_l14": 336,
}


class _VisionWrapper(nn.Module):
    def __init__(self, encoder) -> None:
        super().__init__()
        self.model = encoder.model

    def forward(self, images):
        return self.model.encode_image(images)


def _maybe_ptq(module: nn.Module, precision: str, calib_dir: Path | None, image_size: int):
    if precision not in {"int8", "fp8"} or calib_dir is None:
        return module
    tensor_dir = calib_dir / "tensors" / str(image_size)
    if not tensor_dir.is_dir():
        print(f"warning: no calib tensors at {tensor_dir}; exporting uncalibrated ONNX", flush=True)
        return module
    from shawaf_vlm.optim.quantize import quantize_ptq

    files = sorted(tensor_dir.glob("*.pt"))[:500]

    def loader():
        for path in files:
            blob = torch.load(path, map_location="cpu")
            yield blob["image"].unsqueeze(0)

    return quantize_ptq(module, loader(), precision=precision)


def _build_engine(onnx_path: Path, engine_path: Path, image_size: int, precision: str) -> None:
    cmd = trtexec_command(onnx_path, image_size, precision=precision, engine_path=engine_path)
    trtexec = shutil.which("trtexec") or (
        "/usr/src/tensorrt/bin/trtexec" if Path("/usr/src/tensorrt/bin/trtexec").exists() else None
    )
    if trtexec is None:
        raise RuntimeError("trtexec not found; install TensorRT in WSL2 or pass --skip-trt")
    # Replace leading "trtexec" with absolute binary.
    full = [trtexec, *cmd.split()[1:]]
    print("running:", " ".join(full), flush=True)
    subprocess.check_call(full)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--models",
        default="pe_core_t16,pe_core_s16,pe_core_b16,pe_core_l14",
    )
    parser.add_argument("--precisions", default="fp16,fp8,int8")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "optimization" / "artifacts")
    parser.add_argument("--image-size", type=int, default=None, help="Override native size (capacity control=224)")
    parser.add_argument("--calib", type=Path, default=ROOT / "results" / "optimization" / "calib")
    parser.add_argument("--device", default="cpu", help="Export device; use cpu while GPU is busy")
    parser.add_argument("--skip-trt", action="store_true", help="Only write ONNX + trtexec command files")
    parser.add_argument("--wait-gpu", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--poll-seconds", type=float, default=30.0)
    args = parser.parse_args(argv)

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    precisions = [p.strip().lower() for p in args.precisions.split(",") if p.strip()]

    needs_cuda = (not args.skip_trt) or str(args.device).startswith("cuda")
    if needs_cuda:
        if args.wait_gpu:
            wait_until_gpu_idle(poll_seconds=args.poll_seconds)
        else:
            assert_gpu_idle()

    args.out.mkdir(parents=True, exist_ok=True)
    summary = []
    for model_key in models:
        image_size = args.image_size or NATIVE_SIZE.get(model_key, 224)
        for precision in precisions:
            # Reload per precision: ModelOpt PTQ mutates the module in place.
            print(
                f"==> loading {model_key} image_size={image_size} precision={precision} device={args.device}",
                flush=True,
            )
            encoder = build_encoder(model_key, device=args.device, image_size=image_size)
            if not hasattr(encoder, "model"):
                raise TypeError(f"{model_key} has no .model vision tower")
            module = _VisionWrapper(encoder)
            module = _maybe_ptq(
                module,
                precision,
                args.calib if args.calib.is_dir() else None,
                image_size,
            )
            tag = f"{model_key}_{image_size}_{precision}"
            dest = args.out / tag
            dest.mkdir(parents=True, exist_ok=True)
            onnx_path = dest / "vision.onnx"
            onnx_ok = False
            onnx_error = None
            print(f"exporting ONNX {tag} -> {onnx_path}", flush=True)
            try:
                export_module_onnx(module, onnx_path, image_size, device="cpu")
                onnx_ok = True
            except Exception as exc:  # noqa: BLE001 — FP8 QDQ often fails TorchScript ONNX
                onnx_error = f"{type(exc).__name__}: {exc}"
                print(f"ONNX export failed ({precision}): {onnx_error}", flush=True)
                # Keep a PTQ torch snapshot so the run is not a dead end without TRT/WSL.
                torch.save({"model_key": model_key, "precision": precision, "state_hint": "wrapped_vision"}, dest / "ptq_module.pt")
                try:
                    torch.save(module.state_dict(), dest / "ptq_state_dict.pt")
                except Exception as save_exc:  # noqa: BLE001
                    print(f"could not save state_dict: {save_exc}", flush=True)
            cmd = None
            engine_built = False
            if onnx_ok:
                cmd = trtexec_command(
                    onnx_path, image_size, precision=precision, engine_path=dest / "vision.plan"
                )
                (dest / "trtexec.txt").write_text(cmd + "\n", encoding="utf-8")
                if not args.skip_trt:
                    _build_engine(onnx_path, dest / "vision.plan", image_size, precision)
                    engine_built = True
            meta = {
                "model_key": model_key,
                "text_encoder_key": model_key.replace("_trt", ""),
                "image_size": image_size,
                "precision": precision,
                "onnx": str(onnx_path) if onnx_ok else None,
                "onnx_error": onnx_error,
                "engine": str(dest / "vision.plan") if engine_built else None,
                "trtexec": cmd,
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "name": tag,
            }
            (dest / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
            summary.append(meta)
            print(f"wrote {dest}", flush=True)

    summary_path = args.out / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"summary -> {summary_path}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Deploy cost of a (fine-tuned) open_clip vision tower: PyTorch FP16, ONNX Runtime, TensorRT.

Measures ms/frame of the vision tower on the current GPU (Kaggle T4 for the paper)
for every backend that is installed, each step fail-soft:

- ``torch_fp16``     PyTorch autocast FP16 (the protocol's reference path)
- ``ort_cuda_fp32``  ONNX Runtime CUDA EP on the exported ONNX graph
- ``ort_trt_fp16``   ONNX Runtime TensorRT EP, FP16 engine (needs ``tensorrt``)
- ``ort_trt_int8``   TensorRT EP on a QDQ INT8 graph (static calibration on the
                     fine-tune *val* crops, never a test set)

Only speed is measured here. INT8 *accuracy* comes from
``scripts/eval_protocol.py --int8-fakequant`` (ModelOpt fake-quant, labelled as
such). InternVideo2 (8-frame clip tower, remote code) is not exported.

Example::

    SHAWAF_PE_B16_FT=best.pt python scripts/deploy_compress.py --model pe_core_b16_ft \\
        --calib finetune_data/rstpreid/val.jsonl --out results_public/pe_core_b16/run/deploy_compress.json
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import protocol  # noqa: E402


def _time(fn, frames: int, reps: int, sync) -> float:
    for _ in range(3):
        fn()
    sync()
    start = time.perf_counter()
    for _ in range(reps):
        fn()
    sync()
    return round(1000.0 * (time.perf_counter() - start) / (reps * frames), 4)


def calibration_batches(calib: list[Path], preprocess, n: int, batch: int):
    """Letterboxed val crops -> preprocessed NCHW float32 numpy batches."""

    from PIL import Image

    from shawaf_vlm.finetune.data import merge_sources

    proto = protocol.load_protocol()
    fill = tuple(proto["fit"]["fill_rgb"])
    rows = merge_sources(calib)
    step = max(len(rows) // max(n, 1), 1)
    images = []
    for row in rows[::step][:n]:
        path = Path(row.image)
        img = Image.open(path if path.is_absolute() else Path(row.base_dir) / path).convert("RGB")
        side = max(img.size)
        canvas = Image.new("RGB", (side, side), fill)
        canvas.paste(img, ((side - img.width) // 2, (side - img.height) // 2))
        images.append(preprocess(canvas).numpy())
    arr = np.stack(images).astype(np.float32)
    return [arr[i:i + batch] for i in range(0, len(arr), batch)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--batch", type=int, default=32)
    parser.add_argument("--reps", type=int, default=20)
    parser.add_argument("--calib", nargs="*", type=Path, default=[], help="val jsonl(s) for INT8 calibration")
    parser.add_argument("--calib-images", type=int, default=128)
    parser.add_argument("--calib-batch", type=int, default=8, help="calibration batch (host RAM), not the timing batch")
    parser.add_argument("--device", default="cuda")
    args = parser.parse_args()

    import os

    # Build eager: once torch.compile has run in this process, the TorchScript trace used for the ONNX
    # export fails ("FX to torch.jit.trace a dynamo-optimized function"). Compiled speed is timed last.
    os.environ["SHAWAF_COMPILE"] = "0"

    import torch

    from shawaf_vlm.models.registry import build_encoder

    sync = torch.cuda.synchronize if torch.cuda.is_available() else (lambda: None)
    encoder = build_encoder(args.model, device=args.device)
    model = encoder.model.eval()
    eager_encode_image = model.encode_image
    size, batch = args.image_size, args.batch
    work = args.out.parent / f"_onnx_{args.model}"
    work.mkdir(parents=True, exist_ok=True)
    report: dict = {
        "model": args.model, "image_size": size, "batch": batch,
        "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        "weights_mb": round(sum(p.numel() * 2 for p in model.visual.parameters()) / 2**20, 1),
        "ms_per_frame": {}, "errors": {},
        "note": ("speed only; INT8 accuracy = eval_protocol --int8-fakequant (fake-quant, labelled). "
                 "torch_fp16 = eager autocast; torch_fp16_compile = same after torch.compile"),
    }

    x = torch.randn(batch, 3, size, size, device=args.device)
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16, enabled=args.device.startswith("cuda")):
        report["ms_per_frame"]["torch_fp16"] = _time(lambda: model.encode_image(x), batch, args.reps, sync)
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()
        with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
            model.encode_image(x)
        report["torch_fp16_peak_mb"] = round(torch.cuda.max_memory_allocated() / 2**20, 1)

    onnx_path = work / "vision.onnx"
    try:
        from shawaf_vlm.optim.export import export_module_onnx

        class _Vision(torch.nn.Module):
            def __init__(self, m):
                super().__init__()
                self.m = m

            def forward(self, images):
                return self.m.encode_image(images)

        export_module_onnx(_Vision(model.float().cpu()), onnx_path, size, device="cpu")
        model.to(args.device)
        report["onnx_mb"] = round(onnx_path.stat().st_size / 2**20, 1)
    except Exception as exc:
        report["errors"]["onnx_export"] = f"{type(exc).__name__}: {str(exc)[:300]}"

    def save() -> None:
        """Write after every stage: a later stage that crashes or is OOM-killed keeps the earlier numbers."""

        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(protocol.stamp(report), indent=2), encoding="utf-8")

    save()
    xn = x.float().cpu().numpy()
    ort = None
    try:
        import onnxruntime as ort

        report["onnxruntime"] = ort.__version__
        if hasattr(ort, "preload_dlls"):  # ORT >= 1.21: load CUDA / cuDNN from the nvidia-* pip wheels torch uses
            try:
                ort.preload_dlls()
            except Exception as exc:
                report["errors"]["ort_preload_dlls"] = f"{type(exc).__name__}: {str(exc)[:300]}"
        providers = ort.get_available_providers()
        report["ort_providers"] = providers
    except Exception as exc:
        report["errors"]["onnxruntime"] = f"{type(exc).__name__}: {str(exc)[:300]}"
        providers = []

    def bench(path, prov, opts, key) -> bool:
        try:
            sess = ort.InferenceSession(str(path), providers=[(prov, opts), "CPUExecutionProvider"])
            if sess.get_providers()[0] != prov:  # ORT silently falls back to CPU when an EP fails to load
                raise RuntimeError(f"{prov} not active ({sess.get_providers()})")
            feed = {"images": xn}
            report["ms_per_frame"][key] = _time(lambda: sess.run(None, feed), batch, args.reps, lambda: None)
            return True
        except Exception as exc:
            report["errors"][key] = f"{type(exc).__name__}: {str(exc)[:300]}"
            return False
        finally:
            save()

    cache = str(work / "trt_cache")
    trt_ok = False
    if onnx_path.is_file() and "CUDAExecutionProvider" in providers:
        bench(onnx_path, "CUDAExecutionProvider", {}, "ort_cuda_fp32")
    if onnx_path.is_file() and "TensorrtExecutionProvider" in providers:
        trt_ok = bench(onnx_path, "TensorrtExecutionProvider",
                       {"trt_fp16_enable": True, "trt_engine_cache_enable": True, "trt_engine_cache_path": cache},
                       "ort_trt_fp16")
    elif ort is not None:
        report["errors"]["tensorrt"] = "TensorrtExecutionProvider not available"

    # Compiled PyTorch after the ONNX export, so it cannot break the trace.
    if args.device.startswith("cuda"):
        try:
            model.to(args.device, dtype=torch.float16)  # as loaded; the ONNX export cast it to fp32
            compiled = torch.compile(eager_encode_image, dynamic=False)
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
                report["ms_per_frame"]["torch_fp16_compile"] = _time(lambda: compiled(x), batch, args.reps, sync)
        except Exception as exc:
            report["errors"]["torch_compile"] = f"{type(exc).__name__}: {str(exc)[:300]}"
        save()

    # TensorRT INT8 last: the calibration pass is the step that needs the most host RAM.
    if args.calib and trt_ok:
        try:
            from onnxruntime.quantization import CalibrationDataReader, QuantFormat, QuantType, quantize_static

            batches = calibration_batches(args.calib, encoder.preprocess, args.calib_images, args.calib_batch)
            # ORT flushes min/max every CalibMaxIntermediateOutputs (=2) batches and then flushes once more at
            # the end; with an even batch count that last flush is empty and raises "No data is collected".
            if len(batches) % 2 == 0:
                batches = batches[:-1]

            class _Reader(CalibrationDataReader):
                def __init__(self):
                    self.it = iter(batches)

                def get_next(self):
                    b = next(self.it, None)
                    return None if b is None else {"images": b}

            qdq = work / "vision_int8_qdq.onnx"
            # CalibMaxIntermediateOutputs: merge min/max every few batches instead of keeping every
            # activation of every calibration batch in RAM (that got the process OOM-killed on Kaggle).
            quantize_static(str(onnx_path), str(qdq), _Reader(), quant_format=QuantFormat.QDQ,
                            activation_type=QuantType.QInt8, weight_type=QuantType.QInt8, per_channel=True,
                            extra_options={"CalibMaxIntermediateOutputs": 2})
            report["int8_onnx_mb"] = round(qdq.stat().st_size / 2**20, 1)
            report["int8_calibration"] = {"images": sum(len(b) for b in batches), "batch": args.calib_batch,
                                          "sources": [str(p) for p in args.calib]}
            bench(qdq, "TensorrtExecutionProvider",
                  {"trt_int8_enable": True, "trt_fp16_enable": True, "trt_engine_cache_enable": True,
                   "trt_engine_cache_path": cache}, "ort_trt_int8")
        except Exception as exc:
            report["errors"]["ort_trt_int8"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    elif args.calib:
        report["errors"]["ort_trt_int8"] = "skipped: the TensorRT FP16 engine did not run"

    save()
    print(json.dumps({k: report[k] for k in ("ms_per_frame", "errors")}, indent=2))

if __name__ == "__main__":
    main()

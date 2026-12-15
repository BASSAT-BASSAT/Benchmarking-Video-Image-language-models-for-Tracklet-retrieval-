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


QUERIES = (
    "a man in a black jacket and blue jeans walking to the left",
    "a woman with long hair wearing a red dress and carrying a white bag",
    "a person in a grey hoodie riding a bicycle",
    "a young man with a backpack talking on the phone",
    "an older woman in a beige coat pushing a stroller across the street",
    "a man in a white shirt and dark trousers standing near the door",
    "a child in a yellow t-shirt running",
    "a person wearing a blue cap and green shorts sitting on a bench",
)


def retrieval_cost(encoder, device: str, gallery_sizes: list[int], k: int = 10) -> dict:
    """Query-side cost at batch 1: text encoder (tokenize + forward) and exact top-k over a gallery.

    Search cost depends only on the embedding size, not on the weights, so random unit vectors stand in
    for the gallery. GPU = FP16 matmul + topk (gallery resident in VRAM); CPU = FP32 NumPy matmul +
    argpartition. No ANN index: this is the exact search the protocol uses.
    """

    import torch

    def sync():
        torch.cuda.synchronize()

    if hasattr(encoder, "_encode_text_batch"):
        # what a search service runs per query: tokenize + text tower + L2 norm, without encode_texts'
        # batching loop and progress bar (that overhead is not part of serving)
        from shawaf_vlm.models.frame_encoders import l2_normalize_torch, to_numpy

        def embed(q):
            return to_numpy(l2_normalize_torch(encoder._encode_text_batch([q])))

        text_path = "tokenize + text tower + L2 norm (serving path, no progress bar)"
    else:
        def embed(q):
            return encoder.encode_texts([q], batch_size=1)

        text_path = "encode_texts (batch 1)"
    for q in QUERIES[:3]:  # warm-up (tokenizer, kernels)
        embed(q)
    sync()
    times = []
    for _ in range(5):
        for q in QUERIES:
            t = time.perf_counter()
            embed(q)
            sync()
            times.append(1000.0 * (time.perf_counter() - t))
    query = embed(QUERIES[0])
    dim = int(np.asarray(query).shape[-1])
    out: dict = {
        "text_ms_per_query": {"median": round(float(np.median(times)), 3), "p95": round(float(np.percentile(times, 95)), 3),
                              "n": len(times), "batch": 1, "backend": "PyTorch FP16 eager", "path": text_path},
        "embedding_dim": dim, "top_k": k, "search": {},
        "note": "exact search over random unit vectors of the model's embedding size; query = text + search",
    }
    rng = np.random.default_rng(0)
    q_gpu = torch.nn.functional.normalize(torch.randn(1, dim, device=device), dim=-1).half()
    q_cpu = q_gpu.float().cpu().numpy()
    for n in gallery_sizes:
        row: dict = {}
        try:
            gal = torch.nn.functional.normalize(torch.randn(n, dim, device=device, dtype=torch.float16), dim=-1)
            for _ in range(3):
                torch.topk(q_gpu @ gal.T, k)
            sync()
            ts = []
            for _ in range(50):
                t = time.perf_counter()
                torch.topk(q_gpu @ gal.T, k)
                sync()
                ts.append(1000.0 * (time.perf_counter() - t))
            row["gpu_fp16_ms"] = round(float(np.median(ts)), 4)
            row["gpu_mb"] = round(gal.numel() * 2 / 2**20, 1)
            del gal
            torch.cuda.empty_cache()
        except Exception as exc:
            row["gpu_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        try:
            gal = rng.standard_normal((n, dim), dtype=np.float32)
            gal /= np.linalg.norm(gal, axis=1, keepdims=True)
            ts = []
            for _ in range(10 if n >= 1_000_000 else 30):
                t = time.perf_counter()
                s = gal @ q_cpu[0]
                np.argpartition(-s, k)[:k]
                ts.append(1000.0 * (time.perf_counter() - t))
            row["cpu_fp32_ms"] = round(float(np.median(ts)), 4)
            del gal
        except Exception as exc:
            row["cpu_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        if "gpu_fp16_ms" in row:
            row["query_total_gpu_ms"] = round(out["text_ms_per_query"]["median"] + row["gpu_fp16_ms"], 3)
        out["search"][str(n)] = row
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--image-size", type=int, default=224)
    parser.add_argument("--batch", type=int, default=32)
    parser.add_argument("--reps", type=int, default=20)
    parser.add_argument("--calib", nargs="*", type=Path, default=[], help="val jsonl(s) for INT8 calibration")
    parser.add_argument("--retrieval", action=argparse.BooleanOptionalAction, default=True,
                        help="also time the query side: text encoder + exact top-k search")
    parser.add_argument("--gallery-sizes", type=int, nargs="+", default=[1_000, 10_000, 100_000, 1_000_000])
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
        """Time one session. TensorRT runs strict (every node on TensorRT); if that cannot be built, the
        mixed TensorRT/CPU session is still timed but stored as <key>_partial with the reason in errors."""

        from shawaf_vlm.optim.ort_vision import strict_session

        feed = {"images": xn}
        try:
            sess = strict_session(path, prov, opts)
            report["ms_per_frame"][key] = _time(lambda: sess.run(None, feed), batch, args.reps, lambda: None)
            return True
        except Exception as exc:
            report["errors"][key] = f"{type(exc).__name__}: {str(exc)[:300]}"
            if prov != "TensorrtExecutionProvider":
                return False
        finally:
            save()
        try:
            sess = strict_session(path, prov, opts, strict=False)
            report["ms_per_frame"][f"{key}_partial"] = _time(lambda: sess.run(None, feed), batch, args.reps, lambda: None)
            return True
        except Exception as exc:
            report["errors"][f"{key}_partial"] = f"{type(exc).__name__}: {str(exc)[:300]}"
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

    if args.retrieval and args.device.startswith("cuda"):
        try:
            report["retrieval"] = retrieval_cost(encoder, args.device, args.gallery_sizes)
        except Exception as exc:
            report["errors"]["retrieval"] = f"{type(exc).__name__}: {str(exc)[:300]}"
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
            from shawaf_vlm.optim.ort_vision import TRT_QDQ_EXTRA, TRT_QDQ_OP_TYPES

            quantize_static(str(onnx_path), str(qdq), _Reader(), quant_format=QuantFormat.QDQ,
                            activation_type=QuantType.QInt8, weight_type=QuantType.QInt8, per_channel=True,
                            op_types_to_quantize=TRT_QDQ_OP_TYPES,
                            extra_options={**TRT_QDQ_EXTRA, "CalibMaxIntermediateOutputs": 2})
            from shawaf_vlm.optim.ort_vision import ENGINE_SPEC

            report["int8_qdq"] = {"op_types": TRT_QDQ_OP_TYPES, **TRT_QDQ_EXTRA, "per_channel": True, "spec": ENGINE_SPEC}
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

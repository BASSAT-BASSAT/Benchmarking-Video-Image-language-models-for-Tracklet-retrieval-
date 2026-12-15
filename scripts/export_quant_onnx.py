#!/usr/bin/env python3
"""Export a ModelOpt-quantized vision tower as a real low-bit ONNX model and measure it.

Fake-quant (what ``eval_protocol.py --int8-fakequant`` / ``--quant-state`` scores) keeps full-precision
weights, so it is neither smaller nor faster. This script writes the same quantized model with real low-bit
weights, in formats ONNX Runtime executes:

- ``int8_sq``: INT8 QuantizeLinear/DequantizeLinear graph; int8 weights, ModelOpt's weight / activation scales
               and SmoothQuant multipliers written as they are.
- ``int4``:    4-bit ``MatMulNBits`` (com.microsoft); ModelOpt's per-block scales and integer weights are
               packed as they are, so no second rounding happens.

It also writes the FP32 reference graph, checks every exported graph against the PyTorch model it came from
(cosine on real calibration crops) and, with ``--bench``, times ONNX Runtime on the CUDA and CPU providers.
Report: ``<out-dir>/export_<tag>.json``.

    python scripts/export_quant_onnx.py --model pe_core_b16_ft --alpha 0.5 --format int4 \\
        --calib finetune_data/rstpreid/val.jsonl --out-dir onnx_q --tag int4_ptq --bench
    python scripts/export_quant_onnx.py ... --format int4 --quant-state qat_int4/qat_state.pt --tag int4_qat
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("SHAWAF_COMPILE", "0")

INT4_MAX = 7  # ModelOpt signed 4-bit: q = clamp(round(w * 7 / amax), -8, 7)


def file_mb(path: Path) -> float:
    total = path.stat().st_size
    data = path.with_name(path.name + ".data")
    if data.is_file():
        total += data.stat().st_size
    return round(total / 2**20, 2)


def cosine_rows(a: np.ndarray, b: np.ndarray) -> float:
    a = a / np.linalg.norm(a, axis=1, keepdims=True)
    b = b / np.linalg.norm(b, axis=1, keepdims=True)
    return float((a * b).sum(1).min())


def bake_quantized(visual) -> dict:
    """Swap every ModelOpt-quantized Linear / Conv2d for a plain layer holding its exact fake-quant weight.

    Returns {weight bytes: (entry, orientation)} for both orientations the exporter may store a weight in
    ("W" = (out, in, ...), "WT" = (in, out) for MatMul). ``entry`` holds ModelOpt's integers and scales
    (``q``, ``scale``, ``bits``, ``block``), the activation scale (``act_scale``, INT8 per-tensor) and the
    SmoothQuant multiplier on the input (``pqs``), so the ONNX graph can be written with exactly those numbers.
    """

    import torch
    from torch import nn

    tables = {}
    for name, mod in [(n, m) for n, m in visual.named_modules() if isinstance(m, (nn.Linear, nn.Conv2d))]:
        wq, iq = getattr(mod, "weight_quantizer", None), getattr(mod, "input_quantizer", None)
        w_on = wq is not None and wq.is_enabled
        a_on = iq is not None and iq.is_enabled and iq.num_bits == 8 and iq.axis is None
        pqs = getattr(iq, "pre_quant_scale", None) if iq is not None else None
        if not (w_on or a_on or pqs is not None):
            continue
        w = mod.weight.detach().float().cpu()
        entry = {"name": name, "kind": "conv" if isinstance(mod, nn.Conv2d) else "linear", "bits": None}
        deq = w
        if w_on:
            bits = int(wq.num_bits)
            block = (wq.block_sizes or {}).get(-1)
            if bits == 4 and block and isinstance(mod, nn.Linear):
                out_f, in_f = w.shape
                nb = in_f // int(block)
                scale = (wq.amax.detach().float().cpu().reshape(out_f, nb) / INT4_MAX).clamp_min(1e-12)
                q = torch.clamp(torch.round(w.reshape(out_f, nb, int(block)) / scale[..., None]), -8, 7)
                deq = (q * scale[..., None]).reshape(out_f, in_f)
                entry.update(bits=4, block=int(block), q=q.reshape(out_f, in_f).numpy().astype(np.int8),
                             scale=scale.numpy().astype(np.float32))
            elif bits == 8 and not block:
                amax = wq.amax.detach().float().cpu()
                scale = (amax.reshape(-1) / 127.0).clamp_min(1e-12)
                shape = [-1] + [1] * (w.ndim - 1)
                q = torch.clamp(torch.round(w / scale.reshape(shape)), -128, 127)
                deq = q * scale.reshape(shape)
                entry.update(bits=8, q=q.numpy().astype(np.int8), scale=scale.numpy().astype(np.float32))
            else:
                raise RuntimeError(f"{name}: no ONNX writer for {bits}-bit weights with block {block}")
        if a_on:
            entry["act_scale"] = float(iq.amax.detach().float().cpu().reshape(-1)[0]) / 127.0
        if pqs is not None:
            entry["pqs"] = pqs.detach().float().cpu().numpy().reshape(-1)
        if isinstance(mod, nn.Linear):
            plain = nn.Linear(mod.in_features, mod.out_features, bias=mod.bias is not None)
        else:
            plain = nn.Conv2d(mod.in_channels, mod.out_channels, mod.kernel_size, mod.stride, mod.padding,
                              mod.dilation, mod.groups, bias=mod.bias is not None, padding_mode=mod.padding_mode)
        plain.weight.data = deq.clone()
        if mod.bias is not None:
            plain.bias.data = mod.bias.detach().float().cpu().clone()
        parent = visual.get_submodule(name.rsplit(".", 1)[0]) if "." in name else visual
        setattr(parent, name.rsplit(".", 1)[-1], plain)
        arr = deq.numpy().astype(np.float32)
        tables[np.ascontiguousarray(arr).tobytes()] = (entry, "W")
        if arr.ndim == 2:
            tables[np.ascontiguousarray(arr.T).tobytes()] = (entry, "WT")
    return tables


def _prune(model) -> None:
    graph = model.graph
    used = {n for node in graph.node for n in node.input}
    keep = [i for i in graph.initializer if i.name in used]
    del graph.initializer[:]
    graph.initializer.extend(keep)


def insert_int8_qdq(path: Path, tables: dict) -> int:
    """INT8 graph with ModelOpt's numbers: int8 weight -> DequantizeLinear, input -> (x pqs) -> Q -> DQ."""

    import onnx
    from onnx import helper, numpy_helper

    model = onnx.load(str(path))
    graph = model.graph
    inits = {i.name: i for i in graph.initializer}
    done, out_nodes = 0, []
    for node in graph.node:
        if node.op_type not in ("MatMul", "Gemm", "Conv") or len(node.input) < 2 or node.input[1] not in inits:
            out_nodes.append(node)
            continue
        hit = tables.get(numpy_helper.to_array(inits[node.input[1]]).astype(np.float32).tobytes())
        if hit is None or hit[0]["bits"] not in (8, None):
            out_nodes.append(node)
            continue
        entry, orient = hit
        base = node.name or node.output[0]
        if entry["bits"] == 8:
            q = entry["q"].T if orient == "WT" else entry["q"]
            axis = 1 if orient == "WT" else 0
            names = (f"{base}_w_int8", f"{base}_w_scale", f"{base}_w_zp")
            graph.initializer.extend([numpy_helper.from_array(np.ascontiguousarray(q), names[0]),
                                      numpy_helper.from_array(entry["scale"], names[1]),
                                      numpy_helper.from_array(np.zeros(entry["scale"].shape, np.int8), names[2])])
            out_nodes.append(helper.make_node("DequantizeLinear", list(names), [f"{base}_w_deq"], axis=axis))
            node.input[1] = f"{base}_w_deq"
        x = node.input[0]
        if "pqs" in entry:
            pqs = entry["pqs"].reshape(-1, 1, 1) if entry["kind"] == "conv" else entry["pqs"]
            graph.initializer.append(numpy_helper.from_array(pqs.astype(np.float32), f"{base}_pqs"))
            out_nodes.append(helper.make_node("Mul", [x, f"{base}_pqs"], [f"{base}_x_smooth"]))
            x = f"{base}_x_smooth"
        if "act_scale" in entry:
            graph.initializer.extend([numpy_helper.from_array(np.array(entry["act_scale"], np.float32), f"{base}_a_scale"),
                                      numpy_helper.from_array(np.array(0, np.int8), f"{base}_a_zp")])
            out_nodes.append(helper.make_node("QuantizeLinear", [x, f"{base}_a_scale", f"{base}_a_zp"], [f"{base}_xq"]))
            out_nodes.append(helper.make_node("DequantizeLinear", [f"{base}_xq", f"{base}_a_scale", f"{base}_a_zp"],
                                              [f"{base}_xdq"]))
            x = f"{base}_xdq"
        node.input[0] = x
        out_nodes.append(node)
        done += 1
    del graph.node[:]
    graph.node.extend(out_nodes)
    _prune(model)
    onnx.save(model, str(path))
    return done


def pack_int4_matmuls(path: Path, tables: dict) -> int:
    """Replace MatMul(X, W^T const) by com.microsoft MatMulNBits with ModelOpt's integers and scales."""

    import onnx
    from onnx import helper, numpy_helper

    model = onnx.load(str(path))
    graph = model.graph
    inits = {i.name: i for i in graph.initializer}
    packed = 0
    new_nodes = []
    for node in graph.node:
        hit, bias = None, None
        if node.op_type == "MatMul" and node.input[1] in inits:
            hit = tables.get(numpy_helper.to_array(inits[node.input[1]]).astype(np.float32).tobytes())
            if hit is not None and hit[1] != "WT":
                hit = None
        elif node.op_type == "Gemm" and node.input[1] in inits:
            attrs = {a.name: helper.get_attribute_value(a) for a in node.attribute}
            plain = attrs.get("alpha", 1.0) == 1.0 and attrs.get("beta", 1.0) == 1.0 and not attrs.get("transA", 0)
            hit = tables.get(numpy_helper.to_array(inits[node.input[1]]).astype(np.float32).tobytes())
            want = "W" if attrs.get("transB", 0) else "WT"  # Gemm(A, W, transB=1) == A @ W^T
            if hit is None or not plain or hit[1] != want:
                hit = None
            elif len(node.input) > 2 and node.input[2]:
                bias = node.input[2]
        if hit is None or hit[0]["bits"] != 4:
            new_nodes.append(node)
            continue
        entry = hit[0]
        q, scale, block = entry["q"], entry["scale"], entry["block"]  # q (N, K) in [-8, 7]; scale (N, K/block)
        n_out, k_in = q.shape
        u = (q.astype(np.int16) + 8).astype(np.uint8).reshape(n_out, k_in // block, block)
        blob = (u[..., 0::2] & 0x0F) | ((u[..., 1::2] & 0x0F) << 4)  # low nibble = even element
        base = node.input[1]
        b_name, s_name = base + "_q4", base + "_q4_scales"
        graph.initializer.append(numpy_helper.from_array(blob.astype(np.uint8), b_name))
        graph.initializer.append(numpy_helper.from_array(scale.reshape(-1).astype(np.float32), s_name))
        out = node.output[0] if bias is None else f"{base}_nbits_out"
        new_nodes.append(helper.make_node("MatMulNBits", [node.input[0], b_name, s_name], [out],
                                          name=(node.name or base) + "_nbits", domain="com.microsoft",
                                          K=k_in, N=n_out, bits=4, block_size=block))
        if bias is not None:
            new_nodes.append(helper.make_node("Add", [out, bias], [node.output[0]]))
        packed += 1
    del graph.node[:]
    graph.node.extend(new_nodes)
    _prune(model)
    if not any(o.domain == "com.microsoft" for o in model.opset_import):
        model.opset_import.append(helper.make_opsetid("com.microsoft", 1))
    onnx.save(model, str(path))
    return packed


def ort_session(path: Path, provider: str):
    import onnxruntime as ort

    getattr(ort, "preload_dlls", lambda: None)()
    sess = ort.InferenceSession(str(path), providers=[provider] if provider == "CPUExecutionProvider"
                                else [provider, "CPUExecutionProvider"])
    return sess, sess.get_providers()[0]


def bench(path: Path, provider: str, batch: np.ndarray, iters: int) -> dict:
    sess, active = ort_session(path, provider)
    name = sess.get_inputs()[0].name
    for _ in range(2):
        sess.run(None, {name: batch})
    t = time.perf_counter()
    for _ in range(iters):
        sess.run(None, {name: batch})
    ms = (time.perf_counter() - t) / iters / len(batch) * 1000
    return {"ms_per_frame": round(ms, 3), "batch": int(len(batch)), "provider": active}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", default="pe_core_b16_ft")
    parser.add_argument("--alpha", type=float, required=True)
    parser.add_argument("--format", required=True, choices=("int8_sq", "int4", "fp32"))
    parser.add_argument("--calib", type=Path, nargs="+", required=True, help="val jsonl: PTQ calibration + checks")
    parser.add_argument("--quant-state", type=Path, default=None, help="QAT state (scripts/qat_vision.py)")
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--tag", required=True, help="file stem, e.g. int4_ptq / int4_qat")
    parser.add_argument("--calib-images", type=int, default=256)
    parser.add_argument("--bench", action="store_true", help="time ONNX Runtime CUDA and CPU")
    parser.add_argument("--cpu-iters", type=int, default=3)
    parser.add_argument("--gpu-iters", type=int, default=20)
    args = parser.parse_args()

    os.environ["SHAWAF_FT_ALPHA"] = str(args.alpha)
    import torch

    from deploy_compress import calibration_batches
    from shawaf_vlm.models.registry import build_encoder
    from shawaf_vlm.optim.export import export_module_onnx
    from shawaf_vlm.optim.quantize import quantize_vision, restore_quant_state

    device = "cuda" if torch.cuda.is_available() else "cpu"
    encoder = build_encoder(args.model, device=device)
    visual = encoder.model.visual.float().eval()
    calib = calibration_batches(args.calib, encoder.preprocess, args.calib_images, 32)
    check = calib[0]
    report: dict = {"model": args.model, "alpha": args.alpha, "format": args.format, "tag": args.tag,
                    "ft_checkpoint": getattr(encoder, "ft_checkpoint", None), "torch": torch.__version__}
    if args.format != "fp32":
        if args.quant_state:
            report["quant"] = restore_quant_state(visual, args.quant_state)
            report["source"] = str(args.quant_state)
        else:
            with torch.no_grad():
                report["quant"] = quantize_vision(
                    visual, args.format, [torch.from_numpy(b).to(device) for b in calib])
            report["source"] = "ptq"
    with torch.no_grad():
        ref = visual(torch.from_numpy(check).to(device)).float().cpu().numpy()  # the model eval_protocol scores

    args.out_dir.mkdir(parents=True, exist_ok=True)
    path = args.out_dir / f"vision_{args.tag}.onnx"
    visual = visual.cpu()
    tables = bake_quantized(visual) if args.format != "fp32" else {}
    layers = len({id(e) for e, _ in tables.values()})
    report["layers_baked"] = layers
    if args.format == "int4":  # weight-only: the baked plain model must equal the fake-quant model
        with torch.no_grad():
            baked = visual(torch.from_numpy(check)).float().numpy()
        report["baked_weights_cosine_vs_fakequant"] = round(cosine_rows(baked, ref), 6)
    export_module_onnx(visual, path, encoder.image_size or 224)
    if args.format == "int8_sq":
        report["int8_layers_written"] = insert_int8_qdq(path, tables)
        written = report["int8_layers_written"]
    elif args.format == "int4":
        report["int4_matmuls_packed"] = pack_int4_matmuls(path, tables)
        written = report["int4_matmuls_packed"]
    else:
        written = 0
    if written != layers:
        raise RuntimeError(f"wrote {written} quantized ONNX nodes but baked {layers} layers")
    report["onnx"] = str(path)
    report["onnx_mb"] = file_mb(path)

    sess, active = ort_session(path, "CPUExecutionProvider")
    out = sess.run(None, {sess.get_inputs()[0].name: check})[0]
    report["min_cosine_vs_torch_cpu"] = round(cosine_rows(out, ref), 6)
    print(f"{path.name}: {report['onnx_mb']} MB, min cosine vs PyTorch (ORT CPU) {report['min_cosine_vs_torch_cpu']}",
          flush=True)
    if args.bench:
        import onnxruntime as ort

        batch = np.concatenate(calib)[:32].astype(np.float32)
        report["bench"] = {}
        if "CUDAExecutionProvider" in ort.get_available_providers():
            sess, active = ort_session(path, "CUDAExecutionProvider")
            out = sess.run(None, {sess.get_inputs()[0].name: check})[0]
            report["min_cosine_vs_torch_cuda"] = round(cosine_rows(out, ref), 6)
            report["bench"]["ort_cuda"] = bench(path, "CUDAExecutionProvider", batch, args.gpu_iters)
        report["bench"]["ort_cpu"] = bench(path, "CPUExecutionProvider", batch, args.cpu_iters)
        report["cpu_threads"] = os.cpu_count()
        print(json.dumps(report["bench"]), flush=True)
    if report["min_cosine_vs_torch_cpu"] < 0.99:
        report["warning"] = "exported graph disagrees with the PyTorch fake-quant model"
    (args.out_dir / f"export_{args.tag}.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("quant",)}, indent=1), flush=True)


if __name__ == "__main__":
    main()

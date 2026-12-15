"""Real low-bit ONNX packing (scripts/export_quant_onnx.py) must reproduce the fake-quant weights exactly."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

onnx = pytest.importorskip("onnx")
ort = pytest.importorskip("onnxruntime")
from onnx import TensorProto, helper, numpy_helper  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("export_quant_onnx", ROOT / "scripts" / "export_quant_onnx.py")
eq = importlib.util.module_from_spec(spec)
sys.modules["export_quant_onnx"] = eq
spec.loader.exec_module(eq)


def _matmul_model(path: Path, wt: np.ndarray) -> None:
    k, n = wt.shape
    graph = helper.make_graph(
        [helper.make_node("MatMul", ["x", "w"], ["y"], name="mm")], "g",
        [helper.make_tensor_value_info("x", TensorProto.FLOAT, [None, k])],
        [helper.make_tensor_value_info("y", TensorProto.FLOAT, [None, n])],
        [numpy_helper.from_array(wt, "w")])
    onnx.save(helper.make_model(graph, opset_imports=[helper.make_opsetid("", 17)]), str(path))


def test_int4_packing_matches_dequantized_weights(tmp_path):
    rng = np.random.default_rng(0)
    n_out, k_in, block = 16, 256, 128
    q = rng.integers(-7, 8, size=(n_out, k_in)).astype(np.int8)
    scale = rng.uniform(0.01, 0.05, size=(n_out, k_in // block)).astype(np.float32)
    deq = (q.reshape(n_out, -1, block) * scale[..., None]).reshape(n_out, k_in).astype(np.float32)
    path = tmp_path / "m.onnx"
    _matmul_model(path, deq.T.copy())
    entry = {"bits": 4, "q": q, "scale": scale, "block": block, "kind": "linear"}
    tables = {np.ascontiguousarray(deq.T).astype(np.float32).tobytes(): (entry, "WT")}
    assert eq.pack_int4_matmuls(path, tables) == 1
    model = onnx.load(str(path))
    assert [n.op_type for n in model.graph.node] == ["MatMulNBits"]
    x = rng.standard_normal((4, k_in)).astype(np.float32)
    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    got = sess.run(None, {"x": x})[0]
    np.testing.assert_allclose(got, x @ deq.T, rtol=1e-4, atol=1e-4)


def test_int8_qdq_writer_matches_reference(tmp_path):
    rng = np.random.default_rng(1)
    k, n = 32, 8
    w = rng.standard_normal((n, k)).astype(np.float32)  # torch Linear layout (out, in)
    scale = (np.abs(w).max(1) / 127).astype(np.float32)
    q = np.clip(np.round(w / scale[:, None]), -128, 127).astype(np.int8)
    deq = (q * scale[:, None]).astype(np.float32)
    pqs = rng.uniform(0.5, 2.0, size=k).astype(np.float32)
    act_scale = 3.0 / 127
    path = tmp_path / "m.onnx"
    _matmul_model(path, np.ascontiguousarray(deq.T))
    entry = {"bits": 8, "q": q, "scale": scale, "kind": "linear", "pqs": pqs, "act_scale": act_scale}
    tables = {np.ascontiguousarray(deq.T).tobytes(): (entry, "WT")}
    assert eq.insert_int8_qdq(path, tables) == 1
    model = onnx.load(str(path))
    ops = [nd.op_type for nd in model.graph.node]
    assert ops.count("DequantizeLinear") == 2 and "QuantizeLinear" in ops and "Mul" in ops
    assert any(i.data_type == TensorProto.INT8 and len(i.dims) == 2 for i in model.graph.initializer)
    x = rng.standard_normal((5, k)).astype(np.float32)
    xs = x * pqs
    xq = np.clip(np.round(xs / act_scale), -128, 127) * act_scale  # what ModelOpt's fake-quant computes
    got = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"]).run(None, {"x": x})[0]
    np.testing.assert_allclose(got, xq @ deq.T, rtol=1e-4, atol=1e-4)

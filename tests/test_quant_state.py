"""A QAT state saved from an fp32 model must restore into an fp16 model and run (notebook 9, eval_protocol)."""

from __future__ import annotations

import copy

import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("modelopt.torch.quantization")

from shawaf_vlm.optim.quantize import quant_summary, quantize_vision, restore_quant_state, save_quant_state  # noqa: E402

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def _model():
    torch.manual_seed(0)
    return torch.nn.Sequential(torch.nn.Linear(128, 128), torch.nn.GELU(), torch.nn.Linear(128, 32))


@pytest.mark.parametrize("fmt", ["int8_sq", "int4"])
def test_fp32_state_restores_into_fp16_model(tmp_path, fmt):
    base = _model()
    student = copy.deepcopy(base).to(DEVICE)
    batches = [torch.randn(16, 128, device=DEVICE) for _ in range(3)]
    with torch.no_grad():
        info = quantize_vision(student, fmt, batches)
    assert info["weight_quantizers"] == 2
    path = tmp_path / "state.pt"
    save_quant_state(student, path, {"format": fmt})

    fresh = copy.deepcopy(base).to(DEVICE, torch.float16 if DEVICE == "cuda" else torch.float32)
    meta = restore_quant_state(fresh, path)
    assert meta["format"] == fmt and quant_summary(fresh)["weight_quantizers"] == 2
    x = batches[0].to(next(fresh.parameters()).dtype)
    with torch.no_grad():
        out = fresh(x)
        ref = student(batches[0])
    assert out.dtype == x.dtype
    cos = torch.nn.functional.cosine_similarity(out.float(), ref.float(), dim=-1)
    assert float(cos.min()) > 0.99

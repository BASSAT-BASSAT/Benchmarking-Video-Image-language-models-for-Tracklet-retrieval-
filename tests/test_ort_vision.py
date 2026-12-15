import numpy as np
import pytest

torch = pytest.importorskip("torch")

from shawaf_vlm.optim.ort_vision import ENGINE_SPEC, PRECISIONS, TRT_QDQ_EXTRA, OrtVision


class _FakeInput:
    name = "images"


class _FakeSession:
    """Stands in for an ONNX Runtime session: records batch sizes, returns per-image means as features."""

    def __init__(self):
        self.batches = []

    def get_inputs(self):
        return [_FakeInput()]

    def run(self, _outputs, feed):
        x = feed["images"]
        assert x.dtype == np.float32 and x.flags["C_CONTIGUOUS"]
        self.batches.append(len(x))
        return [x.reshape(len(x), 3, -1).mean(axis=2)]


def test_ort_vision_chunks_and_keeps_order():
    sess = _FakeSession()
    vision = OrtVision(sess, max_batch=32, device="cpu")
    images = torch.randn(70, 3, 8, 8, dtype=torch.float16)
    out = vision(images)
    assert sess.batches == [32, 32, 6]
    expected = images.float().reshape(70, 3, -1).mean(dim=2)
    assert torch.allclose(out, expected, atol=1e-5)
    normed = vision(images, normalize=True)
    assert torch.allclose(normed.norm(dim=-1), torch.ones(70), atol=1e-5)


def test_trt_qdq_settings_are_symmetric_without_bias():
    assert TRT_QDQ_EXTRA["ActivationSymmetric"] and TRT_QDQ_EXTRA["WeightSymmetric"]
    assert TRT_QDQ_EXTRA["QuantizeBias"] is False
    assert {"trt_fp16", "trt_int8"} <= set(PRECISIONS)
    assert ENGINE_SPEC

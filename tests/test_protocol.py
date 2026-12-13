"""The frozen evaluation protocol: one file, read by every instruction model."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from shawaf_vlm import protocol


@pytest.fixture()
def custom_protocol(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict:
    data = json.loads(protocol.protocol_path().read_text(encoding="utf-8"))
    data["version"] = "test-9.9"
    data["instructions"]["query"] = "UNIQUE QUERY INSTRUCTION 42"
    data["instructions"]["gallery"] = "UNIQUE GALLERY INSTRUCTION 7"
    path = tmp_path / "protocol.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setenv(protocol.PROTOCOL_ENV, str(path))
    return data


def test_repo_protocol_has_frozen_values() -> None:
    proto = protocol.load_protocol()
    assert proto["version"]
    assert proto["gallery"] == {
        "mode": "windows", "window": 8, "stride": 4, "sample_fps": 8.0, "max_frames": 16, "select": "uniform",
    }
    assert proto["fit"]["mode"] == "letterbox"
    assert proto["pool"] == "query_max"
    assert proto["query_mode"] == "clean"
    assert proto["alexandria_captions"] == ["v2"]
    assert proto["bootstrap"]["resamples"] == 2000
    assert proto["wise_ft"]["alphas"] == [round(0.1 * i, 1) for i in range(11)]
    assert proto["precision"] == "fp16"


def test_every_registered_instruction_model_reads_the_protocol_string(custom_protocol: dict) -> None:
    from shawaf_vlm.models.embeddinggemma2 import EmbeddingGemma2Encoder
    from shawaf_vlm.models.gme_qwen2_vl import GmeQwen2VLEncoder
    from shawaf_vlm.models.jina_clip_v2 import JinaClipV2Encoder
    from shawaf_vlm.models.qwen3_vl_embedding import Qwen3VLEmbeddingEncoder
    from shawaf_vlm.models.registry import all_specs

    classes = {
        "embeddinggemma2": EmbeddingGemma2Encoder,
        "gme_qwen2_vl_2b": GmeQwen2VLEncoder,
        "jina_clip_v2": JinaClipV2Encoder,
        "qwen3_vl_embed_2b": Qwen3VLEmbeddingEncoder,
    }
    listed = set(protocol.instruction_models())
    assert listed == set(classes), "protocol query_models must list exactly the instruction models"
    assert listed <= set(all_specs())
    for key, cls in classes.items():
        enc = cls.__new__(cls)  # no weights
        assert enc.query_instruction().strip() == "UNIQUE QUERY INSTRUCTION 42", key


def test_qwen3_puts_query_instruction_in_system_message(custom_protocol: dict) -> None:
    from shawaf_vlm.models.qwen3_vl_embedding import Qwen3VLEmbeddingEncoder

    enc = Qwen3VLEmbeddingEncoder.__new__(Qwen3VLEmbeddingEncoder)
    enc.max_frames = 8
    enc.instruction = protocol.gallery_instruction()
    captured = []
    enc._encode = lambda items, batch_size, label: captured.extend(items)
    enc.encode_texts(["a man in red"])
    conv = enc._format_input(captured[0])
    assert conv[0]["content"][0]["text"] == "UNIQUE QUERY INSTRUCTION 42"
    gallery = enc._format_input({"video": [Path("a.jpg")]})
    assert gallery[0]["content"][0]["text"] == "UNIQUE GALLERY INSTRUCTION 7"


def test_jina_prefixes_protocol_instruction(custom_protocol: dict) -> None:
    from shawaf_vlm.models.jina_clip_v2 import JinaClipV2Encoder

    torch = pytest.importorskip("torch")
    enc = JinaClipV2Encoder.__new__(JinaClipV2Encoder)
    seen = []

    class _M:
        def encode_text(self, texts, truncate_dim=None):
            seen.extend(texts)
            return torch.zeros(len(texts), 4)

    enc.model = _M()
    enc._encode_text_batch(["girl in red"])
    assert seen == ["UNIQUE QUERY INSTRUCTION 42 girl in red"]


def test_stamp_records_version(custom_protocol: dict) -> None:
    out = protocol.stamp({"x": 1})
    assert out["protocol_version"] == "test-9.9"

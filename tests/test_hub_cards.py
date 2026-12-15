"""The Hub card generator runs offline on results_public and fills the result table from real files."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("update_hub_cards", ROOT / "scripts" / "update_hub_cards.py")
cards = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cards)


@pytest.mark.parametrize("fam", list(cards.FAMILIES))
def test_card_renders(fam):
    run = cards.RES / fam / cards.FAMILIES[fam]["run"]
    if not (run / "finetuned").is_dir():
        pytest.skip("results_public not fetched")
    text = cards.card(fam, {"shipped_mb": 100.0, "onnx_mb": 50.0})
    assert text.startswith("---\nlicense: other")
    assert "shipped/open_clip_fp16.safetensors" in text and "onnx/vision_fp32.onnx" in text
    assert "| Alexandria (campus video, held out) | –" not in text  # zero-shot number found
    assert "**–**" not in text  # every fine-tuned number found

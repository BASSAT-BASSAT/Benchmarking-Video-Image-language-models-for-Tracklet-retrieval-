"""Rule-based attribute parser and slot matching (shawaf_vlm.attribute_slots)."""

from __future__ import annotations

import pytest

from shawaf_vlm.attribute_slots import (
    SLOT_COLUMNS,
    coarse_equal,
    coarse_garment_type,
    colour_families,
    merge_slots,
    parse_caption,
    slot_matches,
)


def _stated(slots: dict[str, str]) -> dict[str, str]:
    return {k: v for k, v in slots.items() if v}


def test_parse_alexandria_style_caption():
    s = parse_caption("a bearded young man with glasses in a light pink button-up shirt and black jeans "
                      "is drinking from a black bottle")
    assert set(s) == set(SLOT_COLUMNS)
    assert _stated(s) == {
        "age_gender": "young man", "face": "glasses+beard", "upper_color": "light pink",
        "upper_type": "button-up shirt", "lower_color": "black", "lower_type": "jeans",
        "held": "black bottle", "action": "drinking",
    }


def test_parse_layers_headwear_and_lists():
    s = parse_caption("a young woman in a black jacket over a red patterned t-shirt and black jeans "
                      "with a pink patterned hijab and a black shoulder bag, seated, is on her phone and talking")
    assert s["upper_color"] == "black" and s["upper_type"] == "jacket"
    assert s["upper_under"] == "red patterned t-shirt"
    assert s["hair"] == "patterned pink hijab"
    assert s["accessories"] == "black shoulder bag"
    assert s["posture"] == "seated"
    assert s["action"] == "using a phone;talking"


def test_parse_tvpreid_style_caption():
    s = parse_caption("The man is wearing a black jacket and matching pants. His short hair is also black. "
                      "He is walking with a black backpack on his back and a white cup in his hand.")
    assert s["age_gender"] == "man"
    assert (s["lower_color"], s["lower_type"]) == ("black", "pants")
    assert s["hair"] == "short black hair"
    assert s["accessories"] == "black backpack"
    assert s["held"] == "white cup"
    assert s["posture"] == "walking"
    assert s["upper_under"] == ""


def test_carried_garment_is_held_not_worn():
    s = parse_caption("The woman is wearing a white coat and white pants. She is walking and carrying a black coat.")
    assert (s["upper_color"], s["upper_type"]) == ("white", "coat")
    assert s["upper_under"] == ""
    assert s["held"] == "black coat"


def test_garment_reference_is_not_an_under_layer():
    s = parse_caption("The man is wearing a black coat and black trousers. His hands are in the pockets of coat.")
    assert s["upper_under"] == ""


def test_parser_is_deterministic():
    text = "The woman with long brown hair is wearing a grey jacket, black pants and black boots."
    assert parse_caption(text) == parse_caption(text)


def test_colour_families_and_coarse_types():
    assert colour_families("dark grey") == {"grey"}
    assert colour_families("navy") == {"blue"}
    assert colour_families("black and white") == {"black", "white"}
    assert coarse_garment_type("graphic t-shirt") == "t-shirt"
    assert coarse_garment_type("wide trousers") == "trousers"
    assert coarse_garment_type("cargo pants") == "trousers"
    assert coarse_garment_type("knit sweater") == "sweater"
    assert coarse_garment_type("cardigan") == "sweater"


@pytest.mark.parametrize("col,q,c,strict,coarse,lenient", [
    # graphic t-shirt vs t-shirt: strict no, coarse yes
    ("upper_type", "t-shirt", "graphic t-shirt", False, True, True),
    ("upper_color", "black", "black", True, True, True),
    ("upper_color", "grey", "dark grey", False, True, True),
    ("upper_color", "black", "white", False, False, False),
    ("upper_type", "t-shirt", "hoodie", False, False, False),
    # unstated candidate value: only lenient accepts
    ("lower_color", "blue", "", False, False, True),
    # age unstated in the candidate is compatible under coarse; gender never is
    ("age_gender", "young man", "man", False, True, True),
    ("age_gender", "young man", "young woman", False, False, False),
    ("footwear", "white sneakers", "white shoes", False, True, True),
    ("hair", "hair tied back", "long ponytail", False, True, True),
    ("hair", "long dark hair", "long black hair", False, True, True),
    ("accessories", "black bag", "black shoulder bag", False, True, True),
    ("action", "using a phone", "talking on the phone", False, True, True),
    ("action", "drinking", "fighting", False, False, False),
])
def test_slot_matches_rules(col, q, c, strict, coarse, lenient):
    cands = [c] if c else []
    assert slot_matches(col, q, cands, "strict") is strict
    assert slot_matches(col, q, cands, "coarse") is coarse
    assert slot_matches(col, q, cands, "lenient") is lenient


def test_empty_query_matches_everything_and_bad_rule_raises():
    assert slot_matches("upper_color", "", ["red"], "strict")
    with pytest.raises(ValueError):
        slot_matches("upper_color", "red", ["red"], "fuzzy")


def test_merge_slots_and_alternatives():
    a = parse_caption("The man is wearing a black jacket and grey pants. He is wearing black shoes.")
    b = parse_caption("The man is wearing a black coat and grey trousers. He carries a black backpack.")
    m = merge_slots([a, b])
    assert m["upper_type"] == ["jacket", "coat"]
    assert m["accessories"] == ["black backpack"]
    assert m["footwear"] == ["black shoes"]
    # a query matches if it matches either caption's value
    assert slot_matches("upper_type", "coat", m["upper_type"], "strict")
    assert slot_matches("upper_type", "jacket", m["upper_type"], "strict")


def test_coarse_equal_both_empty():
    assert coarse_equal("hair", "", "")
    assert not coarse_equal("hair", "", "short hair")

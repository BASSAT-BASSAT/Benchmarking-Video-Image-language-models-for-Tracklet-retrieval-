#!/usr/bin/env python3
"""Validate the rule-based attribute parser (``shawaf_vlm.attribute_slots.parse_caption``).

Two reference sets:

- ``alexandria_dev``: the 129 hand-extracted Alexandria slots (``caption_slots.csv``) against
  ``caption_v2``. The parser's vocabularies were written while reading these captions, so this
  is an in-sample (development) score: an upper bound, not a generalisation estimate.
- ``tvpreid_heldout``: 30 TVPReid test captions (10 per subset, drawn with
  ``random.Random(2026)``) whose slots were written by hand *before* the parser was run on
  them. Its misses were then fixed, so its current score is optimistic; the first-pass macro
  score is recorded in ``FIRST_PASS_MACRO``.
- ``tvpreid_heldout2``: 28 fresh TVPReid captions (``random.Random(2027)``) labelled after those
  fixes; its first score (``FIRST_PASS_MACRO_2``) is the unbiased out-of-sample estimate. The
  mechanical misses it revealed were fixed afterwards, so its current per-slot score is optimistic.

Per slot it reports, for the ``strict`` (normalised string equality) and ``coarse``
(mutual coarse-feature match, see ``attribute_slots.coarse_equal``) criteria:

- ``agreement``: fraction of captions where parser and reference agree (both empty counts);
- ``precision``: of the values the parser emitted, the fraction that agree;
- ``recall``: of the values the reference states, the fraction the parser got.

List slots (accessories, held, action) are scored per item. Output:
``results_public/analysis/parser_validation.json`` and a printed table.

Usage::

    python scripts/validate_attribute_parser.py
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shawaf_vlm.attribute_slots import (  # noqa: E402
    LIST_COLUMNS,
    SLOT_COLUMNS,
    coarse_equal,
    coarse_features_item,
    features_match,
    items,
    normalise_value,
    parse_caption,
)

# Hand labels for held-out TVPReid captions (subset, video_id, caption index, caption, slots).
# Written from the caption text alone, following the Alexandria conventions
# (girl -> young woman; 'matching pants' after a black jacket -> black; walking/running = posture;
# carried garments = held; bags = accessories).
TVPREID_HELDOUT: list[tuple[str, str, int, str, dict[str, str]]] = [
    ("prid", "person0308", 0, "The girl is wearing a pink pullover and she is wearing pink pants. She has long and black hair. She is wearing a black shoes. She is running at the beginning, and then stops slowly to walk.",
     dict(age_gender="young woman", upper_color="pink", upper_type="pullover", lower_color="pink", lower_type="pants", footwear="black shoes", hair="long black hair", posture="running")),
    ("prid", "person0965", 0, "The man is wearing a black coat, black trousers and black shoes. He is wearing glasses. He is walking in the sunshine with one hand in his pocket.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="black", lower_type="trousers", footwear="black shoes", face="glasses", posture="walking")),
    ("prid", "person0559", 0, "The woman is wearing a black coat, black skirt and black high heels. She has long and brown hair. She is walking with a light grey coat in her hand.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="black", lower_type="skirt", footwear="black high heels", hair="long brown hair", held="light grey coat", posture="walking")),
    ("prid", "person1055", 0, "The man is wearing a black coat and he is wearing black pants. He has no hair. He is wearing a black shoes. He is walking and talking on the phone.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="black", lower_type="pants", footwear="black shoes", hair="bald", posture="walking", action="talking on the phone")),
    ("prid", "person1039", 1, "The woman is wearing a light yellow coat and carrying a black bag. She has short and brown hair. She is wearing a black skirt and a black shoes. She is walking.",
     dict(age_gender="woman", upper_color="light yellow", upper_type="coat", lower_color="black", lower_type="skirt", footwear="black shoes", hair="short brown hair", accessories="black bag", posture="walking")),
    ("prid", "person0480", 0, "The woman is wearing a black overcoat and she is wearing black pants. She has long and black hair. She is wearing a dark grey boots. She's pushing a trolley.",
     dict(age_gender="woman", upper_color="black", upper_type="overcoat", lower_color="black", lower_type="pants", footwear="dark grey boots", hair="long black hair", action="pushing a trolley")),
    ("prid", "person0438", 1, "The woman, with long brown hair, is walking while carrying a black coat. She is dressed in a white coat, white pants, and black shoes.",
     dict(age_gender="woman", upper_color="white", upper_type="coat", lower_color="white", lower_type="pants", footwear="black shoes", hair="long brown hair", held="black coat", posture="walking")),
    ("prid", "person0859", 0, "The man is wearing a black coat and he is wearing black pants. He has short and grey hair. He is wearing a black shoes. He is walking and carrying a handbag.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="black", lower_type="pants", footwear="black shoes", hair="short grey hair", accessories="handbag", posture="walking")),
    ("prid", "person0622", 1, "The woman is donning a grey cardigan, paired with grey trousers and black shoes. Additionally, she wears glasses. As she walks, she carries a red coat in one hand and a black shoulder bag on her shoulder.",
     dict(age_gender="woman", upper_color="grey", upper_type="cardigan", lower_color="grey", lower_type="trousers", footwear="black shoes", face="glasses", accessories="black shoulder bag", held="red coat", posture="walking")),
    ("prid", "person0486", 1, "The man is wearing a black overcoat, blue jeans and dark grey shoes. He is wearing a pair of glasses. He is walking in the street.",
     dict(age_gender="man", upper_color="black", upper_type="overcoat", lower_color="blue", lower_type="jeans", footwear="dark grey shoes", face="glasses", posture="walking")),
    ("ilids", "person0006", 1, "The man is wearing a black jacket and black trousers, with short black hair. He is also sporting black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0115", 1, "The woman is wearing a black coat, black trousers and black shoes. She was walking with a red backpack on his back.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="black", lower_type="trousers", footwear="black shoes", accessories="red backpack", posture="walking")),
    ("ilids", "person0257", 1, "The man is wearing a grey jacket and he is wearing blue trousers. He has short and black hair. He is wearing a black shoes.",
     dict(age_gender="man", upper_color="grey", upper_type="jacket", lower_color="blue", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0243", 0, "The man is wearing a green coat and he is wearing black trousers. He has short and brown hair. He is wearing a black shoes.",
     dict(age_gender="man", upper_color="green", upper_type="coat", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short brown hair")),
    ("ilids", "person0166", 1, "The man is wearing a black coat and blue trousers. He is carrying a backpack and walking on the road.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="blue", lower_type="trousers", accessories="backpack", posture="walking")),
    ("ilids", "person0574", 0, "The man is wearing a black jacket and he is wearing blue pants. He has short and black hair. He is wearing a brown shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="pants", footwear="brown shoes", hair="short black hair")),
    ("ilids", "person0488", 1, "The man is wearing a black jacket and black pants, with short black hair and black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0350", 1, "The man is dressed in a black jacket and matching pants, with short black hair and black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0501", 1, "The man is dressed in a black jacket and matching pants, with short black hair and black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0170", 1, "The man is dressed in a black jacket and matching trousers. His short hair is also black, and he completes his outfit with black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("duke", "person0164", 1, "The man with short black hair is walking while wearing a black jacket over blue jeans. He has paired them with grey shoes and is looking at his cell phone.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="jeans", footwear="grey shoes", hair="short black hair", posture="walking", action="looking at a phone")),
    ("duke", "person2026", 1, "The man is dressed in a blue jacket and black pants, with short black hair and black shoes.",
     dict(age_gender="man", upper_color="blue", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("duke", "person2002", 1, "The man is wearing a green jacket and carrying a black bag. He trousers are blue and shoes are brown. He is walking on the road",
     dict(age_gender="man", upper_color="green", upper_type="jacket", lower_color="blue", lower_type="trousers", footwear="brown shoes", accessories="black bag", posture="walking")),
    ("duke", "person1072", 0, "The man is wearing a blue coat, brown pants and grey shoes. He has short brown hair. He is walking on the road with a black backpack on his back and his hands in his pockets.",
     dict(age_gender="man", upper_color="blue", upper_type="coat", lower_color="brown", lower_type="pants", footwear="grey shoes", hair="short brown hair", accessories="black backpack", posture="walking")),
    ("duke", "person3275", 0, "The man is wearing a grey jacket and he is wearing black pants. He has short and black hair. He is wearing glasses. He is wearing a yellow shoes. He is carrying a black backpack.",
     dict(age_gender="man", upper_color="grey", upper_type="jacket", lower_color="black", lower_type="pants", footwear="yellow shoes", hair="short black hair", face="glasses", accessories="black backpack")),
    ("duke", "person0583", 0, "The man with glasses is wearing a black jacket and he is wearing blue jeans. He has short and black hair. He is wearing white shoes. He is walking with a black backpack on his back.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="jeans", footwear="white shoes", hair="short black hair", face="glasses", accessories="black backpack", posture="walking")),
    ("duke", "person3146", 0, "The woman is wearing a white coat. Her trousers are black. She is wearing a white hat. She is carrying a black backpack. She is walking with a white cup.",
     dict(age_gender="woman", upper_color="white", upper_type="coat", lower_color="black", lower_type="trousers", hair="white hat", accessories="black backpack", held="white cup", posture="walking")),
    ("duke", "person1583", 0, "The man is wearing a grey jacket and he is wearing blue pants. He has short and black hair. He is wearing black shoes.",
     dict(age_gender="man", upper_color="grey", upper_type="jacket", lower_color="blue", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("duke", "person0314", 1, "The woman is wearing a black jacket and she is wearing blue pants. She has shoulder length and black hair. She is wearing a black shoes. She is walking with a black and white backpack on her back.",
     dict(age_gender="woman", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="pants", footwear="black shoes", hair="shoulder-length black hair", accessories="black and white backpack", posture="walking")),
    ("duke", "person2272", 1, "The man is wearing a black coat, brown trousers and black shoes. He is wearing glasses. He was walking with a black backpack on his back.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="brown", lower_type="trousers", footwear="black shoes", face="glasses", accessories="black backpack", posture="walking")),
]


# Second, fresh held-out sample (random.Random(2027), 10 per subset; the two captions that repeat
# the first sample are dropped). Labelled after the first round of parser fixes and before
# running the parser on them (first score: FIRST_PASS_MACRO_2).
TVPREID_HELDOUT_2: list[tuple[str, str, int, str, dict[str, str]]] = [
    ("prid", "person0875", 1, "The woman, with long black hair, is wearing a grey coat and black trousers. She wears a pair of black shoes as she runs.",
     dict(age_gender="woman", upper_color="grey", upper_type="coat", lower_color="black", lower_type="trousers", footwear="black shoes", hair="long black hair", posture="running")),
    ("prid", "person0058", 1, "The man is wearing a green jacket and grey pants, with short black hair and black shoes. He walks with a backpack on his back.",
     dict(age_gender="man", upper_color="green", upper_type="jacket", lower_color="grey", lower_type="pants", footwear="black shoes", hair="short black hair", accessories="backpack", posture="walking")),
    ("prid", "person0687", 0, "The man is wearing a black coat and black trousers. His hair is short and black. He is walking on the road with a black backpack on his back and a white handbag in his hand..",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="black", lower_type="trousers", hair="short black hair", accessories="black backpack;white handbag", posture="walking")),
    ("prid", "person1018", 1, "The man is walking while wearing a black jacket, dark grey pants, and black shoes. He has short black hair.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="dark grey", lower_type="pants", footwear="black shoes", hair="short black hair", posture="walking")),
    ("prid", "person0159", 1, "The woman, who has brown hair, is dressed in green overalls and black shoes. As she walked, she carried a black coat in her hand.",
     dict(age_gender="woman", upper_color="green", upper_type="overalls", footwear="black shoes", hair="brown hair", held="black coat", posture="walking")),
    ("prid", "person0785", 0, "The man is wearing a dark green coat and he is wearing black pants. He has short and black hair. He is wearing a black shoes. He is walking with a black backpack on his back.",
     dict(age_gender="man", upper_color="dark green", upper_type="coat", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair", accessories="black backpack", posture="walking")),
    ("prid", "person0964", 1, "The woman is wearing a black coat, dark blue jeans and white shoes. She is wearing glasses. She is walking with a black shoulder bag on her shoulder.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="dark blue", lower_type="jeans", footwear="white shoes", face="glasses", accessories="black shoulder bag", posture="walking")),
    ("prid", "person0971", 1, "The man, with short black hair, is walking in a black vest and black pants. He's also wearing brown shoes.",
     dict(age_gender="man", upper_color="black", upper_type="vest", lower_color="black", lower_type="pants", footwear="brown shoes", hair="short black hair", posture="walking")),
    ("prid", "person0481", 1, "The woman is wearing a black coat, black trousers, and black shoes. She has long and black hair. She's walking. She wears a pair of glasses.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="black", lower_type="trousers", footwear="black shoes", hair="long black hair", face="glasses", posture="walking")),
    ("prid", "person0244", 0, "The man is wearing a black coat and he is wearing dark grey pants. He has short and black hair. He is wearing a black shoes. He is walking and carrying a black handbag.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="dark grey", lower_type="pants", footwear="black shoes", hair="short black hair", accessories="black handbag", posture="walking")),
    ("ilids", "person0241", 1, "The man is dressed in a black jacket and black trousers, with short black hair and black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0501", 0, "The man is wearing a black jacket and he is wearing black pants. He has short and black hair. He is wearing a black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0426", 0, "The man is wearing a black jacket and he is wearing black pants. He has short and black hair. He is wearing a black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="pants", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0311", 1, "The woman is wearing a black coat, black skirt, and black shoes. She has short black hair. She's walking.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="black", lower_type="skirt", footwear="black shoes", hair="short black hair", posture="walking")),
    ("ilids", "person0574", 1, "The man is dressed in a black jacket and blue pants, with short black hair and brown shoes as his choice of footwear.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="pants", footwear="brown shoes", hair="short black hair")),
    ("ilids", "person0059", 0, "The woman is wearing a black jacket and she is wearing black trousers. She has short and black hair. She is wearing a black shoes.",
     dict(age_gender="woman", upper_color="black", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("ilids", "person0112", 1, "The woman is wearing a brown coat, grey skirt and black shoes. She was walking with a brown bag on her hand.",
     dict(age_gender="woman", upper_color="brown", upper_type="coat", lower_color="grey", lower_type="skirt", footwear="black shoes", accessories="brown bag", posture="walking")),
    ("ilids", "person0042", 0, "The man is wearing a black jacket and he is wearing black trousers. He has short and black hair. He is wearing a black shoes.",
     dict(age_gender="man", upper_color="black", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair")),
    ("duke", "person0661", 1, "The man with short black hair is wearing a dark grey jacket, black trousers and black shoes. He is putting his hands in jacket pockets. He is walking with a dark blue backpack on his back.",
     dict(age_gender="man", upper_color="dark grey", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black shoes", hair="short black hair", accessories="dark blue backpack", posture="walking")),
    ("duke", "person1726", 0, "The woman is wearing a white coat, a pair of dark blue trousers and black leather boots. She has long and black hair. She is walking with a black backpack and her hands in the pockets.",
     dict(age_gender="woman", upper_color="white", upper_type="coat", lower_color="dark blue", lower_type="trousers", footwear="black leather boots", hair="long black hair", accessories="black backpack", posture="walking")),
    ("duke", "person3644", 1, "The woman with long black hair is wearing a brown jacket, black trousers, and black boots, while walking. She is also carrying a red handbag and taking a grey umbrella with her.",
     dict(age_gender="woman", upper_color="brown", upper_type="jacket", lower_color="black", lower_type="trousers", footwear="black boots", hair="long black hair", accessories="red handbag", held="grey umbrella", posture="walking")),
    ("duke", "person4298", 0, "The man is wearing a black coat and he is wearing grey trousers. He has short and black hair. He is wearing a brown shoes. He is wearing black glasses. He was walking with a black backpack on his back.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="grey", lower_type="trousers", footwear="brown shoes", hair="short black hair", face="glasses", accessories="black backpack", posture="walking")),
    ("duke", "person2641", 0, "The man is clad in a sleek black coat and trousers, accessorized with a pair of glasses. He confidently walks along the road.",
     dict(age_gender="man", upper_color="black", upper_type="coat", lower_color="black", lower_type="trousers", face="glasses", posture="walking")),
    ("duke", "person1086", 0, "The man is wearing a blue jacket and he is wearing brown pants. He has short and brown hair. He is wearing brown shoes. He is walking on the road with a bottle in his hand and a grey backpack on his back.",
     dict(age_gender="man", upper_color="blue", upper_type="jacket", lower_color="brown", lower_type="pants", footwear="brown shoes", hair="short brown hair", accessories="grey backpack", held="bottle", posture="walking")),
    ("duke", "person3133", 0, "The woman is wearing a red jacket. Her trousers are blue. She is wearing a pair of brown shoes. She was calling and walking with a black backpack.",
     dict(age_gender="woman", upper_color="red", upper_type="jacket", lower_color="blue", lower_type="trousers", footwear="brown shoes", accessories="black backpack", posture="walking", action="talking on the phone")),
    ("duke", "person3425", 1, "The woman has long black hair and is dressed in a black jacket and blue jeans. She is wearing black shoes and carrying a black backpack and book.",
     dict(age_gender="woman", upper_color="black", upper_type="jacket", lower_color="blue", lower_type="jeans", footwear="black shoes", hair="long black hair", accessories="black backpack", held="book")),
    ("duke", "person0417", 0, "The woman with a grey hat is wearing a black coat and she is wearing blue purple striped trousers. She has long and claret hair. She is wearing white shoes. She is walking with a cup in her left hand. Her right hand is in her coat pocket.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="blue and purple", lower_type="striped trousers", footwear="white shoes", hair="grey hat", held="cup", posture="walking")),
    ("duke", "person0569", 0, "The woman with long brown hair is wearing a black coat, blue jeans and brown shoes. She is walking with a sky blue backpack on her back. She is holding a white box in her left hand.",
     dict(age_gender="woman", upper_color="black", upper_type="coat", lower_color="blue", lower_type="jeans", footwear="brown shoes", hair="long brown hair", accessories="sky blue backpack", held="white box", posture="walking")),
]


# Macro scores (over slots stated by reference or parser) of the FIRST scoring of each held-out
# set, before any parser fix informed by that set. These are the honest out-of-sample numbers;
# the per_slot results written below reflect the current (since-fixed) parser.
FIRST_PASS_MACRO = {"strict": {"agreement": 0.9719, "precision": 0.9165, "recall": 0.9256},
                    "coarse": {"agreement": 0.9745, "precision": 0.9192, "recall": 0.9286}}
FIRST_PASS_MACRO_2 = {"strict": {"agreement": 0.9725, "precision": 0.9079, "recall": 0.8911},
                      "coarse": {"agreement": 0.978, "precision": 0.9167, "recall": 0.8997}}


def _item_hits(col: str, a: list[str], b: list[str], rule: str) -> int:
    """How many items of ``a`` have a counterpart in ``b``."""

    if rule == "strict":
        nb = {normalise_value(x) for x in b}
        return sum(normalise_value(x) in nb for x in a)
    fb = [coarse_features_item(col, x) for x in b]
    hits = 0
    for x in a:
        fx = coarse_features_item(col, x)
        if any(features_match(fx, f, False) and features_match(f, fx, False) for f in fb):
            hits += 1
    return hits


def score(pairs: list[tuple[dict[str, str], dict[str, str]]]) -> dict[str, dict]:
    """pairs: (reference slots, parsed slots)."""

    out: dict[str, dict] = {}
    for col in SLOT_COLUMNS:
        row: dict = {"n": len(pairs)}
        for rule in ("strict", "coarse"):
            agree = 0
            tp_p = tp_r = n_par = n_ref = 0
            for ref, par in pairs:
                rv, pv = (ref.get(col) or "").strip(), (par.get(col) or "").strip()
                if col in LIST_COLUMNS:
                    ri, pi = items(rv), items(pv)
                    hp, hr = _item_hits(col, pi, ri, rule), _item_hits(col, ri, pi, rule)
                    agree += int(hp == len(pi) and hr == len(ri))
                    tp_p, tp_r, n_par, n_ref = tp_p + hp, tp_r + hr, n_par + len(pi), n_ref + len(ri)
                else:
                    same = (normalise_value(rv) == normalise_value(pv)) if rule == "strict" else coarse_equal(col, rv, pv)
                    agree += int(same)
                    if pv:
                        n_par += 1
                        tp_p += int(bool(rv) and same)
                    if rv:
                        n_ref += 1
                        tp_r += int(bool(pv) and same)
            row[rule] = {
                "agreement": round(agree / len(pairs), 4) if pairs else None,
                "precision": round(tp_p / n_par, 4) if n_par else None,
                "recall": round(tp_r / n_ref, 4) if n_ref else None,
            }
        row["n_reference_stated"] = sum(bool((r.get(col) or "").strip()) for r, _ in pairs)
        row["n_parser_stated"] = sum(bool((p.get(col) or "").strip()) for _, p in pairs)
        out[col] = row
    # macro over slots that the reference states at least once
    stated = [c for c in SLOT_COLUMNS if out[c]["n_reference_stated"] or out[c]["n_parser_stated"]]
    def mean(vals):
        vals = [v for v in vals if v is not None]
        return round(sum(vals) / len(vals), 4) if vals else None

    # macro over slots stated by the reference or the parser; a None precision (parser never
    # emitted the slot) is left out of the precision mean rather than counted as 0
    out["_macro"] = {rule: {k: mean(out[c][rule][k] for c in stated)
                            for k in ("agreement", "precision", "recall")} for rule in ("strict", "coarse")}
    out["_macro"]["slots"] = stated
    return out


def disagreements(pairs, ids) -> list[dict]:
    rows = []
    for (ref, par), rid in zip(pairs, ids):
        for col in SLOT_COLUMNS:
            rv, pv = (ref.get(col) or "").strip(), (par.get(col) or "").strip()
            if normalise_value(rv) != normalise_value(pv):
                rows.append({"id": rid, "slot": col, "reference": rv, "parsed": pv,
                             "coarse_equal": coarse_equal(col, rv, pv)})
    return rows


def print_table(name: str, res: dict) -> None:
    print(f"\n{name}  (n={res['age_gender']['n']})")
    print(f"{'slot':13s} {'ref':>4s} {'par':>4s} | {'strict agr':>10s} {'P':>6s} {'R':>6s} | {'coarse agr':>10s} {'P':>6s} {'R':>6s}")

    def f(x):
        return "   -  " if x is None else f"{x:6.3f}"

    for col in SLOT_COLUMNS:
        r = res[col]
        s, c = r["strict"], r["coarse"]
        print(f"{col:13s} {r['n_reference_stated']:4d} {r['n_parser_stated']:4d} | {s['agreement']:10.3f} {f(s['precision'])} "
              f"{f(s['recall'])} | {c['agreement']:10.3f} {f(c['precision'])} {f(c['recall'])}")
    m = res["_macro"]
    print(f"{'macro':13s} {'':4s} {'':4s} | {m['strict']['agreement']:10.3f} {m['strict']['precision']:6.3f} "
          f"{m['strict']['recall']:6.3f} | {m['coarse']['agreement']:10.3f} {m['coarse']['precision']:6.3f} {m['coarse']['recall']:6.3f}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "results_public" / "analysis" / "parser_validation.json")
    args = ap.parse_args()

    data = ROOT / "data" / "alexandria"
    with (data / "captions.csv").open(encoding="utf-8", newline="") as fh:
        v2 = {r["track_id"]: r["caption_v2"] for r in csv.DictReader(fh)}
    with (data / "caption_slots.csv").open(encoding="utf-8", newline="") as fh:
        hand = list(csv.DictReader(fh))
    alex_pairs = [({c: h[c] for c in SLOT_COLUMNS}, parse_caption(v2[h["track_id"]])) for h in hand]
    alex_ids = [h["track_id"] for h in hand]

    tv_pairs = [({c: ref.get(c, "") for c in SLOT_COLUMNS}, parse_caption(text))
                for _, _, _, text, ref in TVPREID_HELDOUT]
    tv_ids = [f"{s}/{v}#{k}" for s, v, k, _, _ in TVPREID_HELDOUT]
    tv2_pairs = [({c: ref.get(c, "") for c in SLOT_COLUMNS}, parse_caption(text))
                 for _, _, _, text, ref in TVPREID_HELDOUT_2]
    tv2_ids = [f"{s}/{v}#{k}" for s, v, k, _, _ in TVPREID_HELDOUT_2]

    result = {
        "parser": "shawaf_vlm.attribute_slots.parse_caption (rule-based, deterministic)",
        "criteria": {
            "strict": "normalised string equality (gray->grey, tee->t-shirt, ...)",
            "coarse": "mutual coarse match: colour family + coarse garment type, hair length/style/colour, "
                      "object type + colour family, action family (attribute_slots.coarse_equal)",
            "agreement": "fraction of captions where parser == reference (both empty counts as agreement)",
            "precision": "of parser-stated values (items for list slots), fraction matching the reference",
            "recall": "of reference-stated values (items for list slots), fraction the parser matched",
        },
        "sets": {
            "alexandria_dev": {
                "description": "129 Alexandria caption_v2 vs hand slots (caption_slots.csv). IN-SAMPLE: the "
                               "parser vocabularies were written while reading these captions.",
                "per_slot": score(alex_pairs),
                "disagreements": disagreements(alex_pairs, alex_ids),
            },
            "tvpreid_heldout": {
                "description": "30 TVPReid test captions (10 per subset, random.Random(2026)) hand-labelled "
                               "before running the parser on them. After the first scoring the parser was "
                               "fixed for the misses it revealed (bald, 'matching pants', 'hair is black', "
                               "'with a cup', 'pushing a trolley'), so the per_slot numbers below are "
                               "optimistic; first_pass_macro is the honest first score.",
                "first_pass_macro": FIRST_PASS_MACRO,
                "per_slot": score(tv_pairs),
                "disagreements": disagreements(tv_pairs, tv_ids),
            },
            "tvpreid_heldout2": {
                "description": "28 fresh TVPReid test captions (random.Random(2027), duplicates of the first "
                               "sample removed), hand-labelled after the first round of fixes and before "
                               "running the parser. first_pass_macro is its first score (unbiased for the "
                               "parser at that point); mechanical misses it revealed (verb forms 'runs'/"
                               "'walked', 'calling', 'overalls', 'coat pocket' read as a garment, 'black coat "
                               "and trousers') were then fixed, so per_slot is optimistic.",
                "first_pass_macro": FIRST_PASS_MACRO_2,
                "per_slot": score(tv2_pairs),
                "disagreements": disagreements(tv2_pairs, tv2_ids),
            },
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for name, s in result["sets"].items():
        print_table(name, s["per_slot"])
        bad = [d for d in s["disagreements"] if not d["coarse_equal"]]
        if bad:
            print(f"  coarse disagreements ({len(bad)}):")
            for d in bad:
                print(f"    {d['id']:28s} {d['slot']:12s} ref={d['reference']!r} parsed={d['parsed']!r}")
    print(f"\nwrote {args.out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"""Query-specificity levels, positives and metrics (shawaf_vlm.specificity)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pytest

from shawaf_vlm.attribute_slots import SLOT_COLUMNS
from shawaf_vlm.specificity import (
    GROUP_ORDER,
    SpecQuery,
    build_specificity,
    build_specificity_set,
    compute_positives,
    make_queries,
    render,
    specificity_metrics,
)

ROOT = Path(__file__).resolve().parents[1]


def _slots(**kw: str) -> dict[str, str]:
    return {c: kw.get(c, "") for c in SLOT_COLUMNS}


def _gallery(rows: dict[str, dict[str, str]]) -> dict[str, dict[str, list[str]]]:
    return {t: {c: ([v[c]] if v[c] else []) for c in SLOT_COLUMNS} for t, v in rows.items()}


A = _slots(age_gender="young man", upper_color="black", upper_type="t-shirt", lower_color="blue",
           lower_type="jeans", action="drinking")
B = _slots(age_gender="young man", upper_color="black", upper_type="graphic t-shirt", lower_color="black",
           lower_type="jeans", action="talking")
C = _slots(age_gender="man", upper_color="dark grey", upper_type="t-shirt", action="drinking")
D = _slots(age_gender="young woman", upper_color="black", upper_type="t-shirt", lower_color="blue",
           lower_type="jeans", action="drinking")


def test_level_construction():
    qs = make_queries("toy:x", "a", "a", A, "a young man in black drinking")
    by = {(q.scheme, q.level): (q, spec) for q, spec in qs}
    cum = [by[("cumulative", i)][0] for i in range(len(GROUP_ORDER))]
    assert [q.level_name for q in cum] == list(GROUP_ORDER) == [
        "age_gender", "upper", "lower", "hair_face", "extras_posture", "action"]
    assert cum[0].text == "a young man"
    assert cum[1].text == "a young man wearing a black t-shirt"
    assert cum[2].text == "a young man wearing a black t-shirt and blue jeans"
    # hair_face and extras_posture are empty for A: same text, flagged
    assert cum[3].added_empty and cum[3].text == cum[2].text
    assert cum[4].added_empty and cum[4].text == cum[2].text
    assert cum[5].text.endswith(", drinking")
    assert by[("full_template", 0)][0].text == cum[5].text
    assert by[("appearance_only", 0)][0].text == cum[2].text
    assert by[("action_only", 0)][0].text == "a person drinking"
    assert by[("original", 0)][0].text == "a young man in black drinking"
    # loo drops exactly one group; its slot spec has that group's columns empty
    q, spec = by[("loo", 1)]
    assert q.level_name == "-upper" and not spec["upper_color"] and spec["lower_type"] == "jeans"
    assert len({q.uid for q, _ in qs}) == len(qs)


def test_action_only_skipped_without_action():
    qs = make_queries("toy:x", "c", "c", _slots(age_gender="man", upper_color="red", upper_type="shirt"), "x")
    assert not any(q.scheme == "action_only" for q, _ in qs)


def test_render_template():
    s = _slots(age_gender="young woman", hair="black hijab", upper_color="maroon", upper_type="long jacket",
               lower_color="grey", lower_type="wide trousers", footwear="white sneakers",
               accessories="black bag", held="laptop", posture="seated", action="talking;drinking")
    assert render(s) == ("a young woman wearing a black hijab, a long maroon jacket, wide grey trousers and "
                         "white sneakers, with a black bag, holding a laptop, seated, talking and drinking")
    assert render(_slots()) == "a person"


def test_positives_strict_vs_coarse_vs_lenient():
    gallery = _gallery({"a": A, "b": B, "c": C, "d": D})
    person = {"a": "P1", "b": "b", "c": "c", "d": "P1"}  # a and d are the same person (synthetic)
    qs = make_queries("toy:x", "a", "a", A, "orig")
    pos, targets = compute_positives(qs, list(gallery), gallery, person)
    uid = {(q.scheme, q.level): q.uid for q, _ in qs}

    up = uid[("cumulative", 1)]  # "a young man wearing a black t-shirt"
    assert pos["strict"][up] == ["a", "d"]          # B's graphic t-shirt is not strict; d = same person
    assert pos["coarse"][up] == ["a", "b", "d"]     # graphic t-shirt is a t-shirt; C is 'man' but dark grey
    assert pos["lenient"][up] == ["a", "b", "d"]

    low = uid[("cumulative", 2)]  # + blue jeans
    assert pos["coarse"][low] == ["a", "d"]
    # C states no lower: lenient keeps it only if age/upper match -> dark grey != black, so no
    assert pos["lenient"][low] == ["a", "d"]

    act = uid[("action_only", 0)]
    assert pos["strict"][act] == ["a", "c", "d"]
    assert targets[up] == ["a", "d"]
    for rule in pos:  # target always included; rules nest
        for u in pos[rule]:
            assert set(targets[u]) <= set(pos[rule][u])
    for u in pos["strict"]:
        assert set(pos["strict"][u]) <= set(pos["coarse"][u]) <= set(pos["lenient"][u])


def _q(uid, scheme="cumulative", level=0, track="t0"):
    return SpecQuery(uid=uid, dataset="toy:x", target_track=track, scheme=scheme, level=level,
                     level_name=f"L{level}", text="x")


def test_metrics_toy_matrix_and_chance_correction():
    gids = ["g0", "g1", "g2", "g3"]
    queries = [_q("q0", track="g0"), _q("q1", track="g1"), _q("q2", level=1, track="g2")]
    scores = np.array([
        [0.1, 0.9, 0.5, 0.0],   # q0: target g0 ranked 3rd; g1 (semantic positive) ranked 1st
        [0.2, 0.8, 0.1, 0.0],   # q1: target g1 ranked 1st
        [0.0, 0.0, 1.0, 0.5],   # q2: target g2 ranked 1st
    ])
    target = {"q0": ["g0"], "q1": ["g1"], "q2": ["g2"]}
    positives = {"coarse": {"q0": ["g0", "g1"], "q1": ["g1"], "q2": ["g2", "g3"]}}
    m = specificity_metrics(scores, queries, positives, gids, target)
    l0, l1 = m["cumulative|0"], m["cumulative|1"]
    assert l0["n_queries"] == 2 and l1["n_queries"] == 1
    assert l0["target_R1"] == pytest.approx(0.5)
    assert l0["target_R5"] == pytest.approx(1.0)
    assert l0["target_mAP"] == pytest.approx((1 / 3 + 1) / 2)
    assert l0["coarse_R1"] == pytest.approx(1.0)
    # q0 positives g1 (rank 1), g0 (rank 3): AP = (1/1 + 2/3) / 2
    assert l0["coarse_mAP"] == pytest.approx(((1 + 2 / 3) / 2 + 1) / 2)
    assert l0["coarse_npos_mean"] == pytest.approx(1.5)
    assert l0["coarse_npos_median"] == pytest.approx(1.5)
    chance = (2 / 4 + 1 / 4) / 2
    assert l0["coarse_chance_R1"] == pytest.approx(chance)
    assert l0["coarse_R1_cc"] == pytest.approx((1.0 - chance) / (1 - chance))
    assert l0["target_chance_R1"] == pytest.approx(0.25)
    assert l0["target_R1_cc"] == pytest.approx((0.5 - 0.25) / 0.75)
    assert l1["coarse_chance_R1"] == pytest.approx(0.5)


def test_metrics_random_scores_are_near_chance():
    rng = np.random.default_rng(0)
    gids = [f"g{i}" for i in range(20)]
    queries = [_q(f"q{i}", track=f"g{i % 20}") for i in range(4000)]
    positives = {"coarse": {q.uid: [q.target_track] + [f"g{(int(q.uid[1:]) + k) % 20}" for k in (1, 2, 3, 4)]
                            for q in queries}}
    target = {q.uid: [q.target_track] for q in queries}
    m = specificity_metrics(rng.standard_normal((4000, 20)), queries, positives, gids, target)["cumulative|0"]
    assert m["coarse_chance_R1"] == pytest.approx(0.25)
    assert m["coarse_R1"] == pytest.approx(0.25, abs=0.03)
    assert abs(m["coarse_R1_cc"]) < 0.04


def test_metrics_shape_check_and_missing_target():
    with pytest.raises(ValueError):
        specificity_metrics(np.zeros((1, 2)), [_q("q0")], {"coarse": {}}, ["a", "b", "c"], {})
    m = specificity_metrics(np.zeros((1, 2)), [_q("q0", track="zz")], {"coarse": {"q0": []}}, ["a", "b"],
                            {"q0": ["zz"]})
    assert m["cumulative|0"]["n_skipped"] == 1 and m["cumulative|0"]["n_queries"] == 0


@dataclass(frozen=True)
class _Item:
    track_id: str
    person_id: int
    text: str = ""


@dataclass(frozen=True)
class _Splits:
    query: list
    gallery: list


def test_parsed_dataset_from_splits():
    """Any non-Alexandria dataset: captions are parsed; gallery slots merge an item's captions."""

    gallery = [_Item("v1", 1), _Item("v2", 2), _Item("v3", 1)]
    query = [
        _Item("v1", 1, "The man is wearing a black jacket and blue jeans. He is walking."),
        _Item("v1", 1, "The man is dressed in a black coat and blue jeans."),
        _Item("v2", 2, "The woman is wearing a red coat and black trousers."),
        _Item("v3", 1, "The man is wearing a grey hoodie and blue jeans."),
    ]
    spec = build_specificity_set("tvpreid:toy", _Splits(query, gallery))
    assert spec.gallery_track_ids == ["v1", "v2", "v3"]
    assert {s["source_id"] for s in spec.sources} == {"v1#0", "v1#1", "v2#0", "v3#0"}
    assert spec.gallery_slots["v1"]["upper_type"] == ["jacket", "coat"]
    full = {q.source_id: q.uid for q in spec.queries if q.scheme == "full_template"}
    # "black coat" query: v1 is positive via its second caption; v3 (same person_id) via target
    assert spec.target_positives[full["v1#1"]] == ["v1", "v3"]
    assert spec.positives["strict"][full["v1#1"]] == ["v1", "v3"]
    assert spec.positives["strict"][full["v2#0"]] == ["v2"]
    q2, p2 = build_specificity("tvpreid:toy", _Splits(query, gallery))
    assert [q.uid for q in q2] == [q.uid for q in spec.queries] and p2 == spec.positives


@pytest.mark.skipif(not (ROOT / "data" / "alexandria" / "caption_slots.csv").is_file(),
                    reason="Alexandria slot CSVs not present")
def test_alexandria_csv_invariants():
    queries, positives = build_specificity("alexandria:all")
    spec = build_specificity_set("alexandria:all")
    assert len(spec.gallery_track_ids) == 129
    assert len({q.uid for q in queries}) == len(queries)
    assert set(positives) == {"strict", "coarse", "lenient"}
    by_track = {}
    for q in queries:
        assert q.target_track in positives["strict"][q.uid]
        assert set(spec.target_positives[q.uid]) <= set(positives["strict"][q.uid])
        assert set(positives["strict"][q.uid]) <= set(positives["coarse"][q.uid]) <= set(positives["lenient"][q.uid])
        by_track.setdefault(q.target_track, {})[(q.scheme, q.level)] = q
    for qs in by_track.values():
        assert qs[("cumulative", 5)].text == qs[("full_template", 0)].text
        assert {lvl for (s, lvl) in qs if s == "cumulative"} == set(range(6))
    # same-person tracklets are targets for each other (P17 has 6 tracklets)
    q = next(q for q in queries if q.target_track == "day4_28/person_1" and q.scheme == "cumulative")
    assert len(spec.target_positives[q.uid]) == 6
    # deterministic
    q2, p2 = build_specificity("alexandria:all")
    assert [x.text for x in q2] == [x.text for x in queries] and p2 == positives

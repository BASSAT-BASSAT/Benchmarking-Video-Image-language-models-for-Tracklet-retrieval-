"""Analysis helpers: frame conditions, feature cache, motion labels, sanity check, specificity wiring."""

from __future__ import annotations

import csv
import json
import sys
import types
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from shawaf_vlm import analysis_conditions as ac

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _crops(tmp_path: Path, n: int) -> list[Path]:
    tmp_path.mkdir(parents=True, exist_ok=True)
    out = []
    for i in range(n):
        p = tmp_path / f"crop_{i:03d}.jpg"
        p.write_bytes(b"x")
        out.append(p)
    return out


def test_uniform_clip_and_middle(tmp_path):
    crops = _crops(tmp_path, 20)
    clip = ac.uniform_clip(crops, 8)
    assert len(clip) == 8
    assert clip[0] == crops[0] and clip[-1] == crops[-1]
    assert [crops.index(p) for p in clip] == sorted(crops.index(p) for p in clip)
    assert ac.middle_frame(crops) == crops[9]
    assert ac.uniform_clip([], 8) == [] and ac.middle_frame([]) is None
    few = crops[:3]
    assert ac.uniform_clip(few, 8) == few + [few[-1]] * 5


@pytest.mark.parametrize("cond", ac.TEMPORAL_CONDITIONS)
def test_condition_clips_deterministic(tmp_path, cond):
    crops = _crops(tmp_path, 30)
    ordered = ac.uniform_clip(crops, 8)
    mid = ac.middle_frame(crops)
    a = ac.condition_clip(cond, ordered, mid, "day1_1/person_1", seed=0)
    b = ac.condition_clip(cond, ordered, mid, "day1_1/person_1", seed=0)
    assert a == b
    expected_len = 1 if cond == "single" else 8
    assert len(a) == expected_len
    if cond == "single":
        assert a == [mid]
    elif cond == "repeat8":
        assert a == [mid] * 8
    elif cond == "ordered8":
        assert a == ordered
    elif cond == "reversed8":
        assert a == ordered[::-1]
    else:  # shuffled8: same multiset, different order
        assert sorted(map(str, a)) == sorted(map(str, ordered)) and a != ordered


def test_shuffle_differs_across_tracklets_and_seeds(tmp_path):
    ordered = ac.uniform_clip(_crops(tmp_path, 40), 8)
    perms = {tuple(map(str, ac.shuffled(ordered, f"t{i}", 0))) for i in range(10)}
    assert len(perms) > 1
    assert ac.shuffle_seed("t0", 0) == ac.shuffle_seed("t0", 0)


def test_temporal_clips_gallery(tmp_path):
    g = [SimpleNamespace(track_id=f"t{i}", crop_paths=tuple(_crops(tmp_path / f"t{i}", 5 + i))) for i in range(3)]
    for cond in ac.TEMPORAL_CONDITIONS:
        clips = ac.temporal_clips(g, cond)
        assert len(clips) == 3
    with pytest.raises(ValueError):
        ac.condition_clip("bogus", [], Path("x"), "t")


def test_cache_round_trip(tmp_path):
    feats = np.random.default_rng(0).normal(size=(5, 4)).astype(np.float32)
    meta = {"model": "m", "alpha": None, "protocol_hash": "abc", "condition": "single", "ms_per_frame": 1.5}
    path = ac.cache_file(tmp_path, "m", "alexandria:all", "single")
    ac.save_feature_cache(path, feats, [2, 3], ["a/1", "b/2"], meta)
    hit = ac.load_feature_cache(path, {"model": "m", "protocol_hash": "abc", "alpha": None}, ["a/1", "b/2"])
    assert hit is not None
    np.testing.assert_array_equal(hit["feats"], feats)
    assert hit["counts"] == [2, 3] and hit["track_ids"] == ["a/1", "b/2"] and hit["meta"]["ms_per_frame"] == 1.5
    assert ac.load_feature_cache(path, {"protocol_hash": "other"}) is None
    assert ac.load_feature_cache(path, None, ["a/1", "c/3"]) is None
    assert ac.load_feature_cache(tmp_path / "missing.npz") is None
    assert not list(path.parent.glob("*.tmp.npz"))


def test_protocol_hash_stable():
    assert ac.protocol_hash({"version": "v", "description": "a"}) == ac.protocol_hash({"version": "v", "description": "b"})
    assert ac.protocol_hash({"version": "v"}) != ac.protocol_hash({"version": "w"})


def test_motion_label_csv_schema():
    path = ac.MOTION_LABELS_PATH
    assert path.is_file(), "data/analysis/action_motion_labels.csv is missing"
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        assert tuple(reader.fieldnames) == ac.MOTION_FIELDS
        rows = list(reader)
    assert rows
    for r in rows:
        assert r["dataset"] in ("alexandria", "groot")
        assert r["needs_motion"] in ac.MOTION_VALUES
        assert r["reason"].strip()
        assert r["status"] == ac.MOTION_RULE_VERSION
        assert r["single_frame_cue"] in ("strong", "partial", "weak", "")
        assert r["action"] == ac.action_key(r["action"])
    keys = [(r["dataset"], r["action"]) for r in rows]
    assert len(keys) == len(set(keys))
    alex = {r["action"] for r in rows if r["dataset"] == "alexandria"}
    with (ROOT / "data" / "alexandria" / "captions.csv").open(encoding="utf-8") as fh:
        classes = {ac.action_key(r["action_class"]) for r in csv.DictReader(fh)} - {"", "none", "other"}
    assert classes <= alex
    labels = ac.load_motion_labels()
    assert len(labels) == len(rows)


def test_draft_motion_rules():
    assert ac.draft_motion_label("drinking")[0] == "no"
    assert ac.draft_motion_label("person standing on the sidewalk")[0] == "no"  # 'sidewalk' is not 'walk'
    assert ac.draft_motion_label("woman crossing street")[0] == "yes"
    assert ac.draft_motion_label("watching fight")[0] == "no"
    assert ac.draft_motion_label("man walking on sidewalk")[0] == "yes"
    assert ac.draft_motion_label("man talking to his cell phone")[0] == "no"  # phone call = object state
    assert ac.draft_motion_label("talking")[0] == "yes"
    assert ac.draft_motion_label("man standing and using phone")[0] == "no"
    assert ac.draft_motion_label("man using cell phone while walking")[0] == "yes"  # any dynamic verb wins
    assert ac.draft_motion_label("a person on the street")[0] == "unclear"
    assert ac.draft_motion_label("woman walking on sidewalk while talking on cell phone")[0] == "yes"
    assert ac.motion_label("man walking on the crosswalk")[:2] == ("yes", "strong")  # walking, not crossing


def test_motion_csv_matches_rule_v1():
    for (dataset, action), row in ac.load_motion_rows().items():
        label, cue, _ = ac.motion_label(action)
        assert (row["needs_motion"], row["single_frame_cue"]) == (label, cue), (dataset, action)


def test_order_invariance_check():
    f = np.random.default_rng(1).normal(size=(6, 4)).astype(np.float32)
    feats = {"ordered8": f, "shuffled8": f.copy(), "reversed8": f.copy(), "single": f[:, ::-1].copy(),
             "repeat8": f[:, ::-1].copy()}
    m = {c: {"v2": 50.0} for c in feats}
    ok = ac.order_invariance_check("pe_core_s16", feats, m)
    assert ok["order_invariant_expected"] and ok["passed"] is True
    bad = dict(feats, shuffled8=f + 1.0)
    assert ac.order_invariance_check("pe_core_s16", bad, m)["passed"] is False
    vid = ac.order_invariance_check("internvideo2", bad, m)
    assert vid["order_invariant_expected"] is False and vid["passed"] is None


def test_export_paired_view(tmp_path):
    import eval_analysis as ea

    d = tmp_path / "analysis" / "temporal" / "m"
    d.mkdir(parents=True)
    res = {"dataset": "alexandria:all", "protocol_version": "p", "analysis_version": "a",
           "conditions": {"single": {"ms_per_frame": 1.0}, "ordered8": {"ms_per_frame": 2.0}},
           "results": {"single": {"v2": {"query_max": {"tracklet": {"R1": 1.0}}}},
                       "ordered8": {"v2": {"query_max": {"tracklet": {"R1": 2.0}}}}}}
    ranks = {"protocol_version": "p", "first_rank": {c: {"v2": {"query_ids": ["0:a"], "tracklet": [1]}}
                                                     for c in ("single", "ordered8")}}
    (d / "alexandria_all__a1.00.json").write_text(json.dumps(res), encoding="utf-8")
    (d / "alexandria_all__a1.00.ranks.json").write_text(json.dumps(ranks), encoding="utf-8")
    made = ea.export_paired_view(tmp_path / "analysis", tmp_path / "view")
    assert made == {"temporal": {"m": ["m@single", "m@ordered8"]}}
    r = json.loads((tmp_path / "view/temporal/zero_shot/m@single/alexandria_all.ranks.json").read_text())
    assert r["first_rank"]["v2"]["tracklet"] == [1]
    j = json.loads((tmp_path / "view/temporal/zero_shot/m@ordered8/alexandria_all.json").read_text())
    assert j["results"]["v2"]["query_max"]["tracklet"]["R1"] == 2.0 and j["ms_per_frame"] == 2.0


def test_specificity_guard_and_wiring(monkeypatch):
    import eval_analysis as ea

    monkeypatch.setitem(sys.modules, "shawaf_vlm.specificity", None)
    with pytest.raises(RuntimeError, match="specificity.py"):
        ea._import_specificity()

    @dataclass
    class SpecQuery:  # local stub of the shawaf_vlm.specificity API
        uid: str
        dataset: str
        target_track: str
        scheme: str
        level: int
        level_name: str
        text: str

    seen = {}

    def build_specificity(dataset, splits=None):
        qs = [SpecQuery(f"{t}#{lv}", dataset, t, "cumulative", lv, f"L{lv}", f"q {t} {lv}")
              for t in ("a", "b", "c") for lv in (0, 1)]
        pos = {r: {q.uid: [q.target_track] for q in qs} for r in ("strict", "coarse", "lenient")}
        return qs, pos

    def specificity_metrics(scores, queries, positives, gallery_track_ids, target_positives):
        seen.update(shape=scores.shape, targets=target_positives)
        return {"ok": True}

    stub = types.ModuleType("shawaf_vlm.specificity")
    stub.SpecQuery, stub.build_specificity, stub.specificity_metrics = SpecQuery, build_specificity, specificity_metrics
    monkeypatch.setitem(sys.modules, "shawaf_vlm.specificity", stub)

    gallery = [SimpleNamespace(track_id=t, person_id=p) for t, p in (("a", 1), ("b", 1), ("c", 2))]
    eye = np.eye(3, dtype=np.float32)
    text_of = {"a": eye[0], "b": eye[1], "c": eye[2]}

    def gal(dataset, cond, encode=True):
        if cond != "protocol":
            return None
        return {"feats": eye, "counts": [1, 1, 1], "meta": {"source": "cache"}}

    ctx = SimpleNamespace(
        splits=lambda d: SimpleNamespace(gallery=gallery), args=SimpleNamespace(captions_file=None),
        encode_text=lambda texts: np.stack([text_of[t.split()[1]] for t in texts]), cfg={}, gallery=gal,
        pool="query_max", alpha_gl=0.5)
    body, ranks = ea.run_specificity(ctx, "tvpreid:prid")
    assert seen["shape"] == (6, 3)
    assert seen["targets"]["a#0"] == ["a", "b"]  # own tracklet + same person
    assert body["specificity_metrics"]["protocol"] == {"ok": True}
    assert set(ranks["protocol"]) == {"cumulative:0", "cumulative:1"}
    assert ranks["protocol"]["cumulative:0"]["target_tracklet"] == [1, 1, 1]
    assert body["target_metrics"]["protocol"]["cumulative:1"]["target_person"]["R1"] == 100.0


def test_frame_select_conditions_and_config():
    import importlib.util

    spec = importlib.util.spec_from_file_location("eval_analysis_fs", ROOT / "scripts" / "eval_analysis.py")
    ea = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ea)
    cfg = json.loads((ROOT / "configs" / "analysis.json").read_text(encoding="utf-8"))
    conds = ea.frame_select_conditions(cfg)
    assert conds[:3] == ["uniform_4", "quality_4", "diverse_4"]
    assert "uniform_8" in conds and ea.PAIRED_REFERENCE["frame_select"] == "uniform_8"
    assert "frame_select" in ea.EXPERIMENTS and "frame_select" in ea.RUNNERS
    assert ea.frame_select_conditions({}) == [f"{s}_{k}" for k in (4, 8, 16) for s in ("uniform", "quality", "diverse")]

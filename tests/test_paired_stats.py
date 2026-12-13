"""Known-answer tests for shawaf_vlm.paired_stats."""

from __future__ import annotations

import math

import numpy as np
import pytest

from shawaf_vlm import paired_stats as ps


# ------------------------------------------------------------------ McNemar ----
@pytest.mark.parametrize("b,c,expected", [
    (0, 0, 1.0),
    (5, 5, 1.0),
    (0, 5, 2 / 32),            # 2 * (1/2)^5
    (1, 9, 2 * 11 / 1024),     # 2 * (C(10,0)+C(10,1)) / 2^10
    (3, 12, 2 * (1 + 15 + 105 + 455) / 2**15),
])
def test_mcnemar_exact_known_answers(b, c, expected):
    assert ps.mcnemar_exact(b, c) == pytest.approx(expected, rel=1e-12)
    assert ps.mcnemar_exact(c, b) == pytest.approx(expected, rel=1e-12)


def test_mcnemar_matches_scipy():
    stats = pytest.importorskip("scipy.stats")
    for b, c in [(7, 13), (4, 15), (11, 25), (3, 83), (0, 1), (50, 70), (400, 460)]:
        ref = stats.binomtest(min(b, c), b + c, 0.5, alternative="two-sided").pvalue
        assert ps.mcnemar_exact(b, c) == pytest.approx(ref, rel=1e-9, abs=1e-300)


def test_discordant_counts():
    assert ps.discordant_counts([1, 1, 0, 0, 1], [1, 0, 1, 0, 0]) == (2, 1)


# --------------------------------------------------------------------- Holm ----
def test_holm_known_answer_and_order():
    p = [0.01, 0.04, 0.03, 0.005]
    # sorted: 0.005*4=0.02, 0.01*3=0.03, 0.03*2=0.06, 0.04*1=0.04 -> monotone 0.06
    assert ps.holm(p) == pytest.approx([0.03, 0.06, 0.06, 0.02])


def test_holm_caps_monotone_and_nan():
    out = ps.holm([0.5, None, 0.2, float("nan"), 0.9])
    assert math.isnan(out[1]) and math.isnan(out[3])
    assert out[2] == pytest.approx(0.6)            # family size 3
    assert out[0] == pytest.approx(1.0)            # 0.5*2 = 1.0
    assert out[4] == pytest.approx(1.0)
    adj = ps.holm(list(np.linspace(0.001, 0.05, 20)))
    assert all(x <= y for x, y in zip(adj, adj[1:]))


def test_holm_matches_statsmodels_if_available():
    mt = pytest.importorskip("statsmodels.stats.multitest")
    rng = np.random.default_rng(3)
    p = rng.uniform(0, 0.2, 15)
    assert ps.holm(p) == pytest.approx(mt.multipletests(p, method="holm")[1])


# ----------------------------------------------------------- effect sizes ----
def test_cohens_h():
    assert ps.cohens_h(0.5, 0.5) == 0.0
    assert ps.cohens_h(1.0, 0.0) == pytest.approx(math.pi)
    assert ps.cohens_h(0.8, 0.7) == pytest.approx(2 * math.asin(math.sqrt(0.8)) - 2 * math.asin(math.sqrt(0.7)))


def test_discordant_odds_ratio():
    assert ps.discordant_odds_ratio(6, 3)["or"] == pytest.approx(2.0)
    assert ps.discordant_odds_ratio(0, 4)["or"] == pytest.approx(0.5 / 4.5)
    r = ps.discordant_odds_ratio(10, 20)
    if r["low"] is not None:
        assert r["low"] < 0.5 < r["high"]


# ---------------------------------------------------------------- bootstrap ----
def _toy(n=120, seed=0):
    rng = np.random.default_rng(seed)
    a = (rng.uniform(size=n) < 0.7).astype(float)
    b = (rng.uniform(size=n) < 0.6).astype(float)
    clusters = [f"p{i // 3}" for i in range(n)]
    return a, b, clusters


def test_paired_bootstrap_reproducible_and_contains_delta():
    a, b, cl = _toy()
    r1 = ps.paired_bootstrap_diff(a, b, clusters=cl, n_boot=2000, seed=7, scale=100)
    r2 = ps.paired_bootstrap_diff(a, b, clusters=cl, n_boot=2000, seed=7, scale=100)
    r3 = ps.paired_bootstrap_diff(a, b, clusters=cl, n_boot=2000, seed=8, scale=100, return_samples=True)
    assert r1 == r2
    s7 = ps.paired_bootstrap_diff(a, b, clusters=cl, n_boot=2000, seed=7, scale=100, return_samples=True)["samples"]
    assert not np.array_equal(s7, r3["samples"])
    assert r1["delta"] == pytest.approx(100 * (a.mean() - b.mean()))
    assert r1["low"] <= r1["delta"] <= r1["high"]
    assert r1["n_clusters"] == 40 and r1["level"] == "cluster"


def test_bootstrap_identical_models_is_zero():
    a, _, cl = _toy()
    r = ps.paired_bootstrap_diff(a, a, clusters=cl, n_boot=500, seed=0)
    assert r["delta"] == r["low"] == r["high"] == 0.0


def test_singleton_clusters_equal_query_bootstrap():
    a, b, _ = _toy()
    q = ps.paired_bootstrap_diff(a, b, n_boot=1000, seed=1)
    s = ps.paired_bootstrap_diff(a, b, clusters=list(range(a.size)), n_boot=1000, seed=1)
    assert q["low"] == pytest.approx(s["low"]) and q["high"] == pytest.approx(s["high"])


def test_cluster_bootstrap_wider_for_perfectly_clustered_data():
    # each cluster repeats one outcome 4 times: effective n is n/4, so the CI must widen ~2x
    rng = np.random.default_rng(0)
    base_a = (rng.uniform(size=50) < 0.6).astype(float)
    base_b = (rng.uniform(size=50) < 0.5).astype(float)
    a, b = np.repeat(base_a, 4), np.repeat(base_b, 4)
    cl = np.repeat(np.arange(50), 4)
    q = ps.paired_bootstrap_diff(a, b, n_boot=4000, seed=0)
    c = ps.paired_bootstrap_diff(a, b, clusters=cl, n_boot=4000, seed=0)
    assert (c["high"] - c["low"]) > 1.6 * (q["high"] - q["low"])


def test_multi_metric_bootstrap_shape():
    a, b, cl = _toy()
    r = ps.paired_bootstrap_diff(np.stack([a, a], 1), np.stack([b, a], 1), clusters=cl, n_boot=300, seed=0,
                                 return_samples=True)
    assert len(r["delta"]) == 2 and r["samples"].shape == (300, 2)
    assert r["low"][1] == r["high"][1] == 0.0


def test_per_query_metrics_ap_equals_rr():
    m = ps.per_query_metrics([1, 2, 4, 20])
    assert m["R1"].tolist() == [1, 0, 0, 0]
    assert m["R5"].tolist() == [1, 1, 1, 0]
    assert m["RR"].tolist() == pytest.approx([1, 0.5, 0.25, 0.05])


# ----------------------------------------------------------- sign-flip test ----
def test_signflip_reproducible_and_sane():
    a, b, cl = _toy(n=300, seed=2)
    p1 = ps.paired_signflip_test(a, b, clusters=cl, n_perm=2000, seed=5)["p"]
    p2 = ps.paired_signflip_test(a, b, clusters=cl, n_perm=2000, seed=5)["p"]
    assert p1 == p2
    assert ps.paired_signflip_test(a, a, n_perm=500, seed=0)["p"] == 1.0
    strong = ps.paired_signflip_test(np.ones(60), np.zeros(60), n_perm=2000, seed=0)["p"]
    assert strong == pytest.approx(1 / 2001)


def test_signflip_close_to_mcnemar_without_clusters():
    rng = np.random.default_rng(11)
    a = (rng.uniform(size=400) < 0.62).astype(float)
    b = (rng.uniform(size=400) < 0.55).astype(float)
    x, y = ps.discordant_counts(a, b)
    p_perm = ps.paired_signflip_test(a, b, n_perm=20000, seed=0)["p"]
    assert p_perm == pytest.approx(ps.mcnemar_exact(x, y), abs=0.02)


# ----------------------------------------------------------- non-inferiority ----
def test_noninferiority_verdicts():
    rng = np.random.default_rng(0)
    close = rng.normal(-1.0, 1.0, 10000)     # lower 5% ~ -2.6 > -5
    far = rng.normal(-6.0, 1.0, 10000)
    ni = ps.noninferiority(close, 5.0, observed=-1.0)
    assert ni["noninferior"] and ni["equivalent"]
    assert ni["lower_one_sided"] == pytest.approx(-1.0 - 1.645, abs=0.1)
    assert not ps.noninferiority(far, 5.0)["noninferior"]
    wide = rng.normal(0.0, 4.0, 10000)       # lower ~ -6.6
    assert not ps.noninferiority(wide, 5.0)["noninferior"]
    with pytest.raises(ValueError):
        ps.noninferiority(close, 0.0)


# --------------------------------------------------------------- CLI smoke ----
def test_cli_analyse_level_on_synthetic_results(tmp_path):
    import importlib.util
    import json
    from pathlib import Path

    spec = importlib.util.spec_from_file_location(
        "paired_stats_cli", Path(__file__).resolve().parents[1] / "scripts" / "paired_stats.py")
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    rng = np.random.default_rng(0)
    qids = [f"{i}:{1000 + i // 4}_c1_{i:04d}" for i in range(80)]  # rstpreid-style: 20 persons
    for model, p in (("good", 0.7), ("bad", 0.3)):
        ranks = np.where(rng.uniform(size=80) < p, 1, rng.integers(2, 20, 80)).tolist()
        r1 = 100 * float(np.mean(np.asarray(ranks) == 1))
        d = tmp_path / "zero_shot" / model
        d.mkdir(parents=True)
        (d / "rstpreid_test.ranks.json").write_text(json.dumps(
            {"model": model, "pool": "query_max", "protocol_version": "x",
             "first_rank": {"default": {"query_ids": qids, "tracklet": ranks}}}))
        (d / "rstpreid_test.json").write_text(json.dumps(
            {"ms_per_frame": 1.0, "results": {"default": {"query_max": {"tracklet": {
                "R1": r1, "mAP": 0.0, "mean_positives": 5.0}}}}}))
    cfg = cli.load_stats_config(tmp_path / "missing.json") | {"n_boot": 500, "n_perm": 500}
    models = cli.load_dataset(tmp_path, "rstpreid:test", None)
    (t,) = cli.analyse_level("rstpreid:test", models, "default", "tracklet", None, cfg, top_k=2)
    assert t["reference"] == "good" and t["clusters"]["person"]["n"] == 20
    assert not t["map_available"]
    row = t["rows"][0]
    assert row["model"] == "bad" and row["delta"]["R1"] < 0
    assert row["p_mcnemar_holm"] == pytest.approx(row["p_mcnemar"])  # family of one
    again = cli.analyse_level("rstpreid:test", models, "default", "tracklet", None, cfg, top_k=2)[0]
    assert again["rows"][0]["ci"] == row["ci"]

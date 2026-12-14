"""build_leaderboard.py on a synthetic results_public tree (no GPU, no network)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

from shawaf_vlm import protocol

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("build_leaderboard", ROOT / "scripts" / "build_leaderboard.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _write(dirpath: Path, model: str, dataset: str, hits: np.ndarray, *, alpha=None, version=None, ms=2.0):
    proto = protocol.load_protocol()
    caption = "v2" if dataset.startswith("alexandria") else "default"
    r1 = 100.0 * float((hits == 1).mean())
    levels = {"tracklet": {"R1": r1, "R5": 90.0, "mAP": 50.0, "mINP": 40.0, "R1_ci95": [r1 - 5, r1 + 5]}}
    if caption == "v2":
        levels["person"] = {"R1": r1 + 1, "R5": 95.0, "mAP": 55.0, "mINP": 45.0}
    results = {caption: {"query_max": levels}}
    if caption == "v2":
        results["v2_appearance"] = {"query_max": {"tracklet": {"R1": r1 - 10}}}
        results["v2_action"] = {"query_max": {"tracklet": {"R1": 5.0}}}
    name = dataset.replace(":", "_") + (f"__a{alpha:.2f}" if alpha is not None else "")
    dirpath.mkdir(parents=True, exist_ok=True)
    payload = {"model": model, "dataset": dataset, "alpha": alpha, "results": results, "ms_per_frame": ms,
               "s_per_tracklet": 0.03, "peak_mem_mb": 1000.0, "text_ms_per_query": 5.0, "gpu": "Tesla T4",
               "protocol_version": version or proto["version"], "protocol": proto}
    (dirpath / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    ids = [f"{i}:t{i}" for i in range(len(hits))]
    (dirpath / f"{name}.ranks.json").write_text(json.dumps(
        {"first_rank": {caption: {"query_ids": ids, "tracklet": hits.tolist()}}}), encoding="utf-8")


@pytest.fixture()
def tree(tmp_path: Path) -> Path:
    rng = np.random.default_rng(0)
    root = tmp_path / "results_public"
    sets = [*protocol.load_protocol()["datasets"]["ood"]]
    for model, p in (("pe_core_l14", 0.6), ("pe_core_b16", 0.5), ("siglip2_b16", 0.4), ("irra", 0.3)):
        for ds in sets:
            _write(root / "zero_shot" / model, model, ds, np.where(rng.random(200) < p, 1, 3))
    run = root / "pe_core_b16" / "run1"
    for a in protocol.wise_alphas():
        for ds in sets:
            _write(run / "finetuned", "pe_core_b16_ft", ds, np.where(rng.random(200) < 0.5 + 0.2 * a, 1, 3), alpha=a)
    (run / "wise_select.json").write_text(json.dumps({
        "selected_alpha": 0.7, "curve": [{"alpha": a, "mean_val_r1": 50 + a} for a in protocol.wise_alphas()],
        "protocol_version": protocol.protocol_version()}), encoding="utf-8")
    return root


def test_leaderboard_builds_every_derived_table(tree: Path, tmp_path: Path) -> None:
    mod = _load()
    store = mod.Store(tree)
    lb = mod.build(store, {})
    assert lb["protocol_version"] == protocol.protocol_version()
    assert lb["zero_shot"]["alexandria:all"][0]["model"] == "pe_core_l14"
    assert [c["model"] for c in lb["family_selection"]["top3"]][:2] == ["pe_core_l14", "siglip2_b16"]
    effect = lb["effect_of_finetuning"][0]
    assert effect["selected_alpha"] == 0.5 and effect["val_alpha"] == 0.7  # fixed shipped alpha; val pick = ablation
    assert [r["stage"] for r in effect["rows"]][:4] == ["zero-shot", "fine-tuned (alpha 1)", "WiSE alpha 0.5 (shipped, fixed)",
                                                       "WiSE alpha 0.7 (val-selected, ablation)"]
    assert lb["paired"] and all(0.0 <= p["p_mcnemar"] <= 1.0 for p in lb["paired"])
    assert {p["b"] for p in lb["paired"]} == {"zero-shot base", "frozen PE-L/14"}
    assert lb["action_gap"][0]["alexandria v2_action"] == 5.0
    assert mod.markdown(lb).startswith("# Leaderboard")

    site = json.loads((ROOT / "docs" / "site" / "data.json").read_text(encoding="utf-8"))
    tables = mod.site_tables(lb, store, {}, site["tables"])
    assert tables["wise"]["rows"][0][0] == 0.0 and len(tables["wise"]["rows"]) == 11
    assert tables["wise_curves"]["rows"][0][1]["selected_alpha"] == 0.5
    assert tables["wise_curves"]["rows"][0][1]["val_alpha"] == 0.7
    assert all(v is None for r in tables["tokens"]["rows"] for v in r[1:])
    assert tables["alexandria_zero_shot"]["rows"][0][0]


def test_leaderboard_refuses_mixed_protocol_versions(tree: Path) -> None:
    mod = _load()
    _write(tree / "zero_shot" / "xclip", "xclip", "alexandria:all", np.ones(10, dtype=int), version="old-protocol")
    with pytest.raises(SystemExit, match="mix protocol versions"):
        mod.build(mod.Store(tree), {})


def test_mcnemar_exact_matches_binomial() -> None:
    mod = _load()
    assert mod.mcnemar_exact(0, 0) == 1.0
    assert mod.mcnemar_exact(10, 0) == pytest.approx(2 / 2**10)
    assert mod.mcnemar_exact(5, 5) == pytest.approx(1.0)


def test_generated_notebooks_follow_the_rules() -> None:
    for name, extra in (("zero_shot_all_kaggle.ipynb", "paper_zero_shot"),
                        ("finetune_families_kaggle.ipynb", "select_wise_alpha.py")):
        nb = json.loads((ROOT / "notebooks" / name).read_text(encoding="utf-8"))
        src = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
        compile(src, name, "exec")
        assert 'REPO_BRANCH = "main"' in src
        assert 'RESULTS_BRANCH = "kaggle-results"' in src
        assert "credential.helper=" in src and "assert RESULTS_BRANCH != \"main\"" in src
        assert "print(GITHUB_TOKEN" not in src
        assert "caption_v1" not in src and "--captions v1" not in src
        assert extra in src
    ft = json.loads((ROOT / "notebooks" / "finetune_families_kaggle.ipynb").read_text(encoding="utf-8"))
    src = "\n".join("".join(c["source"]) for c in ft["cells"])
    for family in ("pe_core_b16", "internvideo2", "mobileclip2_b"):
        assert f'"{family}"' in src
    assert "siglip2" not in src

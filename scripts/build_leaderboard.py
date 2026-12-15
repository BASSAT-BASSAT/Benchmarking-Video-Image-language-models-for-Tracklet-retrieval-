#!/usr/bin/env python3
"""Build every derived number from the Kaggle notebooks' pushed results.

Input: ``results_public/**`` (``--fetch`` pulls it from the ``kaggle-results`` branch):

- ``zero_shot/<model>/<dataset>.json`` (+ ``.ranks.json``) from ``zero_shot_all_kaggle.ipynb``
- ``<family>/<run_id>/`` from ``finetune_families_kaggle.ipynb``: ``training.json``,
  ``wise_select.json``, ``zero_shot_base/``, ``finetuned/<dataset>__a<alpha>.json``,
  ``compression/`` (``deploy_cost.json``, ``*__int8fq.json``), ``prune/`` (``scan.json``,
  ``*__prune.json``)

Refuses to mix protocol versions. Computes: zero-shot leaderboard per dataset; the
top-3 family rule; effect of fine-tuning (zero-shot vs fine-tuned alpha=1 vs WiSE at
the val-selected alpha, with deltas); alpha curves; action gap; paired bootstrap CIs
and exact McNemar tests (each FT/WiSE model vs its zero-shot base and vs frozen
PE-L/14); Pareto data; deploy cost, compression and pruning tables.

Writes ``docs/leaderboard.md`` + ``docs/leaderboard.json``. With ``--write-site`` it also
rewrites the tables in ``docs/site/data.json`` (every number from this chain; anything
the chain does not produce is null) so ``python docs/site/build.py`` regenerates the site.

    python scripts/build_leaderboard.py --fetch --write-site
"""

from __future__ import annotations

import argparse
import datetime
import io
import json
import math
import subprocess
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import protocol  # noqa: E402

RESULTS_BRANCH = "kaggle-results"
FROZEN_REFERENCE = "pe_core_l14"
FAMILY_PREFIXES = (
    ("pe_core", "Perception Encoder (PE-Core)"), ("siglip2", "SigLIP 2"), ("mobileclip2", "MobileCLIP2"),
    ("internvideo2", "InternVideo2"), ("openai_clip", "OpenAI CLIP"), ("eva02", "EVA02-CLIP"),
    ("dfn_clip", "DFN-CLIP"), ("irra", "IRRA"), ("xclip", "X-CLIP"), ("languagebind", "LanguageBind"),
    ("jina_clip", "Jina CLIP v2"), ("qwen3_vl", "Qwen3-VL-Embedding"), ("gme_", "GME"),
    ("embeddinggemma2", "EmbeddingGemma 2"),
)
FAMILY_LABEL = {"pe_core_b16": "PE-B/16", "internvideo2": "InternVideo2 CLIP-S", "mobileclip2_b": "MobileCLIP2-B", "siglip2_b16": "SigLIP2-B/16",
                "pe_core_l14": "PE-L/14"}
DS_LABEL = {"alexandria:all": "Alexandria", "groot:appearance": "GroOT appearance", "groot:action": "GroOT action",
            "groot:combined": "GroOT combined", "rstpreid:test": "RSTPReid test", "tvpreid:prid": "TVPReid PRID",
            "tvpreid:ilids": "TVPReid iLIDS", "tvpreid:duke": "TVPReid Duke", "icfg_pedes:test": "ICFG-PEDES test",
            "activitynet:paragraph": "ActivityNet paragraph (general video)"}


def family_of(model: str) -> str:
    for prefix, name in FAMILY_PREFIXES:
        if model.startswith(prefix):
            return name
    return model


def label_of(model: str) -> str:
    if model in FAMILY_LABEL:
        return FAMILY_LABEL[model]
    try:
        from shawaf_vlm.models.registry import all_specs

        return all_specs()[model].label
    except Exception:
        return model


# ------------------------------------------------------------------ loading ----
def fetch(dest: Path) -> None:
    """Replace ``dest`` contents with ``results_public/`` from the kaggle-results branch (public read)."""

    subprocess.check_call(["git", "-C", str(ROOT), "fetch", "--depth", "1", "origin",
                           f"+refs/heads/{RESULTS_BRANCH}:refs/remotes/origin/{RESULTS_BRANCH}"])
    blob = subprocess.check_output(["git", "-C", str(ROOT), "archive", "--format=tar",
                                    f"origin/{RESULTS_BRANCH}", "results_public"])
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        tar.extractall(dest.parent, filter="data") if sys.version_info >= (3, 12) else tar.extractall(dest.parent)
    print(f"fetched {RESULTS_BRANCH}:results_public -> {dest}")


class Store:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.zero_shot: dict[str, dict[str, dict]] = defaultdict(dict)  # model -> dataset -> payload
        self.runs: dict[str, dict[str, dict]] = defaultdict(dict)  # family -> run_id -> record
        self.versions: dict[str, list[str]] = defaultdict(list)
        self._load()

    def _read(self, path: Path) -> dict:
        data = json.loads(path.read_text(encoding="utf-8"))
        version = data.get("protocol_version")
        if version:
            self.versions[version].append(str(path.relative_to(self.root)))
        return data

    def _load(self) -> None:
        for path in sorted((self.root / "zero_shot").glob("*/*.json")):
            if path.name.endswith(".ranks.json"):
                continue
            d = self._read(path)
            if "results" in d and not d.get("variant"):
                self.zero_shot[path.parent.name][d["dataset"]] = {**d, "_path": path}
        for fam_dir in sorted(p for p in self.root.iterdir() if p.is_dir() and p.name != "zero_shot"):
            for run_dir in sorted(p for p in fam_dir.iterdir() if p.is_dir()):
                rec: dict = {"dir": run_dir, "base": {}, "ft": defaultdict(dict), "int8": {}, "prune": {},
                             "engines": defaultdict(dict)}
                for name in ("training", "wise_select"):
                    f = run_dir / f"{name}.json"
                    if f.is_file():
                        rec[name] = self._read(f)
                for sub, key in (("zero_shot_base", "base"), ("finetuned", "ft"), ("compression", "int8"),
                                 ("prune", "prune")):
                    for f in sorted((run_dir / sub).glob("*.json")):
                        if f.name.endswith(".ranks.json"):
                            continue
                        d = self._read(f)
                        if "results" not in d:
                            rec[f.stem] = d  # deploy_cost.json, scan.json
                            continue
                        d["_path"] = f
                        if key == "ft":
                            rec["ft"][round(float(d["alpha"]), 2)][d["dataset"]] = d
                        elif key == "int8" and d.get("variant") not in (None, "int8fq"):
                            # deployed-engine accuracy (eval_protocol --ort-vision): trt_fp16, trt_int8, ...
                            rec["engines"][d["variant"]][d["dataset"]] = d
                        else:
                            rec[key][d["dataset"]] = d
                self.runs[fam_dir.name][run_dir.name] = rec

    def check_versions(self) -> str | None:
        if len(self.versions) > 1:
            lines = [f"  {v}: {len(files)} file(s), e.g. {files[0]}" for v, files in self.versions.items()]
            raise SystemExit("refusing to mix protocol versions:\n" + "\n".join(lines))
        return next(iter(self.versions), None)

    def latest_run(self, family: str, pinned: dict[str, str]) -> dict | None:
        runs = self.runs.get(family) or {}
        if not runs:
            return None
        run_id = pinned.get(family) or sorted(runs)[-1]
        return {**runs[run_id], "run_id": run_id}


# ------------------------------------------------------------------ metrics ----
def head(d: dict | None, level: str = "tracklet", caption: str | None = None) -> dict | None:
    if not d:
        return None
    res = d["results"]
    key = caption or ("v2" if "v2" in res else "default")
    if key not in res:
        return None
    pool = d.get("protocol", {}).get("pool", "query_max")
    return res[key][pool].get(level)


def r1(d, level="tracklet", caption=None):
    m = head(d, level, caption)
    return None if m is None else round(m["R1"], 2)


def metric(d, name, level="tracklet", caption=None, nd=2):
    m = head(d, level, caption)
    if m is None or m.get(name) is None:
        return None
    v = m[name]
    return [round(x, 1) for x in v] if isinstance(v, list) else round(v, nd)


def ranks(d: dict | None, caption: str | None = None, level: str = "tracklet"):
    if not d:
        return None
    path = d["_path"].with_name(d["_path"].stem + ".ranks.json")
    if not path.is_file():
        return None
    fr = json.loads(path.read_text(encoding="utf-8"))["first_rank"]
    key = caption or ("v2" if "v2" in fr else "default")
    if key not in fr or level not in fr[key]:
        return None
    return fr[key]["query_ids"], np.asarray(fr[key][level])


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    if n == 0:
        return 1.0
    try:
        from scipy.stats import binomtest

        return float(binomtest(min(b, c), n, 0.5, alternative="two-sided").pvalue)
    except Exception:
        k = min(b, c)
        tail = sum(math.comb(n, i) for i in range(k + 1))
        return min(1.0, 2.0 * tail / 2**n)


def paired_test(a: dict, b: dict, resamples: int, seed: int) -> dict | None:
    ra, rb = ranks(a), ranks(b)
    if ra is None or rb is None or ra[0] != rb[0]:
        return None
    ha = (ra[1] == 1).astype(np.float64)
    hb = (rb[1] == 1).astype(np.float64)
    n = len(ha)
    rng = np.random.default_rng(seed)
    diff = ha - hb
    boots = []
    for start in range(0, resamples, 200):
        idx = rng.integers(0, n, (min(200, resamples - start), n))
        boots.append(diff[idx].mean(axis=1))
    boots = np.concatenate(boots) * 100.0
    only_a, only_b = int(((ha == 1) & (hb == 0)).sum()), int(((ha == 0) & (hb == 1)).sum())
    return {"r1_a": round(100 * ha.mean(), 2), "r1_b": round(100 * hb.mean(), 2),
            "delta": round(100 * diff.mean(), 2),
            "ci95": [round(float(np.percentile(boots, 2.5)), 2), round(float(np.percentile(boots, 97.5)), 2)],
            "a_only": only_a, "b_only": only_b, "p_mcnemar": mcnemar_exact(only_a, only_b), "n": n}


def mean_or_none(values):
    vals = [v for v in values if v is not None]
    return round(sum(vals) / len(vals), 2) if vals and len(vals) == len(values) else None


# ------------------------------------------------------------------- tables ----
def build(store: Store, pinned: dict[str, str]) -> dict:
    proto = protocol.load_protocol()
    version = store.check_versions()
    if version and version != proto["version"]:
        raise SystemExit(f"results are {version} but configs/protocol.json is {proto['version']}")
    sets = proto["datasets"]
    ood, ind, gen = list(sets["ood"]), list(sets["in_domain"]), list(sets.get("general_video", []))
    all_sets = ood + ind + gen
    boot = proto.get("bootstrap", {"resamples": 2000, "seed": 0})
    zs = store.zero_shot
    out: dict = {"protocol_version": version, "protocol": proto["version"], "generated": datetime.date.today().isoformat()}

    # zero-shot leaderboard per dataset
    lb = {}
    for ds in all_sets:
        rows = []
        for model, by_ds in zs.items():
            d = by_ds.get(ds)
            if not d:
                continue
            rows.append({"model": model, "label": label_of(model), "R1": r1(d), "R1_ci95": metric(d, "R1_ci95"),
                         **{k: metric(d, k) for k in ("R5", "R10", "R20", "mAP", "mINP", "MRR", "nDCG5", "nDCG10")},
                         "person_R1": r1(d, "person"), "ms_per_frame": d.get("ms_per_frame"),
                         "s_per_tracklet": d.get("s_per_tracklet"), "text_ms_per_query": d.get("text_ms_per_query"),
                         "peak_mem_mb": d.get("peak_mem_mb"), "model_load_s": d.get("model_load_s"), "gpu": d.get("gpu")})
        lb[ds] = sorted(rows, key=lambda r: -(r["R1"] or -1))
    out["zero_shot"] = lb

    # top-3 family rule (protocol fine_tune_selection_rule)
    rule = proto["fine_tune_selection_rule"]
    cands = []
    for model, by_ds in zs.items():
        alex = by_ds.get("alexandria:all") or next(iter(by_ds.values()))
        ms = alex.get("ms_per_frame")
        score = mean_or_none([r1(by_ds.get(ds)) for ds in ood])
        cands.append({"model": model, "family": family_of(model), "ood_mean_r1": score, "ms_per_frame": ms,
                      "gpu": alex.get("gpu"), "eligible": score is not None and ms is not None
                      and ms <= rule["max_ms_per_frame"]})
    best = {}
    for c in sorted(cands, key=lambda c: -(c["ood_mean_r1"] or -1)):
        if c["eligible"] and c["family"] not in best:
            best[c["family"]] = c
    out["family_selection"] = {"rule": rule, "candidates": cands, "top3": list(best.values())[:3]}

    # fine-tuned families
    effect, curves, paired, action_gap, runs_out = [], [], [], [], {}
    for family in sorted(store.runs):
        run = store.latest_run(family, pinned)
        if run is None or not any(run["ft"].values()):  # e.g. analysis/ or a temporal-head run: not a fine-tuned family
            continue
        base = run["base"] or zs.get(family, {})
        sel = round(float(proto["wise_ft"]["shipped_alpha"]), 2)
        val_sel = (run.get("wise_select") or {}).get("selected_alpha")
        val_sel = None if val_sel is None else round(float(val_sel), 2)
        ft1 = run["ft"].get(1.0, {})
        wsel = run["ft"].get(sel, {})
        stages = [("zero-shot", base), ("fine-tuned (alpha 1)", ft1), (f"WiSE alpha {sel:g} (shipped, fixed)", wsel)]
        if val_sel is not None and val_sel not in (sel, 1.0):
            stages.append((f"WiSE alpha {val_sel:g} (val-selected, ablation)", run["ft"].get(val_sel, {})))
        rows = []
        for stage, src in stages:
            rows.append({"stage": stage, **{ds: r1(src.get(ds)) for ds in all_sets}})
        for stage, src in stages[1:]:
            rows.append({"stage": f"delta {stage.split(' (')[0]} vs zero-shot",
                         **{ds: (None if r1(src.get(ds)) is None or r1(base.get(ds)) is None
                                 else round(r1(src.get(ds)) - r1(base.get(ds)), 2)) for ds in all_sets}})
        effect.append({"family": family, "run_id": run["run_id"], "selected_alpha": sel, "val_alpha": val_sel,
                       "rows": rows})
        curve = {"val": [[r["alpha"], r["mean_val_r1"]] for r in (run.get("wise_select") or {}).get("curve", [])]}
        for ds in all_sets:
            pts = [[a, r1(run["ft"][a].get(ds))] for a in sorted(run["ft"])]
            if any(v is not None for _, v in pts):
                curve[ds] = pts
        curves.append({"family": family, "selected_alpha": sel, "val_alpha": val_sel, "points": curve,
                       "selection_rule": proto["wise_ft"]["shipped_rule"]})
        for stage, src in stages[:3]:
            d = src.get("alexandria:all")
            action_gap.append({"family": family, "stage": stage,
                               **{f"alexandria {c}": r1(d, caption=c) for c in ("v2", "v2_appearance", "v2_action")},
                               **{DS_LABEL[g]: r1(src.get(g)) for g in ("groot:appearance", "groot:action", "groot:combined")}})
        comps = [("fine-tuned (alpha 1)", ft1, "zero-shot base", base)]
        if wsel:
            comps += [(f"WiSE {sel:g}", wsel, "zero-shot base", base),
                      (f"WiSE {sel:g}", wsel, "frozen PE-L/14", zs.get(FROZEN_REFERENCE, {}))]
        comps.append(("fine-tuned (alpha 1)", ft1, "frozen PE-L/14", zs.get(FROZEN_REFERENCE, {})))
        for an, a, bn, b in comps:
            for ds in all_sets:
                t = paired_test(a.get(ds), b.get(ds), int(boot["resamples"]), int(boot["seed"]))
                if t:
                    paired.append({"family": family, "a": f"{FAMILY_LABEL.get(family, family)} {an}", "b": bn,
                                   "dataset": ds, **t})
        runs_out[family] = {"run_id": run["run_id"], "selected_alpha": sel, "val_alpha": val_sel, "training": run.get("training"),
                            "deploy_cost": run.get("deploy_cost"), "prune_scan": run.get("scan"),
                            "int8": {ds: {"fp16_r1": r1(wsel.get(ds) or ft1.get(ds)), "int8_r1": r1(d),
                                          "fp16_map": metric(wsel.get(ds) or ft1.get(ds), "mAP"),
                                          "int8_map": metric(d, "mAP")} for ds, d in run["int8"].items()},
                            "prune": {ds: {"r1": r1(d), "ft_r1": r1(ft1.get(ds)), "ms_per_frame": d.get("ms_per_frame"),
                                           "dropped": d.get("compression")} for ds, d in run["prune"].items()},
                            "engines": {v: {ds: {"r1": r1(d), "mAP": metric(d, "mAP")} for ds, d in by_ds.items()}
                                        for v, by_ds in run["engines"].items()},
                            "shipped_r1": {ds: r1(wsel.get(ds) or ft1.get(ds)) for ds in all_sets}}
    out.update(effect_of_finetuning=effect, wise_curves=curves, paired=paired, action_gap=action_gap, runs=runs_out)

    # Pareto: Alexandria R1 vs ms/frame
    pareto = []
    for model, by_ds in zs.items():
        d = by_ds.get("alexandria:all")
        if d:
            pareto.append({"m": label_of(model), "ms": d.get("ms_per_frame"), "r1": r1(d), "k": "zs", "gpu": d.get("gpu")})
    for family, info in runs_out.items():
        run = store.latest_run(family, pinned)
        for a, k, name in ((1.0, "ft", "fine-tuned"), (info["selected_alpha"], "ship", f"+ WiSE {info['selected_alpha']}")):
            d = run["ft"].get(a, {}).get("alexandria:all") if a is not None else None
            if d:
                pareto.append({"m": f"{FAMILY_LABEL.get(family, family)} {name}", "ms": d.get("ms_per_frame"),
                               "r1": r1(d), "k": k, "gpu": d.get("gpu")})
    out["pareto"] = pareto
    return out


# -------------------------------------------------------------- site tables ----
def site_tables(lb: dict, store: Store, pinned: dict[str, str], old: dict) -> dict:
    """data.json tables, same column layout as before; every number from the chain or null."""

    proto = lb["protocol"]
    src = "scripts/build_leaderboard.py <- results_public (kaggle-results)"
    zs = store.zero_shot
    T = {}

    def tab(name, columns, rows, note=None):
        T[name] = {"protocol": proto, "source": src, "columns": columns, "rows": rows}
        if note:
            T[name]["note"] = note

    def zrow(model, ds):
        return zs.get(model, {}).get(ds)

    models = sorted(zs, key=lambda m: -(r1(zrow(m, "alexandria:all")) or -1))
    pair = lambda d: None if r1(d) is None else [r1(d), metric(d, "mAP")]  # noqa: E731
    tab("tvpreid", ["model", "prid [R1, mAP]", "ilids [R1, mAP]", "duke [R1, mAP]"],
        [[label_of(m)] + [pair(zrow(m, f"tvpreid:{s}")) for s in ("prid", "ilids", "duke")] for m in models
         if all(zrow(m, f"tvpreid:{s}") for s in ("prid", "ilids", "duke"))])
    tab("rstpreid", ["model", "[R1, mAP]"], [[label_of(m), pair(zrow(m, "rstpreid:test"))] for m in models])
    tab("groot", ["model", "appearance R1", "action R1", "combined R1"],
        [[label_of(m)] + [r1(zrow(m, f"groot:{c}")) for c in ("appearance", "action", "combined")] for m in models])
    tab("activitynet", ["model", "paragraph [R1, mAP]", "sentence [R1, mAP]", "mean R1"],
        [[label_of(m), pair(zrow(m, "activitynet:paragraph")), None, r1(zrow(m, "activitynet:paragraph"))]
         for m in models if zrow(m, "activitynet:paragraph")],
        "general video; protocol evaluates paragraph queries only (mean R1 = paragraph R1)")
    tab("t4_ms_per_clip", ["model", "ms per 8-frame clip (Kaggle T4)"],
        [[label_of(m), round(8 * zrow(m, "alexandria:all")["ms_per_frame"], 2)] for m in models
         if zrow(m, "alexandria:all") and "T4" in str(zrow(m, "alexandria:all").get("gpu"))])
    alex_rows = []
    for m in models:
        d = zrow(m, "alexandria:all")
        if not d or d.get("peak_mem_mb") is None:
            continue
        ci = metric(d, "R1_ci95")
        alex_rows.append([label_of(m), f"letterbox, {d['protocol']['gallery']['max_frames']} frames, {d['gpu']}",
                          r1(d), f"[{ci[0]}, {ci[1]}]" if ci else None, metric(d, "R5"), metric(d, "mAP"),
                          metric(d, "mINP"), r1(d, "person"), metric(d, "R5", "person"), metric(d, "mAP", "person"),
                          d.get("ms_per_frame"), d.get("s_per_tracklet"), d.get("peak_mem_mb")])
    tab("alexandria_zero_shot", ["model", "setting", "R1", "R1 95% CI", "R5", "mAP", "mINP", "person R1", "person R5",
                                 "person mAP", "ms/frame", "s/person", "peak MB"], alex_rows,
        "s/person = gallery encode seconds per tracklet (one person per Alexandria tracklet)")

    cols = ["alexandria:all", "groot:combined", "rstpreid:test", "tvpreid:prid", "tvpreid:ilids", "tvpreid:duke"]
    eff = []
    for e in lb["effect_of_finetuning"]:
        for row in e["rows"]:
            eff.append([FAMILY_LABEL.get(e["family"], e["family"]), row["stage"]] + [row.get(c) for c in cols])
    tab("effect_of_finetuning", ["family", "stage", "OOD Alexandria R1", "OOD GroOT combined R1",
                                 "in-domain RSTPReid test R1", "in-domain TVPReid PRID R1", "in-domain TVPReid iLIDS R1",
                                 "in-domain TVPReid Duke R1"], eff)

    ship_family, ship_score = pick_ship(lb)
    ship = store.latest_run(ship_family, pinned) if ship_family else None
    sel = lb["runs"][ship_family]["selected_alpha"] if ship_family else None
    shipped = ship["ft"].get(sel, {}) if ship else {}
    idood = []
    for split, dss in (("Held-out", ["alexandria:all", "groot:combined"]),
                       ("In-domain", ["rstpreid:test", "tvpreid:prid", "tvpreid:ilids", "tvpreid:duke", "icfg_pedes:test"])):
        for ds in dss:
            d = shipped.get(ds)
            idood.append([split, DS_LABEL[ds], r1(d), metric(d, "mAP"), d.get("ms_per_frame") if d else None])
    tab("id_ood", ["split", "dataset", "R1", "mAP", "ms/frame"], idood,
        f"shipped model: {ship_family} WiSE alpha {sel} (val-selected)" if ship_family else "no fine-tune run yet")

    prow = []
    for p in lb["paired"]:
        if p["dataset"] not in ("alexandria:all", "groot:combined"):
            continue
        prow.append([f"{p['a']} vs {p['b']}", DS_LABEL[p["dataset"]], p["r1_a"], p["r1_b"],
                     f"{p['delta']:+.1f} [{p['ci95'][0]:.1f}, {p['ci95'][1]:.1f}]", f"{p['a_only']} / {p['b_only']}",
                     f"{p['p_mcnemar']:.3g}"])
    tab("paired", ["comparison", "data", "R1 A", "R1 B", "delta [95% CI]", "A-only / B-only", "p (exact McNemar)"], prow,
        f"paired bootstrap {protocol.load_protocol()['bootstrap']['resamples']} resamples; exact McNemar")

    wise_rows = []
    if ship:
        for a in sorted(ship["ft"]):
            ad, gd = ship["ft"][a].get("alexandria:all"), ship["ft"][a].get("groot:combined")
            wise_rows.append([a, r1(ad), metric(ad, "R5"), metric(ad, "mAP"), r1(gd), metric(gd, "R5"), metric(gd, "mAP")])
    tab("wise", ["alpha", "alex R1", "alex R5", "alex mAP", "groot R1", "groot R5", "groot mAP"], wise_rows,
        f"{ship_family}; shipped alpha {sel} (fixed)" if ship_family else None)

    T["wise_curves"] = {"protocol": proto, "source": src, "columns": old.get("wise_curves", {}).get("columns"),
                        "rows": [[FAMILY_LABEL.get(c["family"], c["family"]),
                                  {"protocol": proto, "selection_rule": "fixed 0.5 for every family (val-selected alpha shown as ablation)",
                                   "selected_alpha": c["selected_alpha"], "val_alpha": c.get("val_alpha"),
                                   "points": {DS_LABEL.get(k, k): v for k, v in c["points"].items()
                                              if k in ("alexandria:all", "groot:combined", "val")}}]
                                 for c in lb["wise_curves"]]}

    # caption tables: Alexandria audited captions, chain numbers only
    def alex(d, lvl):
        return r1(d, lvl), metric(d, "R5", lvl)

    four = [("Frozen PE-L/14", zrow(FROZEN_REFERENCE, "alexandria:all")), ("Frozen PE-B/16", zrow("pe_core_b16", "alexandria:all"))]
    if ship:
        four += [(f"Fine-tuned {FAMILY_LABEL.get(ship_family, ship_family)}", ship["ft"].get(1.0, {}).get("alexandria:all")),
                 (f"Fine-tuned + WiSE {sel}", shipped.get("alexandria:all"))]
    tab("caption_audit", ["model", "tracklet R1", "tracklet R5", "person R1", "person R5"],
        [[n, *alex(d, "tracklet"), *alex(d, "person")] for n, d in four])
    full = []
    for n, d in four:
        for lvl in ("tracklet", "person"):
            ci = metric(d, "R1_ci95", lvl)
            full.append([n, lvl, r1(d, lvl), f"[{ci[0]}, {ci[1]}]" if ci else None, metric(d, "R5", lvl),
                         metric(d, "mAP", lvl), metric(d, "mINP", lvl)])
    tab("caption_full", ["model", "level", "R1", "R1 95% CI", "R5", "mAP", "mINP"], full)

    dep = []
    for m in models:
        d = zrow(m, "alexandria:all")
        if d:
            dep.append([label_of(m), d.get("gpu"), None, d.get("ms_per_frame"), d.get("s_per_tracklet"),
                        d.get("peak_mem_mb"), d.get("text_ms_per_query")])
    for fam, info in lb["runs"].items():
        run = store.latest_run(fam, pinned)
        d = run["ft"].get(info["selected_alpha"], {}).get("alexandria:all") if info["selected_alpha"] is not None else None
        dc = info.get("deploy_cost") or {}
        if d:
            dep.append([f"{FAMILY_LABEL.get(fam, fam)} WiSE {info['selected_alpha']}", d.get("gpu"), dc.get("weights_mb"),
                        d.get("ms_per_frame"), d.get("s_per_tracklet"), d.get("peak_mem_mb"), d.get("text_ms_per_query")])
    tab("deploy", ["model", "gpu", "weights MB", "ms/frame", "s/person", "peak MB", "text query ms"], dep)

    info = lb["runs"].get(ship_family, {}) if ship_family else {}
    q = []
    for ds in ("alexandria:all", "groot:combined"):
        v = (info.get("int8") or {}).get(ds)
        fmt = lambda a, b: None if a is None else f"{a:.2f} / {b:.2f}"  # noqa: E731
        q.append([DS_LABEL[ds], fmt(v["fp16_r1"], v["fp16_map"]) if v else None,
                  fmt(v["int8_r1"], v["int8_map"]) if v else None,
                  f"{v['int8_r1'] - v['fp16_r1']:+.2f}" if v and None not in (v["int8_r1"], v["fp16_r1"]) else None])
    tab("quant", ["dataset", "FP16 R1/mAP", "INT8 R1/mAP", "delta R1"], q, "INT8 = ModelOpt fake-quant (accuracy only)")
    ms = ((info.get("deploy_cost") or {}).get("ms_per_frame")) or {}
    tab("quant_cost", ["cost", "FP16", "INT8"],
        [["ms / frame, PyTorch", ms.get("torch_fp16"), None],
         ["ms / frame, ONNX Runtime CUDA (FP32 graph)", ms.get("ort_cuda_fp32"), None],
         ["ms / frame, TensorRT", ms.get("ort_trt_fp16"), ms.get("ort_trt_int8")]],
        f"vision tower only, {(info.get('deploy_cost') or {}).get('gpu')}")

    # Inference engines of every fine-tuned run (notebook 8): speed, deployed accuracy, query-side cost.
    eng_speed, ret = [], []
    for fam, finfo in lb["runs"].items():
        dc = finfo.get("deploy_cost") or {}
        ms = dc.get("ms_per_frame") or {}
        label = FAMILY_LABEL.get(fam, fam)
        if ms:
            eng_speed.append([label, dc.get("gpu"), ms.get("torch_fp16"), ms.get("torch_fp16_compile"),
                              ms.get("ort_cuda_fp32")])
        r = dc.get("retrieval") or {}
        if r:
            srch = r.get("search") or {}
            g = lambda n, k: (srch.get(str(n)) or {}).get(k)  # noqa: E731
            ret.append([label, r.get("embedding_dim"), (r.get("text_ms_per_query") or {}).get("median"),
                        g(1_000, "gpu_fp16_ms"), g(100_000, "gpu_fp16_ms"), g(1_000_000, "gpu_fp16_ms"),
                        g(1_000_000, "cpu_fp32_ms"), g(1_000_000, "query_total_gpu_ms")])
    tab("engines_speed", ["model", "gpu", "PyTorch FP16", "PyTorch compiled", "ORT CUDA FP32"],
        eng_speed, "ms per frame, vision tower, batch 32, 224 px; ONNX Runtime includes host-device copies")
    tab("retrieval_ft", ["model", "dim", "text ms", "search 1k GPU", "search 100k GPU", "search 1M GPU", "search 1M CPU",
                         "query 1M GPU"], ret, "ms per query, batch 1; exact top-10; GPU FP16, CPU FP32")

    # pruning was run on one family (PE-B); use whichever run has a scan, not the shipped family
    pfam = next((f for f, v in lb["runs"].items() if v.get("prune_scan")), ship_family)
    info = lb["runs"].get(pfam, {}) if pfam else {}
    scan = (info.get("prune_scan") or {}) if info else {}
    towers = scan.get("towers", {})
    cut = scan.get("selected_cut", {})
    pr = []
    pruned = info.get("prune") or {}
    if cut:
        pr.append([f"vision -{len(cut.get('vision', []))} {cut.get('vision', [])}, text -{len(cut.get('text', []))} "
                   f"{cut.get('text', [])}",
                   f"{(pruned.get('alexandria:all') or {}).get('ms_per_frame')} ms/frame vs "
                   f"{(info.get('deploy_cost') or {}).get('ms_per_frame', {}).get('torch_fp16')} (vision only, unpruned)",
                   (pruned.get("alexandria:all") or {}).get("r1"), (pruned.get("groot:combined") or {}).get("r1"),
                   scan.get("rule")])
    tab("prune", ["cut", "cost", "alex R1", "groot R1", "keep"], pr)
    T["scan_vision"] = {"protocol": proto, "source": src, "columns": ["val R1 after skipping block i"],
                        "rows": [round(r["r1"], 1) for r in towers.get("vision", {}).get("single_skip", [])]}
    T["scan_text"] = {"protocol": proto, "source": src, "columns": ["val R1 after skipping block i"],
                      "rows": [round(r["r1"], 1) for r in towers.get("text", {}).get("single_skip", [])]}
    T["cut_vision"] = {"protocol": proto, "source": src, "columns": ["block index"], "rows": cut.get("vision", [])}
    T["cut_text6"] = {"protocol": proto, "source": src, "columns": ["block index"], "rows": cut.get("text", [])}
    T["pareto"] = {"protocol": proto, "source": src, "columns": old.get("pareto", {}).get("columns"),
                   "rows": [{k: p[k] for k in ("m", "ms", "r1", "k")} for p in lb["pareto"]]}
    # Not produced by the notebooks: keep the layout, null every number.
    for name in ("tokens", "forward", "ft_shapes"):
        rows = old.get(name, {}).get("rows", [])
        T[name] = {**old.get(name, {}), "protocol": "not produced by the notebook chain",
                   "rows": [[r[0]] + [None] * (len(r) - 1) if isinstance(r, list) else r for r in rows]}
    T["family_selection"] = {"protocol": proto, "source": src,
                             "columns": ["family", "best model", "OOD mean R1", "ms/frame", "gpu"],
                             "rows": [[c["family"], label_of(c["model"]), c["ood_mean_r1"], c["ms_per_frame"], c["gpu"]]
                                      for c in lb["family_selection"]["top3"]]}
    return T


def caption_changes() -> list:
    import csv

    counts: dict[str, int] = defaultdict(int)
    with (ROOT / "data" / "alexandria" / "captions.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            counts[row.get("change") or "ok"] += 1
    return [[k, v] for k, v in sorted(counts.items(), key=lambda kv: -kv[1])]


# ----------------------------------------------------------------- markdown ----
def fmt(v, nd=2):
    return "-" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def markdown(lb: dict) -> str:
    out = [f"# Leaderboard ({lb['protocol']})", "",
           "Generated by `scripts/build_leaderboard.py` from the `kaggle-results` branch. Every number below comes "
           "from `notebooks/zero_shot_all_kaggle.ipynb` or `notebooks/finetune_families_kaggle.ipynb` under the frozen "
           "protocol (`docs/protocol.md`). Alexandria uses the audited captions (caption_v2) only. Rank-1 is "
           "tracklet level, `query_max` pooling.", ""]
    out += ["## Zero-shot, per dataset", ""]
    for ds, rows in lb["zero_shot"].items():
        if not rows:
            continue
        out += [f"### {DS_LABEL.get(ds, ds)}", "", "| model | R1 [95% CI] | R5 | R10 | mAP | mINP | MRR | nDCG@10 | ms/frame | s/tracklet | text ms | peak MB | GPU |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            ci = f" [{r['R1_ci95'][0]}, {r['R1_ci95'][1]}]" if r["R1_ci95"] else ""
            out.append(f"| {r['label']} | {fmt(r['R1'])}{ci} | {fmt(r['R5'])} | {fmt(r['R10'])} | {fmt(r['mAP'])} | "
                       f"{fmt(r['mINP'])} | {fmt(r['MRR'])} | {fmt(r['nDCG10'])} | {fmt(r['ms_per_frame'])} | "
                       f"{fmt(r['s_per_tracklet'], 4)} | {fmt(r['text_ms_per_query'])} | {fmt(r['peak_mem_mb'], 0)} | {r['gpu']} |")
        out.append("")
    fs = lb["family_selection"]
    out += ["## Fine-tune family selection (top-3 rule)", "", f"Rule: {fs['rule']['families']}. Metric: {fs['rule']['metric']}. "
            f"Speed limit: {fs['rule']['max_ms_per_frame']} ms/frame.", "", "| rank | family | best model | OOD mean R1 | ms/frame | GPU |",
            "|---|---|---|---|---|---|"]
    for i, c in enumerate(fs["top3"], 1):
        out.append(f"| {i} | {c['family']} | {label_of(c['model'])} | {fmt(c['ood_mean_r1'])} | {fmt(c['ms_per_frame'])} | {c['gpu']} |")
    out += ["", "## Effect of fine-tuning", ""]
    for e in lb["effect_of_finetuning"]:
        dss = [k for k in e["rows"][0] if k != "stage"]
        out += [f"### {FAMILY_LABEL.get(e['family'], e['family'])} (run `{e['run_id']}`, shipped alpha {e['selected_alpha']} fixed; val-selected {e.get('val_alpha')})", "",
                "| stage | " + " | ".join(DS_LABEL.get(d, d) for d in dss) + " |", "|---" * (len(dss) + 1) + "|"]
        for r in e["rows"]:
            out.append(f"| {r['stage']} | " + " | ".join(fmt(r[d]) for d in dss) + " |")
        out.append("")
    out += ["## WiSE-FT alpha curves (Rank-1; val curve = mean RSTPReid/TVPReid val R1)", ""]
    for c in lb["wise_curves"]:
        keys = list(c["points"])
        alphas = sorted({a for k in keys for a, _ in c["points"][k]})
        out += [f"### {FAMILY_LABEL.get(c['family'], c['family'])} (shipped alpha {c['selected_alpha']}, val-selected {c.get('val_alpha')})", "",
                "| alpha | " + " | ".join(DS_LABEL.get(k, k) for k in keys) + " |", "|---" * (len(keys) + 1) + "|"]
        for a in alphas:
            vals = [dict((round(x, 2), y) for x, y in c["points"][k]).get(round(a, 2)) for k in keys]
            out.append(f"| {a:g} | " + " | ".join(fmt(v) for v in vals) + " |")
        out.append("")
    out += ["## Action gap (Rank-1: full vs appearance-only vs action-only queries)", "",
            "| family | stage | Alex full | Alex appearance | Alex action | GroOT appearance | GroOT action | GroOT combined |",
            "|---|---|---|---|---|---|---|---|"]
    for r in lb["action_gap"]:
        out.append(f"| {r['family']} | {r['stage']} | {fmt(r['alexandria v2'])} | {fmt(r['alexandria v2_appearance'])} | "
                   f"{fmt(r['alexandria v2_action'])} | {fmt(r['GroOT appearance'])} | {fmt(r['GroOT action'])} | {fmt(r['GroOT combined'])} |")
    out += ["", "## Paired tests (same queries; paired bootstrap 95% CI of the Rank-1 delta; exact McNemar)", "",
            "| A | B | dataset | R1 A | R1 B | delta [95% CI] | A-only / B-only | p |", "|---|---|---|---|---|---|---|---|"]
    for p in lb["paired"]:
        out.append(f"| {p['a']} | {p['b']} | {DS_LABEL.get(p['dataset'], p['dataset'])} | {p['r1_a']} | {p['r1_b']} | "
                   f"{p['delta']:+.2f} [{p['ci95'][0]}, {p['ci95'][1]}] | {p['a_only']} / {p['b_only']} | {p['p_mcnemar']:.3g} |")
    out += ["", "## Training, compression and pruning", ""]
    for fam, info in lb["runs"].items():
        t = info.get("training") or {}
        dc = info.get("deploy_cost") or {}
        out.append(f"- **{FAMILY_LABEL.get(fam, fam)}** (`{info['run_id']}`): train GPU-hours {t.get('train_gpu_hours')}, "
                   f"peak VRAM {t.get('peak_vram_mb')} MB on {t.get('gpus')}x {t.get('gpu')}; best val epoch {t.get('best_epoch')}; "
                   f"deploy ms/frame {dc.get('ms_per_frame')}; INT8 fake-quant {info.get('int8') or '-'}; "
                   f"pruned {info.get('prune') or '-'}")
    out.append("")
    return "\n".join(out)


def pick_ship(lb: dict) -> tuple[str | None, float | None]:
    """Shipped model = best fine-tuned family by mean OOD Rank-1 at the fixed WiSE alpha (protocol rule)."""
    ship_family, ship_score = None, None
    for e in lb["effect_of_finetuning"]:
        wrow = next((r for r in e["rows"] if r["stage"].startswith("WiSE")), None)
        score = mean_or_none([wrow.get(ds) for ds in protocol.load_protocol()["datasets"]["ood"]]) if wrow else None
        if score is not None and (ship_score is None or score > ship_score):
            ship_family, ship_score = e["family"], score
    return ship_family, ship_score


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--results", type=Path, default=ROOT / "results_public")
    parser.add_argument("--fetch", action="store_true", help=f"pull results_public from origin/{RESULTS_BRANCH} first")
    parser.add_argument("--run", action="append", default=[], help="pin a run: <family>=<run_id> (default: latest)")
    parser.add_argument("--out-md", type=Path, default=ROOT / "docs" / "leaderboard.md")
    parser.add_argument("--out-json", type=Path, default=ROOT / "docs" / "leaderboard.json")
    parser.add_argument("--write-site", action="store_true", help="also rewrite docs/site/data.json tables")
    parser.add_argument("--site-data", type=Path, default=ROOT / "docs" / "site" / "data.json")
    args = parser.parse_args()

    if args.fetch:
        fetch(args.results)
    if not args.results.is_dir():
        raise SystemExit(f"{args.results} not found (use --fetch)")
    pinned = dict(item.split("=", 1) for item in args.run)
    store = Store(args.results)
    lb = build(store, pinned)
    args.out_json.write_text(json.dumps(lb, indent=1, default=str), encoding="utf-8")
    args.out_md.write_text(markdown(lb), encoding="utf-8")
    print(f"wrote {args.out_md} and {args.out_json} ({lb['protocol_version'] or 'no results yet'})")
    if args.write_site:
        site = json.loads(args.site_data.read_text(encoding="utf-8"))
        tables = site_tables(lb, store, pinned, site["tables"])
        tables["caption_changes"] = {**site["tables"].get("caption_changes", {}), "rows": caption_changes(),
                                     "source": "data/alexandria/captions.csv (change column)"}
        site["tables"].update(tables)
        site["meta"] = {**site.get("meta", {}), "updated": datetime.date.today().isoformat(),
                        "protocol_version": lb["protocol_version"]}
        fam, score = pick_ship(lb)
        if fam:
            a = lb["runs"][fam]["selected_alpha"]
            lab = FAMILY_LABEL.get(fam, fam)
            site["meta"]["ship"] = {
                "label": f"Fine-tuned {lab} + WiSE {a:g}", "family": lab, "alpha": a,
                "names": [f"Fine-tuned + WiSE {a}", f"{lab} + WiSE {a:g}", f"{lab} WiSE {a}", f"Fine-tuned {lab} + WiSE {a:g}"],
                "note": f"protocol rule: best fine-tuned family by mean held-out Rank-1 at the fixed WiSE alpha {a:g} "
                        f"(mean {score:.2f})"}
        for key, ds in (("alexandria_queries", "alexandria:all"), ("groot_queries", "groot:combined")):
            d = next((by_ds[ds] for by_ds in store.zero_shot.values() if ds in by_ds), None)
            site["meta"][key] = (head(d) or {}).get("num_queries") if d else None
        args.site_data.write_text(json.dumps(site, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"updated {args.site_data}; now run: python docs/site/build.py")


if __name__ == "__main__":
    main()

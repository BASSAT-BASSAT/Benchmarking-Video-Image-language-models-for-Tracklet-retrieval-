#!/usr/bin/env python3
"""Paired significance tests between retrieval models on the same queries.

Reads the per-query first-positive ranks every evaluation writes next to its result
(``zero_shot/<model>/<dataset>.ranks.json``) and, per dataset x level, compares every
model with a reference model (default: best Rank-1):

- paired bootstrap 95% CI of delta R1/R5/R10/MRR (candidate - reference, points), at
  query level and with cluster resampling (person groups; Alexandria also clip groups);
- exact McNemar on paired Rank-1 hits, and a cluster sign-flip randomisation test;
- Holm adjustment across the family of comparisons in each table;
- effect sizes: delta R1 points, Cohen's h, discordant-pair odds ratio (exact CI);
- non-inferiority / equivalence vs the reference with margin
  ``configs/analysis.json: stats.noninferiority_margin_r1`` (R1 points);
- the "statistically indistinguishable top group" and a pairwise table among the top-k.

Writes ``results_public/analysis/paired_stats/<dataset>.json`` and ``.md``.

    python scripts/paired_stats.py --from-branch kaggle-results \\
        --datasets alexandria:all tvpreid:duke rstpreid:test
"""

from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm import paired_stats as ps  # noqa: E402

ANALYSIS_CONFIG = ROOT / "configs" / "analysis.json"
ALEXANDRIA_CAPTIONS = ROOT / "data" / "alexandria" / "captions.csv"
DEFAULT_OUT = ROOT / "results_public" / "analysis" / "paired_stats"
METRICS = ("R1", "R5", "R10", "RR")


# ------------------------------------------------------------------ config ----
def load_stats_config(path: Path = ANALYSIS_CONFIG) -> dict:
    defaults = {"n_boot": 10000, "n_perm": 10000, "seed": 0, "alpha": 0.05, "noninferiority_margin_r1": 5.0,
                "caption_set": {"alexandria:all": "v2"}, "clusters": {}}
    if path.is_file():
        defaults.update(json.loads(path.read_text(encoding="utf-8")).get("stats", {}))
    return defaults


def model_label(model: str) -> str:
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_leaderboard import label_of  # reuse the leaderboard's display names

        return label_of(model)
    except Exception:
        return model


# ----------------------------------------------------------------- loading ----
def extract_branch(branch: str, dest: Path, fetch: bool) -> Path:
    if fetch:
        subprocess.check_call(["git", "-C", str(ROOT), "fetch", "origin", branch])
    blob = subprocess.check_output(["git", "-C", str(ROOT), "archive", "--format=tar", f"origin/{branch}",
                                    "results_public/zero_shot"])
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        if sys.version_info >= (3, 12):
            tar.extractall(dest, filter="data")
        else:
            tar.extractall(dest)
    return dest / "results_public"


def load_dataset(root: Path, dataset: str, models: list[str] | None) -> dict[str, dict]:
    stem = dataset.replace(":", "_")
    out = {}
    for rp in sorted((root / "zero_shot").glob(f"*/{stem}.ranks.json")):
        model = rp.parent.name
        if models and model not in models:
            continue
        res_path = rp.with_name(f"{stem}.json")
        if not res_path.is_file():
            continue
        out[model] = {"ranks": json.loads(rp.read_text(encoding="utf-8")),
                      "result": json.loads(res_path.read_text(encoding="utf-8"))}
    versions = {d["ranks"].get("protocol_version") for d in out.values()}
    if len(versions) > 1:
        raise SystemExit(f"{dataset}: refusing to mix protocol versions {sorted(map(str, versions))}")
    return out


# ---------------------------------------------------------------- clusters ----
def _track(qid: str) -> str:
    return qid.split(":", 1)[1] if ":" in qid else qid


def cluster_labels(dataset: str, query_ids: list[str]) -> dict[str, dict]:
    """Cluster schemes for a dataset: {name: {"labels": [...], "how": str}}.

    alexandria:all  person = captions.csv person_id of the query's track (identity can
                    recur across clips); clip = track_id prefix before '/'.
    tvpreid:*       person = query track id ('i:person4324'); the dataset has two
                    captions per person video, both pointing at the same gallery person.
    rstpreid:test   person = image id prefix before the first '_' ('3901_c14_0007' -> 3901);
                    two captions per image, five images per person.
    """

    tracks = [_track(q) for q in query_ids]
    name = dataset.split(":")[0]
    if name == "alexandria":
        with ALEXANDRIA_CAPTIONS.open(encoding="utf-8", newline="") as fh:
            person = {r["track_id"]: r["person_id"] or r["track_id"] for r in csv.DictReader(fh)}
        missing = [t for t in tracks if t not in person]
        if missing:
            raise SystemExit(f"alexandria: {len(missing)} query tracks missing from {ALEXANDRIA_CAPTIONS}: {missing[:3]}")
        return {"person": {"labels": [person[t] for t in tracks],
                           "how": "person_id from data/alexandria/captions.csv (identity across clips)"},
                "clip": {"labels": [t.split("/")[0] for t in tracks], "how": "track_id prefix before '/' (video clip)"}}
    if name == "tvpreid":
        return {"person": {"labels": tracks, "how": "query track id = gallery person id (2 captions per person)"}}
    if name == "rstpreid":
        return {"person": {"labels": [t.split("_")[0] for t in tracks],
                           "how": "image id prefix before '_' = person id (2 captions x 5 images per person)"}}
    return {}


# ----------------------------------------------------------------- compare ----
def fmt_ci(d: float, lo: float, hi: float, nd: int = 1) -> str:
    return f"{d:+.{nd}f} [{lo:+.{nd}f}, {hi:+.{nd}f}]"


def fmt_p(p: float | None) -> str:
    if p is None or (isinstance(p, float) and np.isnan(p)):
        return "-"
    return "<1e-4" if p < 1e-4 else f"{p:.3g}"


def compare_pair(qa: dict, qb: dict, clusters: dict, primary: str | None, cfg: dict,
                 metrics: tuple[str, ...] = METRICS) -> dict:
    """Candidate ``qa`` vs reference ``qb`` (per-query metric dicts)."""

    a = np.stack([qa[m] for m in metrics], axis=1)
    b = np.stack([qb[m] for m in metrics], axis=1)
    common = dict(n_boot=cfg["n_boot"], seed=cfg["seed"], alpha=cfg["alpha"], scale=100.0)
    boot = {"query": ps.paired_bootstrap_diff(a, b, return_samples=True, **common)}
    for name, spec in clusters.items():
        boot[name] = ps.paired_bootstrap_diff(a, b, clusters=spec["labels"], return_samples=True, **common)
    b_only_a, b_only_ref = ps.discordant_counts(qa["R1"], qb["R1"])
    r1a, r1b = float(qa["R1"].mean()), float(qb["R1"].mean())
    row = {
        "R1": 100 * r1a, "R1_ref": 100 * r1b,
        "delta": dict(zip(metrics, boot["query"]["delta"])),
        "ci": {k: {m: [v["low"][i], v["high"][i]] for i, m in enumerate(metrics)} for k, v in boot.items()},
        "n_clusters": {k: v["n_clusters"] for k, v in boot.items()},
        "a_only": b_only_a, "ref_only": b_only_ref,
        "p_mcnemar": ps.mcnemar_exact(b_only_a, b_only_ref),
        "cohens_h": ps.cohens_h(r1a, r1b),
        "odds_ratio_discordant": ps.discordant_odds_ratio(b_only_a, b_only_ref),
    }
    for name, spec in clusters.items():
        row[f"p_signflip_{name}"] = ps.paired_signflip_test(qa["R1"], qb["R1"], clusters=spec["labels"],
                                                            n_perm=cfg["n_perm"], seed=cfg["seed"])["p"]
    row["p_signflip_query"] = ps.paired_signflip_test(qa["R1"], qb["R1"], n_perm=cfg["n_perm"], seed=cfg["seed"])["p"]
    ni_level = primary if primary in boot else "query"
    row["noninferiority"] = {**ps.noninferiority(boot[ni_level]["samples"][:, 0], cfg["noninferiority_margin_r1"],
                                                 alpha=cfg["alpha"], observed=row["delta"]["R1"]),
                             "bootstrap_level": ni_level}
    return row


def analyse_level(dataset: str, models: dict[str, dict], caption: str, level: str, references: list[str] | None,
                  cfg: dict, top_k: int) -> list[dict] | None:
    per_model, ids = {}, None
    for model, d in models.items():
        fr = d["ranks"]["first_rank"].get(caption)
        if not fr or level not in fr:
            continue
        if ids is None:
            ids = fr["query_ids"]
        elif fr["query_ids"] != ids:
            raise SystemExit(f"{dataset}/{caption}: query ids of {model} differ from the others (not paired)")
        per_model[model] = ps.per_query_metrics(fr[level])
        ap = (fr.get("ap") or {}).get(level)  # per-query AP, if eval_protocol stores it (see docs)
        if ap is not None:
            per_model[model]["AP"] = np.asarray(ap, dtype=np.float64)
    if len(per_model) < 2:
        return None
    pool = next(iter(models.values()))["ranks"].get("pool", "query_max")
    heads = {m: models[m]["result"]["results"][caption][pool][level] for m in per_model}
    single_pos = all(abs(h.get("mean_positives", 0) - 1.0) < 1e-9 for h in heads.values())
    stored_ap = all("AP" in q for q in per_model.values())
    if not stored_ap:
        for q in per_model.values():
            q.pop("AP", None)
            if single_pos:
                q["AP"] = q["RR"]  # one positive per query: AP = 1/rank exactly
    metrics = METRICS + (("AP",) if stored_ap or single_pos else ())
    for m, h in heads.items():  # sanity: per-query AP reproduces the reported mAP
        if "AP" in per_model[m] and abs(100 * per_model[m]["AP"].mean() - h["mAP"]) > 1e-4:
            raise SystemExit(f"{dataset}/{m}: per-query AP mean != reported mAP {h['mAP']:.3f}")
    for m, h in heads.items():  # sanity: ranks reproduce the reported R1
        if abs(100 * per_model[m]["R1"].mean() - h["R1"]) > 1e-6:
            raise SystemExit(f"{dataset}/{m}: ranks R1 {100 * per_model[m]['R1'].mean():.3f} != result R1 {h['R1']:.3f}")
    clusters = cluster_labels(dataset, ids)
    ccfg = cfg.get("clusters", {}).get(dataset, {})
    primary = ccfg.get("primary") if ccfg.get("primary") in clusters else (next(iter(clusters), None))
    order = sorted(per_model, key=lambda m: (-per_model[m]["R1"].mean(), -per_model[m]["RR"].mean(), m))
    refs = references or [order[0]]
    tables = []
    for ref in refs:
        if ref not in per_model:
            print(f"  skip reference {ref}: no {dataset}/{caption}/{level} ranks")
            continue
        rows = []
        for m in order:
            if m == ref:
                continue
            row = compare_pair(per_model[m], per_model[ref], clusters, primary, cfg, metrics)
            row.update(model=m, label=model_label(m), ms_per_frame=models[m]["result"].get("ms_per_frame"),
                       mAP=heads[m]["mAP"])
            rows.append(row)
        p_keys = ["p_mcnemar", "p_signflip_query"] + [f"p_signflip_{c}" for c in clusters]
        for key in p_keys:
            for row, adj in zip(rows, ps.holm([r[key] for r in rows])):
                row[f"{key}_holm"] = adj
        primary_key = f"p_signflip_{primary}_holm" if primary else "p_mcnemar_holm"
        for row in rows:
            row["distinguishable"] = bool(row[primary_key] < cfg["alpha"])
        top_group = [ref] + [r["model"] for r in rows if not r["distinguishable"]]
        # pairwise among the top-k by R1 (one Holm family)
        top = order[:top_k]
        pairs = []
        for i in range(len(top)):
            for j in range(i + 1, len(top)):
                x, y = top[i], top[j]
                bx, by = ps.discordant_counts(per_model[x]["R1"], per_model[y]["R1"])
                pr = {"a": x, "b": y, "delta_R1": 100 * float(per_model[x]["R1"].mean() - per_model[y]["R1"].mean()),
                      "a_only": bx, "b_only": by, "p_mcnemar": ps.mcnemar_exact(bx, by)}
                if primary:
                    pr["p_signflip_primary"] = ps.paired_signflip_test(
                        per_model[x]["R1"], per_model[y]["R1"], clusters=clusters[primary]["labels"],
                        n_perm=cfg["n_perm"], seed=cfg["seed"])["p"]
                    bt = ps.paired_bootstrap_diff(per_model[x]["R1"], per_model[y]["R1"],
                                                  clusters=clusters[primary]["labels"], n_boot=cfg["n_boot"],
                                                  seed=cfg["seed"], alpha=cfg["alpha"], scale=100.0)
                    pr["ci_primary"] = [bt["low"], bt["high"]]
                pairs.append(pr)
        for key in ("p_mcnemar", "p_signflip_primary"):
            if pairs and key in pairs[0]:
                for pr, adj in zip(pairs, ps.holm([p[key] for p in pairs])):
                    pr[f"{key}_holm"] = adj
        tables.append({
            "dataset": dataset, "caption_set": caption, "level": level, "reference": ref,
            "reference_label": model_label(ref), "reference_R1": 100 * float(per_model[ref]["R1"].mean()),
            "reference_ms_per_frame": models[ref]["result"].get("ms_per_frame"),
            "n_queries": len(ids), "n_models": len(per_model),
            "clusters": {k: {"how": v["how"], "n": len(set(v["labels"]))} for k, v in clusters.items()},
            "primary_cluster": primary, "primary_test": f"cluster sign-flip ({primary})" if primary else "exact McNemar",
            "map_available": "AP" in metrics,
            "map_note": ("per-query AP read from .ranks.json" if stored_ap else
                         "one positive per query: AP = 1/rank, so delta mAP = delta MRR" if single_pos else
                         "several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed "
                         "(delta MRR shown instead)"),
            "top_group": top_group, "rows": rows, "pairwise_top": pairs,
        })
    return tables


# ----------------------------------------------------------------- writing ----
def table_md(t: dict, cfg: dict) -> list[str]:
    cl = list(t["clusters"])
    margin = cfg["noninferiority_margin_r1"]
    lines = [f"### {t['dataset']} - {t['level']} level - captions `{t['caption_set']}` - reference "
             f"{t['reference_label']} (R1 {t['reference_R1']:.2f}, {t['reference_ms_per_frame']} ms/frame)", "",
             f"n = {t['n_queries']} queries" + "".join(f"; {k} clusters = {v['n']} ({v['how']})" for k, v in t["clusters"].items())
             + f". Delta = model - reference, Rank-1 points, 95% paired bootstrap CI ({cfg['n_boot']} resamples, seed "
             f"{cfg['seed']}). Primary test: {t['primary_test']}; Holm over the {len(t['rows'])} comparisons. "
             f"{t['map_note']}. NI: one-sided 95% lower bound of delta R1 "
             f"({'cluster ' + str(t['primary_cluster']) if t['primary_cluster'] else 'query'} bootstrap) vs -{margin:g}.", ""]
    head = ["model", "R1", "ms/frame", "dR1 [CI query]"] + [f"dR1 [CI {c}]" for c in cl]
    head += [("dmAP" if t["map_available"] else "dMRR") + f" [CI {t['primary_cluster'] or 'query'}]",
             "model-only / ref-only", "McNemar p (Holm)"]
    head += [f"sign-flip {c} p (Holm)" for c in cl]
    head += ["Cohen's h", "OR disc. [95% CI]", f"NI (d={margin:g}) LB", "verdict"]
    lines += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    pc = t["primary_cluster"] or "query"
    for r in t["rows"]:
        d = r["delta"]
        orr = r["odds_ratio_discordant"]
        or_s = f"{orr['or']:.2f}" + (f" [{orr['low']:.2f}, {orr['high']:.2f}]" if orr["low"] is not None else "")
        ni = r["noninferiority"]
        verdict = ("equivalent" if ni["equivalent"] else "non-inferior") if ni["noninferior"] else "not shown"
        cells = [r["label"] + (" *" if not r["distinguishable"] else ""), f"{r['R1']:.2f}", str(r["ms_per_frame"]),
                 fmt_ci(d["R1"], *r["ci"]["query"]["R1"])]
        cells += [fmt_ci(d["R1"], *r["ci"][c]["R1"]) for c in cl]
        mk = "AP" if t["map_available"] else "RR"
        cells += [fmt_ci(d[mk], *r["ci"][pc][mk]), f"{r['a_only']} / {r['ref_only']}",
                  f"{fmt_p(r['p_mcnemar'])} ({fmt_p(r['p_mcnemar_holm'])})"]
        cells += [f"{fmt_p(r[f'p_signflip_{c}'])} ({fmt_p(r[f'p_signflip_{c}_holm'])})" for c in cl]
        cells += [f"{r['cohens_h']:+.2f}", or_s, f"{ni['lower_one_sided']:+.1f}", verdict]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "`*` = not distinguishable from the reference (Holm-adjusted primary test p >= "
              f"{cfg['alpha']}).", "",
              "**Statistically indistinguishable top group** (reference + models not distinguishable from it): "
              + ", ".join(model_label(m) for m in t["top_group"]), ""]
    if t["pairwise_top"]:
        lines += [f"Pairwise among the top {len({p['a'] for p in t['pairwise_top']} | {p['b'] for p in t['pairwise_top']})} "
                  "by R1 (one Holm family):", "",
                  "| A | B | dR1 (A-B) | CI " + (t["primary_cluster"] or "") + " | A-only / B-only | McNemar p (Holm) | "
                  "sign-flip p (Holm) |", "|---|---|---|---|---|---|---|"]
        for p in t["pairwise_top"]:
            ci = p.get("ci_primary")
            lines.append(f"| {model_label(p['a'])} | {model_label(p['b'])} | {p['delta_R1']:+.1f} | "
                         + (f"[{ci[0]:+.1f}, {ci[1]:+.1f}]" if ci else "-") + f" | {p['a_only']} / {p['b_only']} | "
                         f"{fmt_p(p['p_mcnemar'])} ({fmt_p(p.get('p_mcnemar_holm'))}) | "
                         f"{fmt_p(p.get('p_signflip_primary'))} ({fmt_p(p.get('p_signflip_primary_holm'))}) |")
        lines.append("")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT / "results_public", help="dir containing zero_shot/")
    parser.add_argument("--from-branch", default=None, help="read results_public/ from origin/<branch> (git archive)")
    parser.add_argument("--fetch", action="store_true", help="git fetch the branch first")
    parser.add_argument("--datasets", nargs="+", default=["alexandria:all", "tvpreid:duke", "rstpreid:test"])
    parser.add_argument("--models", nargs="*", default=None, help="default: every model with ranks")
    parser.add_argument("--reference", nargs="*", default=None, help="default: best R1 per dataset x level")
    parser.add_argument("--levels", nargs="*", default=["tracklet", "person"], help="levels present are used")
    parser.add_argument("--caption-set", default=None, help="default: configs/analysis.json caption_set, else 'default'")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--config", type=Path, default=ANALYSIS_CONFIG)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    cfg = load_stats_config(args.config)
    tmp = None
    root = args.root
    if args.from_branch:
        tmp = tempfile.TemporaryDirectory()
        root = extract_branch(args.from_branch, Path(tmp.name), args.fetch)
    args.out.mkdir(parents=True, exist_ok=True)
    try:
        for dataset in args.datasets:
            models = load_dataset(root, dataset, args.models)
            if len(models) < 2:
                print(f"{dataset}: fewer than 2 models with ranks, skipped")
                continue
            caption = args.caption_set or cfg.get("caption_set", {}).get(dataset, "default")
            tables = []
            for level in args.levels:
                t = analyse_level(dataset, models, caption, level, args.reference, cfg, args.top_k)
                if t:
                    tables += t
            if not tables:
                print(f"{dataset}: no caption set '{caption}' in ranks, skipped")
                continue
            stem = dataset.replace(":", "_")
            meta = {"generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                    "source": f"origin/{args.from_branch}" if args.from_branch else str(root),
                    "protocol_version": next(iter(models.values()))["ranks"].get("protocol_version"),
                    "analysis_version": json.loads(args.config.read_text(encoding="utf-8")).get("version")
                    if args.config.is_file() else None,
                    "stats_config": {k: cfg[k] for k in ("n_boot", "n_perm", "seed", "alpha", "noninferiority_margin_r1")},
                    "sign": "delta = model - reference; points (x100)"}
            (args.out / f"{stem}.json").write_text(json.dumps({**meta, "tables": tables}, indent=2), encoding="utf-8")
            md = [f"# Paired statistics: {dataset}", "",
                  f"Source {meta['source']}, protocol {meta['protocol_version']}, generated {meta['generated']} by "
                  "`scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin "
                  f"{cfg['noninferiority_margin_r1']:g} R1 points (configs/analysis.json; to be confirmed by the author).", ""]
            for t in tables:
                md += table_md(t, cfg)
            (args.out / f"{stem}.md").write_text("\n".join(md), encoding="utf-8")
            for t in tables:
                print(f"{dataset} [{t['level']}] ref {t['reference']} R1 {t['reference_R1']:.2f}: top group "
                      f"{t['top_group']}")
            print(f"  -> {args.out / (stem + '.json')}")
    finally:
        if tmp is not None:
            tmp.cleanup()


if __name__ == "__main__":
    main()

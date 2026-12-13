#!/usr/bin/env python3
"""Query-specificity ablation: write the graded queries, positive sets and review page.

All logic lives in ``shawaf_vlm.specificity`` (levels, template, positives, metrics) and
``shawaf_vlm.attribute_slots`` (slot schema, parser, strict / coarse / lenient matching);
this script only materialises it to files for inspection and versioning.

Alexandria (hand slots, ``data/alexandria/caption_slots.csv``) ->

- ``data/alexandria/specificity_queries.csv``: uid, track_id, scheme, level, level_name,
  slots_used, added_slot_empty, query
- ``data/alexandria/specificity_positives.csv``: uid, track_id, scheme, level, level_name, rule,
  n_positives, positives (``;``-separated track ids). ``rule`` is strict / coarse / lenient, plus
  ``target`` (own tracklet + same-person tracklets).
- ``data/alexandria/caption_slots_review.html``: caption_v2, hand slots, parser disagreements and
  the cumulative queries with n_positives per rule; one crop per tracklet when the private crops
  exist locally (relative links only, nothing embedded).

TVPReid (slots parsed from the captions; one query source per caption) -> for each available
subset ``data/specificity/tvpreid_<subset>_slots.csv`` (parsed slots per caption and the merged
gallery slots) and ``data/specificity/tvpreid_<subset>_queries.csv``. Positives are not written
for TVPReid (Duke's would be ~10 MB); ``build_specificity`` regenerates them deterministically.

``data/specificity/ambiguity_summary.json``: model-free n_positives / chance-R1 per
(dataset, scheme, level, rule).

Usage::

    python scripts/specificity_levels.py                 # Alexandria + every local TVPReid subset
    python scripts/specificity_levels.py --datasets alexandria:all tvpreid:ilids
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shawaf_vlm.attribute_slots import SLOT_COLUMNS, normalise_value, parse_caption  # noqa: E402
from shawaf_vlm.specificity import (  # noqa: E402
    GROUP_ORDER,
    SpecificitySet,
    ambiguity_table,
    build_specificity_set,
)

DATA = ROOT / "data" / "alexandria"
OUT = ROOT / "data" / "specificity"
RULE_ORDER = ("strict", "coarse", "lenient")


def _rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows -> {_rel(path)}")


def query_rows(spec: SpecificitySet) -> list[dict]:
    return [{"uid": q.uid, "track_id": q.target_track, "source_id": q.source_id, "scheme": q.scheme,
             "level": q.level, "level_name": q.level_name, "slots_used": q.slots_used,
             "added_slot_empty": int(q.added_empty), "query": q.text} for q in spec.queries]


def positive_rows(spec: SpecificitySet) -> list[dict]:
    rows = []
    for q in spec.queries:
        for rule in ("target", *RULE_ORDER):
            ids = spec.target_positives[q.uid] if rule == "target" else spec.positives[rule][q.uid]
            rows.append({"uid": q.uid, "track_id": q.target_track, "scheme": q.scheme, "level": q.level,
                         "level_name": q.level_name, "rule": rule, "n_positives": len(ids),
                         "positives": ";".join(ids)})
    return rows


def crop_links(meta: Path, out_dir: Path) -> dict[str, str]:
    """Middle crop per tracklet as a path relative to ``out_dir`` (empty if crops are absent)."""

    if not meta.is_file():
        return {}
    root = meta.parents[1]
    links = {}
    for line in meta.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        crops = rec.get("crops") or []
        if crops:
            img = root / crops[len(crops) // 2]
            if img.is_file():
                links[rec["tracklet_id"]] = Path(os.path.relpath(img, out_dir)).as_posix()
    return links


def write_review(path: Path, spec: SpecificitySet, rows: list[dict[str, str]], crops: dict[str, str]) -> None:
    esc = html.escape
    by_source: dict[str, list] = {}
    for q in spec.queries:
        if q.scheme == "cumulative":
            by_source.setdefault(q.source_id, []).append(q)
    other = {(q.source_id, q.scheme): q for q in spec.queries if q.scheme in {"action_only", "appearance_only"}}
    n_dis = 0
    cards = []
    for r in rows:
        t = r["track_id"]
        parsed = parse_caption(r["caption_v2"])
        dis = [c for c in SLOT_COLUMNS if normalise_value(parsed[c]) != normalise_value(r[c])]
        n_dis += bool(dis)
        img = f'<img src="{esc(crops[t])}" alt="" loading="lazy">' if t in crops else ""
        cells = "".join(
            f'<tr class="{"dis" if c in dis else ""}"><th>{c}</th><td>{esc(r[c])}</td>'
            f'<td class="parsed">{esc(parsed[c]) if c in dis else ""}</td></tr>'
            for c in SLOT_COLUMNS if r[c] or c in dis)

        def npos(uid: str) -> str:
            return " / ".join(str(len(spec.positives[rule][uid])) for rule in RULE_ORDER)

        levels = "".join(
            f'<li class="{"same" if q.added_empty else ""}"><b>L{q.level} +{q.level_name}</b> '
            f'<span class="np">{npos(q.uid)}</span><br>{esc(q.text)}</li>' for q in by_source[t])
        extra = "".join(
            f'<li class="alt"><b>{s}</b> <span class="np">{npos(other[(t, s)].uid)}</span><br>'
            f'{esc(other[(t, s)].text)}</li>' for s in ("appearance_only", "action_only") if (t, s) in other)
        notes = f'<p class="notes">{esc(r.get("notes", ""))}</p>' if r.get("notes") else ""
        flag = " flag" if "AMBIGUOUS" in r.get("notes", "") else ""
        cards.append(
            f'<section class="card{flag}" id="{esc(t)}"><div class="img">{img}</div><div>'
            f'<h2>{esc(t)} <small>{esc(r["person_id"])} &middot; class: {esc(r.get("action_class", ""))}</small></h2>'
            f'<p class="cap">{esc(r["caption_v2"])}</p>{notes}<table><tr><th></th><td><i>hand</i></td>'
            f'<td class="parsed"><i>{"parser (where different)" if dis else ""}</i></td></tr>{cells}</table>'
            f'<ol start="0">{levels}</ol><ul>{extra}</ul></div></section>')
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Alexandria caption slots review</title>
<style>
body{{font:14px/1.45 system-ui,sans-serif;margin:24px auto;max-width:1100px;padding:0 16px;color:#222}}
.card{{display:grid;grid-template-columns:140px 1fr;gap:16px;border-top:1px solid #ddd;padding:14px 0}}
.card.flag{{background:#fff7e0}}
.img img{{width:140px;border-radius:4px}}
h2{{font-size:15px;margin:0 0 4px}} h2 small{{color:#777;font-weight:normal}}
.cap{{margin:0 0 6px;font-style:italic}} .notes{{margin:0 0 6px;color:#a15c00;font-size:13px}}
table{{border-collapse:collapse;font-size:13px;margin-bottom:6px}}
th{{text-align:left;color:#666;font-weight:normal;padding:1px 10px 1px 0}} td{{padding:1px 12px 1px 0}}
tr.dis td{{background:#fde8e8}} td.parsed{{color:#b00020}}
ol,ul{{margin:0;padding-left:20px;font-size:13px}} li{{margin:2px 0}} li.same{{color:#999}} li.alt{{color:#335}}
.np{{color:#777;font-size:12px}}
</style></head><body>
<h1>Alexandria caption slots ({len(rows)} tracklets)</h1>
<p>Each card: caption_v2, the hand-extracted slots (<code>caption_slots.csv</code>; rows in red are where the
rule-based parser reads the caption differently, {n_dis} tracklets), the cumulative specificity queries
L0&ndash;L5 ({" &rarr; ".join(GROUP_ORDER)}) and the appearance-only / action-only queries. Numbers are
n_positives under strict / coarse / lenient matching (gallery = {len(spec.gallery_track_ids)} tracklets;
own tracklet and same-person tracklets always count). Grey levels added an empty slot group (same text as
the level before). Highlighted cards carry an AMBIGUOUS note. Generated by
<code>scripts/specificity_levels.py</code>.</p>
{"".join(cards)}
</body></html>
"""
    path.write_text(page, encoding="utf-8")
    print(f"wrote review page ({len(crops)} crops linked, {n_dis} parser disagreements) -> {_rel(path)}")


def tvpreid_slot_rows(spec: SpecificitySet) -> list[dict]:
    rows = []
    for s in spec.sources:
        rows.append({"kind": "caption", "id": s["source_id"], "track_id": s["target_track"],
                     "text": s["original"], **{c: s[c] for c in SLOT_COLUMNS}})
    for t in spec.gallery_track_ids:
        g = spec.gallery_slots[t]
        rows.append({"kind": "gallery_merged", "id": t, "track_id": t, "text": "",
                     **{c: " | ".join(g.get(c, [])) for c in SLOT_COLUMNS}})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--datasets", nargs="*", default=["alexandria:all", "tvpreid:prid", "tvpreid:ilids",
                                                       "tvpreid:duke"])
    ap.add_argument("--crops-meta", type=Path,
                    default=ROOT / "datasets" / "alexandria" / "metadata" / "all-test.jsonl",
                    help="private crop metadata; crops are linked only if present locally")
    ap.add_argument("--out-dir", type=Path, default=OUT)
    args = ap.parse_args()

    summary: dict[str, dict] = {}
    for ds in args.datasets:
        family, _, subset = ds.partition(":")
        try:
            spec = build_specificity_set(ds)
        except FileNotFoundError as exc:
            print(f"skip {ds}: {exc}")
            continue
        summary[ds] = ambiguity_table(spec)
        if family == "alexandria":
            write_csv(DATA / "specificity_queries.csv", query_rows(spec))
            write_csv(DATA / "specificity_positives.csv", positive_rows(spec))
            from shawaf_vlm.specificity import load_alexandria_slots

            rows = load_alexandria_slots()
            crops = crop_links(args.crops_meta, DATA)
            write_review(DATA / "caption_slots_review.html", spec, rows, crops)
        else:
            stem = f"{family}_{subset}"
            write_csv(args.out_dir / f"{stem}_slots.csv", tvpreid_slot_rows(spec))
            write_csv(args.out_dir / f"{stem}_queries.csv", query_rows(spec))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / "ambiguity_summary.json"
    out.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {_rel(out)}")
    for ds, table in summary.items():
        print(f"\n{ds}: mean n_positives (strict / coarse / lenient), gallery {next(iter(table.values()))['n_gallery']}")
        for key, row in table.items():
            if key.startswith(("cumulative", "full_template", "appearance_only", "action_only")):
                print(f"  {key:34s} n={row['n_queries']:5d}  " + " / ".join(
                    f"{row[f'{r}_npos_mean']:6.1f}" for r in RULE_ORDER))


if __name__ == "__main__":
    main()

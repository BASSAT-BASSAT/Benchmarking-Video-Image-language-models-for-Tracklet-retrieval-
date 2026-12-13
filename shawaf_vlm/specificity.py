"""Query-specificity analysis: graded queries, semantic positive sets and metrics.

One person description is rewritten at increasing levels of detail from a single
template, so only the amount of detail changes, not the wording style. Each query
gets three kinds of positives:

- **target**: the intended person (the query's own tracklet + every tracklet of the
  same person). Retrieval of the target measures whether the model finds *that* person.
- **semantic** (per rule ``strict`` / ``coarse`` / ``lenient``): every gallery item
  whose attribute slots are compatible with what the query states. Retrieval of these
  measures whether the model honours the stated detail, without penalising it for
  ranking an equally-valid look-alike first.
- **ambiguity**: ``n_positives`` (size of the semantic set) and the chance R1 it implies.

Public API (imported by the analysis runner)::

    queries, positives = build_specificity("alexandria:all")      # or "tvpreid:ilids", splits=...
    spec = build_specificity_set("tvpreid:ilids", splits)          # + targets, gallery ids, slots
    metrics = specificity_metrics(scores, queries, positives, gallery_track_ids, target_positives)

Alexandria uses the hand-extracted slots in ``data/alexandria/caption_slots.csv``.
Every other dataset is parsed on the fly with ``shawaf_vlm.attribute_slots.parse_caption``
(deterministic: no model, no randomness).
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Sequence

import numpy as np

from shawaf_vlm.attribute_slots import (
    RULES,
    SLOT_COLUMNS,
    items,
    merge_slots,
    parse_caption,
    slot_matches,
)

ROOT = Path(__file__).resolve().parents[1]
ALEXANDRIA_DATA = ROOT / "data" / "alexandria"

# Cumulative level groups (L0..L5) and the slot columns each one adds.
GROUPS: dict[str, tuple[str, ...]] = {
    "age_gender": ("age_gender",),
    "upper": ("upper_color", "upper_type", "upper_under"),
    "lower": ("lower_color", "lower_type", "footwear"),
    "hair_face": ("hair", "face", "build"),
    "extras_posture": ("accessories", "held", "posture"),
    "action": ("action",),
}
GROUP_ORDER: tuple[str, ...] = tuple(GROUPS)
APPEARANCE_GROUPS: tuple[str, ...] = GROUP_ORDER[:-1]
SCHEMES: tuple[str, ...] = ("cumulative", "loo", "full_template", "appearance_only", "action_only", "original")


@dataclass(frozen=True)
class SpecQuery:
    uid: str
    dataset: str
    target_track: str
    scheme: str
    level: int
    level_name: str
    text: str
    # extra fields (defaults keep the 7-field constructor valid)
    source_id: str = ""          # one per described tracklet / caption
    added_empty: bool = False    # cumulative / loo: the added (dropped) group is empty -> same text as neighbour
    slots_used: str = ""         # groups that contribute text, '+'-joined


@dataclass
class SpecificitySet:
    dataset: str
    queries: list[SpecQuery]
    positives: dict[str, dict[str, list[str]]]       # rule -> uid -> gallery track ids
    target_positives: dict[str, list[str]]           # uid -> own tracklet + same-person tracklets
    gallery_track_ids: list[str]
    query_slots: dict[str, dict[str, str]] = field(default_factory=dict)        # source_id -> slots
    gallery_slots: dict[str, dict[str, list[str]]] = field(default_factory=dict)  # track -> col -> values
    sources: list[dict[str, str]] = field(default_factory=list)


# --------------------------------------------------------------------------------------
# Template
# --------------------------------------------------------------------------------------

HEADWEAR_SUFFIX = ("hijab", "cap", "hat")
COUNTABLE_HAIR = ("ponytail", "braid", "clip", "bun")
FIT_WORDS = {"long", "wide", "fitted", "oversized", "open"}
PLURAL_LOWER = ("jeans", "trousers", "sweatpants", "pants", "shorts", "leggings", "joggers", "chinos",
                "slacks", "sneakers", "shoes", "boots", "heels", "sandals", "glasses", "papers", "overalls")
FACE_PHRASE = {"glasses": "glasses", "beard": "a beard", "glasses+beard": "glasses and a beard",
               "mask": "a mask", "glasses+mask": "glasses and a mask", "beard+mask": "a beard and a mask"}


def article(phrase: str) -> str:
    return ("an " if phrase[:1].lower() in "aeiou" else "a ") + phrase


def join_and(parts: Iterable[str]) -> str:
    parts = [p for p in parts if p]
    if len(parts) <= 1:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def garment(color: str, kind: str) -> str:
    """'wide' + 'black' + 'trousers' -> 'wide black trousers'; 'black' + 'outfit' -> 'all-black outfit'."""

    if not kind:
        return ""
    if kind == "outfit":
        return f"all-{color} outfit" if color else "outfit"
    words = kind.split()
    if color and words[0] in FIT_WORDS and len(words) > 1:
        return f"{words[0]} {color} {' '.join(words[1:])}"
    return f"{color} {kind}".strip()


def counted(phrase: str) -> str:
    return phrase if phrase.endswith(PLURAL_LOWER) else article(phrase)


def render(slots: dict[str, str]) -> str:
    """The single query template. Missing slots are left out."""

    age = slots.get("age_gender") or "person"
    hair = slots.get("hair", "")
    if hair == "bald":
        age, hair = f"bald {age}", ""
    if slots.get("build"):
        age = f"{slots['build']} {age}"
    text = article(age)

    headwear = hair if hair.endswith(HEADWEAR_SUFFIX) else ""
    if hair and not headwear:
        hair_phrase = article(hair) if hair.endswith(COUNTABLE_HAIR) else hair
    else:
        hair_phrase = ""
    with_parts = [hair_phrase, FACE_PHRASE.get(slots.get("face", ""), slots.get("face", ""))]
    if any(with_parts):
        text += " with " + join_and(with_parts)

    upper = garment(slots.get("upper_color", ""), slots.get("upper_type", ""))
    if upper:
        upper = counted(upper)
        if slots.get("upper_under"):
            upper += " over " + article(slots["upper_under"])
    elif slots.get("upper_color"):
        upper = f"{slots['upper_color']} on top"
    lower = garment(slots.get("lower_color", ""), slots.get("lower_type", ""))
    footwear = slots.get("footwear", "")
    wear = [article(headwear) if headwear else "", upper, counted(lower) if lower else "",
            counted(footwear) if footwear else ""]
    if any(wear):
        text += " wearing " + join_and(wear)

    acc = items(slots.get("accessories", ""))
    if acc:
        text += ", with " + join_and([counted(a) for a in acc])
    held = items(slots.get("held", ""))
    if held:
        text += ", holding " + join_and([counted(h) for h in held])
    if slots.get("posture"):
        text += ", " + slots["posture"]
    act = items(slots.get("action", ""))
    if act:
        text += ", " + join_and(act)
    return text


def render_action_only(slots: dict[str, str]) -> str:
    return "a person " + join_and(items(slots.get("action", "")))


def masked(slots: dict[str, str], groups: Iterable[str]) -> dict[str, str]:
    keep = {c for g in groups for c in GROUPS[g]}
    return {c: (slots.get(c, "") if c in keep else "") for c in SLOT_COLUMNS}


def group_empty(slots: dict[str, str], group: str) -> bool:
    return not any((slots.get(c) or "").strip() for c in GROUPS[group])


def _used(slots: dict[str, str], groups: Iterable[str]) -> str:
    return "+".join(g for g in groups if not group_empty(slots, g))


# --------------------------------------------------------------------------------------
# Query construction
# --------------------------------------------------------------------------------------

def make_queries(dataset: str, source_id: str, target_track: str, slots: dict[str, str],
                 original: str) -> list[tuple[SpecQuery, dict[str, str]]]:
    """All scheme/level queries for one described tracklet; returns (query, slots it specifies)."""

    out: list[tuple[SpecQuery, dict[str, str]]] = []

    def add(scheme: str, level: int, name: str, text: str, spec: dict[str, str], empty: bool, used: str) -> None:
        uid = f"{source_id}|{scheme}|{name}"
        out.append((SpecQuery(uid, dataset, target_track, scheme, level, name, text, source_id, empty, used), spec))

    for i, g in enumerate(GROUP_ORDER):
        groups = GROUP_ORDER[: i + 1]
        m = masked(slots, groups)
        add("cumulative", i, g, render(m), m, group_empty(slots, g), _used(slots, groups))
    for i, g in enumerate(GROUP_ORDER):
        groups = [x for x in GROUP_ORDER if x != g]
        m = masked(slots, groups)
        add("loo", i, f"-{g}", render(m), m, group_empty(slots, g), _used(slots, groups))
    full = masked(slots, GROUP_ORDER)
    add("full_template", 0, "full", render(full), full, False, _used(slots, GROUP_ORDER))
    app = masked(slots, APPEARANCE_GROUPS)
    add("appearance_only", 0, "appearance", render(app), app, False, _used(slots, APPEARANCE_GROUPS))
    if not group_empty(slots, "action"):
        act = masked(slots, ["action"])
        add("action_only", 0, "action", render_action_only(act), act, False, "action")
    add("original", 0, "original", original, full, False, _used(slots, GROUP_ORDER))
    return out


# --------------------------------------------------------------------------------------
# Positives
# --------------------------------------------------------------------------------------

def compute_positives(
    specs: Sequence[tuple[SpecQuery, dict[str, str]]],
    gallery_track_ids: Sequence[str],
    gallery_slots: dict[str, dict[str, list[str]]],
    person_of: dict[str, str],
    rules: Sequence[str] = RULES,
) -> tuple[dict[str, dict[str, list[str]]], dict[str, list[str]]]:
    """Semantic positives per rule and target positives, as gallery track-id lists in gallery order."""

    gids = list(gallery_track_ids)
    n = len(gids)
    by_person: dict[str, np.ndarray] = {}
    pkeys = [person_of.get(t, t) for t in gids]
    for p in set(pkeys):
        by_person[p] = np.array([k == p for k in pkeys], dtype=bool)
    index = {t: i for i, t in enumerate(gids)}

    cache: dict[tuple[str, str, str], np.ndarray] = {}

    def col_mask(rule: str, col: str, value: str) -> np.ndarray:
        key = (rule, col, value)
        if key not in cache:
            cache[key] = np.array([slot_matches(col, value, gallery_slots.get(t, {}).get(col, []), rule)
                                   for t in gids], dtype=bool)
        return cache[key]

    positives: dict[str, dict[str, list[str]]] = {r: {} for r in rules}
    targets: dict[str, list[str]] = {}
    for q, spec in specs:
        target = np.zeros(n, dtype=bool)
        tp = person_of.get(q.target_track, q.target_track)
        if tp in by_person:
            target |= by_person[tp]
        if q.target_track in index:
            target[index[q.target_track]] = True
        targets[q.uid] = [gids[i] for i in np.flatnonzero(target)]
        for rule in rules:
            m = np.ones(n, dtype=bool)
            for col in SLOT_COLUMNS:
                v = (spec.get(col) or "").strip()
                if v:
                    m &= col_mask(rule, col, v)
            m |= target
            positives[rule][q.uid] = [gids[i] for i in np.flatnonzero(m)]
    return positives, targets


# --------------------------------------------------------------------------------------
# Dataset sources
# --------------------------------------------------------------------------------------

def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def load_alexandria_slots(data_dir: Path = ALEXANDRIA_DATA) -> list[dict[str, str]]:
    """caption_slots.csv rows (stripped) with caption_v2 attached; validated against person_groups.csv."""

    rows = _read_csv(data_dir / "caption_slots.csv")
    for r in rows:
        if None in r:
            raise ValueError(f"caption_slots.csv: {r.get('track_id')} has extra fields (unquoted comma?)")
        for c in SLOT_COLUMNS:
            r[c] = (r.get(c) or "").strip()
    v2 = {r["track_id"]: r["caption_v2"].strip() for r in _read_csv(data_dir / "captions.csv")}
    missing = [r["track_id"] for r in rows if r["track_id"] not in v2]
    if missing:
        raise ValueError(f"caption_slots.csv tracks missing from captions.csv: {missing}")
    person = alexandria_person_map(data_dir)
    for r in rows:
        r["caption_v2"] = v2[r["track_id"]]
        expected = person.get(r["track_id"], r["track_id"])
        if r["person_id"] != expected:
            raise ValueError(f"{r['track_id']}: person_id {r['person_id']} != person_groups {expected}")
    return rows


def alexandria_person_map(data_dir: Path = ALEXANDRIA_DATA) -> dict[str, str]:
    person: dict[str, str] = {}
    for r in _read_csv(data_dir / "person_groups.csv"):
        for t in r["tracklets"].split():
            person[t] = r["person_id"]
    return person


def _tvpreid_rows(subset: str) -> list[dict[str, Any]]:
    """TVPReid test rows from local metadata (videos are not needed to build queries)."""

    from shawaf_vlm.data.tvpreid import _normalize_config, discover_local_tvpreid

    config = _normalize_config(subset)
    candidates = []
    root = discover_local_tvpreid()
    if root is not None:
        candidates.append(root / "metadata" / f"{config}-test.jsonl")
    candidates.append(ROOT / "datasets" / "metadata" / f"{config}-test.jsonl")
    for path in candidates:
        if path.is_file():
            with path.open(encoding="utf-8") as fh:
                return [json.loads(line) for line in fh if line.strip()]
    raise FileNotFoundError(
        f"TVPReid metadata {config}-test.jsonl not found locally; pass splits=load_splits('tvpreid:{config}')")


def _parsed_sources(dataset: str, splits) -> tuple[list[dict[str, str]], list[str], dict[str, dict[str, list[str]]],
                                                    dict[str, str]]:
    """Generic path: every query caption is a source; gallery slots = merge of the item's captions.

    Returns (sources, gallery_track_ids, gallery_slots, person_of).
    """

    family, _, subset = dataset.partition(":")
    if splits is not None:
        gallery = [(g.track_id, str(g.person_id)) for g in splits.gallery]
        caps = [(q.track_id, q.text) for q in splits.query]
    elif family == "tvpreid":
        rows = _tvpreid_rows(subset)
        gallery = [(str(r["video_id"]), f"{r.get('subset', subset)}/{r['video_id']}") for r in rows]
        caps = [(str(r["video_id"]), str(c).strip()) for r in rows for c in (r.get("captions") or [])
                if c is not None and str(c).strip()]
    else:
        raise ValueError(f"{dataset}: pass splits=load_splits({dataset!r}) to build specificity queries")

    gids = []
    person_of: dict[str, str] = {}
    for t, p in gallery:
        if t not in person_of:
            gids.append(t)
            person_of[t] = p
    seen: dict[str, int] = defaultdict(int)
    sources = []
    per_track: dict[str, list[dict[str, str]]] = defaultdict(list)
    for t, text in caps:
        k = seen[t]
        seen[t] += 1
        slots = parse_caption(text)
        per_track[t].append(slots)
        sources.append({"source_id": f"{t}#{k}", "target_track": t, "original": text, **slots})
    gallery_slots = {t: merge_slots(per_track.get(t, [])) for t in gids}
    return sources, gids, gallery_slots, person_of


def build_specificity_set(dataset: str, splits=None) -> SpecificitySet:
    """Everything the analysis needs for one dataset (deterministic)."""

    family, _, _ = dataset.partition(":")
    if family == "alexandria":
        rows = load_alexandria_slots()
        person_of = {r["track_id"]: r["person_id"] for r in rows}
        gids = [r["track_id"] for r in rows]
        if splits is not None:
            in_split = {g.track_id for g in splits.gallery}
            gids = [g.track_id for g in splits.gallery if g.track_id in person_of]
            rows = [r for r in rows if r["track_id"] in in_split]
        gallery_slots = {r["track_id"]: {c: ([r[c]] if r[c] else []) for c in SLOT_COLUMNS} for r in rows}
        sources = [{"source_id": r["track_id"], "target_track": r["track_id"], "original": r["caption_v2"],
                    **{c: r[c] for c in SLOT_COLUMNS}} for r in rows]
    else:
        sources, gids, gallery_slots, person_of = _parsed_sources(dataset, splits)

    specs: list[tuple[SpecQuery, dict[str, str]]] = []
    for s in sources:
        slots = {c: s[c] for c in SLOT_COLUMNS}
        specs.extend(make_queries(dataset, s["source_id"], s["target_track"], slots, s["original"]))
    positives, targets = compute_positives(specs, gids, gallery_slots, person_of)
    return SpecificitySet(
        dataset=dataset,
        queries=[q for q, _ in specs],
        positives=positives,
        target_positives=targets,
        gallery_track_ids=gids,
        query_slots={s["source_id"]: {c: s[c] for c in SLOT_COLUMNS} for s in sources},
        gallery_slots=gallery_slots,
        sources=sources,
    )


def build_specificity(dataset: str, splits=None) -> tuple[list[SpecQuery], dict[str, dict[str, list[str]]]]:
    """Graded queries and semantic positives (``positives[rule][uid]`` -> gallery track ids).

    ``dataset`` is a key like ``alexandria:all`` or ``tvpreid:ilids``. Pass the loaded
    ``splits`` (``load_splits(dataset)``) whenever available: the gallery is then exactly
    ``splits.gallery`` and track ids match it. Without splits, Alexandria uses the CSVs and
    TVPReid the local metadata jsonl. Positives always include the target's own tracklet and
    its same-person tracklets. Target-only positives: ``build_target_positives``.
    """

    s = build_specificity_set(dataset, splits)
    return s.queries, s.positives


def build_target_positives(dataset: str, queries: Sequence[SpecQuery], splits=None) -> dict[str, list[str]]:
    """uid -> gallery ids of the intended person (own tracklet + same person), for ``queries``."""

    s = build_specificity_set(dataset, splits)
    wanted = {q.uid for q in queries}
    return {u: v for u, v in s.target_positives.items() if u in wanted}


# --------------------------------------------------------------------------------------
# Metrics
# --------------------------------------------------------------------------------------

def _rank_stats(row: np.ndarray, pos_idx: np.ndarray) -> tuple[float, float, float]:
    """(R1, R5, AP) for one score row and positive gallery indices."""

    order = np.argsort(-row, kind="stable")
    rank = np.empty(len(row), dtype=np.int64)
    rank[order] = np.arange(len(row))
    r = np.sort(rank[pos_idx])
    ap = float(np.mean((np.arange(len(r)) + 1) / (r + 1)))
    return float(r[0] == 0), float(r[0] < 5), ap


def specificity_metrics(
    scores: np.ndarray,
    queries: Sequence[SpecQuery],
    positives: dict[str, dict[str, list[str]]],
    gallery_track_ids: Sequence[str],
    target_positives: dict[str, list[str]],
) -> dict[str, dict[str, Any]]:
    """Per (scheme, level) metrics; keys are ``"<scheme>|<level>"``.

    ``scores``: (n_queries, n_gallery) similarities aligned with ``queries`` and
    ``gallery_track_ids``. Positive ids not in the gallery are ignored; a query whose
    target has no gallery item is skipped (counted in ``n_skipped``). All rates are
    fractions in [0, 1]. Per group:

    - ``target_R1``, ``target_R5``, ``target_mAP``, ``target_chance_R1``, ``target_R1_cc``
    - per rule ``r``: ``{r}_R1``, ``{r}_mAP``, ``{r}_npos_mean``, ``{r}_npos_median``,
      ``{r}_chance_R1`` (mean of n_pos / n_gallery) and
      ``{r}_R1_cc`` = (R1 - chance) / (1 - chance)
    - ``n_queries``, ``n_skipped``, ``n_gallery``, ``n_added_empty``, ``scheme``, ``level``, ``level_name``
    """

    scores = np.asarray(scores, dtype=np.float64)
    if scores.shape != (len(queries), len(gallery_track_ids)):
        raise ValueError(f"scores shape {scores.shape} != ({len(queries)}, {len(gallery_track_ids)})")
    gindex = {t: i for i, t in enumerate(gallery_track_ids)}
    ng = len(gallery_track_ids)
    rules = list(positives)

    def idx(ids: Iterable[str]) -> np.ndarray:
        return np.array(sorted({gindex[t] for t in ids if t in gindex}), dtype=np.int64)

    groups: dict[tuple[str, int], list[int]] = defaultdict(list)
    for i, q in enumerate(queries):
        groups[(q.scheme, q.level)].append(i)

    out: dict[str, dict[str, Any]] = {}
    for (scheme, level), qi in sorted(groups.items(), key=lambda kv: (SCHEMES.index(kv[0][0])
                                                                      if kv[0][0] in SCHEMES else 99, kv[0][1])):
        acc: dict[str, list[float]] = defaultdict(list)
        skipped = 0
        empty = 0
        for i in qi:
            q = queries[i]
            tidx = idx(target_positives.get(q.uid, [q.target_track]))
            if len(tidx) == 0:
                skipped += 1
                continue
            empty += int(q.added_empty)
            r1, r5, ap = _rank_stats(scores[i], tidx)
            acc["target_R1"].append(r1)
            acc["target_R5"].append(r5)
            acc["target_mAP"].append(ap)
            acc["target_chance_R1"].append(len(tidx) / ng)
            for rule in rules:
                pidx = idx(positives[rule].get(q.uid, []))
                pidx = np.union1d(pidx, tidx)
                r1, _, ap = _rank_stats(scores[i], pidx)
                acc[f"{rule}_R1"].append(r1)
                acc[f"{rule}_mAP"].append(ap)
                acc[f"{rule}_npos"].append(float(len(pidx)))
                acc[f"{rule}_chance_R1"].append(len(pidx) / ng)
        q0 = queries[qi[0]]
        res: dict[str, Any] = {"scheme": scheme, "level": level, "level_name": q0.level_name,
                               "n_queries": len(qi) - skipped, "n_skipped": skipped, "n_gallery": ng,
                               "n_added_empty": empty}
        if acc:
            for key in ("target_R1", "target_R5", "target_mAP", "target_chance_R1"):
                res[key] = float(np.mean(acc[key]))
            res["target_R1_cc"] = _cc(res["target_R1"], res["target_chance_R1"])
            for rule in rules:
                res[f"{rule}_R1"] = float(np.mean(acc[f"{rule}_R1"]))
                res[f"{rule}_mAP"] = float(np.mean(acc[f"{rule}_mAP"]))
                res[f"{rule}_npos_mean"] = float(np.mean(acc[f"{rule}_npos"]))
                res[f"{rule}_npos_median"] = float(np.median(acc[f"{rule}_npos"]))
                res[f"{rule}_chance_R1"] = float(np.mean(acc[f"{rule}_chance_R1"]))
                res[f"{rule}_R1_cc"] = _cc(res[f"{rule}_R1"], res[f"{rule}_chance_R1"])
        out[f"{scheme}|{level}"] = res
    return out


def _cc(r1: float, chance: float) -> float:
    return float((r1 - chance) / (1 - chance)) if chance < 1 else float("nan")


def ambiguity_table(spec: SpecificitySet) -> dict[str, dict[str, float]]:
    """Model-free summary: mean / median n_positives per (scheme, level) and rule."""

    groups: dict[tuple[str, int, str], list[SpecQuery]] = defaultdict(list)
    for q in spec.queries:
        groups[(q.scheme, q.level, q.level_name)].append(q)
    ng = len(spec.gallery_track_ids)
    out: dict[str, dict[str, float]] = {}
    for (scheme, level, name), qs in sorted(groups.items(), key=lambda kv: (SCHEMES.index(kv[0][0]), kv[0][1])):
        row: dict[str, float] = {"n_queries": len(qs), "n_added_empty": sum(q.added_empty for q in qs),
                                 "n_gallery": ng}
        tgt = [len(spec.target_positives[q.uid]) for q in qs]
        row["target_npos_mean"] = float(np.mean(tgt))
        for rule, pos in spec.positives.items():
            n = [len(pos[q.uid]) for q in qs]
            row[f"{rule}_npos_mean"] = float(np.mean(n))
            row[f"{rule}_npos_median"] = float(np.median(n))
            row[f"{rule}_chance_R1"] = float(np.mean(n) / ng)
        out[f"{scheme}|{level}|{name}"] = row
    return out

"""Public Alexandria caption table (``data/alexandria/captions.csv``): v1 / v2 + person ids.

The crops are private; the captions are in the repo. One row per tracklet:

- ``caption_v1``: original human caption (typos fixed; equals ``caption_fixed`` in
  the private ``actions.csv``). Default query text.
- ``caption_v2``: audited caption (corrections + more detail, approved by the authors).
- ``person_id``: links tracklets that show the same real person across clips
  (person-level metrics count any of them as correct).

The table is read from a local path or an http(s) URL so a Kaggle notebook can
fetch it from GitHub raw. Override with ``SHAWAF_ALEX_CAPTIONS``.
"""

from __future__ import annotations

import csv
import io
import os
from dataclasses import replace
from pathlib import Path

from shawaf_vlm.data.tv_mars import TVMarsSplits

CAPTIONS_ENV = "SHAWAF_ALEX_CAPTIONS"
CAPTION_FIELDS = {"v1": "caption_v1", "v2": "caption_v2"}
GITHUB_REPO = "BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-"


def repo_captions_path() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "alexandria" / "captions.csv"


def github_raw_url(branch: str = "main", path: str = "data/alexandria/captions.csv") -> str:
    return f"https://raw.githubusercontent.com/{GITHUB_REPO}/{branch}/{path}"


def default_captions_source() -> str:
    return os.environ.get(CAPTIONS_ENV, "").strip() or str(repo_captions_path())


def _read_text(source: str | Path) -> str:
    text = str(source)
    if text.startswith(("http://", "https://")):
        from urllib.request import Request, urlopen

        request = Request(text, headers={"User-Agent": "shawaf-vlm"})
        with urlopen(request, timeout=60) as response:  # noqa: S310 (fixed public URL)
            return response.read().decode("utf-8")
    return Path(text).read_text(encoding="utf-8")


def load_caption_table(source: str | Path | None = None) -> dict[str, dict[str, str]]:
    """``track_id -> row`` from a path or URL (default: env, then the repo copy)."""

    raw = _read_text(source if source is not None else default_captions_source())
    rows = {r["track_id"]: r for r in csv.DictReader(io.StringIO(raw.lstrip("﻿")))}
    if not rows or "caption_v1" not in next(iter(rows.values())):
        raise ValueError(f"{source}: not an Alexandria captions.csv (needs track_id, caption_v1, ...)")
    return rows


def caption_text(row: dict[str, str], version: str) -> str:
    if version not in CAPTION_FIELDS:
        raise ValueError(f"caption version must be one of {sorted(CAPTION_FIELDS)}, got {version!r}")
    text = (row.get(CAPTION_FIELDS[version]) or "").strip()
    if not text and version != "v1":
        text = (row.get("caption_v1") or "").strip()
    return text


def apply_captions(splits: TVMarsSplits, table: dict[str, dict[str, str]], version: str) -> TVMarsSplits:
    """Swap every query's text for its ``caption_<version>``.

    Queries whose track is missing from the table keep their original text, so a
    stale table never silently drops queries (the count is printed instead).
    """

    queries, missing = [], 0
    for query in splits.query:
        row = table.get(query.track_id)
        text = caption_text(row, version) if row else ""
        if not text:
            missing += 1
            queries.append(query)
        else:
            queries.append(replace(query, text=text))
    if missing:
        print(f"captions {version}: {missing} queries not in the caption table kept their text", flush=True)
    return TVMarsSplits(query=queries, gallery=splits.gallery, source=f"{splits.source}#captions_{version}")


def person_of(table: dict[str, dict[str, str]], track_ids: list[str]) -> list[str]:
    """Real-person id per tracklet; a tracklet not in the table is its own person."""

    return [(table.get(t) or {}).get("person_id") or t for t in track_ids]


def tracklet_and_person_positives(
    query_tracks: list[str],
    gallery_tracks: list[str],
    table: dict[str, dict[str, str]],
) -> tuple[list[set[int]], list[set[int]]]:
    """Gallery indices that count as correct, per query: own tracklet / same real person."""

    index = {t: i for i, t in enumerate(gallery_tracks)}
    persons = person_of(table, gallery_tracks)
    by_person: dict[str, set[int]] = {}
    for i, p in enumerate(persons):
        by_person.setdefault(p, set()).add(i)
    tracklet, person = [], []
    for track in query_tracks:
        if track not in index:
            raise KeyError(f"query track {track!r} is not in the gallery")
        own = index[track]
        tracklet.append({own})
        person.append(set(by_person[persons[own]]))
    return tracklet, person

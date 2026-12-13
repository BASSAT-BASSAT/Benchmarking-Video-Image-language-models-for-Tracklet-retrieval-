"""ICFG-PEDES official test split (in-domain test for the fine-tuned families).

Source: Hugging Face ``cjc/ICFG-PEDES`` (one zip). Only ``ICFG-PEDES.json`` and the
test JPEGs are extracted; the bundled ``*.pkl`` files are never opened. Layout after
:func:`download_icfg_pedes`::

    <root>/ICFG-PEDES.json      records with split / id / file_path / captions
    <root>/imgs/<file_path>     test images only

Each image is a one-frame gallery item; each caption is a query whose positives are
every image of the same identity (standard text-based person search protocol).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from shawaf_vlm.data.rstpreid import camera_id_from_name
from shawaf_vlm.data.tv_mars import CaptionQuery, GalleryTracklet, TVMarsSplits

HF_REPO = "cjc/ICFG-PEDES"
ZIP_NAME = "ICFG-PDES.zip"
META_NAME = "ICFG-PEDES.json"
ROOT_ENV = "SHAWAF_ICFG_ROOT"


def default_icfg_root() -> Path:
    raw = os.environ.get(ROOT_ENV, "").strip()
    return Path(raw) if raw else Path.home() / ".cache" / "shawaf_vlm" / "ICFG-PEDES"


def discover_local_icfg() -> Path | None:
    root = default_icfg_root()
    return root if (root / META_NAME).is_file() else None


def download_icfg_pedes(root: Path | str | None = None, split: str = "test", token: str | None = None) -> Path:
    """Fetch the Hub zip and extract the JSON plus the images of ``split`` only."""

    import zipfile

    from huggingface_hub import hf_hub_download

    dest = Path(root) if root is not None else default_icfg_root()
    if (dest / META_NAME).is_file() and (dest / f".{split}_done").is_file():
        return dest
    archive = hf_hub_download(HF_REPO, ZIP_NAME, repo_type="dataset", token=token)
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as zf:
        meta_name = next(n for n in zf.namelist() if n.endswith(META_NAME))
        prefix = meta_name.rsplit("/", 1)[0] + "/imgs/"
        records = json.loads(zf.read(meta_name))
        (dest / META_NAME).write_text(json.dumps(records), encoding="utf-8")
        for record in records:
            if str(record.get("split")) != split:
                continue
            rel = str(record["file_path"]).lstrip("/")
            out = dest / "imgs" / rel
            if out.is_file():
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(zf.read(prefix + rel))
    (dest / f".{split}_done").write_text("ok", encoding="utf-8")
    return dest


def load_icfg_pedes(split: str = "test", root: Path | str | None = None) -> TVMarsSplits:
    base = Path(root) if root is not None else discover_local_icfg()
    if base is None or not (base / META_NAME).is_file():
        raise FileNotFoundError(
            f"ICFG-PEDES not found (set {ROOT_ENV} or call download_icfg_pedes(); Hub {HF_REPO})."
        )
    records = json.loads((base / META_NAME).read_text(encoding="utf-8"))
    queries: list[CaptionQuery] = []
    gallery: list[GalleryTracklet] = []
    for record in records:
        if str(record.get("split")) != split:
            continue
        image = base / "imgs" / str(record["file_path"]).lstrip("/")
        if not image.is_file():
            continue
        pid = int(record["id"])
        cam = camera_id_from_name(image.name)
        track_id = str(record["file_path"]).lstrip("/")
        gallery.append(GalleryTracklet(crop_paths=(image,), person_id=pid, camera_id=cam, track_id=track_id))
        for caption in record.get("captions") or []:
            text = str(caption).strip()
            if text:
                queries.append(CaptionQuery(text=text, person_id=pid, camera_id=cam, track_id=track_id, crop_paths=(image,)))
    if not gallery:
        raise FileNotFoundError(f"No ICFG-PEDES {split} images under {base}")
    return TVMarsSplits(query=queries, gallery=gallery, source=f"icfg_pedes:{split}")

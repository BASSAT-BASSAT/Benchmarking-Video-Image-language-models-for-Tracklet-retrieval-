#!/usr/bin/env python3
"""Pack prepared Alexandria for a private Kaggle dataset upload.

Creates a folder + zip Kaggle can ingest via UI or CLI::

    python scripts/pack_alexandria_kaggle.py

Then either:
  - Upload ``build/kaggle_datasets/shawaf-alexandria-ood.zip`` in the Kaggle
    "New Dataset" UI (keep private), or
  - ``kaggle datasets create -p build/kaggle_datasets/shawaf-alexandria-ood --dir-mode zip``

Layout inside the archive (matches repo paths so eval scripts just work)::

    datasets/alexandria/prepared/...
    datasets/alexandria/metadata/...
    datasets/alexandria/actions.csv
    datasets/alexandria/semantic_pairs.csv
    dataset-metadata.json

Never include raw Videos-taken_by_us or Annotations source zips (larger, not needed
for OOD eval once prepared crops exist).
"""

from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "datasets" / "alexandria"
OUT_DIR = ROOT / "build" / "kaggle_datasets" / "shawaf-alexandria-ood"
ZIP_PATH = OUT_DIR.with_suffix(".zip")

# Keep the pack eval-ready and small (~150 MB prepared crops).
INCLUDE_FILES = (
    "actions.csv",
    "semantic_pairs.csv",
    "alexandria_manifest.json",
)
INCLUDE_DIRS = (
    "prepared",
    "metadata",
)

DATASET_METADATA = {
    "title": "SHAWAF Alexandria OOD (private)",
    "id": "bassatbassat/shawaf-alexandria-ood",
    "licenses": [{"name": "other", "path": None}],
    "keywords": ["person-retrieval", "surveillance", "ood-eval"],
    "subtitle": "Prepared Alexandria tracklet crops + captions for SHAWAF OOD eval",
    "description": (
        "PRIVATE test set for SHAWAF text-to-tracklet. Prepared JPEG crops + "
        "metadata JSONL + reviewed actions.csv / semantic_pairs.csv.\n\n"
        "**Do not train or calibrate on this data.** Eval only "
        "(alexandria:all via scripts/eval_finetuned.py / rescore.py).\n\n"
        "Expected path after attach: "
        "`/kaggle/input/shawaf-alexandria-ood/datasets/alexandria/`.\n"
        "Symlink or copy that folder to `<repo>/datasets/alexandria` before eval."
    ),
}


def _copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> None:
    if not (SRC / "prepared").is_dir() or not (SRC / "metadata").is_dir():
        raise SystemExit(f"Missing prepared Alexandria under {SRC}")
    if not (SRC / "actions.csv").is_file():
        raise SystemExit(f"Missing {SRC / 'actions.csv'}")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    alex_dst = OUT_DIR / "datasets" / "alexandria"
    alex_dst.mkdir(parents=True)

    for name in INCLUDE_DIRS:
        _copy_tree(SRC / name, alex_dst / name)
    for name in INCLUDE_FILES:
        src = SRC / name
        if src.is_file():
            shutil.copy2(src, alex_dst / name)

    (OUT_DIR / "dataset-metadata.json").write_text(
        json.dumps(DATASET_METADATA, indent=2) + "\n", encoding="utf-8"
    )
    (OUT_DIR / "README.md").write_text(
        "# SHAWAF Alexandria OOD (private)\n\n"
        "Prepared crops for Kaggle OOD eval. **Eval only — never train.**\n\n"
        "After attaching as a Kaggle dataset input named `shawaf-alexandria-ood`:\n\n"
        "```python\n"
        "from pathlib import Path\n"
        "import os\n"
        "src = Path('/kaggle/input/shawaf-alexandria-ood/datasets/alexandria')\n"
        "dst = Path('datasets/alexandria')\n"
        "dst.parent.mkdir(parents=True, exist_ok=True)\n"
        "if not dst.exists():\n"
        "    os.symlink(src, dst)  # or shutil.copytree\n"
        "```\n",
        encoding="utf-8",
    )

    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    # Zip roots at archive top-level so Kaggle mounts:
    # /kaggle/input/<slug>/datasets/alexandria/...
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for path in OUT_DIR.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(OUT_DIR).as_posix())

    n_files = sum(1 for p in OUT_DIR.rglob("*") if p.is_file())
    size_mb = ZIP_PATH.stat().st_size / (1024**2)
    print(f"folder: {OUT_DIR} ({n_files} files)")
    print(f"zip:    {ZIP_PATH} ({size_mb:.1f} MiB)")
    print("Upload the zip (or folder) as a PRIVATE Kaggle dataset.")
    print("Suggested slug: bassatbassat/shawaf-alexandria-ood")


if __name__ == "__main__":
    main()

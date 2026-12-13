#!/usr/bin/env python3
"""Build a deterministic 500-sample PTQ calibration manifest (train-only).

Sources: RSTPReid train + TVPReid train packaged under ``finetune_data/``.
Never reads Alexandria, GroOT, or any test split.

Writes::

    <out>/manifest.jsonl
    <out>/manifest_meta.json
    <out>/tensors/<image_size>/000000.pt   (optional, --materialize)

CPU-only by default.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.finetune.data import FORBIDDEN_SOURCES, FinetuneSample, load_jsonl  # noqa: E402

DEFAULT_SOURCES = ("rstpreid", "tvpreid")
DEFAULT_SIZES = (224, 336, 384)
CALIB_REVISION = "pe-calib-v1"


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _resolve_image(sample: FinetuneSample) -> Path:
    base = Path(sample.base_dir)
    candidate = base / "images" / sample.image
    if candidate.is_file():
        return candidate
    alt = base / sample.image
    if alt.is_file():
        return alt
    raise FileNotFoundError(f"missing image for {sample.person_id}: {sample.image}")


def _identity_balanced_sample(
    rows: list[FinetuneSample],
    *,
    n: int,
    seed: int,
) -> list[FinetuneSample]:
    """Round-robin across person_ids so calibration is not dominated by one ID."""

    by_pid: dict[str, list[FinetuneSample]] = defaultdict(list)
    for row in rows:
        by_pid[row.person_id].append(row)
    rng = random.Random(seed)
    pids = sorted(by_pid)
    rng.shuffle(pids)
    for pid in pids:
        rng.shuffle(by_pid[pid])

    picked: list[FinetuneSample] = []
    cursor = {pid: 0 for pid in pids}
    while len(picked) < n and pids:
        progress = False
        next_pids: list[str] = []
        for pid in pids:
            idx = cursor[pid]
            bucket = by_pid[pid]
            if idx >= len(bucket):
                continue
            picked.append(bucket[idx])
            cursor[pid] = idx + 1
            progress = True
            next_pids.append(pid)
            if len(picked) >= n:
                break
        if not progress:
            break
        pids = next_pids
    if len(picked) < n:
        raise RuntimeError(f"only {len(picked)} train rows available; need {n}")
    return picked


def _load_train_rows(data_root: Path, sources: tuple[str, ...]) -> list[FinetuneSample]:
    rows: list[FinetuneSample] = []
    missing: list[str] = []
    for source in sources:
        path = data_root / source / "train.jsonl"
        if not path.is_file():
            missing.append(source)
            continue
        loaded = load_jsonl(path)
        for sample in loaded:
            if sample.split.lower() != "train":
                continue
            if sample.source.lower() in FORBIDDEN_SOURCES:
                raise ValueError(f"forbidden source in calib pool: {sample.source}")
            rows.append(sample)
    if not rows:
        raise FileNotFoundError(
            f"no train.jsonl under {data_root} for sources={sources}; missing={missing}"
        )
    if missing:
        print(f"warning: missing packaged sources {missing}; continuing with {len(rows)} rows", flush=True)
    return rows


def _materialize(sample: FinetuneSample, image_path: Path, size: int, dest: Path) -> None:
    import torch
    from torchvision import transforms

    tfm = transforms.Compose(
        [
            transforms.Resize((size, size), interpolation=transforms.InterpolationMode.BICUBIC),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=(0.48145466, 0.4578275, 0.40821073),
                std=(0.26862954, 0.26130258, 0.27577711),
            ),
        ]
    )
    with Image.open(image_path) as img:
        tensor = tfm(img.convert("RGB"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    torch.save({"image": tensor, "caption": sample.captions[0], "person_id": sample.person_id}, dest)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-root", type=Path, default=ROOT / "finetune_data")
    parser.add_argument("--sources", default=",".join(DEFAULT_SOURCES))
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "optimization" / "calib")
    parser.add_argument("--n", type=int, default=500)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--sizes", default=",".join(str(s) for s in DEFAULT_SIZES))
    parser.add_argument(
        "--materialize",
        action="store_true",
        help="Write resized float tensors under out/tensors/<size>/ (CPU).",
    )
    args = parser.parse_args(argv)

    sources = tuple(s.strip() for s in args.sources.split(",") if s.strip())
    sizes = tuple(int(s) for s in args.sizes.split(",") if s.strip())
    rows = _load_train_rows(args.data_root, sources)
    picked = _identity_balanced_sample(rows, n=args.n, seed=args.seed)

    args.out.mkdir(parents=True, exist_ok=True)
    manifest_path = args.out / "manifest.jsonl"
    records: list[dict] = []
    with manifest_path.open("w", encoding="utf-8") as handle:
        for index, sample in enumerate(picked):
            image_path = _resolve_image(sample)
            try:
                image_rel = str(image_path.resolve().relative_to(ROOT.resolve()))
            except ValueError:
                image_rel = str(image_path)
            record = {
                "index": index,
                "source": sample.source,
                "person_id": sample.person_id,
                "image": image_rel,
                "image_abs": str(image_path.resolve()),
                "caption": sample.captions[0],
                "captions": list(sample.captions),
                "sha256": _sha256_file(image_path),
                "seed": args.seed,
                "revision": CALIB_REVISION,
                "image_sizes": list(sizes),
            }
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            records.append(record)
            if args.materialize:
                for size in sizes:
                    dest = args.out / "tensors" / str(size) / f"{index:06d}.pt"
                    _materialize(sample, image_path, size, dest)

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "n": len(records),
        "seed": args.seed,
        "revision": CALIB_REVISION,
        "sources_requested": list(sources),
        "sources_present": sorted({r["source"] for r in records}),
        "unique_person_ids": len({r["person_id"] for r in records}),
        "image_sizes": list(sizes),
        "materialized": bool(args.materialize),
        "manifest": str(manifest_path.resolve().relative_to(ROOT.resolve())),
        "protocol": "docs/quantization_protocol.md",
        "forbidden_note": "train-only RSTPReid/TVPReid; never Alexandria/GroOT/test",
    }
    meta_path = args.out / "manifest_meta.json"
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(
        f"wrote {manifest_path} n={len(records)} persons={meta['unique_person_ids']} "
        f"sources={meta['sources_present']}",
        flush=True,
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Package public person-description data for Kaggle fine-tuning.

Writes::

    finetune_data/<source>/images/...
    finetune_data/<source>/train.jsonl
    finetune_data/<source>/val.jsonl

Never includes Alexandria, GroOT, or any *test* split.

Examples::

    python scripts/build_finetune_dataset.py --source rstpreid
    python scripts/build_finetune_dataset.py --source tvpreid
    python scripts/build_finetune_dataset.py --source cuhk_pedes   # Hub Parquet
    python scripts/build_finetune_dataset.py --source icfg_pedes   # Hub zip (json + jpgs only)
    python scripts/build_finetune_dataset.py --source synth_pedes --max-images 40000
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.data.rstpreid import download_rstpreid, load_rstpreid  # noqa: E402
from shawaf_vlm.data.tvpreid import download_tvpreid  # noqa: E402
from shawaf_vlm.data.hub_video import read_jsonl  # noqa: E402
from shawaf_vlm.sampling import (  # noqa: E402
    _pad_frames,
    _read_fps_rgb_frames,
    _read_uniform_rgb_frames,
    sliding_windows,
)

TARGET_HEIGHT = 384
TVPREID_CONFIGS = ("prid", "ilids", "duke")
# Match eval ``reid_8fps_n64`` + ``uniform8`` (window=8, stride=4).
DEFAULT_SAMPLE_FPS = 8.0
DEFAULT_MAX_FRAMES = 64
DEFAULT_WINDOW = 8
DEFAULT_STRIDE = 4


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--source",
        required=True,
        choices=("rstpreid", "tvpreid", "cuhk_pedes", "icfg_pedes", "synth_pedes", "hico_det", "ava_actions"),
    )
    parser.add_argument("--ava-videos", type=int, default=40, help="AVA hosted videos to download (picked by target-action density)")
    parser.add_argument("--ava-val", type=int, default=600, help="AVA validation crops (action-retrieval val)")
    parser.add_argument("--synth-shards", type=int, default=1, help="SYNTH-PEDES Parquet shards to read (~45k images each)")
    parser.add_argument("--out", type=Path, default=ROOT / "finetune_data")
    parser.add_argument("--hf", default=None, help="Hugging Face dataset id for CUHK / ICFG")
    parser.add_argument("--max-images", type=int, default=None, help="Cap for smoke tests")
    parser.add_argument("--height", type=int, default=TARGET_HEIGHT)
    parser.add_argument(
        "--frames-per-video",
        type=int,
        default=None,
        help="Deprecated alias: sets --window (uniform fallback size)",
    )
    parser.add_argument("--sample-fps", type=float, default=DEFAULT_SAMPLE_FPS, help="TVPReid dense decode FPS")
    parser.add_argument("--max-frames", type=int, default=DEFAULT_MAX_FRAMES, help="TVPReid cap before windowing")
    parser.add_argument("--window", type=int, default=DEFAULT_WINDOW, help="Sliding window size (eval uniform8)")
    parser.add_argument("--stride", type=int, default=DEFAULT_STRIDE, help="Sliding window stride")
    args = parser.parse_args()

    if args.frames_per_video is not None:
        args.window = int(args.frames_per_video)

    dest = args.out / args.source
    images_dir = dest / "images"
    images_dir.mkdir(parents=True, exist_ok=True)

    if args.source == "rstpreid":
        train_rows, val_rows = _package_rstpreid(images_dir, args.height, args.max_images)
    elif args.source == "tvpreid":
        train_rows, val_rows = _package_tvpreid(
            images_dir,
            args.height,
            args.max_images,
            sample_fps=args.sample_fps,
            max_frames=args.max_frames,
            window=args.window,
            stride=args.stride,
        )
    elif args.source == "cuhk_pedes":
        train_rows, val_rows = _package_cuhk(images_dir, args.hf or CUHK_HF, args.height, args.max_images)
    elif args.source == "icfg_pedes":
        train_rows, val_rows = _package_icfg(images_dir, args.hf or ICFG_HF, args.height, args.max_images)
    elif args.source == "hico_det":
        train_rows, val_rows = _package_hico(images_dir, args.hf or HICO_HF, args.height, args.max_images)
    elif args.source == "ava_actions":
        train_rows, val_rows = _package_ava(
            images_dir, args.hf or AVA_HF, args.height, args.max_images, max_videos=args.ava_videos, val_images=args.ava_val
        )
    else:
        train_rows, val_rows = _package_synth(
            images_dir, args.hf or SYNTH_HF, args.height, args.max_images, args.synth_shards
        )

    _write_jsonl(dest / "train.jsonl", train_rows)
    _write_jsonl(dest / "val.jsonl", val_rows)
    print(
        f"wrote {dest}: train={len(train_rows)} val={len(val_rows)} images under {images_dir}",
        flush=True,
    )


def _package_rstpreid(images_dir: Path, height: int, max_images: int | None):
    root = download_rstpreid()
    train_rows: list[dict] = []
    val_rows: list[dict] = []
    # Prefer raw captions file so we keep multi-caption rows intact.
    captions_path = root / "data_captions.json"
    records = json.loads(captions_path.read_text(encoding="utf-8"))
    count = 0
    for record in records:
        split = str(record.get("split", "")).lower()
        if split == "validation":
            split = "val"
        if split not in ("train", "val"):
            continue  # never package test
        img_rel = str(record.get("img_path", "")).replace("\\", "/").lstrip("/")
        src = root / img_rel if img_rel.startswith("imgs/") else root / "imgs" / Path(img_rel).name
        if not src.is_file():
            # load_rstpreid-compatible fallback
            from shawaf_vlm.data.rstpreid import _image_path

            src = _image_path(root, str(record.get("img_path", "")))
        if not src.is_file():
            continue
        person_id = f"rstpreid_{int(record['id'])}"
        captions = record.get("captions") or []
        if isinstance(captions, str):
            captions = [captions]
        captions = [str(c).strip() for c in captions if str(c).strip()]
        if not captions:
            continue
        rel_name = f"{person_id}_{src.stem}.jpg"
        _resize_copy(src, images_dir / rel_name, height)
        row = {
            "image": f"images/{rel_name}",
            "person_id": person_id,
            "captions": captions,
            "split": split,
            "source": "rstpreid",
        }
        (train_rows if split == "train" else val_rows).append(row)
        count += 1
        if max_images is not None and count >= max_images:
            break
    if not train_rows:
        # Sanity: ensure loader sees train via public API
        _ = load_rstpreid(root, split="train")
        raise RuntimeError("No RSTPReid train rows packaged")
    return train_rows, val_rows


def _package_tvpreid(
    images_dir: Path,
    height: int,
    max_images: int | None,
    *,
    sample_fps: float = DEFAULT_SAMPLE_FPS,
    max_frames: int = DEFAULT_MAX_FRAMES,
    window: int = DEFAULT_WINDOW,
    stride: int = DEFAULT_STRIDE,
    splits: tuple[str, ...] = ("train", "val"),
):
    """Download TVPReid train+val; dense 8fps decode + sliding windows → stills.

    Matches eval ``reid_8fps_n64`` (sample_fps=8, max_frames=64) and ``uniform8``
    windows (window=8, stride=4). PE is an image encoder, so each unique frame in
    those windows becomes a still with the tracklet captions.
    """

    train_rows: list[dict] = []
    val_rows: list[dict] = []
    count = 0
    print(
        f"TVPReid package: sample_fps={sample_fps:g} max_frames={max_frames} "
        f"window={window} stride={stride}",
        flush=True,
    )
    for split in splits:
        root = download_tvpreid(configs=TVPREID_CONFIGS, split=split)
        for config in TVPREID_CONFIGS:
            jsonl = root / "metadata" / f"{config}-{split}.jsonl"
            if not jsonl.is_file():
                print(f"skip missing {jsonl}", flush=True)
                continue
            for row in read_jsonl(jsonl):
                video_rel = str(row.get("video", "")).replace("\\", "/")
                video_path = root / video_rel
                if not video_path.is_file():
                    continue
                video_id = str(row.get("video_id", video_path.stem))
                person_id = f"tvpreid_{config}_{video_id}"
                captions = row.get("captions") or []
                if isinstance(captions, str):
                    captions = [captions]
                captions = [str(c).strip() for c in captions if str(c).strip()]
                if not captions:
                    continue
                frames = _tvpreid_window_frames(
                    video_path,
                    sample_fps=sample_fps,
                    max_frames=max_frames,
                    window=window,
                    stride=stride,
                )
                if not frames:
                    continue
                for fi, frame in enumerate(frames):
                    rel_name = f"{person_id}_f{fi:03d}.jpg"
                    _save_array(frame, images_dir / rel_name, height)
                    record = {
                        "image": f"images/{rel_name}",
                        "person_id": person_id,
                        "captions": captions,
                        "split": split,
                        "source": "tvpreid",
                    }
                    (train_rows if split == "train" else val_rows).append(record)
                    count += 1
                    if max_images is not None and count >= max_images:
                        return train_rows, val_rows
    if not train_rows and "train" in splits:
        raise RuntimeError("No TVPReid train frames packaged")
    return train_rows, val_rows


def _tvpreid_window_frames(
    video_path: Path,
    *,
    sample_fps: float,
    max_frames: int,
    window: int,
    stride: int,
) -> list[np.ndarray]:
    """Dense FPS sample, then keep unique frames covered by sliding windows."""

    dense = _read_fps_rgb_frames(video_path, sample_fps=sample_fps, max_frames=max_frames)
    if not dense:
        dense = _read_uniform_rgb_frames(video_path, max(1, window))
    if not dense:
        return []
    if len(dense) < window:
        dense = _pad_frames(dense, window)

    # sliding_windows expects Paths; use placeholder paths keyed by index.
    placeholders = [Path(f"{i:05d}") for i in range(len(dense))]
    windows = sliding_windows(placeholders, window=window, stride=stride)
    keep: list[int] = []
    seen: set[int] = set()
    for win in windows:
        for path in win:
            idx = int(path.name)
            if idx not in seen:
                seen.add(idx)
                keep.append(idx)
    keep.sort()
    return [dense[i] for i in keep]


def _save_array(frame: np.ndarray, dest: Path, height: int) -> None:
    _save_pil(Image.fromarray(frame.astype(np.uint8)), dest, height)


CUHK_HF = "MaulikMadhavi/CUHK-PEDES-processed"
ICFG_HF = "cjc/ICFG-PEDES"
ICFG_ZIP = "ICFG-PDES.zip"
SYNTH_HF = "tuandunghcmut/SYNTH-PEDES"


def _hub_files(repo_id: str, prefix: str = "data/", suffix: str = ".parquet") -> list[str]:
    from huggingface_hub import list_repo_files

    return sorted(f for f in list_repo_files(repo_id, repo_type="dataset") if f.startswith(prefix) and f.endswith(suffix))


def _hub_get(repo_id: str, filename: str) -> Path:
    from huggingface_hub import hf_hub_download

    return Path(hf_hub_download(repo_id, filename, repo_type="dataset"))


def _iter_parquet_rows(path: Path, columns: list[str]):
    import pyarrow.parquet as pq

    handle = pq.ParquetFile(path)
    for group in range(handle.num_row_groups):
        for row in handle.read_row_group(group, columns=columns).to_pylist():
            yield row


def _save_image_bytes(data: bytes, dest: Path, height: int) -> None:
    import io

    if dest.is_file():
        return
    with Image.open(io.BytesIO(data)) as image:
        _save_pil(image, dest, height)


def _package_cuhk(images_dir: Path, hf_id: str, height: int, max_images: int | None):
    """CUHK-PEDES official train split (34k images, ~11k ids) from Hub Parquet.

    The mirror stores every caption of a person on each of that person's
    images, and its filenames lost the sub-dataset folder (ids can collide
    across CUHK01/CUHK03/Market/...). The caption list is unique per person, so
    it is the identity key. 5% of identities are held out as val.
    """

    files = _hub_files(hf_id)
    if not files:
        raise SystemExit(f"No Parquet shards in {hf_id}")
    pid_of: dict[tuple[str, ...], int] = {}
    staged: list[tuple[int, str, list[str]]] = []
    count = 0
    for name in files:
        shard = _hub_get(hf_id, name)
        for row in _iter_parquet_rows(shard, ["image", "text", "filename"]):
            captions = [str(c).strip() for c in (row.get("text") or []) if str(c).strip()]
            image = row.get("image") or {}
            if not captions or not image.get("bytes"):
                continue
            key = tuple(captions)
            pid = pid_of.setdefault(key, len(pid_of))
            rel_name = f"cuhk_{pid:05d}_{count:06d}.jpg"
            _save_image_bytes(image["bytes"], images_dir / rel_name, height)
            staged.append((pid, rel_name, captions))
            count += 1
            if max_images is not None and count >= max_images:
                break
        if max_images is not None and count >= max_images:
            break
    val_ids = set(range(0, len(pid_of), 20))  # 5% of identities, deterministic
    train_rows: list[dict] = []
    val_rows: list[dict] = []
    for pid, rel_name, captions in staged:
        split = "val" if pid in val_ids else "train"
        record = {
            "image": f"images/{rel_name}",
            "person_id": f"cuhk_{pid}",
            "captions": captions,
            "split": split,
            "source": "cuhk_pedes",
        }
        (val_rows if split == "val" else train_rows).append(record)
    print(f"CUHK-PEDES: {count} images, {len(pid_of)} identities", flush=True)
    return train_rows, val_rows


def _package_icfg(images_dir: Path, hf_id: str, height: int, max_images: int | None):
    """ICFG-PEDES official ``train`` split (34,674 images, 3,102 ids) from the Hub zip.

    Reads only ``ICFG-PEDES.json`` and the JPEGs; the bundled ``*.pkl`` files
    are never opened. The ``split`` field is authoritative (the image folder
    names do not match it).
    """

    import zipfile

    archive = _hub_get(hf_id, ICFG_ZIP)
    train_rows: list[dict] = []
    with zipfile.ZipFile(archive) as zf:
        meta_name = next(n for n in zf.namelist() if n.endswith("ICFG-PEDES.json"))
        prefix = meta_name.rsplit("/", 1)[0] + "/imgs/"
        records = json.loads(zf.read(meta_name))
        for record in records:
            if str(record.get("split")) != "train":
                continue  # never package test
            captions = [str(c).strip() for c in record.get("captions") or [] if str(c).strip()]
            if not captions:
                continue
            member = prefix + str(record["file_path"]).lstrip("/")
            rel_name = f"icfg_{Path(member).name}"
            dest = images_dir / rel_name
            if not dest.is_file():
                _save_image_bytes(zf.read(member), dest, height)
            train_rows.append(
                {
                    "image": f"images/{rel_name}",
                    "person_id": f"icfg_{int(record['id'])}",
                    "captions": captions,
                    "split": "train",
                    "source": "icfg_pedes",
                }
            )
            if max_images is not None and len(train_rows) >= max_images:
                break
    print(f"ICFG-PEDES: {len(train_rows)} train images", flush=True)
    return train_rows, []


def _package_synth(images_dir: Path, hf_id: str, height: int, max_images: int | None, shards: int):
    """SYNTH-PEDES (PLIP) slice: MLLM-captioned LUPerson crops, train only.

    Its ``person_id`` groups are noisy (one id can show different outfits), so
    every image is its own identity: no false positives in the identity loss.
    Captions: ``caption_0``, ``caption_1`` and ``prompt_caption`` when present.
    """

    files = _hub_files(hf_id)
    limit = max_images or 40000
    train_rows: list[dict] = []
    for name in files[: max(1, shards)]:
        shard = _hub_get(hf_id, name)
        for row in _iter_parquet_rows(shard, ["image", "person_id", "caption_0", "caption_1", "prompt_caption"]):
            captions = [str(row.get(k) or "").strip() for k in ("caption_0", "caption_1", "prompt_caption")]
            captions = [c for c in captions if c]
            image = row.get("image") or {}
            if not captions or not image.get("bytes"):
                continue
            idx = len(train_rows)
            rel_name = f"synth_{int(row['person_id'])}_{idx:07d}.jpg"
            _save_image_bytes(image["bytes"], images_dir / rel_name, height)
            train_rows.append(
                {
                    "image": f"images/{rel_name}",
                    "person_id": f"synth_{idx}",
                    "captions": captions,
                    "split": "train",
                    "source": "synth_pedes",
                }
            )
            if len(train_rows) >= limit:
                break
        try:
            shard.unlink()  # free disk: the Parquet is ~0.45 GB per shard
        except OSError:
            pass
        if len(train_rows) >= limit:
            break
    print(f"SYNTH-PEDES: {len(train_rows)} images", flush=True)
    return train_rows, []


HICO_HF = "maelic/HICO-DET-coco-format"
AVA_HF = "TornadoLabs/ava-actions"


def _crop_person(image: Image.Image, box_xyxy, pad: float = 0.08) -> Image.Image:
    x1, y1, x2, y2 = box_xyxy
    w, h = x2 - x1, y2 - y1
    x1, x2 = max(0, x1 - pad * w), min(image.width, x2 + pad * w)
    y1, y2 = max(0, y1 - pad * h), min(image.height, y2 + pad * h)
    return image.crop((int(x1), int(y1), int(x2), int(y2)))


def _inside_fraction(obj_xyxy, box_xyxy) -> float:
    ix1, iy1 = max(obj_xyxy[0], box_xyxy[0]), max(obj_xyxy[1], box_xyxy[1])
    ix2, iy2 = min(obj_xyxy[2], box_xyxy[2]), min(obj_xyxy[3], box_xyxy[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area = max(1e-6, (obj_xyxy[2] - obj_xyxy[0]) * (obj_xyxy[3] - obj_xyxy[1]))
    return inter / area


def _package_hico(images_dir: Path, hf_id: str, height: int, max_images: int | None, seed: int = 0):
    """HICO-DET train: one crop per person with its verb+object interactions as captions.

    Keeps an interaction only if the object lies mostly inside the (padded)
    person box, so the crop actually shows it (a phone at the ear, a cup in
    hand). Crops with target verbs (phone, drinking, eating, reading, laptop,
    sitting, hugging, ...) are always kept; others with probability 0.3.
    Test split never read.
    """

    import io
    import random as _random

    from shawaf_vlm.finetune.action_captions import HICO_TARGET_VERBS, hico_captions, hico_signature

    rng = _random.Random(seed)
    cats = json.loads(_hub_get(hf_id, "categories.json").read_text(encoding="utf-8"))
    obj_name = {c["id"]: c["name"] for c in cats["categories"]}
    verb_name = {c["id"]: c["name"] for c in cats["rel_categories"]}
    hand_objects = {"cup", "bottle", "wine_glass", "cell_phone", "book", "laptop", "remote", "keyboard", "mouse"}
    limit = max_images or 25000
    rows: list[dict] = []
    for name in [f for f in _hub_files(hf_id) if "/train-" in f]:
        shard = _hub_get(hf_id, name)
        for rec in _iter_parquet_rows(shard, ["image", "image_id", "objects", "relations"]):
            objects = {o["id"]: o for o in rec.get("objects") or []}
            by_subject: dict[int, list[tuple[str, str]]] = {}
            for rel in rec.get("relations") or []:
                subj, obj = objects.get(rel["subject_id"]), objects.get(rel["object_id"])
                if subj is None or obj is None or obj_name.get(subj["category_id"]) != "person":
                    continue
                sx, sy, sw, sh = subj["bbox"]
                ox, oy, ow, oh = obj["bbox"]
                padded = (sx - 0.15 * sw, sy - 0.15 * sh, sx + 1.15 * sw, sy + 1.15 * sh)
                o_name = obj_name.get(obj["category_id"], "")
                need = 0.1 if o_name == "person" else 0.3
                if _inside_fraction((ox, oy, ox + ow, oy + oh), padded) < need:
                    continue
                by_subject.setdefault(rel["subject_id"], []).append((verb_name[rel["predicate_id"]], o_name))
            if not by_subject:
                continue
            image = None
            for sid, pairs in by_subject.items():
                verbs = {v for v, _ in pairs}
                target = any(
                    v in HICO_TARGET_VERBS and (v not in {"holding", "carrying", "watching"} or o in hand_objects)
                    for v, o in pairs
                )
                if not target and rng.random() > 0.3:
                    continue
                sx, sy, sw, sh = objects[sid]["bbox"]
                if sh < 96 or sw < 24 or sh < 0.8 * sw:  # tiny, or a wide partial view (a hand, a lap)
                    continue
                if image is None:
                    image = Image.open(io.BytesIO(rec["image"]["bytes"])).convert("RGB")
                rel_name = f"hico_{rec['image_id']}_{sid}.jpg"
                dest = images_dir / rel_name
                if not dest.is_file():
                    _save_pil(_crop_person(image, (sx, sy, sx + sw, sy + sh)), dest, height)
                rows.append(
                    {
                        "image": f"images/{rel_name}",
                        "person_id": f"hico_{rec['image_id']}_{sid}",
                        "captions": hico_captions(pairs, rng),
                        "group": hico_signature(pairs),
                        "split": "train",
                        "source": "hico_det",
                    }
                )
                if len(rows) >= limit:
                    break
            if len(rows) >= limit:
                break
        try:
            shard.unlink()
        except OSError:
            pass
        print(f"HICO-DET: {len(rows)} crops after {name}", flush=True)
        if len(rows) >= limit:
            break
    return rows, []


def _ffmpeg_exe() -> str:
    import shutil

    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # pip install imageio-ffmpeg

    return imageio_ffmpeg.get_ffmpeg_exe()


def _package_ava(
    images_dir: Path,
    hf_id: str,
    height: int,
    max_images: int | None,
    max_videos: int = 40,
    val_images: int = 600,
    seed: int = 0,
    workers: int = 3,
):
    """AVA atomic actions: person crops from movie keyframes (1 fps) with composed captions.

    Videos are full movies (~0.1-3.5 GB), so only ``max_videos`` hosted videos
    are used, picked by how many rare target actions (phone, drinking, eating,
    reading, fighting, ...) they hold per GB. Each video is downloaded, the
    annotated 15-minute span is decoded at 1 fps with ffmpeg, the chosen boxes
    are cropped and the video is deleted. Per-signature caps keep "standing and
    watching someone" from drowning out the rare actions. Train crops come from
    AVA train; a small val set from AVA validation (person_id = action
    signature, so any crop doing the same thing counts as a hit).
    """

    import random as _random
    import shutil
    import subprocess
    import tempfile
    from collections import Counter, defaultdict
    from concurrent.futures import ThreadPoolExecutor

    import pandas as pd
    import requests

    from shawaf_vlm.finetune.action_captions import AVA_TARGET, AVA_WEAK, ava_captions, ava_signature

    rng = _random.Random(seed)
    ann = pd.read_parquet(_hub_get(hf_id, "captions.parquet"))
    ann["video_id"] = ann["video_id"].astype(str).str.strip()
    meta = [json.loads(line) for line in _hub_get(hf_id, "metadata.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    hosted = {str(r["video_id"]).strip(): r for r in meta if r.get("video_url") and (r.get("size_bytes") or 0) <= 1.6e9}
    ann = ann[ann["video_id"].isin(hosted)]
    boxes = (
        ann.groupby(["video_id", "frame_timestamp", "person_id", "x1", "y1", "x2", "y2", "split"])["action_name"]
        .apply(list)
        .reset_index()
    )
    freq = Counter(a for labels in boxes["action_name"] for a in labels)

    def rarity(labels) -> float:
        return max((1.0 / freq[a] for a in labels if a in AVA_TARGET), default=0.0)

    boxes["rarity"] = boxes["action_name"].map(rarity)
    score = boxes[boxes["split"] == "train"].groupby("video_id")["rarity"].sum()
    gb = pd.Series({k: hosted[k]["size_bytes"] / 1e9 for k in score.index})
    ranked = (score / gb.clip(lower=0.2)).sort_values(ascending=False)
    val_videos = boxes[boxes["split"] != "train"].groupby("video_id")["rarity"].sum().sort_values(ascending=False)
    chosen = list(ranked.index[:max_videos]) + [v for v in val_videos.index[:4] if v not in ranked.index[:max_videos]]

    limit = max_images or 25000
    cap_per_signature = max(150, limit // 40)
    sig_count: Counter = Counter()
    picked: dict[str, list[dict]] = defaultdict(list)
    n_train = n_val = 0
    order = boxes[boxes["video_id"].isin(chosen)].sample(frac=1.0, random_state=seed)
    order = order.sort_values("rarity", ascending=False, kind="stable")
    for row in order.itertuples(index=False):
        labels = list(row.action_name)
        sig = ava_signature(labels)
        if not sig:
            continue
        is_val = row.split != "train"
        informative = any(a in AVA_TARGET for a in labels) or (
            any(a not in AVA_WEAK for a in labels) and rng.random() < 0.15
        )
        if not informative:
            continue
        if is_val:
            if n_val >= val_images or sig_count["val|" + sig] >= max(10, val_images // 20):
                continue
            sig_count["val|" + sig] += 1
            n_val += 1
        else:
            if n_train >= limit or sig_count[sig] >= cap_per_signature:
                continue
            sig_count[sig] += 1
            n_train += 1
        picked[row.video_id].append(
            {"t": int(row.frame_timestamp), "pid": int(row.person_id), "box": (row.x1, row.y1, row.x2, row.y2),
             "labels": labels, "sig": sig, "val": is_val}
        )
    print(f"AVA: {n_train} train + {n_val} val boxes from {len(picked)} videos "
          f"({sum(hosted[v]['size_bytes'] for v in picked) / 1e9:.1f} GB to download)", flush=True)

    ffmpeg = _ffmpeg_exe()
    scratch = Path(tempfile.mkdtemp(prefix="ava_"))

    def process(video_id: str) -> list[dict]:
        items = picked[video_id]
        work = scratch / video_id.replace("/", "_")
        frames_dir = work / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        video = work / "video.mp4"
        out: list[dict] = []
        try:
            with requests.get(hosted[video_id]["video_url"], stream=True, timeout=120) as resp:
                resp.raise_for_status()
                with video.open("wb") as fh:
                    for chunk in resp.iter_content(1 << 22):
                        fh.write(chunk)
            t0, t1 = min(i["t"] for i in items), max(i["t"] for i in items)
            cmd = [ffmpeg, "-loglevel", "error", "-ss", str(t0), "-i", str(video), "-t", str(t1 - t0 + 1),
                   "-vf", "fps=1,scale=-2:'min(720,ih)'", "-q:v", "3", str(frames_dir / "%05d.jpg")]
            subprocess.run(cmd, check=True)
            cache: dict[int, Image.Image] = {}
            for item in items:
                frame_path = frames_dir / f"{item['t'] - t0 + 1:05d}.jpg"
                if not frame_path.is_file():
                    continue
                if item["t"] not in cache:
                    cache = {item["t"]: Image.open(frame_path).convert("RGB")}
                frame = cache[item["t"]]
                x1, y1, x2, y2 = item["box"]
                box = (x1 * frame.width, y1 * frame.height, x2 * frame.width, y2 * frame.height)
                if box[3] - box[1] < 96 or box[2] - box[0] < 24:
                    continue
                rel_name = f"ava_{video_id}_{item['t']}_{item['pid']}.jpg"
                _save_pil(_crop_person(frame, box, pad=0.05), images_dir / rel_name, height)
                out.append(
                    {
                        "image": f"images/{rel_name}",
                        "person_id": f"ava_val_{item['sig']}" if item["val"] else f"ava_{video_id}_{item['pid']}_{item['sig']}",
                        "captions": ava_captions(item["labels"], rng),
                        "group": item["sig"],
                        "split": "val" if item["val"] else "train",
                        "source": "ava_actions",
                    }
                )
        except Exception as exc:  # one broken video must not stop the package
            print(f"AVA: skip {video_id}: {type(exc).__name__}: {exc}", flush=True)
        finally:
            shutil.rmtree(work, ignore_errors=True)
        return out

    train_rows: list[dict] = []
    val_rows: list[dict] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for done, rows in enumerate(pool.map(process, list(picked)), start=1):
            for r in rows:
                (val_rows if r["split"] == "val" else train_rows).append(r)
            print(f"AVA: {done}/{len(picked)} videos, {len(train_rows)} train / {len(val_rows)} val crops", flush=True)
    shutil.rmtree(scratch, ignore_errors=True)
    return train_rows, val_rows


def _captions_from_row(row) -> list[str]:
    for key in ("captions", "caption", "text", "descriptions"):
        value = row.get(key)
        if value is None:
            continue
        if isinstance(value, str):
            return [value.strip()] if value.strip() else []
        if isinstance(value, (list, tuple)):
            return [str(v).strip() for v in value if str(v).strip()]
    return []


def _resize_copy(src: Path, dest: Path, height: int) -> None:
    if dest.is_file():
        return
    with Image.open(src) as image:
        _save_pil(image.convert("RGB"), dest, height)


def _save_pil(image, dest: Path, height: int) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if hasattr(image, "convert"):
        rgb = image.convert("RGB")
    else:
        rgb = Image.open(image).convert("RGB")
    width, height0 = rgb.size
    if height0 != height:
        new_w = max(1, int(round(width * (height / height0))))
        rgb = rgb.resize((new_w, height), Image.BICUBIC)
    rgb.save(dest, quality=95)


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Download + package public person-description train data for fine-tuning.

Sources (all from the Hugging Face Hub; RSTPReid falls back to the authors'
Google Drive link): RSTPReid, TVPReid, CUHK-PEDES, ICFG-PEDES, SYNTH-PEDES
(appearance captions) and HICO-DET, AVA (action captions built from labels).
Never downloads Alexandria/GroOT, and never packages a test split.

TVPReid packaging matches eval ``reid_8fps_n64`` + sliding ``window=8/stride=4``.

Example::

    python scripts/prepare_finetune_kaggle.py --out /kaggle/working/finetune_data
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "finetune_data")
    parser.add_argument("--skip-rstpreid", action="store_true")
    parser.add_argument("--skip-tvpreid", action="store_true")
    parser.add_argument("--cuhk", action="store_true", help="CUHK-PEDES train (34k images, Hub Parquet)")
    parser.add_argument("--icfg", action="store_true", help="ICFG-PEDES train (34.7k images, Hub zip)")
    parser.add_argument("--synth-images", type=int, default=0, help="SYNTH-PEDES images to add (0 = none)")
    parser.add_argument("--hico-images", type=int, default=0, help="HICO-DET action crops (0 = none)")
    parser.add_argument("--ava-images", type=int, default=0, help="AVA action crops (0 = none)")
    parser.add_argument("--ava-videos", type=int, default=40, help="AVA videos to download")
    parser.add_argument("--max-images", type=int, default=None, help="Smoke cap per source")
    parser.add_argument("--sample-fps", type=float, default=8.0)
    parser.add_argument("--max-frames", type=int, default=64)
    parser.add_argument("--window", type=int, default=8)
    parser.add_argument("--stride", type=int, default=4)
    parser.add_argument("--height", type=int, default=384)
    args = parser.parse_args()

    build = ROOT / "scripts" / "build_finetune_dataset.py"
    common = [
        sys.executable,
        str(build),
        "--out",
        str(args.out),
        "--height",
        str(args.height),
    ]
    if args.max_images is not None:
        common += ["--max-images", str(args.max_images)]

    if not args.skip_rstpreid:
        cmd = common + ["--source", "rstpreid"]
        print("+", " ".join(cmd), flush=True)
        subprocess.check_call(cmd)

    if not args.skip_tvpreid:
        cmd = common + [
            "--source",
            "tvpreid",
            "--sample-fps",
            str(args.sample_fps),
            "--max-frames",
            str(args.max_frames),
            "--window",
            str(args.window),
            "--stride",
            str(args.stride),
        ]
        print("+", " ".join(cmd), flush=True)
        subprocess.check_call(cmd)
        recipe = (
            f"fps{args.sample_fps:g}_n{args.max_frames}_w{args.window}_s{args.stride}\n"
        )
        marker = args.out / "tvpreid" / ".frame_recipe"
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(recipe, encoding="utf-8")

    sources = (
        ("cuhk_pedes", args.cuhk),
        ("icfg_pedes", args.icfg),
        ("synth_pedes", args.synth_images > 0),
        ("hico_det", args.hico_images > 0),
        ("ava_actions", args.ava_images > 0),
    )
    for name, enabled in sources:
        if not enabled:
            continue
        if (args.out / name / "train.jsonl").is_file():
            print(f"skip {name}: already packaged", flush=True)
            continue
        cmd = [sys.executable, str(build), "--out", str(args.out), "--source", name]
        if name == "synth_pedes":
            cap = args.synth_images if args.max_images is None else min(args.synth_images, args.max_images)
            shards = max(1, -(-cap // 44000))  # ~44.7k images per Parquet shard
            cmd += ["--height", "256", "--max-images", str(cap), "--synth-shards", str(shards)]
        elif name in ("hico_det", "ava_actions"):
            cap = args.hico_images if name == "hico_det" else args.ava_images
            if args.max_images is not None:
                cap = min(cap, args.max_images)
            cmd += ["--height", "256", "--max-images", str(cap)]
            if name == "ava_actions":
                cmd += ["--ava-videos", str(args.ava_videos)]
        else:
            cmd += ["--height", str(args.height)]
            if args.max_images is not None:
                cmd += ["--max-images", str(args.max_images)]
        print("+", " ".join(cmd), flush=True)
        subprocess.check_call(cmd)

    print("Done. Train with:", flush=True)
    print(
        f"  python scripts/train_pe_finetune.py --run A "
        f"--train {args.out}/rstpreid/train.jsonl {args.out}/tvpreid/train.jsonl "
        f"--val {args.out}/rstpreid/val.jsonl {args.out}/tvpreid/val.jsonl "
        f"--image-root {args.out}",
        flush=True,
    )


if __name__ == "__main__":
    main()

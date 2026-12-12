#!/usr/bin/env python3
"""Generate notebooks/kaggle_deploy_cost_specialists.ipynb.

Benches InternVideo2 CLIP-S, IRRA, and EmbeddingGemma 2 for VRAM / ms
(encode_videos + text). Local Windows microbench breaks on these; Kaggle T4
is the path. Gemma needs a separate install / kernel restart.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "kaggle_deploy_cost_specialists.ipynb"
REPO_CLONE = (
    "https://github.com/BASSAT-BASSAT/"
    "Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-.git"
)


def md(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.strip("\n").split("\n")],
    }


def code(lines: list[str]) -> dict:
    return {
        "cell_type": "code",
        "metadata": {},
        "outputs": [],
        "execution_count": None,
        "source": [line + "\n" for line in lines],
    }


CELLS = [
    md(
        """# Deploy cost: InternVideo2 · IRRA · EmbeddingGemma 2

Local RTX 5070 microbench fails on these three (pos-embed / env). This notebook
measures the same **ingestion path** as `scripts/bench_deploy_cost.py`:

- 16 random JPEG frames → `encode_videos` → ms/frame, s/person, peak CUDA MB
- one text string → `encode_texts` → text query ms

It does **not** call raw `encode_image` with a square tensor (that is what
broke IRRA 384×128 and InternVideo locally).

## How to run on Kaggle

1. GPU **T4**, Internet on. Clone this repo (or attach as a dataset).
2. **Part A** (InternVideo2 + IRRA): one session with `pip install -e ".[all]"`
   (or at least `internvideo2` + IRRA deps). Run cells through Part A.
3. **Part B** (EmbeddingGemma 2): **new** session (or Restart kernel). Install
   `pip install -e ".[embeddinggemma2]"`, uninstall `torchcodec` / `torchaudio`
   if present, then run Part B only.
4. Download `/kaggle/working/deploy_cost_specialists.jsonl` (and the CSV) into
   `results/finetune/eval/` locally and merge into the results page.
"""
    ),
    md("## 0. Repo root"),
    code(
        [
            "from pathlib import Path",
            "import os, sys, subprocess",
            "",
            "CANDIDATES = [",
            '    Path("/kaggle/working/Embeddings"),',
            '    Path("/kaggle/working/shawaf"),',
            '    Path("/kaggle/input/shawaf-embeddings"),',
            '    Path(".").resolve(),',
            "]",
            "ROOT = None",
            "for path in CANDIDATES:",
            '    if (path / "shawaf_vlm").is_dir() and (path / "pyproject.toml").is_file():',
            "        ROOT = path",
            "        break",
            "if ROOT is None:",
            f'    url = "{REPO_CLONE}"',
            '    dest = Path("/kaggle/working/Embeddings")',
            '    subprocess.check_call(["git", "clone", "--depth", "1", url, str(dest)])',
            "    ROOT = dest",
            "",
            "os.chdir(ROOT)",
            "if str(ROOT) not in sys.path:",
            "    sys.path.insert(0, str(ROOT))",
            'print("ROOT =", ROOT)',
        ]
    ),
    md(
        """## Part A — InternVideo2 + IRRA

Install once, then run the bench cell. Do **not** mix Part B transformers 5.x
into this kernel.
"""
    ),
    code(
        [
            "# Part A install (skip if already done in this session)",
            "import subprocess, sys",
            'subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-e", ".[all]"])',
        ]
    ),
    code(
        [
            "# Shared bench helpers (Part A and Part B both use this)",
            "import gc",
            "import json",
            "import time",
            "from pathlib import Path",
            "",
            "import numpy as np",
            "import torch",
            "from PIL import Image",
            "",
            'OUT_DIR = Path("/kaggle/working") if Path("/kaggle/working").is_dir() else Path("results/finetune/eval")',
            "OUT_DIR.mkdir(parents=True, exist_ok=True)",
            'JSONL = OUT_DIR / "deploy_cost_specialists.jsonl"',
            'CSV = OUT_DIR / "deploy_cost_specialists.csv"',
            "FRAMES = 16",
            "REPS = 5",
            'DEVICE = "cuda" if torch.cuda.is_available() else "cpu"',
            "",
            "",
            "def peak_mb() -> float:",
            "    if not torch.cuda.is_available():",
            "        return 0.0",
            "    torch.cuda.synchronize()",
            "    return torch.cuda.max_memory_allocated() / (1024 ** 2)",
            "",
            "",
            "def reset_peak() -> None:",
            "    if torch.cuda.is_available():",
            "        torch.cuda.empty_cache()",
            "        torch.cuda.reset_peak_memory_stats()",
            "",
            "",
            "def make_jpegs(n: int, height: int = 256, width: int = 128) -> list[Path]:",
            '    d = OUT_DIR / "_cost_frames"',
            "    d.mkdir(parents=True, exist_ok=True)",
            "    paths = []",
            "    rng = np.random.default_rng(0)",
            "    for i in range(n):",
            "        arr = rng.integers(0, 255, (height, width, 3), dtype=np.uint8)",
            '        p = d / f"frame_{i:03d}.jpg"',
            "        Image.fromarray(arr).save(p, quality=90)",
            "        paths.append(p)",
            "    return paths",
            "",
            "",
            "def bench_encoder(name: str, label: str, encoder) -> dict:",
            "    paths = make_jpegs(FRAMES)",
            '    texts = ["a person walking near a red car"]',
            "    # Warmup via encode_videos (ingestion path; avoids square encode_image)",
            "    _ = encoder.encode_videos([paths[: min(4, FRAMES)]], batch_size=1)",
            "    _ = encoder.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "",
            "    reset_peak()",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        _ = encoder.encode_videos([paths], batch_size=1)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    vid_s = (time.perf_counter() - t0) / REPS",
            "    vram = peak_mb()",
            "",
            "    reset_peak()",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        _ = encoder.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    txt_s = (time.perf_counter() - t0) / REPS",
            "    txt_vram = peak_mb()",
            "",
            "    row = {",
            '        "label": label,',
            '        "model": name,',
            '        "device": DEVICE,',
            '        "frames": FRAMES,',
            '        "reps": REPS,',
            '        "s_per_person": round(vid_s, 4),',
            '        "ms_per_frame": round(1000.0 * vid_s / FRAMES, 3),',
            '        "text_query_ms": round(1000.0 * txt_s, 3),',
            '        "peak_cuda_mb": round(vram, 1),',
            '        "peak_cuda_mb_text": round(txt_vram, 1),',
            '        "path": "encode_videos",',
            '        "frame_hw": [256, 128],',
            "    }",
            '    with JSONL.open("a", encoding="utf-8") as f:',
            '        f.write(json.dumps(row) + "\\n")',
            "    print(json.dumps(row, indent=2))",
            "    return row",
            "",
            "",
            "def build(key: str):",
            "    from shawaf_vlm.models.registry import build_encoder",
            "    return build_encoder(key, device=DEVICE)",
            "",
            'print("helpers ready; DEVICE =", DEVICE)',
        ]
    ),
    code(
        [
            "# Part A: InternVideo2 + IRRA (encode_videos only — no square encode_image)",
            "import gc",
            "import torch",
            "",
            "JOBS = [",
            '    ("internvideo2", "InternVideo2 CLIP-S"),',
            '    ("irra", "IRRA"),',
            "]",
            "for key, label in JOBS:",
            '    print("=" * 60, key)',
            "    enc = None",
            "    try:",
            "        enc = build(key)",
            "        bench_encoder(key, label, enc)",
            "    except Exception as e:",
            '        err = {"model": key, "label": label, "error": f"{type(e).__name__}: {e}"}',
            '        print("FAIL", err)',
            '        with JSONL.open("a", encoding="utf-8") as f:',
            '            f.write(json.dumps(err) + "\\n")',
            "    finally:",
            "        if enc is not None:",
            "            del enc",
            "        gc.collect()",
            "        if torch.cuda.is_available():",
            "            torch.cuda.empty_cache()",
            "",
            'print("Part A done →", JSONL)',
        ]
    ),
    md(
        """## Part B — EmbeddingGemma 2

**Restart the kernel** (or open a fresh notebook session) before this section.
Part B needs transformers 5.x via `.[embeddinggemma2]` and conflicts with Part A.
Re-run cells **0** (repo root) and the **shared helpers** cell, then the cells below.
"""
    ),
    code(
        [
            "# Part B install — run only after kernel restart",
            "import subprocess, sys",
            'subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-e", ".[embeddinggemma2]"])',
            "# Avoid torchcodec / torchaudio crashes on Kaggle when loading some HF stacks",
            "for pkg in (\"torchcodec\", \"torchaudio\"):",
            "    subprocess.call([sys.executable, \"-m\", \"pip\", \"uninstall\", \"-y\", pkg])",
        ]
    ),
    code(
        [
            "# Part B: EmbeddingGemma 2",
            "import gc",
            "import torch",
            "",
            'key, label = "embeddinggemma2", "EmbeddingGemma 2"',
            'print("=" * 60, key)',
            "enc = None",
            "try:",
            "    enc = build(key)",
            "    bench_encoder(key, label, enc)",
            "except Exception as e:",
            '    err = {"model": key, "label": label, "error": f"{type(e).__name__}: {e}"}',
            '    print("FAIL", err)',
            '    with JSONL.open("a", encoding="utf-8") as f:',
            '        f.write(json.dumps(err) + "\\n")',
            "finally:",
            "    if enc is not None:",
            "        del enc",
            "    gc.collect()",
            "    if torch.cuda.is_available():",
            "        torch.cuda.empty_cache()",
            "",
            'print("Part B done →", JSONL)',
        ]
    ),
    md(
        """## Export

Download from `/kaggle/working/`:

- `deploy_cost_specialists.jsonl`
- `deploy_cost_specialists.csv` (optional; write below)

Paste rows into `results/finetune/eval/` and update `docs/results.html`.
"""
    ),
    code(
        [
            "# Optional: flatten JSONL → CSV",
            "import csv",
            "import json",
            "from pathlib import Path",
            "",
            "rows = []",
            "for line in JSONL.read_text(encoding=\"utf-8\").splitlines():",
            "    line = line.strip()",
            "    if line:",
            "        rows.append(json.loads(line))",
            "if rows:",
            "    keys = sorted({k for r in rows for k in r})",
            '    with CSV.open("w", newline="", encoding="utf-8") as f:',
            "        w = csv.DictWriter(f, fieldnames=keys, extrasaction=\"ignore\")",
            "        w.writeheader()",
            "        w.writerows(rows)",
            '    print("wrote", CSV, "n=", len(rows))',
            "else:",
            '    print("no rows in", JSONL)',
        ]
    ),
]


def main() -> None:
    nb = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
            "kaggle": {"accelerator": "gpu", "isInternetEnabled": True},
        },
        "cells": CELLS,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(nb, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(CELLS)} cells)")


if __name__ == "__main__":
    main()

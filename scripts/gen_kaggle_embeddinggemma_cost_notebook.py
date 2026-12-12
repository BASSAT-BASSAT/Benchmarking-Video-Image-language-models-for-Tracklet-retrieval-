#!/usr/bin/env python3
"""Generate notebooks/kaggle_embeddinggemma_cost.ipynb.

Standalone Kaggle T4 session for EmbeddingGemma 2 deploy cost only.
Needs a fresh kernel (transformers ≥ 5.19); do not mix with InternVideo/IRRA.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "kaggle_embeddinggemma_cost.ipynb"
REPO = (
    "https://github.com/BASSAT-BASSAT/"
    "Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-.git"
)
REPO_BRANCH = "feat/alexandria-ingestion-benchmark"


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
        f"""# EmbeddingGemma 2 — deploy cost (Kaggle T4)

Fresh session only. Measures the same path as `scripts/bench_deploy_cost.py`:

- 16 JPEG frames → `encode_videos` → ms/frame, s/person, peak CUDA MB
- one text → `encode_texts` → text query ms

**Setup:** GPU T4, Internet on, secret `hugging_face` / `HF_TOKEN`.
Clones `{REPO_BRANCH}` (has the registry + cost helpers).

Download `/kaggle/working/deploy_cost_embeddinggemma2.jsonl` → paste into
`docs/results.html` GPU table.
"""
    ),
    md("## 0. Clone repo"),
    code(
        [
            "from pathlib import Path",
            "import os, sys, subprocess",
            "",
            f'REPO_URL = "{REPO}"',
            f'REPO_BRANCH = "{REPO_BRANCH}"',
            'CANDIDATES = [Path("/kaggle/working/Embeddings"), Path(".").resolve()]',
            "ROOT = next((p for p in CANDIDATES if (p / 'shawaf_vlm').is_dir() and (p / 'pyproject.toml').is_file()), None)",
            "if ROOT is None:",
            '    dest = Path("/kaggle/working/Embeddings")',
            '    subprocess.check_call(["git", "clone", "--depth", "1", "--branch", REPO_BRANCH, REPO_URL, str(dest)])',
            "    ROOT = dest",
            "os.chdir(ROOT)",
            "sys.path.insert(0, str(ROOT))",
            'print("ROOT", ROOT)',
        ]
    ),
    md("## 1. Install EmbeddingGemma stack (transformers ≥ 5.19)"),
    code(
        [
            "import subprocess, sys",
            "",
            'subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-e", ".[embeddinggemma2]"])',
            "# Kaggle often pulls broken ABI wheels; pin the known-good range from Tier-A.",
            "for pkg in ('torchcodec', 'torchaudio', 'sentence-transformers'):",
            "    subprocess.call([sys.executable, '-m', 'pip', 'uninstall', '-y', pkg])",
            "subprocess.check_call([",
            "    sys.executable, '-m', 'pip', 'install', '-q',",
            "    'sentence-transformers>=6.1.0,<7.0',",
            "    'transformers>=5.19.0,<6.0',",
            "])",
            "if 'transformers' in sys.modules or 'sentence_transformers' in sys.modules:",
            "    raise RuntimeError('Restart kernel, then Run All from the top (transformers already imported).')",
            "print('install ok — if this is the first install in the session, restart kernel once, then Run All')",
        ]
    ),
    md(
        """## 2. HF login + runtime check

If you just installed: **Restart session/kernel**, re-run §0 + §1 (skip reinstall if already done) + this cell.
"""
    ),
    code(
        [
            "import os, sys",
            "from pathlib import Path",
            "",
            "def _secret(*names):",
            "    for name in names:",
            "        try:",
            "            from kaggle_secrets import UserSecretsClient",
            "            v = UserSecretsClient().get_secret(name)",
            "            if v:",
            "                return v",
            "        except Exception:",
            "            pass",
            "        v = os.environ.get(name)",
            "        if v:",
            "            return v",
            "    return None",
            "",
            'token = _secret("hugging_face", "HF_TOKEN", "HUGGING_FACE_HUB_TOKEN")',
            "assert token, 'Set Kaggle secret hugging_face / HF_TOKEN (Gemma may need gated access)'",
            "os.environ['HF_TOKEN'] = token",
            "os.environ['HUGGING_FACE_HUB_TOKEN'] = token",
            "from huggingface_hub import login",
            "login(token=token, add_to_git_credential=False)",
            "",
            "from shawaf_vlm.models.sentence_transformers_compat import (",
            "    assert_embeddinggemma2_runtime,",
            "    prepare_embeddinggemma2_import_env,",
            ")",
            "prepare_embeddinggemma2_import_env()",
            "assert_embeddinggemma2_runtime()",
            "import transformers, sentence_transformers",
            'print("transformers", transformers.__version__, "ST", sentence_transformers.__version__)',
        ]
    ),
    md("## 3. Bench EmbeddingGemma 2"),
    code(
        [
            "import gc, json, time",
            "from pathlib import Path",
            "",
            "import numpy as np",
            "import torch",
            "from PIL import Image",
            "",
            "from shawaf_vlm.models.registry import build_encoder",
            "",
            'OUT = Path("/kaggle/working")',
            'JSONL = OUT / "deploy_cost_embeddinggemma2.jsonl"',
            "FRAMES, REPS = 16, 5",
            'DEVICE = "cuda" if torch.cuda.is_available() else "cpu"',
            "",
            "def make_jpegs(n=FRAMES):",
            "    d = OUT / '_gemma_cost_frames'",
            "    d.mkdir(parents=True, exist_ok=True)",
            "    rng = np.random.default_rng(0)",
            "    paths = []",
            "    for i in range(n):",
            "        arr = rng.integers(0, 255, (256, 128, 3), dtype=np.uint8)",
            "        p = d / f'f{i:03d}.jpg'",
            "        Image.fromarray(arr).save(p, quality=90)",
            "        paths.append(p)",
            "    return paths",
            "",
            "enc = None",
            "try:",
            '    print("loading embeddinggemma2…")',
            '    enc = build_encoder("embeddinggemma2", device=DEVICE)',
            "    paths = make_jpegs()",
            "    texts = ['a person walking near a red car']",
            "    enc.encode_videos([paths[:4]], batch_size=1)",
            "    enc.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "        torch.cuda.reset_peak_memory_stats()",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        enc.encode_videos([paths], batch_size=1)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    vid = (time.perf_counter() - t0) / REPS",
            "    vram = torch.cuda.max_memory_allocated() / 1024**2 if torch.cuda.is_available() else 0.0",
            "    if torch.cuda.is_available():",
            "        torch.cuda.reset_peak_memory_stats()",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        enc.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    txt = (time.perf_counter() - t0) / REPS",
            "    row = {",
            "        'label': 'EmbeddingGemma 2',",
            "        'model': 'embeddinggemma2',",
            "        'device': DEVICE,",
            "        'frames': FRAMES,",
            "        'reps': REPS,",
            "        'ms_per_frame': round(1000.0 * vid / FRAMES, 3),",
            "        's_per_person': round(vid, 4),",
            "        'text_query_ms': round(1000.0 * txt, 3),",
            "        'peak_cuda_mb': round(vram, 1),",
            "        'path': 'encode_videos',",
            "    }",
            "    JSONL.write_text(json.dumps(row) + '\\n', encoding='utf-8')",
            "    print(json.dumps(row, indent=2))",
            "    print('wrote', JSONL)",
            "except Exception as e:",
            "    err = {'model': 'embeddinggemma2', 'error': f'{type(e).__name__}: {e}'}",
            "    JSONL.write_text(json.dumps(err) + '\\n', encoding='utf-8')",
            "    print('FAIL', err)",
            "    raise",
            "finally:",
            "    if enc is not None:",
            "        del enc",
            "    gc.collect()",
            "    if torch.cuda.is_available():",
            "        torch.cuda.empty_cache()",
        ]
    ),
    md(
        """## 4. Done

Download `/kaggle/working/deploy_cost_embeddinggemma2.jsonl`.

Fill the EmbeddingGemma row in `docs/results.html` GPU table with
`ms_per_frame`, `s_per_person`, `peak_cuda_mb`, `text_query_ms`.
"""
    ),
]


def main() -> None:
    nb = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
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

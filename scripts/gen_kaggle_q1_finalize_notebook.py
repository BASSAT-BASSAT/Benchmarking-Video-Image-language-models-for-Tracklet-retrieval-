#!/usr/bin/env python3
"""Generate notebooks/kaggle_q1_finalize.ipynb.

One Kaggle T4 notebook to close Q1 numbers:

1. Clone repo, wire private Alexandria (+ optional GroOT) Kaggle datasets
2. Pull fine-tuned PE-B + text −6 prune from Hugging Face
3. Eval both on Alexandria + GroOT (+ optional ID)
4. Specialist deploy cost (InternVideo2 / IRRA / EmbeddingGemma)

Outputs under ``/kaggle/working/q1_finalize/`` for download into
``results/finetune/eval/``.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "kaggle_q1_finalize.ipynb"
REPO = (
    "https://github.com/BASSAT-BASSAT/"
    "Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-.git"
)
# Default GitHub branch is main; Q1 eval scripts live on this feature branch.
REPO_BRANCH = "feat/alexandria-ingestion-benchmark"
HUB_A2 = "bassatbassat/pe-core-b16-person-text-retrieval-a2"
HUB_PRUNE = "bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6"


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
        f"""# Q1 finalize — Hub weights · Alexandria OOD · costs

Run on **Kaggle T4**, Internet on. Secrets: `hugging_face` (or `HF_TOKEN`).

**Inputs to attach (Datasets):**

| Source | Required | Contents |
|--------|----------|----------|
| Kaggle `mohamedbassat/shawaf-alexandria-dataset` | yes | `…/datasets/alexandria` (prepared + actions) |
| Hub `bassatbassat/GroOT-MOT17` | auto | downloaded in-notebook (no Kaggle upload) |

**Hub models:**

- `{HUB_A2}` — fine-tuned PE-B
- `{HUB_PRUNE}` — text −6 prune

Download `/kaggle/working/q1_finalize/` when done and merge into `docs/results.html`.
"""
    ),
    md("## 0. Repo + data wiring"),
    code(
        [
            "from pathlib import Path",
            "import os, sys, shutil, subprocess",
            "",
            f'REPO_URL = "{REPO}"',
            f'REPO_BRANCH = "{REPO_BRANCH}"',
            'CANDIDATES = [Path("/kaggle/working/Embeddings"), Path("/kaggle/working/shawaf"), Path(".").resolve()]',
            "ROOT = next((p for p in CANDIDATES if (p / 'shawaf_vlm').is_dir() and (p / 'pyproject.toml').is_file()), None)",
            "if ROOT is None:",
            '    dest = Path("/kaggle/working/Embeddings")',
            '    subprocess.check_call(["git", "clone", "--depth", "1", "--branch", REPO_BRANCH, REPO_URL, str(dest)])',
            "    ROOT = dest",
            "elif not (ROOT / 'scripts' / 'eval_finetuned.py').is_file():",
            "    # Wrong branch / stale clone (main has no eval_finetuned.py)",
            '    print("WARN: scripts/eval_finetuned.py missing — fetching", REPO_BRANCH)',
            '    subprocess.check_call(["git", "-C", str(ROOT), "fetch", "--depth", "1", "origin", REPO_BRANCH])',
            '    subprocess.check_call(["git", "-C", str(ROOT), "checkout", "FETCH_HEAD"])',
            '    assert (ROOT / "scripts" / "eval_finetuned.py").is_file(), "eval_finetuned.py still missing after checkout"',
            "os.chdir(ROOT)",
            "sys.path.insert(0, str(ROOT))",
            'print("ROOT", ROOT)',
            "",
            "# --- Alexandria (private Kaggle dataset) ---",
            "# Known mount: /kaggle/input/datasets/mohamedbassat/shawaf-alexandria-dataset/datasets/alexandria",
            "alex_candidates = [",
            "    Path('/kaggle/input/datasets/mohamedbassat/shawaf-alexandria-dataset/datasets/alexandria'),",
            "    Path('/kaggle/input/shawaf-alexandria-dataset/datasets/alexandria'),",
            "    Path('/kaggle/input/shawaf-alexandria-ood/datasets/alexandria'),",
            "]",
            "alex_candidates += sorted(Path('/kaggle/input').glob('**/datasets/alexandria'))",
            "alex_candidates += sorted(Path('/kaggle/input').glob('**/alexandria'))",
            "alex_src = None",
            "seen = set()",
            "for p in alex_candidates:",
            "    key = str(p)",
            "    if key in seen:",
            "        continue",
            "    seen.add(key)",
            "    if (p / 'prepared').is_dir() and (p / 'metadata').is_dir():",
            "        alex_src = p",
            "        break",
            "assert alex_src is not None, (",
            "    'Attach Kaggle dataset mohamedbassat/shawaf-alexandria-dataset '",
            "    '(expect …/datasets/alexandria/prepared + metadata)'",
            ")",
            "alex_dst = ROOT / 'datasets' / 'alexandria'",
            "if alex_dst.exists() or alex_dst.is_symlink():",
            "    if alex_dst.is_symlink() or alex_dst.is_file():",
            "        alex_dst.unlink()",
            "    else:",
            "        shutil.rmtree(alex_dst)",
            "try:",
            "    alex_dst.parent.mkdir(parents=True, exist_ok=True)",
            "    os.symlink(alex_src, alex_dst)",
            "except OSError:",
            "    shutil.copytree(alex_src, alex_dst)",
            "assert (alex_dst / 'actions.csv').is_file()",
            'print("Alexandria →", alex_dst, "from", alex_src)',
        ]
    ),
    code(
        [
            "import subprocess, sys",
            'subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-e", ".[all]"])',
        ]
    ),
    md("## 1. Hugging Face login + pull checkpoints + GroOT"),
    code(
        [
            "import os",
            "from pathlib import Path",
            "",
            "def _kaggle_secret(*names):",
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
            'token = _kaggle_secret("hugging_face", "HF_TOKEN", "HUGGING_FACE_HUB_TOKEN")',
            "assert token, 'Set Kaggle secret hugging_face / HF_TOKEN'",
            "os.environ['HF_TOKEN'] = token",
            "os.environ['HUGGING_FACE_HUB_TOKEN'] = token",
            "from huggingface_hub import login, hf_hub_download",
            "login(token=token, add_to_git_credential=False)",
            "",
            f'HUB_A2 = "{HUB_A2}"',
            f'HUB_PRUNE = "{HUB_PRUNE}"',
            'CKPT_A2 = Path("/kaggle/working/ckpts/a2")',
            'CKPT_PRUNE = Path("/kaggle/working/ckpts/prune_t6")',
            "for repo, dest in ((HUB_A2, CKPT_A2), (HUB_PRUNE, CKPT_PRUNE)):",
            "    dest.mkdir(parents=True, exist_ok=True)",
            "    path = hf_hub_download(repo_id=repo, filename='best.pt', local_dir=str(dest))",
            "    for side in ('config.json', 'history.json', 'README.md'):",
            "        try:",
            "            hf_hub_download(repo_id=repo, filename=side, local_dir=str(dest))",
            "        except Exception:",
            "            pass",
            '    print("got", path)',
            "",
            "# GroOT-MOT17 from Hub (no Kaggle dataset)",
            "import shawaf_vlm.data.groot as _groot_mod",
            "from shawaf_vlm.data.groot import download_groot, discover_local_groot, CONFIGS, SPLIT",
            "",
            "# Combined-only pulls are valid; older clones required all 4 JSONLs.",
            "def _looks_ok(path):",
            "    meta = Path(path) / 'metadata'",
            "    return meta.is_dir() and any((meta / f'{c}-{SPLIT}.jsonl').is_file() for c in CONFIGS)",
            "_groot_mod._looks_like_groot_root = _looks_ok",
            "",
            "groot = discover_local_groot()",
            "if groot is None:",
            "    print('Downloading bassatbassat/GroOT-MOT17 (combined)…')",
            "    groot = download_groot(configs=('combined',), token=token)",
            "os.environ['SHAWAF_GROOT_ROOT'] = str(groot)",
            "assert _looks_ok(groot), f'GroOT incomplete at {groot}'",
            'print("GroOT →", groot)',
            'print("SHAWAF_GROOT_ROOT =", os.environ["SHAWAF_GROOT_ROOT"])',
        ]
    ),
    md("## 2. Eval fine-tuned PE-B (Alexandria + GroOT)"),
    code(
        [
            "import os, subprocess, sys",
            "from pathlib import Path",
            "",
            'OUT = Path("/kaggle/working/q1_finalize")',
            "OUT.mkdir(parents=True, exist_ok=True)",
            "os.environ['SHAWAF_PE_B16_FT'] = str(CKPT_A2 / 'best.pt')",
            "cmd = [",
            "    sys.executable, 'scripts/eval_finetuned.py',",
            "    '--model', 'pe_core_b16_ft', '--fit', 'native', '--max-frames', '16',",
            "    '--skip-id',  # public ID sets optional; attach TVPReid/RSTP if you want them",
            "    '--run-name', 'pe_b16_run_a2_kaggle',",
            "    '--out', str(OUT),",
            "]",
            "print('+', ' '.join(cmd), flush=True)",
            "rc = subprocess.call(cmd)",
            "print('a2 eval rc', rc)",
            "print((OUT / 'pe_b16_run_a2_kaggle' / 'id_ood_summary.csv').read_text() if (OUT / 'pe_b16_run_a2_kaggle' / 'id_ood_summary.csv').is_file() else 'no csv')",
        ]
    ),
    md("## 3. Eval text −6 prune (same OOD)"),
    code(
        [
            "import os, subprocess, sys",
            "from pathlib import Path",
            "",
            "os.environ['SHAWAF_PE_B16_FT'] = str(CKPT_PRUNE / 'best.pt')",
            "cmd = [",
            "    sys.executable, 'scripts/eval_finetuned.py',",
            "    '--model', 'pe_core_b16_ft', '--fit', 'native', '--max-frames', '16',",
            "    '--skip-id',",
            "    '--run-name', 'pe_b16_ft_prune_t6_kaggle',",
            "    '--out', str(OUT),",
            "]",
            "print('+', ' '.join(cmd), flush=True)",
            "rc = subprocess.call(cmd)",
            "print('prune eval rc', rc)",
            "p = OUT / 'pe_b16_ft_prune_t6_kaggle' / 'id_ood_summary.csv'",
            "print(p.read_text() if p.is_file() else 'no csv')",
        ]
    ),
    md(
        """## 4. Specialist deploy cost (InternVideo2 · IRRA)

Same path as `notebooks/kaggle_deploy_cost_specialists.ipynb` Part A.
For EmbeddingGemma: **restart kernel**, re-run §0 wiring + helpers from that notebook Part B
(or open `kaggle_deploy_cost_specialists.ipynb` in a fresh session).
"""
    ),
    code(
        [
            "import gc, json, time",
            "from pathlib import Path",
            "import numpy as np",
            "import torch",
            "from PIL import Image",
            "from shawaf_vlm.models.registry import build_encoder",
            "",
            "COST = OUT / 'deploy_cost_specialists.jsonl'",
            "FRAMES, REPS = 16, 5",
            "DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'",
            "",
            "def make_jpegs(n=FRAMES):",
            "    d = OUT / '_cost_frames'",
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
            "def bench(key, label):",
            "    enc = build_encoder(key, device=DEVICE)",
            "    paths = make_jpegs()",
            "    texts = ['a person walking near a red car']",
            "    enc.encode_videos([paths[:4]], batch_size=1)",
            "    enc.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize(); torch.cuda.reset_peak_memory_stats()",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        enc.encode_videos([paths], batch_size=1)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    vid = (time.perf_counter() - t0) / REPS",
            "    vram = torch.cuda.max_memory_allocated() / 1024**2 if torch.cuda.is_available() else 0",
            "    t0 = time.perf_counter()",
            "    for _ in range(REPS):",
            "        enc.encode_texts(texts)",
            "    if torch.cuda.is_available():",
            "        torch.cuda.synchronize()",
            "    txt = (time.perf_counter() - t0) / REPS",
            "    row = {",
            "        'label': label, 'model': key, 'device': DEVICE,",
            "        'ms_per_frame': round(1000 * vid / FRAMES, 3),",
            "        's_per_person': round(vid, 4),",
            "        'text_query_ms': round(1000 * txt, 3),",
            "        'peak_cuda_mb': round(vram, 1),",
            "        'path': 'encode_videos',",
            "    }",
            "    with COST.open('a', encoding='utf-8') as f:",
            "        f.write(json.dumps(row) + '\\n')",
            "    print(json.dumps(row, indent=2))",
            "    del enc; gc.collect()",
            "    if torch.cuda.is_available():",
            "        torch.cuda.empty_cache()",
            "",
            "for key, label in (('internvideo2', 'InternVideo2 CLIP-S'), ('irra', 'IRRA')):",
            "    try:",
            "        bench(key, label)",
            "    except Exception as e:",
            "        err = {'model': key, 'label': label, 'error': f'{type(e).__name__}: {e}'}",
            "        print('FAIL', err)",
            "        with COST.open('a', encoding='utf-8') as f:",
            "            f.write(json.dumps(err) + '\\n')",
            "print('wrote', COST)",
        ]
    ),
    md(
        """## 5. Download checklist

From `/kaggle/working/q1_finalize/`:

- `pe_b16_run_a2_kaggle/id_ood_summary.csv`
- `pe_b16_ft_prune_t6_kaggle/id_ood_summary.csv`
- `deploy_cost_specialists.jsonl`

Paste into `results/finetune/eval/` and refresh `docs/results.html`.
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

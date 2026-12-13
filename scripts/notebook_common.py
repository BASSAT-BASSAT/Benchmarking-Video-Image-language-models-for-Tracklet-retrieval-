"""Cell builders shared by the Kaggle notebook generators.

Used by ``gen_zero_shot_all_notebook.py`` and ``gen_finetune_families_notebook.py``:
repo clone + install, secrets, private Alexandria mount, public data from the
Hugging Face Hub, and the fail-soft push of result files to the ``kaggle-results``
branch on GitHub.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_SLUG = "BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-"
REPO_BRANCH = "main"
RESULTS_BRANCH = "kaggle-results"


def package_version() -> str:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    return re.search(r'^version = "([^"]+)"', text, re.M).group(1)


def md(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.strip("\n").split("\n")]}


def code(text: str) -> dict:
    lines = text.strip("\n").split("\n")
    return {"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None,
            "source": [line + "\n" for line in lines]}


def write_notebook(path: Path, cells: list[dict]) -> None:
    nb = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "pygments_lexer": "ipython3"},
            "kaggle": {"accelerator": "nvidiaTeslaT4", "isInternetEnabled": True, "isGpuEnabled": True},
        },
        "cells": cells,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(nb, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {path} ({len(cells)} cells)")


SETUP_CELL = r'''
import os, sys, json, shutil, subprocess
from pathlib import Path

REPO_URL = f"https://github.com/{REPO_SLUG}.git"
ON_KAGGLE = Path("/kaggle/working").is_dir()
WORK = Path("/kaggle/working") if ON_KAGGLE else Path.cwd() / "kaggle_work"
WORK.mkdir(parents=True, exist_ok=True)


def run(cmd, cwd=None, env=None):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.check_call([str(c) for c in cmd], cwd=str(cwd) if cwd else None, env=env)


if ON_KAGGLE:
    ROOT = WORK / "shawaf-vlm"
    if ROOT.exists():
        run(["git", "fetch", "--depth", "1", "origin", REPO_BRANCH], cwd=ROOT)
        run(["git", "checkout", "-B", REPO_BRANCH, "FETCH_HEAD"], cwd=ROOT)
    else:
        run(["git", "clone", "--depth", "1", "--branch", REPO_BRANCH, REPO_URL, ROOT])
    run([sys.executable, "-m", "pip", "install", "-q", "-e", f"{ROOT}[all]", "gdown",
         "opencv-python-headless", "pyarrow", "imageio-ffmpeg"])
else:
    ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "shawaf_vlm").is_dir())
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
for name in [m for m in sys.modules if m == "shawaf_vlm" or m.startswith("shawaf_vlm.")]:
    del sys.modules[name]
import shawaf_vlm
from shawaf_vlm.protocol import load_protocol

print("shawaf_vlm", shawaf_vlm.__version__, "at", ROOT)
assert shawaf_vlm.__version__ == EXPECTED_VERSION, (
    f"expected {EXPECTED_VERSION}, got {shawaf_vlm.__version__}: push the branch, then restart the session")
PROTOCOL = load_protocol()
print("protocol", PROTOCOL["version"])
'''

# internvideo2_s2_1b imports the upstream InternVideo code: notebooks that run it use this
# variant of SETUP_CELL (sparse clone of InternVideo2/multi_modality + INTERNVIDEO_ROOT).
INTERNVIDEO_CLONE = r'''
    # internvideo2_s2_1b imports the upstream InternVideo code (weights come from the Hub).
    # Sparse checkout: only InternVideo2/multi_modality is needed.
    IV_ROOT = WORK / "InternVideo"
    if not (IV_ROOT / "InternVideo2" / "multi_modality").is_dir():
        if IV_ROOT.exists():
            shutil.rmtree(IV_ROOT)
        run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse",
             "https://github.com/OpenGVLab/InternVideo.git", IV_ROOT])
        run(["git", "sparse-checkout", "set", "InternVideo2/multi_modality"], cwd=IV_ROOT)
    os.environ["INTERNVIDEO_ROOT"] = str(IV_ROOT)
'''
_SETUP_ANCHOR = "else:\n    ROOT = next("
assert _SETUP_ANCHOR in SETUP_CELL
SETUP_CELL_INTERNVIDEO = SETUP_CELL.replace(_SETUP_ANCHOR, INTERNVIDEO_CLONE.lstrip("\n") + _SETUP_ANCHOR, 1)

# Per-profile virtualenvs for models with incompatible pins. Kaggle's python has no ensurepip,
# so venvs are created --without-pip (pip is importable from the system site-packages) with a
# get-pip.py fallback. Needs ``run``, ``ON_KAGGLE``, ``WORK``, ``ROOT`` from SETUP_CELL.
PROFILE_CELL = r'''
PROFILE_EXTRAS = {"modern": "extended_modern", "gme": "extended_gme", "embeddinggemma2": "embeddinggemma2"}
PROFILE_PY = {"base": Path(sys.executable)}


def _venv_has_pip(py):
    return subprocess.call([str(py), "-m", "pip", "--version"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0


def profile_python(profile):
    if profile in PROFILE_PY:
        return PROFILE_PY[profile]
    venv = Path("/tmp/venv_" + profile) if ON_KAGGLE else WORK / f"venv_{profile}"
    py = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not py.exists():
        # Kaggle's system python ships without ensurepip, so `python -m venv` fails while
        # bootstrapping pip. --without-pip skips that; pip is still importable from the
        # system site-packages and installs into the venv (its sys.prefix).
        run([sys.executable, "-m", "venv", "--system-site-packages", "--without-pip", venv])
        if not _venv_has_pip(py):  # fallback: bootstrap pip into the venv
            import urllib.request
            get_pip = venv / "get-pip.py"
            urllib.request.urlretrieve("https://bootstrap.pypa.io/get-pip.py", get_pip)
            run([py, get_pip, "-q"])
        run([py, "-m", "pip", "install", "-q", "-e", f"{ROOT}[{PROFILE_EXTRAS[profile]}]"])
        if profile == "embeddinggemma2":  # torchcodec/torchaudio wheels clash with the pinned torch on Kaggle
            subprocess.call([str(py), "-m", "pip", "uninstall", "-y", "torchcodec", "torchaudio"])
    PROFILE_PY[profile] = py
    return py
'''


SECRETS_CELL = r'''
def kaggle_secret(*names):
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
        try:
            from kaggle_secrets import UserSecretsClient

            value = UserSecretsClient().get_secret(name)
            if value:
                return value
        except Exception:
            pass
    return None


os.environ["HF_HUB_DISABLE_XET"] = "1"
HF_TOKEN = kaggle_secret("HF_TOKEN", "hugging_face")
if HF_TOKEN:
    os.environ["HF_TOKEN"] = HF_TOKEN
    os.environ["HUGGING_FACE_HUB_TOKEN"] = HF_TOKEN
print("HF_TOKEN", "loaded" if HF_TOKEN else "MISSING (downloads still work for public repos; no Hub upload)")
# GITHUB_TOKEN: fine-grained PAT, contents:write on this repository only. Never printed.
GITHUB_TOKEN = kaggle_secret("GITHUB_TOKEN")
print("GITHUB_TOKEN", "loaded" if GITHUB_TOKEN else "MISSING: results stay in /kaggle/working (download them by hand)")
'''

PUSH_CELL = r'''
RESULTS_BRANCH = "kaggle-results"   # results only; never main


def _git(args, cwd, check=True):
    """git without any credential helper; the token only ever lives in the URL argument."""

    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="echo")
    full = ["git", "-c", "credential.helper=", "-c", "user.name=kaggle-results-bot",
            "-c", "user.email=kaggle-results-bot@users.noreply.github.com", *args]
    proc = subprocess.run(full, cwd=str(cwd), capture_output=True, text=True, env=env)
    out = (proc.stdout + proc.stderr)
    if GITHUB_TOKEN:
        out = out.replace(GITHUB_TOKEN, "***")
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {args[0]} failed: {out.strip()[-500:]}")
    return proc.returncode, out


def _remote(with_token):
    if with_token and GITHUB_TOKEN:
        return f"https://x-access-token:{GITHUB_TOKEN}@github.com/{REPO_SLUG}.git"
    return f"https://github.com/{REPO_SLUG}.git"


def _checkout_results(work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    _git(["init", "-q"], work)
    code_, _ = _git(["fetch", "-q", "--depth", "1", _remote(False), f"refs/heads/{RESULTS_BRANCH}"], work, check=False)
    if code_ == 0:
        _git(["checkout", "-q", "-B", RESULTS_BRANCH, "FETCH_HEAD"], work)
    else:  # first push creates the branch
        _git(["checkout", "-q", "--orphan", RESULTS_BRANCH], work)
    return work


def pull_existing_results(rel_dir, local_dir):
    """Copy results already on the kaggle-results branch into local_dir (resume support; public read)."""

    work = _checkout_results(WORK / "_results_pull")
    src = work / rel_dir
    n = 0
    if src.is_dir():
        for f in src.rglob("*.json"):
            dest = Path(local_dir) / f.relative_to(src)
            if not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dest)
                n += 1
    print(f"resume: {n} result file(s) from {RESULTS_BRANCH}:{rel_dir}")
    return n


def push_results(local_dir, rel_dir, message, patterns=("*.json", "*.csv", "*.md")):
    """Commit local_dir into rel_dir on the kaggle-results branch. Fail-soft: never raises."""

    if not GITHUB_TOKEN:
        print("push skipped: no GITHUB_TOKEN secret; files are in", local_dir)
        return False
    assert RESULTS_BRANCH != "main"
    if not Path(local_dir).is_dir() or not any(
            f for pattern in patterns for f in Path(local_dir).rglob(pattern)):
        print("push skipped: no result files in", local_dir)
        return False
    for attempt in range(3):
        try:
            work = _checkout_results(WORK / "_results_push")
            dest = work / rel_dir
            for pattern in patterns:
                for f in Path(local_dir).rglob(pattern):
                    target = dest / f.relative_to(local_dir)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, target)
            _git(["add", "-A", rel_dir], work)
            if _git(["diff", "--cached", "--quiet"], work, check=False)[0] == 0:
                print("push: nothing new")
                return True
            _git(["commit", "-q", "-m", message], work)
            _git(["push", "-q", _remote(True), f"HEAD:refs/heads/{RESULTS_BRANCH}"], work)
            print(f"pushed {rel_dir} -> {RESULTS_BRANCH}")
            return True
        except Exception as exc:  # concurrent push or network: retry from a fresh checkout
            print(f"push attempt {attempt + 1} failed: {exc}")
    print("push failed; results are still in", local_dir)
    return False
'''

EVAL_DATA_CELL = r'''
# --- Alexandria crops: private Kaggle dataset (attach mohamedbassat/shawaf-alexandria-dataset) ---
alex_src = None
candidates = [
    Path("/kaggle/input/datasets/mohamedbassat/shawaf-alexandria-dataset/datasets/alexandria"),
    Path("/kaggle/input/shawaf-alexandria-dataset/datasets/alexandria"),
    *sorted(Path("/kaggle/input").glob("**/datasets/alexandria")),
    *sorted(Path("/kaggle/input").glob("**/alexandria")),
] if ON_KAGGLE else [ROOT / "datasets" / "alexandria"]
for p in candidates:
    if (p / "prepared").is_dir() and (p / "metadata").is_dir():
        alex_src = p
        break
ALEXANDRIA_OK = alex_src is not None
if ALEXANDRIA_OK and ON_KAGGLE:
    alex_dst = ROOT / "datasets" / "alexandria"
    if alex_dst.is_symlink() or alex_dst.is_file():
        alex_dst.unlink()
    elif alex_dst.exists():
        shutil.rmtree(alex_dst)
    alex_dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.symlink(alex_src, alex_dst)
    except OSError:
        shutil.copytree(alex_src, alex_dst)
print("Alexandria crops:", alex_src if ALEXANDRIA_OK else "NOT ATTACHED (Alexandria skipped)")
# Captions are public: pulled from GitHub raw at the same branch (audited caption_v2 only).
os.environ["SHAWAF_ALEX_CAPTIONS"] = (
    f"https://raw.githubusercontent.com/{REPO_SLUG}/{REPO_BRANCH}/data/alexandria/captions.csv")

# --- Public sets from the Hugging Face Hub (never Kaggle datasets) ---
DATA_HOME = Path("/tmp/shawaf_eval") if ON_KAGGLE else Path.home() / ".cache" / "shawaf_vlm"
os.environ["SHAWAF_GROOT_ROOT"] = str(DATA_HOME / "GroOT-MOT17")
os.environ["SHAWAF_ICFG_ROOT"] = str(DATA_HOME / "ICFG-PEDES")
os.environ["SHAWAF_ACTIVITYNET_ROOT"] = str(DATA_HOME / "ActivityNet_Captions")
os.environ["SHAWAF_PAD_CACHE"] = str(DATA_HOME / "_pad_cache")
from shawaf_vlm.retrieval.datasets import load_splits

AVAILABLE = []
for ds in EVAL_DATASETS:
    if ds.startswith("alexandria") and not ALEXANDRIA_OK:
        continue
    try:
        if ds.startswith("groot"):
            from shawaf_vlm.data.groot import download_groot

            download_groot(configs=(ds.split(":")[1],), token=HF_TOKEN, local_dir=DATA_HOME / "GroOT-MOT17")
        splits = load_splits(ds, download=True)
        AVAILABLE.append(ds)
        print(f"{ds:22s} queries={len(splits.query):6d} gallery={len(splits.gallery):6d}")
    except Exception as exc:
        print(f"{ds:22s} UNAVAILABLE: {type(exc).__name__}: {str(exc)[:200]}")
print("datasets:", AVAILABLE)
'''

SHARD_CELL = r'''
import queue
import threading
import time

import torch

N_GPUS = max(torch.cuda.device_count(), 1)
for i in range(torch.cuda.device_count()):
    p = torch.cuda.get_device_properties(i)
    print(f"cuda:{i} {p.name} {p.total_memory / 2**30:.1f} GiB")
assert torch.cuda.is_available() or not ON_KAGGLE, "no GPU: set Accelerator to GPU T4 x2"
GPU_NAME = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu"
LOG_DIR = WORK / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)


def run_sharded(jobs, python=sys.executable, on_done=None):
    """Run (label, argv) jobs as fresh processes, one queue worker per GPU (CUDA_VISIBLE_DEVICES).

    Returns the labels that failed. ``on_done(label, ok)`` runs on the main thread lock.
    """

    todo = queue.Queue()
    for job in jobs:
        todo.put(job)
    failed, lock = [], threading.Lock()

    def worker(gpu):
        while True:
            try:
                label, argv = todo.get_nowait()
            except queue.Empty:
                return
            env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(gpu), PYTHONUNBUFFERED="1",
                       TOKENIZERS_PARALLELISM="false", OMP_NUM_THREADS="2")
            log = LOG_DIR / f"{label.replace('/', '_')}.log"
            t0 = time.time()
            with log.open("w", encoding="utf-8") as fh:
                code_ = subprocess.call([str(python), *map(str, argv)], cwd=str(ROOT), env=env,
                                        stdout=fh, stderr=subprocess.STDOUT)
            ok = code_ == 0
            lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
            tail = [l for l in lines
                    if l.strip().startswith(("R1", "FAILED", "==")) or " R1 " in l][-6:]
            if not ok:  # show why: the last lines hold the traceback
                tail += ["--- log tail: " + str(log)] + [l for l in lines if l.strip()][-12:]
            with lock:
                print(f"[gpu{gpu}] {'ok ' if ok else 'ERR'} {label} ({(time.time() - t0) / 60:.1f} min)", flush=True)
                for l in tail:
                    print("        ", l.strip()[:160], flush=True)
                if not ok:
                    failed.append(label)
                if on_done:
                    on_done(label, ok)

    threads = [threading.Thread(target=worker, args=(g,), daemon=True) for g in range(N_GPUS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return failed
'''

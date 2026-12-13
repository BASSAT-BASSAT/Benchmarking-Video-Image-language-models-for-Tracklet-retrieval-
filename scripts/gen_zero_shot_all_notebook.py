#!/usr/bin/env python3
"""Generate notebooks/zero_shot_all_kaggle.ipynb: every zero-shot model x every protocol dataset.

Kaggle (T4 x2, Internet on, secrets HF_TOKEN + GITHUB_TOKEN, private Alexandria
dataset attached). Models come from ``MODEL_GROUPS["paper_zero_shot"]``; datasets
from ``configs/protocol.json`` (OOD + in-domain, ActivityNet optional as
"general video"). Each model runs ``scripts/eval_protocol.py`` in a fresh process
on one GPU (models are sharded over both GPUs), inside the pip profile it needs.
Results (metrics, per-query ranks, cost, GPU name, protocol version) are pushed to
``results_public/zero_shot/<model>/`` on the ``kaggle-results`` branch; files
already there are skipped, so the notebook can be re-run until everything is done.

    python scripts/gen_zero_shot_all_notebook.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from notebook_common import (  # noqa: E402
    EVAL_DATA_CELL,
    PUSH_CELL,
    REPO_BRANCH,
    REPO_SLUG,
    ROOT,
    SECRETS_CELL,
    SETUP_CELL,
    SHARD_CELL,
    code,
    md,
    package_version,
    write_notebook,
)

OUT = ROOT / "notebooks" / "zero_shot_all_kaggle.ipynb"


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# Zero-shot benchmark: every model x every dataset (frozen protocol)

One run produces every zero-shot number in the report: Rank-1/5/10/20, mAP, mINP, MRR, nDCG@5/10,
a bootstrap 95% CI for Rank-1, per-query ranks (for paired tests) and deploy cost on the same GPU
(ms/frame, s/tracklet, text ms/query, peak VRAM, model load s, GPU name).

- **Settings:** GPU T4 x2, Internet on. Secrets: `HF_TOKEN`, `GITHUB_TOKEN` (fine-grained PAT,
  contents:write on this repo only). Attach the private Alexandria dataset.
- **Protocol:** `configs/protocol.json` (windows 8/4 @ 8 fps, max 16 frames, letterbox, query_max,
  Alexandria audited captions only). Every result file records the protocol version.
- **Output:** `results_public/zero_shot/<model>/` on the `kaggle-results` branch. Re-running skips
  model x dataset pairs already there.
- After both notebooks: `python scripts/build_leaderboard.py` then `python docs/site/build.py`.

Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"

MODELS = None              # None = MODEL_GROUPS["paper_zero_shot"] minus known-broken; or a list of keys
SKIP_MODELS = []           # e.g. ["gme_qwen2_vl_2b"] to leave a slow model for a later session
INCLUDE_ACTIVITYNET = True  # optional "general video" set (ActivityNet Captions val1, 1000 videos)
RERUN = False              # True = recompute files already on kaggle-results
RESULTS_REL = "results_public/zero_shot"
'''),
        md("## 2. Setup (clone `main`, install, protocol)"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        md("## 3. Models, datasets and GPUs"),
        code('''
from shawaf_vlm.models.groups import ENV_PROFILE_ORDER, KNOWN_BROKEN, MODEL_GROUPS, env_profile
from shawaf_vlm.models.registry import all_specs

specs = all_specs()
if MODELS is None:
    MODELS = [m for m in MODEL_GROUPS["paper_zero_shot"] if m not in KNOWN_BROKEN]
MODELS = [m for m in MODELS if m not in SKIP_MODELS and m in specs]
for m, why in KNOWN_BROKEN.items():
    print(f"skipped {m}: {why}")
sets = PROTOCOL["datasets"]
EVAL_DATASETS = [*sets["ood"], *sets["in_domain"]] + (list(sets["general_video"]) if INCLUDE_ACTIVITYNET else [])
print("protocol", PROTOCOL["version"], "| models", len(MODELS), "| datasets", EVAL_DATASETS)
for name, why in sets.get("unavailable", {}).items():
    print(f"not evaluated {name}: {why}")
'''),
        code(SHARD_CELL),
        md("## 4. Data (Alexandria from the attached dataset; everything else from the Hugging Face Hub)"),
        code(EVAL_DATA_CELL),
        md("## 5. Resume: pull results already on `kaggle-results`"),
        code('''
OUT = WORK / RESULTS_REL
OUT.mkdir(parents=True, exist_ok=True)
if not RERUN:
    pull_existing_results(RESULTS_REL, OUT)

import importlib.util

_spec = importlib.util.spec_from_file_location("eval_protocol", ROOT / "scripts" / "eval_protocol.py")
eval_protocol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eval_protocol)


def todo_for(model):
    return [d for d in AVAILABLE
            if RERUN or not eval_protocol.result_path(OUT / model, d, None, "protocol").is_file()]


plan = {m: todo_for(m) for m in MODELS}
for m, ds in plan.items():
    print(f"{m:24s} [{env_profile(m)}] {'done' if not ds else ', '.join(ds)}")
'''),
        md("""
## 6. Pip profiles

Some models pin incompatible `transformers` versions. Each profile other than `base` gets its own
virtualenv that sees the base packages (`--system-site-packages`) and overrides only its pins, so
the kernel's own environment never changes.
"""),
        code('''
PROFILE_EXTRAS = {"modern": "extended_modern", "gme": "extended_gme", "embeddinggemma2": "embeddinggemma2"}
PROFILE_PY = {"base": Path(sys.executable)}


def profile_python(profile):
    if profile in PROFILE_PY:
        return PROFILE_PY[profile]
    venv = Path("/tmp/venv_" + profile) if ON_KAGGLE else WORK / f"venv_{profile}"
    py = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not py.exists():
        run([sys.executable, "-m", "venv", "--system-site-packages", venv])
        run([py, "-m", "pip", "install", "-q", "-e", f"{ROOT}[{PROFILE_EXTRAS[profile]}]"])
        if profile == "embeddinggemma2":  # torchcodec/torchaudio wheels clash with the pinned torch on Kaggle
            subprocess.call([str(py), "-m", "pip", "uninstall", "-y", "torchcodec", "torchaudio"])
    PROFILE_PY[profile] = py
    return py
'''),
        md("## 7. Run (models sharded over the GPUs; results pushed after every model)"),
        code('''
def eval_argv(model, datasets):
    return ["scripts/eval_protocol.py", "--model", model, "--datasets", *datasets,
            "--out", OUT / model, "--download"] + (["--rerun"] if RERUN else [])


def on_done(label, ok):
    model = label.split("/")[0]
    push_results(OUT / model, f"{RESULTS_REL}/{model}",
                 f"zero-shot {model} ({PROTOCOL['version']}, {GPU_NAME})")


ALL_FAILED = []
for profile in ENV_PROFILE_ORDER:
    jobs = [(m, eval_argv(m, ds)) for m, ds in plan.items() if ds and env_profile(m) == profile]
    if not jobs:
        continue
    try:
        py = profile_python(profile)
    except Exception as exc:
        print(f"profile {profile} could not be installed: {exc}")
        ALL_FAILED += [label for label, _ in jobs]
        continue
    print(f"== profile {profile}: {len(jobs)} model(s) on {N_GPUS} GPU(s)")
    ALL_FAILED += run_sharded(jobs, python=py, on_done=on_done)
print("failed:", ALL_FAILED or "none (see logs/ for details)")
'''),
        md("## 8. Summary (protocol pool `query_max`; Alexandria = caption_v2, tracklet level)"),
        code('''
rows = []
for f in sorted(OUT.glob("*/*.json")):
    if f.name.endswith(".ranks.json"):
        continue
    d = json.loads(f.read_text(encoding="utf-8"))
    head = d["results"].get("v2", d["results"].get("default"))
    if head is None:
        continue
    m = head[PROTOCOL["pool"]]["tracklet"]
    rows.append((d["model"], d["dataset"], m["R1"], m.get("R1_ci95"), m["mAP"], d["ms_per_frame"],
                 d.get("s_per_tracklet"), d["peak_mem_mb"], d["gpu"], d["protocol_version"]))
print(f"{'model':24s} {'dataset':20s} {'R1':>6s} {'CI':>14s} {'mAP':>6s} {'ms/f':>7s} {'s/trk':>7s} {'MB':>7s}  gpu")
for r in rows:
    print(f"{r[0]:24s} {r[1]:20s} {r[2]:6.2f} {str(r[3]):>14s} {r[4]:6.2f} {r[5]:7.2f} {str(r[6]):>7s} {str(r[7]):>7s}  {r[8]}")
assert len({r[-1] for r in rows}) <= 1, "mixed protocol versions in results"
push_results(OUT, RESULTS_REL, f"zero-shot sweep ({PROTOCOL['version']}, {GPU_NAME})")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())


if __name__ == "__main__":
    main()

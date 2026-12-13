#!/usr/bin/env python3
"""Generate notebooks/analysis_kaggle.ipynb: the reviewer analyses (labelled ablations).

Kaggle (T4 x2, Internet on, secrets HF_TOKEN + GITHUB_TOKEN, private Alexandria dataset
attached). Same conventions as the zero-shot notebook: clone ``main``, version assert,
public data from the Hugging Face Hub, jobs sharded over the GPUs in fresh processes,
results pushed to ``results_public/analysis/`` on ``kaggle-results`` after every model,
files already there are skipped (resume).

Order: specificity (cheap; encodes and caches the protocol gallery), temporal,
frame_budget, native (subset), deploy cost (``scripts/bench_deploy.py`` on one GPU alone),
paired statistics (headline zero-shot ranks and the analysis conditions).
Fine-tuned models get ``best.pt`` from the Hugging Face Hub, the repo the fine-tune
notebook pushes to (``<hf user>/<family hub_repo_name>``); WiSE alpha = the val-selected
alpha found on ``kaggle-results`` (else 1.0). Unavailable checkpoints are skipped.

    python scripts/gen_analysis_notebook.py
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

OUT = ROOT / "notebooks" / "analysis_kaggle.ipynb"
DEPLOY_MODELS = ("pe_core_t16", "pe_core_s16", "pe_core_b16", "pe_core_l14", "siglip2", "siglip2_b16",
                 "mobileclip2_b", "irra", "internvideo2", "languagebind")
PAIRED_DATASETS = ("alexandria:all", "tvpreid:prid", "tvpreid:ilids", "tvpreid:duke", "rstpreid:test")


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# Analysis experiments (labelled ablations, not headline numbers)

Answers the reviewer's questions with `scripts/eval_analysis.py` (see `docs/analysis/README.md`):

- **specificity** (RQ2): queries of increasing detail on the cached protocol gallery;
- **temporal** (RQ3): single / repeat8 / ordered8 / shuffled8 / reversed8 clips per tracklet vs the
  protocol, per query set, action queries split by `needs_motion` (rule v1 labels), automatic
  order-invariance check for frame-averaging encoders;
- **frame_budget** (RQ3/RQ4): protocol windows with 1/2/4/8/16 frames per tracklet, accuracy vs cost;
- **frame_select** (RQ3/RQ4): which frames to keep at 4/8/16 frames: uniform (protocol) vs quality vs diverse;
- **native** (subset): native preprocessing and native clip length vs the protocol;
- **deploy cost** (RQ4): `scripts/bench_deploy.py` on one GPU alone;
- **paired statistics**: `scripts/paired_stats.py` on the headline zero-shot ranks and on the analysis conditions.

Settings: GPU T4 x2, Internet on, secrets `HF_TOKEN` and `GITHUB_TOKEN`, private Alexandria dataset attached.
Every file records `protocol_version` and `analysis_version` (`configs/analysis.json`). Output:
`results_public/analysis/` on `kaggle-results`; re-running skips files already there.

Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"

MODELS = None               # None = configs/analysis.json models (zero_shot + finetuned); or a list of keys
SKIP_MODELS = []
EXPERIMENTS = ["specificity", "temporal", "frame_budget", "frame_select", "native"]   # run in this order
RUN_DEPLOY = True           # scripts/bench_deploy.py on GPU 0 alone
RUN_PAIRED = True           # scripts/paired_stats.py (headline zero-shot + analysis conditions)
HF_FT_USER = None           # Hub user of the fine-tuned checkpoints; None = the HF_TOKEN's user
FT_ALPHA = None             # None = val-selected WiSE alpha from kaggle-results (else 1.0); or a float
RERUN = False               # True = recompute files already on kaggle-results
RESULTS_REL = "results_public/analysis"
DEPLOY_MODELS = {list(DEPLOY_MODELS)}
PAIRED_DATASETS = {list(PAIRED_DATASETS)}
'''),
        md("## 2. Setup (clone `main`, install, protocol)"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        md("## 3. Models, datasets and GPUs"),
        code('''
from shawaf_vlm.analysis_conditions import ANALYSIS_VERSION, load_analysis_config
from shawaf_vlm.models.groups import KNOWN_BROKEN
from shawaf_vlm.models.registry import all_specs

ACFG = load_analysis_config()
assert ACFG.get("version") == ANALYSIS_VERSION, (ACFG.get("version"), ANALYSIS_VERSION)
specs = all_specs()
FT_MODELS = list(ACFG["models"]["finetuned"])
if MODELS is None:
    MODELS = [*ACFG["models"]["zero_shot"], *FT_MODELS]
MODELS = [m for m in MODELS if m not in SKIP_MODELS and m in specs and m not in KNOWN_BROKEN]
EVAL_DATASETS = sorted({d for e in EXPERIMENTS for d in ACFG.get(e, {}).get("datasets", [])})
print("protocol", PROTOCOL["version"], "| analysis", ANALYSIS_VERSION)
print("models", MODELS)
print("datasets", EVAL_DATASETS)
'''),
        code(SHARD_CELL),
        md("## 4. Data (Alexandria from the attached dataset; everything else from the Hugging Face Hub)"),
        code(EVAL_DATA_CELL),
        md("""
## 5. Fine-tuned checkpoints from the Hugging Face Hub

`best.pt` from `<hf user>/<family hub_repo_name>` (pushed by `finetune_families_kaggle.ipynb`); the
checkpoint env var is set for the eval subprocesses. WiSE alpha: the val-selected alpha in
`results_public/<family>/<run_id>/wise_select.json` on `kaggle-results` (latest run), else 1.0.
A model whose checkpoint is unavailable is skipped.
"""),
        code('''
import importlib.util

_spec = importlib.util.spec_from_file_location("eval_protocol", ROOT / "scripts" / "eval_protocol.py")
eval_protocol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eval_protocol)
from shawaf_vlm.finetune.families import family_info

FT_ALPHAS = {}
_results_checkout = _checkout_results(WORK / "_results_alpha")
for m in [m for m in MODELS if m in FT_MODELS]:
    info = family_info(eval_protocol.FT_FAMILY[m])
    try:
        from huggingface_hub import HfApi, hf_hub_download

        user = HF_FT_USER or HfApi(token=HF_TOKEN).whoami()["name"]
        path = hf_hub_download(repo_id=f"{user}/{info.hub_repo_name}", filename="best.pt",
                               local_dir=str(WORK / "ft" / info.key), token=HF_TOKEN)
        os.environ[info.ft_env] = str(path)
    except Exception as exc:
        print(f"{m}: checkpoint unavailable ({type(exc).__name__}: {str(exc)[:160]}); skipped")
        MODELS.remove(m)
        continue
    alpha = FT_ALPHA
    if alpha is None:
        sel = sorted((_results_checkout / "results_public" / info.key).glob("*/wise_select.json"))
        alpha = float(json.loads(sel[-1].read_text(encoding="utf-8"))["selected_alpha"]) if sel else 1.0
    FT_ALPHAS[m] = float(alpha)
    print(f"{m}: {path} | alpha {FT_ALPHAS[m]}")
'''),
        md("## 6. Resume: pull results already on `kaggle-results`"),
        code('''
OUT = WORK / RESULTS_REL
CACHE = WORK / "analysis_cache"      # gallery features (.npz); never pushed
for d in (OUT, CACHE):
    d.mkdir(parents=True, exist_ok=True)
if not RERUN:
    pull_existing_results(RESULTS_REL, OUT)


def exp_datasets(exp):
    return [d for d in ACFG.get(exp, {}).get("datasets", []) if d in AVAILABLE]


def exp_models(exp):
    if exp == "native":
        return [m for m in MODELS if m in ACFG["native"]["models"]]
    return list(MODELS)


def todo(exp, model):
    alpha = FT_ALPHAS.get(model) if model in FT_MODELS else None
    return [d for d in exp_datasets(exp)
            if RERUN or not eval_protocol.result_path(OUT / exp / model, d, alpha, "protocol").is_file()]


for exp in EXPERIMENTS:
    for m in exp_models(exp):
        ds = todo(exp, m)
        print(f"{exp:13s} {m:20s} {'done' if not ds else ', '.join(ds)}")
'''),
        md("""
## 7. Run the experiments (models sharded over the GPUs; results pushed after every model)

specificity -> temporal -> frame_budget -> frame_select -> native. Specificity encodes and caches the protocol gallery
first; later steps load it from `CACHE`. If `shawaf_vlm/specificity.py` is missing the specificity job
fails with a clear message and the rest still runs.
"""),
        code('''
def analysis_argv(exp, model):
    argv = ["scripts/eval_analysis.py", "--model", model, "--experiments", exp, "--datasets", *todo(exp, model),
            "--out", OUT, "--cache", CACHE, "--download"]
    if model in FT_ALPHAS:
        argv += ["--alpha", FT_ALPHAS[model]]
    return argv + (["--rerun"] if RERUN else [])


def on_done(label, ok):
    exp, model = label.split("/")
    push_results(OUT / exp / model, f"{RESULTS_REL}/{exp}/{model}",
                 f"analysis {exp} {model} ({PROTOCOL['version']}, {ANALYSIS_VERSION}, {GPU_NAME})")


ALL_FAILED = []
for exp in EXPERIMENTS:
    jobs = [(f"{exp}/{m}", analysis_argv(exp, m)) for m in exp_models(exp) if todo(exp, m)]
    print(f"== {exp}: {len(jobs)} model(s) on {N_GPUS} GPU(s)")
    if jobs:
        ALL_FAILED += run_sharded(jobs, on_done=on_done)
print("failed:", ALL_FAILED or "none (see logs/ for details)")
'''),
        md("""
## 8. Deploy cost (one GPU alone, so timings are not shared)

Real Alexandria crops (`--frames auto`), FP16, visual / text latency and throughput, ANN search up to
100k. Writes `results_public/analysis/deploy/<gpu_slug>/<model>.json` and `deploy/summary.md`.
"""),
        code('''
if RUN_DEPLOY:
    subprocess.call([sys.executable, "-m", "pip", "install", "-q", "faiss-cpu"])
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="0", PYTHONUNBUFFERED="1", TOKENIZERS_PARALLELISM="false")
    rc = subprocess.call([sys.executable, "scripts/bench_deploy.py", "--models", *DEPLOY_MODELS, "--device", "cuda",
                          "--precision", "fp16", "--frames", "auto", "--ann-max-n", "100000"], cwd=str(ROOT), env=env)
    if rc == 0:
        rc = subprocess.call([sys.executable, "scripts/summarize_deploy.py"], cwd=str(ROOT))
    print("deploy exit", rc)
    push_results(ROOT / "results_public" / "analysis" / "deploy", f"{RESULTS_REL}/deploy",
                 f"analysis deploy cost ({GPU_NAME})")
'''),
        md("""
## 9. Paired statistics

(a) Headline zero-shot ranks from `kaggle-results` -> `results_public/analysis/paired_stats/`.
(b) Analysis conditions: each condition becomes a pseudo-model `<model>@<condition>`
(`eval_analysis.py --export-paired-view`), compared within a model against a reference condition
(temporal: ordered8; frame_budget: 16 frames; frame_select: uniform_8; native: protocol) ->
`results_public/analysis/paired_stats_analysis/<experiment>/<model>/`.
"""),
        code('''
if RUN_PAIRED:
    # the clone is shallow / single-branch: create origin/kaggle-results for `git archive`
    run(["git", "fetch", "--depth", "1", "origin",
         "+refs/heads/kaggle-results:refs/remotes/origin/kaggle-results"], cwd=ROOT)
    rc = subprocess.call([sys.executable, "scripts/paired_stats.py", "--from-branch", "kaggle-results",
                          "--datasets", *PAIRED_DATASETS], cwd=str(ROOT))
    print("paired_stats (zero-shot) exit", rc)
    push_results(ROOT / "results_public" / "analysis" / "paired_stats", f"{RESULTS_REL}/paired_stats",
                 f"analysis paired stats, zero-shot ({PROTOCOL['version']})")

    VIEW = WORK / "_paired_view"
    if VIEW.exists():
        shutil.rmtree(VIEW)
    run([sys.executable, "scripts/eval_analysis.py", "--out", OUT, "--export-paired-view", VIEW], cwd=ROOT)
    REF = {"temporal": "ordered8", "frame_budget": "16", "frame_select": "uniform_8", "native": "protocol"}
    PS_OUT = OUT / "paired_stats_analysis"
    for exp, ref in REF.items():
        for model_dir in sorted((VIEW / exp / "zero_shot").glob("*@" + ref)):
            model = model_dir.name.split("@")[0]
            names = sorted(p.name for p in (VIEW / exp / "zero_shot").glob(model + "@*"))
            sets = sorted({p.name[:-len(".ranks.json")].replace("_", ":", 1) for p in model_dir.glob("*.ranks.json")})
            rc = subprocess.call([sys.executable, "scripts/paired_stats.py", "--root", VIEW / exp, "--datasets", *sets,
                                  "--models", *names, "--reference", model_dir.name,
                                  "--out", PS_OUT / exp / model], cwd=str(ROOT))
            print(f"paired_stats {exp}/{model} exit", rc)
    push_results(PS_OUT, f"{RESULTS_REL}/paired_stats_analysis", f"analysis paired stats, conditions ({ANALYSIS_VERSION})")
'''),
        md("## 10. Summary (Rank-1, protocol pool `query_max`, tracklet level; first query set of each dataset)"),
        code('''
def r1(res, qset=None):
    q = qset or next(iter(res))
    return res[q][PROTOCOL["pool"]]["tracklet"]["R1"]


versions = set()
for exp in ("temporal", "frame_budget", "frame_select", "native"):
    print(f"\\n== {exp}")
    for f in sorted((OUT / exp).glob("*/*.json")):
        if f.name.endswith(".ranks.json"):
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        versions.add((d["protocol_version"], d["analysis_version"]))
        cells = "  ".join(f"{c}={r1(v):.1f}" for c, v in d["results"].items())
        extra = ""
        if exp == "temporal" and d.get("sanity"):
            extra = f"  | order-invariance: {d['sanity']['passed']}"
        print(f"{d['model']:20s} {d['dataset']:18s} {cells}{extra}")
print("\\n== specificity")
for f in sorted((OUT / "specificity").glob("*/*.json")):
    if f.name.endswith(".ranks.json"):
        continue
    d = json.loads(f.read_text(encoding="utf-8"))
    versions.add((d["protocol_version"], d["analysis_version"]))
    tm = d["target_metrics"].get("protocol", {})
    cum = {k: v["target_person"]["R1"] for k, v in tm.items() if k.startswith("cumulative:")}
    print(f"{d['model']:20s} {d['dataset']:18s} " + "  ".join(f"{k.split(':')[1]}={v:.1f}" for k, v in sorted(cum.items())))
print("\\nversions:", versions)
assert len(versions) <= 1, "mixed protocol / analysis versions"
push_results(OUT, RESULTS_REL, f"analysis sweep ({PROTOCOL['version']}, {ANALYSIS_VERSION}, {GPU_NAME})")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())


if __name__ == "__main__":
    main()

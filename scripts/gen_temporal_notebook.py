#!/usr/bin/env python3
"""Generate notebooks/temporal_head_kaggle.ipynb: does temporal modelling help the best image model?

Frozen fine-tuned PE-B (shipped WiSE alpha, from the Hugging Face Hub) encodes every TVPReid
frame once; a small transformer over the frames of each window (CLIP4Clip "seqTransf", gate
initialised to 0 = mean pooling) is trained on TVPReid train and selected on TVPReid val. The
result is evaluated under the frozen protocol on every dataset and compared with the same
PE-B with mean pooling (``finetuned/*__a0.50.json`` of the PE-B run).

    python scripts/gen_temporal_notebook.py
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

OUT = ROOT / "notebooks" / "temporal_head_kaggle.ipynb"


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# Temporal head on frozen fine-tuned PE-B (TVPReid): does modelling time help?

- **Question:** the paper fine-tunes image-text encoders. Does adding temporal modelling to the best one help?
- **Design:** same backbone, frames, windows and text tower as `pe_core_b16_ft` at the protocol's shipped
  alpha. Only a 2-layer transformer over the 8 frames of each window is trained, with a gate that starts at 0,
  so the untrained head *is* the protocol's mean pooling.
- **Data:** TVPReid train (the only training set with real video and action-bearing captions); epoch selected
  on TVPReid val. Never Alexandria, GroOT or a test split.
- **Output:** `results_public/pe_core_b16_temporal/<run_id>/` on `kaggle-results`; head weights uploaded to the
  PE-B Hugging Face repo as `temporal_head.pt`.
- **Settings:** GPU T4 x2, Internet on, secrets `HF_TOKEN` and `GITHUB_TOKEN`, private Alexandria dataset attached.

Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"
RUN_ID = "pe_core_b16_temporal_run1"
PE_RUN_ID = "pe_core_b16_20261213"      # the PE-B run whose mean-pooling results are the baseline
HEAD = dict(epochs=30, batch=256, lr=1e-4, layers=2, patience=5)
TVPREID = dict(sample_fps=8.0, max_frames=64, window=8, stride=4)
'''),
        md("## 2. Setup"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        code(SHARD_CELL),
        code('''
from shawaf_vlm.finetune.families import family_info
from shawaf_vlm.protocol import shipped_alpha

ALPHA = shipped_alpha()
INFO = family_info("pe_core_b16")
DATA = Path("/tmp/finetune_data") if ON_KAGGLE else ROOT / "finetune_data"
RESULTS_REL = f"results_public/pe_core_b16_temporal/{RUN_ID}"
RUN_DIR = WORK / RESULTS_REL
HEAD_DIR = WORK / "temporal" / RUN_ID
for d in (DATA, RUN_DIR, HEAD_DIR):
    d.mkdir(parents=True, exist_ok=True)
pull_existing_results(RESULTS_REL, RUN_DIR)
print("alpha", ALPHA, "| GPU", GPU_NAME)
'''),
        md("## 3. TVPReid train/val frames (Hugging Face Hub) and the fine-tuned PE-B"),
        code('''
run([sys.executable, "scripts/prepare_finetune_kaggle.py", "--out", DATA, "--skip-rstpreid",
     "--sample-fps", TVPREID["sample_fps"], "--max-frames", TVPREID["max_frames"],
     "--window", TVPREID["window"], "--stride", TVPREID["stride"]], cwd=ROOT)
TRAIN, VAL = DATA / "tvpreid" / "train.jsonl", DATA / "tvpreid" / "val.jsonl"
assert TRAIN.is_file() and VAL.is_file()

from huggingface_hub import HfApi, hf_hub_download

HUB_REPO = f"{HfApi(token=HF_TOKEN).whoami()['name']}/{INFO.hub_repo_name}"
CKPT = Path(hf_hub_download(repo_id=HUB_REPO, filename="best.pt", local_dir=str(WORK / "ft" / "pe_core_b16"),
                            token=HF_TOKEN))
os.environ["SHAWAF_PE_B16_FT"] = str(CKPT)
os.environ["SHAWAF_FT_ALPHA"] = str(ALPHA)
print("PE-B from https://huggingface.co/" + HUB_REPO)
'''),
        md("## 4. Train the temporal head (frozen PE-B features, cached once)"),
        code('''
head_path = HEAD_DIR / "temporal_head.pt"
report_path = RUN_DIR / "temporal_training.json"
if not (head_path.is_file() and report_path.is_file()):
    run([sys.executable, "scripts/train_temporal_head.py", "--train", TRAIN, "--val", VAL, "--checkpoint", CKPT,
         "--alpha", ALPHA, "--out", HEAD_DIR, "--epochs", HEAD["epochs"], "--batch", HEAD["batch"],
         "--lr", HEAD["lr"], "--layers", HEAD["layers"], "--patience", HEAD["patience"]], cwd=ROOT)
    report = json.loads((HEAD_DIR / "temporal_training.json").read_text(encoding="utf-8"))
    report.update(run_id=RUN_ID, gpu=GPU_NAME, pe_run_id=PE_RUN_ID, hub_repo=HUB_REPO)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    try:
        HfApi(token=HF_TOKEN).upload_file(path_or_fileobj=str(head_path), path_in_repo="temporal_head.pt",
                                          repo_id=HUB_REPO, commit_message=f"{RUN_ID}: temporal head")
    except Exception as exc:
        print("Hub upload failed (results continue):", type(exc).__name__, str(exc)[:200])
    push_results(RUN_DIR, RESULTS_REL, f"pe_core_b16_temporal {RUN_ID}: training")
elif not head_path.is_file():
    head_path = Path(hf_hub_download(repo_id=HUB_REPO, filename="temporal_head.pt", local_dir=str(HEAD_DIR),
                                     token=HF_TOKEN))
os.environ["SHAWAF_TEMPORAL_HEAD"] = str(head_path)
report = json.loads(report_path.read_text(encoding="utf-8"))
print({k: report[k] for k in ("val_r1_mean_pooling", "val_r1_best", "best_epoch", "val_r1_best_frames_shuffled", "gate")})
'''),
        md("## 5. Evaluation data"),
        code('''
sets = PROTOCOL["datasets"]
EVAL_DATASETS = [*sets["ood"], *sets["in_domain"]]
'''),
        code(EVAL_DATA_CELL),
        md("## 6. Protocol evaluation of PE-B + temporal head on every dataset (sharded over both GPUs)"),
        code('''
half = (len(AVAILABLE) + 1) // 2
jobs = [(f"temporal_{i}", ["scripts/eval_protocol.py", "--model", "pe_core_b16_ft_temporal", "--alpha", ALPHA,
                          "--datasets", *part, "--download", "--run-id", RUN_ID, "--out", RUN_DIR / "temporal"])
        for i, part in enumerate((AVAILABLE[:half], AVAILABLE[half:])) if part]
failed = run_sharded(jobs, on_done=lambda label, ok: push_results(RUN_DIR, RESULTS_REL,
                                                                 f"pe_core_b16_temporal {RUN_ID}: {label}"))
print("failed:", failed or "none")
'''),
        md("## 7. Temporal head vs mean pooling (same PE-B, same alpha; Rank-1, `query_max`, tracklet level)"),
        code('''
base_dir = WORK / "_baseline"
pull_existing_results(f"results_public/pe_core_b16/{PE_RUN_ID}/finetuned", base_dir)


def r1(path, key):
    if not path.is_file():
        return None
    res = json.loads(path.read_text(encoding="utf-8"))["results"]
    r = res.get(key) or res.get("default")
    return round(r[PROTOCOL["pool"]]["tracklet"]["R1"], 2) if r else None


print(f"{'dataset':28s} {'mean pool':>10s} {'temporal':>10s}")
for p in sorted((RUN_DIR / "temporal").glob("*.json")):
    if p.name.endswith(".ranks.json"):
        continue
    ds = p.name.split("__")[0]
    for key in (("v2", "v2_appearance", "v2_action") if ds.startswith("alexandria") else ("default",)):
        b = r1(base_dir / f"{ds}__a{ALPHA:.2f}.json", key)
        print(f"{ds + ' ' + key:28s} {str(b):>10s} {str(r1(p, key)):>10s}")
push_results(RUN_DIR, RESULTS_REL, f"pe_core_b16_temporal {RUN_ID}: final ({PROTOCOL['version']}, {GPU_NAME})")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate notebooks/finetune_families_kaggle.ipynb: fine-tune one FAMILY and evaluate it.

FAMILY is one of ``pe_core_b16``, ``internvideo2`` (InternVideo2 CLIP-S),
``mobileclip2_b``. One run, on Kaggle T4 x2 (fp16), produces every fine-tuning
number for that family under the frozen protocol:

1. train (torchrun, LoRA, identity InfoNCE + SDM) on Hugging Face data only; val curve,
   train GPU-hours, peak VRAM;
2. push ``best.pt`` to the Hugging Face Hub (one repo per family);
3. WiSE-FT alpha selection on validation only (RSTPReid val + TVPReid val);
4. evaluation of zero-shot base / fine-tuned (alpha=1) / full WiSE grid on every protocol
   dataset (per-query ranks + cost); the action gap comes from Alexandria
   ``v2_appearance`` / ``v2_action`` and GroOT appearance / action / combined;
5. compression of the shipped model: deploy cost (PyTorch FP16, ONNX Runtime, TensorRT
   FP16/INT8 when installable) + INT8 fake-quant accuracy (labelled);
6. optional depth-pruning scan + pruned eval (default on for pe_core_b16);
7. push everything to ``results_public/<family>/<run_id>/`` on ``kaggle-results``.

    python scripts/gen_finetune_families_notebook.py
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

OUT = ROOT / "notebooks" / "finetune_families_kaggle.ipynb"
FAMILY_CHOICES = ("pe_core_b16", "mobileclip2_b", "siglip2_b16", "internvideo2")


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# Fine-tune one model family for text-to-person retrieval, then evaluate it (frozen protocol)

Set `FAMILY` below: `pe_core_b16` (PE-Core-B/16), `internvideo2` (InternVideo2 CLIP-S, 8-frame clips)
or `mobileclip2_b` (MobileCLIP2-B). Run once per family.

- **Settings:** GPU T4 x2 (fp16), Internet on. Secrets: `HF_TOKEN` (write, for the Hub upload) and
  `GITHUB_TOKEN` (fine-grained PAT, contents:write on this repo only). Attach the private Alexandria
  dataset.
- **Training data:** Hugging Face Hub only (RSTPReid, TVPReid, CUHK-PEDES, ICFG-PEDES, SYNTH-PEDES,
  HICO-DET, AVA). Never Alexandria, GroOT or a test split.
- **Clips:** TVPReid tracklets are the only true frame sequences. CUHK-PEDES, ICFG-PEDES, RSTPReid and
  SYNTH-PEDES are single person crops taken from surveillance/street video and released without
  temporal neighbours (several images of one identity come from different times or cameras, so they
  must not be stacked into a fake clip); each crop is repeated across the clip length. HICO-DET is true
  stills (same treatment). AVA is keyframe crops from movies (same treatment for now). A clip is never
  built from different images of the same identity.
- **WiSE-FT:** alpha is selected on validation only (mean of RSTPReid val and TVPReid val Rank-1;
  ties go to the larger alpha); the full curve is reported on every test set without re-selection.
- **Output:** `results_public/<family>/<run_id>/` on the `kaggle-results` branch.
- After both notebooks: `python scripts/build_leaderboard.py` then `python docs/site/build.py`.

Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
import datetime

FAMILY = "pe_core_b16"      # one of {list(FAMILY_CHOICES)}
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"
RUN_ID = None               # None = <family>_<UTC date>; reuse an id to resume a run
FINISH_FROM_HUB = False     # True (with RUN_ID): take best.pt from the Hub, skip training, run only what is missing

FAMILY_DEFAULTS = {{
    # batch = clips (or crops) per GPU; IV2 items are 8-frame clips, so batches are small and SYNTH is off.
    # val_ids = validation identities; IV2 uses 300 because 1500 x 8-frame clips took >2 h on one GPU.
    "pe_core_b16":   dict(batch_per_gpu=128, lr=2e-4, epochs=15, grad_checkpoint=True,  synth=20000,
                          hico=20000, ava=20000, prune=True,  compress=True,  val_ids=1500),
    "mobileclip2_b": dict(batch_per_gpu=128, lr=2e-4, epochs=15, grad_checkpoint=True,  synth=20000,
                          hico=20000, ava=20000, prune=False, compress=True,  val_ids=1500),
    # same recipe as PE-B and MobileCLIP2-B (third B-size family, Google)
    "siglip2_b16":   dict(batch_per_gpu=128, lr=2e-4, epochs=15, grad_checkpoint=True,  synth=20000,
                          hico=20000, ava=20000, prune=False, compress=True,  val_ids=1500),
    # IV2: one 8-frame clip costs ~8 crops and a full epoch (3847 steps x 12.5 s) is over 13 h on 2x T4,
    # so training is capped at 2000 steps (~7 h, ~14 GPU-h, similar to PE-B 18.6 / MobileCLIP2-B 12.3
    # GPU-h), the val alpha scan is skipped and only alpha 0 / 0.5 / 1 are evaluated.
    "internvideo2":  dict(batch_per_gpu=8,   lr=1e-4, epochs=1,  grad_checkpoint=True,  synth=0,
                          hico=5000,  ava=5000,  prune=False, compress=False, val_ids=300,
                          max_steps=2000, wise_select=False, wise_grid=False),
}}
assert FAMILY in FAMILY_DEFAULTS, FAMILY
CFG = dict(FAMILY_DEFAULTS[FAMILY])
CFG.update({{}})            # per-run overrides, e.g. {{"epochs": 3}}
if FINISH_FROM_HUB:         # only the WiSE val sources are needed (calibration / pruning scan)
    assert RUN_ID, "FINISH_FROM_HUB needs the RUN_ID of the finished run"
    CFG.update(synth=0, hico=0, ava=0)

LORA_RANK = 16
LORA_MLP = True
TRAIN_VISION_HEAD = True
ITC_WEIGHT, SDM_WEIGHT = 1.0, 1.0
SHORT_CAPTION_PROB = 0.3
WARMUP_STEPS = 300
EARLY_STOP_PATIENCE = 3
USE_CUHK, USE_ICFG = (False, False) if FINISH_FROM_HUB else (True, True)
AVA_VIDEOS = 40
TVPREID = dict(sample_fps=8.0, max_frames=64, window=8, stride=4)
MAX_STEPS = CFG.get("max_steps")  # training step cap (None = full epochs); e.g. 30 for a smoke run

PUSH_TO_HUB = True
WISE_GRID = CFG.get("wise_grid", True)  # every alpha of the protocol grid (else only 0, shipped, 1)
COMPRESS = CFG["compress"]  # deploy cost + INT8 fake-quant accuracy of the shipped model
PRUNE = CFG["prune"]        # depth-pruning scan + pruned eval (open_clip PE only)
PRUNE_MAX_VAL_DROP = 1.0    # keep the deepest cut whose val Rank-1 drop is within this many points

RUN_ID = RUN_ID or f"{{FAMILY}}_{{datetime.datetime.utcnow():%Y%m%d}}"
print(FAMILY, RUN_ID, CFG)
'''),
        md("## 2. Setup (clone `main`, install, protocol)"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        code(SHARD_CELL),
        code('''
from shawaf_vlm.finetune.families import family_info
from shawaf_vlm.protocol import wise_alphas

INFO = family_info(FAMILY)
FT_KEY = INFO.ft_registry_key
DATA = Path("/tmp/finetune_data") if ON_KAGGLE else ROOT / "finetune_data"
RESULTS_REL = f"results_public/{FAMILY}/{RUN_ID}"
RUN_DIR = WORK / RESULTS_REL
TRAIN_DIR = WORK / "train" / RUN_ID
for d in (DATA, RUN_DIR, TRAIN_DIR):
    d.mkdir(parents=True, exist_ok=True)
os.environ[INFO.ft_env] = str(TRAIN_DIR / "best.pt")
pull_existing_results(RESULTS_REL, RUN_DIR)
print("family", FAMILY, "| ft key", FT_KEY, "| env", INFO.ft_env, "| frames", INFO.num_frames, "| GPU", GPU_NAME)
'''),
        md("## 3. Training data (Hugging Face Hub only)"),
        code('''
cmd = [sys.executable, "scripts/prepare_finetune_kaggle.py", "--out", DATA,
       "--sample-fps", TVPREID["sample_fps"], "--max-frames", TVPREID["max_frames"],
       "--window", TVPREID["window"], "--stride", TVPREID["stride"]]
if (DATA / "rstpreid" / "train.jsonl").is_file():
    cmd.append("--skip-rstpreid")
if (DATA / "tvpreid" / "train.jsonl").is_file():
    cmd.append("--skip-tvpreid")
cmd += ["--cuhk"] if USE_CUHK else []
cmd += ["--icfg"] if USE_ICFG else []
cmd += ["--synth-images", CFG["synth"]] if CFG["synth"] else []
cmd += ["--hico-images", CFG["hico"]] if CFG["hico"] else []
cmd += ["--ava-images", CFG["ava"], "--ava-videos", AVA_VIDEOS] if CFG["ava"] else []
run(cmd, cwd=ROOT)

wanted = {"rstpreid", "tvpreid"} | ({"cuhk_pedes"} if USE_CUHK else set()) | ({"icfg_pedes"} if USE_ICFG else set()) \\
    | ({"synth_pedes"} if CFG["synth"] else set()) | ({"hico_det"} if CFG["hico"] else set()) \\
    | ({"ava_actions"} if CFG["ava"] else set())
train_files = [DATA / s / "train.jsonl" for s in sorted(wanted)]
val_files = [p for p in (DATA / s / "val.jsonl" for s in sorted(wanted)) if p.is_file() and p.stat().st_size > 0]
WISE_VAL = [DATA / s / "val.jsonl" for s in PROTOCOL["wise_ft"]["val_sources"]]
assert all(p.is_file() for p in WISE_VAL), WISE_VAL
for path in train_files + val_files:
    n = sum(1 for _ in path.open(encoding="utf-8"))
    print(f"{path.parent.name:12s} {path.stem:5s} rows={n:8,d}")
'''),
        md("""
## 4. Train (torchrun over both T4s, fp16 autocast)

Loss: identity-aware InfoNCE + SDM (IRRA) with the model's own temperature frozen (for InternVideo2 its
`temp` is mapped to `logit_scale = log(1/temp)`). LoRA (merged at export) on attention + MLP of both
towers, vision head trained. `epoch -1` is the zero-shot val score; `best.pt` is written only when an
epoch beats it. Skipped when `best.pt` already exists for this RUN_ID.
"""),
        code('''
cfg = dict(
    base_key=FAMILY, family=FAMILY, num_frames=INFO.num_frames,
    train_jsonl=[str(p) for p in train_files], val_jsonl=[str(p) for p in val_files],
    image_root=str(DATA), output_dir=str(TRAIN_DIR),
    epochs=CFG["epochs"], batch_size=CFG["batch_per_gpu"], lr=CFG["lr"], warmup_steps=WARMUP_STEPS,
    num_workers=2, fit=PROTOCOL["fit"]["mode"], device="cuda", seed=int(PROTOCOL["seed"]),
    use_lora=True, lora_rank=LORA_RANK, lora_on_text=True, lora_mlp=LORA_MLP,
    train_vision_head=TRAIN_VISION_HEAD, grad_checkpoint=CFG["grad_checkpoint"], freeze_logit_scale=True,
    itc_weight=ITC_WEIGHT, sdm_weight=SDM_WEIGHT, short_caption_prob=SHORT_CAPTION_PROB,
    samples_per_identity=2, pk_batches=True, gather_features=True, select_metric="val_r1",
    val_max_identities=CFG["val_ids"], early_stop_patience=EARLY_STOP_PATIENCE, max_steps=MAX_STEPS,
    log_every=25, save_every_epoch=False, save_optimizer=False,
)
cfg_path = TRAIN_DIR / "train_config.json"
TRAIN_WALL_S = None
if FINISH_FROM_HUB and not (TRAIN_DIR / "best.pt").is_file():
    from huggingface_hub import HfApi, hf_hub_download

    _repo = f"{HfApi(token=HF_TOKEN).whoami()['name']}/{INFO.hub_repo_name}"
    for _name in ("best.pt", "history.json", "train_config.json"):
        hf_hub_download(repo_id=_repo, filename=_name, local_dir=str(TRAIN_DIR), token=HF_TOKEN)
    print("finished run: best.pt from https://huggingface.co/" + _repo)
if not FINISH_FROM_HUB:
    cfg_path.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
if not (TRAIN_DIR / "best.pt").is_file():
    script = ROOT / "scripts" / "train_pe_finetune.py"
    launch = ([sys.executable, "-m", "torch.distributed.run", "--standalone", f"--nproc_per_node={N_GPUS}"]
              if N_GPUS > 1 else [sys.executable]) + [str(script), "--config", str(cfg_path)]
    env = dict(os.environ, PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", PYTHONUNBUFFERED="1", TOKENIZERS_PARALLELISM="false", OMP_NUM_THREADS="2")
    t0 = time.time()
    proc = subprocess.Popen(launch, cwd=str(ROOT), env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, bufsize=1)
    with open(TRAIN_DIR / "train.log", "w", encoding="utf-8") as log_file:
        for line in proc.stdout:
            if "Warning" in line or "warnings.warn" in line:
                continue
            print(line, end="", flush=True)
            log_file.write(line)
    assert proc.wait() == 0, f"training failed; see {TRAIN_DIR / 'train.log'}"
    TRAIN_WALL_S = time.time() - t0
assert (TRAIN_DIR / "best.pt").is_file(), "no best.pt: no epoch beat zero-shot val"
'''),
        md("## 5. Training record (val curve, GPU-hours, peak VRAM)"),
        code('''
history = json.loads((TRAIN_DIR / "history.json").read_text(encoding="utf-8"))
if FINISH_FROM_HUB and (RUN_DIR / "training.json").is_file():
    print("training record already on kaggle-results; kept as is")
else:
    history = json.loads((TRAIN_DIR / "history.json").read_text(encoding="utf-8"))
    prev = RUN_DIR / "training.json"
    old = json.loads(prev.read_text(encoding="utf-8")) if prev.is_file() else {}
    train_s = sum(float(r.get("seconds", 0)) for r in history if r.get("epoch", 0) >= 0)
    training = {
        "family": FAMILY, "run_id": RUN_ID, "kind": "training", "gpu": GPU_NAME, "gpus": N_GPUS,
        "protocol_version": PROTOCOL["version"], "config": cfg,
        "val_curve": [{k: r.get(k) for k in ("epoch", "train_loss", "val_r1", "val_r5", "val_map", "seconds",
                                             "train_peak_mem_mb")} for r in history],
        "best_epoch": max(history, key=lambda r: r.get("val_r1", -1))["epoch"],
        "train_wall_s": TRAIN_WALL_S or old.get("train_wall_s") or train_s,
        "peak_vram_mb": max((r.get("train_peak_mem_mb") or 0) for r in history) or None,
    }
    training["train_gpu_hours"] = round(training["train_wall_s"] * N_GPUS / 3600, 3)
    prev.write_text(json.dumps(training, indent=2), encoding="utf-8")
    for r in training["val_curve"]:
        print(r)
    print("GPU-hours", training["train_gpu_hours"], "| peak VRAM MB", training["peak_vram_mb"])
    push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: training record")
'''),
        md("## 6. Publish `best.pt` to the Hugging Face Hub (one repo per family)"),
        code('''
HUB_REPO = None
if FINISH_FROM_HUB:
    print("Hub upload skipped: the model is already on the Hub")
elif PUSH_TO_HUB and HF_TOKEN:
    try:
        from huggingface_hub import HfApi

        api = HfApi(token=HF_TOKEN)
        HUB_REPO = f"{api.whoami()['name']}/{INFO.hub_repo_name}"
        api.create_repo(HUB_REPO, repo_type="model", private=False, exist_ok=True)
        best = max(history, key=lambda r: r.get("val_r1", -1))
        card = (f"---\\nlicense: other\\nlicense_name: research-only\\ntags: [person-retrieval, text-to-video-retrieval, lora]\\n---\\n\\n"
                f"# {INFO.base_checkpoint} fine-tuned for text-to-person retrieval\\n\\n"
                f"LoRA r{LORA_RANK} (merged), identity InfoNCE + SDM, protocol {PROTOCOL['version']}, run `{RUN_ID}`.\\n"
                f"Training data (train splits only, Hugging Face Hub): {', '.join(p.parent.name for p in train_files)}.\\n"
                f"Best val epoch {best['epoch']}: Rank-1 {best.get('val_r1', float('nan')):.2f}. "
                f"Load with `{INFO.ft_env}=best.pt` and registry key `{FT_KEY}` (WiSE alpha via SHAWAF_FT_ALPHA).\\n")
        (TRAIN_DIR / "README.md").write_text(card, encoding="utf-8")
        for name in ("best.pt", "train_config.json", "history.json", "README.md"):
            api.upload_file(path_or_fileobj=str(TRAIN_DIR / name), path_in_repo=name, repo_id=HUB_REPO,
                            commit_message=f"{RUN_ID}: {name}")
        print("uploaded to https://huggingface.co/" + HUB_REPO)
    except Exception as exc:
        print("Hub upload failed (results continue):", type(exc).__name__, str(exc)[:300])
else:
    print("Hub upload skipped (PUSH_TO_HUB False or no HF_TOKEN)")
'''),
        md("## 7. WiSE-FT alpha on validation only (RSTPReid val + TVPReid val)"),
        code('''
wise_path = RUN_DIR / "wise_select.json"
if not wise_path.is_file() and not CFG.get("wise_select", True):
    wise_path.write_text(json.dumps({"selected_alpha": None, "curve": [],
                                     "skipped": "val alpha scan skipped for this family (time budget)"}), encoding="utf-8")
if not wise_path.is_file():
    run([sys.executable, "scripts/select_wise_alpha.py", "--family", FAMILY, "--checkpoint", TRAIN_DIR / "best.pt",
         "--val", *WISE_VAL, "--val-max-identities", CFG["val_ids"], "--out", wise_path], cwd=ROOT)
wise = json.loads(wise_path.read_text(encoding="utf-8"))
wise.update(family=FAMILY, run_id=RUN_ID, gpu=GPU_NAME, hub_repo=HUB_REPO)
wise_path.write_text(json.dumps(wise, indent=2), encoding="utf-8")
from shawaf_vlm.protocol import shipped_alpha

ALPHA = shipped_alpha()      # fixed equal blend for every family (protocol wise_ft.shipped_alpha)
print("val-selected alpha (ablation):", wise["selected_alpha"], "| shipped alpha (fixed):", ALPHA)
push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: WiSE alpha {ALPHA} (val)")
'''),
        md("## 8. Evaluation data"),
        code('''
sets = PROTOCOL["datasets"]
EVAL_DATASETS = [*sets["ood"], *sets["in_domain"]]
'''),
        code(EVAL_DATA_CELL),
        md("""
## 9. Zero-shot base, fine-tuned (alpha = 1) and the WiSE grid on every dataset

Each alpha re-encodes the galleries (the weights change). Jobs are sharded over both GPUs; files
already on `kaggle-results` are skipped. The action gap (full vs appearance-only vs action-only
queries) is part of every Alexandria file (`v2`, `v2_appearance`, `v2_action`) and of the GroOT
appearance / action / combined sets.
"""),
        code('''
alphas = wise_alphas() if WISE_GRID else sorted({0.0, ALPHA, 1.0})
base_args = ["--datasets", *AVAILABLE, "--download", "--run-id", RUN_ID]
jobs = [("zero_shot_base", ["scripts/eval_protocol.py", "--model", FAMILY, "--out", RUN_DIR / "zero_shot_base",
                            *base_args])]
# Long alphas first so both GPUs stay busy; selected and 1.0 go first so they land even if time runs out.
for a in sorted(alphas, key=lambda a: (a not in (ALPHA, 1.0), -a)):
    jobs.append((f"wise_a{a:.2f}", ["scripts/eval_protocol.py", "--model", FT_KEY, "--alpha", a,
                                    "--out", RUN_DIR / "finetuned", *base_args]))
lock_push = lambda label, ok: push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: {label}")
failed = run_sharded(jobs, on_done=lock_push)
print("failed:", failed or "none")
'''),
        md("""
## 10. Compression of the shipped model (selected alpha)

Deploy cost on this GPU for PyTorch FP16, ONNX Runtime and TensorRT (FP16, INT8 with static
calibration on val crops) when installable. INT8 *accuracy* is ModelOpt fake-quant of the vision tower,
labelled as such: its timing is not deploy speed. InternVideo2 is not exported (remote-code clip tower).
"""),
        code('''
if COMPRESS and FAMILY != "internvideo2":
    # one pip call per package: a package with no wheel for this Python must not block the others
    for pkg in ("nvidia-modelopt>=0.43", "onnx>=1.17", "onnxruntime-gpu>=1.21", "onnxscript"):
        subprocess.call([sys.executable, "-m", "pip", "install", "-q", pkg])
    subprocess.call([sys.executable, "-m", "pip", "install", "-q", "tensorrt"])  # optional; TRT EP only if it imports
    env = dict(os.environ, SHAWAF_FT_ALPHA=str(ALPHA))
    rc = subprocess.call([sys.executable, "scripts/deploy_compress.py", "--model", FT_KEY,
                          "--calib", *WISE_VAL, "--out", str(RUN_DIR / "compression" / "deploy_cost.json")],
                         cwd=str(ROOT), env=env)
    print("deploy_compress exit", rc)
    failed = run_sharded([("int8_fakequant", ["scripts/eval_protocol.py", "--model", FT_KEY, "--alpha", ALPHA,
                                              "--variant", "int8fq", "--int8-fakequant", *WISE_VAL,
                                              "--out", RUN_DIR / "compression", *base_args])])
    print("int8 fake-quant eval failed:" if failed else "int8 fake-quant eval done", failed or "")
    push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: compression")
else:
    print("compression skipped for", FAMILY)
'''),
        md("## 11. Depth pruning: val scan, then protocol eval of the chosen cut (fine-tuned, alpha = 1)"),
        code('''
if PRUNE and FAMILY.startswith("pe_core"):
    scan_path = RUN_DIR / "prune" / "scan.json"
    scan_path.parent.mkdir(parents=True, exist_ok=True)
    if not scan_path.is_file():
        run([sys.executable, "scripts/prune_scan.py", "--checkpoint", TRAIN_DIR / "best.pt", "--val", *WISE_VAL,
             "--base-key", FAMILY, "--fit", "letterbox", "--out", scan_path], cwd=ROOT)
    scan = json.loads(scan_path.read_text(encoding="utf-8"))
    full_r1 = scan["full"]["val_r1"]
    cut = {}
    for tower, rec in scan["towers"].items():
        ok = [g for g in rec["greedy"] if full_r1 - g["r1"] <= PRUNE_MAX_VAL_DROP]
        cut[tower] = ok[-1]["dropped"] if ok else []
    scan.update(selected_cut=cut, rule=f"deepest greedy cut with val R1 drop <= {PRUNE_MAX_VAL_DROP}",
                family=FAMILY, run_id=RUN_ID, gpu=GPU_NAME, protocol_version=PROTOCOL["version"])
    scan_path.write_text(json.dumps(scan, indent=2), encoding="utf-8")
    print("cut", cut)
    if cut.get("vision") or cut.get("text"):
        argv = ["scripts/eval_protocol.py", "--model", FT_KEY, "--alpha", 1.0, "--variant", "prune",
                "--out", RUN_DIR / "prune", *base_args]
        argv += ["--drop-vision", *cut.get("vision", [])] if cut.get("vision") else []
        argv += ["--drop-text", *cut.get("text", [])] if cut.get("text") else []
        print("failed:", run_sharded([("pruned", argv)]) or "none")
    push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: pruning")
else:
    print("pruning skipped for", FAMILY)
'''),
        md("## 12. Summary (protocol pool `query_max`, tracklet level; Alexandria = caption_v2)"),
        code('''
def head(path, key="v2"):
    d = json.loads(path.read_text(encoding="utf-8"))
    if "results" not in d:  # e.g. compression/deploy_cost.json (speed only)
        return None
    res = d["results"].get(key) or d["results"].get("default")
    return res[PROTOCOL["pool"]]["tracklet"]["R1"] if res else None


print(f"shipped alpha (fixed) = {ALPHA} | val-selected (ablation) = {wise['selected_alpha']}")
rows = sorted(p for p in RUN_DIR.rglob("*.json") if not p.name.endswith(".ranks.json")
              and p.parent.name in ("zero_shot_base", "finetuned", "compression", "prune"))
for p in rows:
    print(f"{p.parent.name:15s} {p.stem:40s} R1 {head(p)}")
alex = sorted(RUN_DIR.glob("*/alexandria_all*.json"))
for p in alex:
    if p.name.endswith(".ranks.json"):
        continue
    print(f"action gap {p.parent.name:15s} {p.stem:28s} full {head(p)} | appearance {head(p, 'v2_appearance')}"
          f" | action {head(p, 'v2_action')}")
push_results(RUN_DIR, RESULTS_REL, f"{FAMILY} {RUN_ID}: final ({PROTOCOL['version']}, {GPU_NAME})")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())


if __name__ == "__main__":
    main()

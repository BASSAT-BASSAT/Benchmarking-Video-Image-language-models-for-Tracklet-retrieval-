#!/usr/bin/env python3
"""Generate notebooks/deploy_cost_kaggle.ipynb: deploy cost only, for every finished fine-tuned family.

No training and no accuracy evaluation. For each finished run it downloads ``best.pt`` from the Hub,
builds the shipped model (fixed WiSE alpha) and runs ``scripts/deploy_compress.py``: PyTorch FP16
(eager and torch.compile), ONNX Runtime CUDA, and TensorRT FP16 / INT8 through ONNX Runtime when they
install. The result replaces ``results_public/<family>/<run_id>/compression/deploy_cost.json`` on
``kaggle-results``.

    python scripts/gen_deploy_cost_notebook.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from notebook_common import (  # noqa: E402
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

OUT = ROOT / "notebooks" / "deploy_cost_kaggle.ipynb"

# Finished runs on kaggle-results (family -> run_id).
RUNS = {
    "pe_core_b16": "pe_core_b16_20261213",
    "mobileclip2_b": "mobileclip2_b_20261213",
    "siglip2_b16": "siglip2_b16_20261214",
}


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# Deploy cost of the fine-tuned models (speed only)

For each finished fine-tuned run: download `best.pt` from the Hugging Face Hub, build the shipped model
(fixed WiSE alpha) and time the vision tower on this GPU (batch 32, 224 px):

| Key | Backend |
|---|---|
| `torch_fp16` | PyTorch eager, FP16 autocast |
| `torch_fp16_compile` | The same after `torch.compile` |
| `ort_cuda_fp32` | ONNX Runtime, CUDA execution provider |
| `ort_trt_fp16` | ONNX Runtime, TensorRT execution provider, FP16 engine |
| `ort_trt_int8` | TensorRT INT8 engine from a QDQ graph calibrated on about 120 RSTPReid **val** crops (only if TensorRT FP16 ran) |

No accuracy is computed here: INT8 accuracy is already in each run's `compression/*__int8fq.json`.
Every backend is fail-soft; anything that cannot run is listed under `errors` in the result file.

Output: `results_public/<family>/<run_id>/compression/deploy_cost.json` on `kaggle-results` (replaces the
old file). Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"
RUNS = {RUNS!r}
FORCE = False   # True: re-time a run even if its deploy_cost.json already has ONNX Runtime numbers and no errors
'''),
        md("## 2. Setup (clone `main`, install, protocol)"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        code(SHARD_CELL),
        md("""
## 3. ONNX Runtime (GPU) and TensorRT

The CPU `onnxruntime` package shadows the GPU one, so it is removed first. pip output is shown, not
hidden: if a wheel does not install, the reason is printed here. The check runs in a fresh process,
as `deploy_compress.py` does.
"""),
        code('''
def pip(*args):
    proc = subprocess.run([sys.executable, "-m", "pip", *args], capture_output=True, text=True)
    tail = (proc.stdout + proc.stderr).strip().splitlines()[-6:]
    print(f"pip {' '.join(args)} -> exit {proc.returncode}")
    for line in tail:
        print("   ", line)
    return proc.returncode


pip("uninstall", "-y", "onnxruntime")
for pkg in ("onnx>=1.17", "onnxscript", "onnxruntime-gpu>=1.21"):
    pip("install", pkg)
# ONNX Runtime's TensorRT provider links libnvinfer.so.10, i.e. TensorRT 10 for CUDA 12. Plain `tensorrt`
# now resolves to TensorRT 11 (CUDA 13), which it cannot load, so remove that and pin 10.x.
pip("uninstall", "-y", "tensorrt", "tensorrt_cu13", "tensorrt_cu13_libs", "tensorrt_cu13_bindings")
pip("install", "tensorrt-cu12>=10,<11")  # optional; only the TensorRT execution provider needs it

# TensorRT's pip wheel keeps libnvinfer in tensorrt_libs; ONNX Runtime finds it through LD_LIBRARY_PATH.
probe = subprocess.run([sys.executable, "-c", "import os, tensorrt_libs; print(os.path.dirname(tensorrt_libs.__file__))"],
                       capture_output=True, text=True)
TRT_LIBS = probe.stdout.strip() if probe.returncode == 0 else ""
if TRT_LIBS and not list(Path(TRT_LIBS).glob("libnvinfer.so.10*")):
    print("TensorRT libs found but no libnvinfer.so.10:", sorted(p.name for p in Path(TRT_LIBS).glob("libnvinfer.so*")))
    TRT_LIBS = ""
DEPLOY_ENV = dict(os.environ, PYTHONUNBUFFERED="1", CUDA_VISIBLE_DEVICES="0")
if TRT_LIBS:
    DEPLOY_ENV["LD_LIBRARY_PATH"] = TRT_LIBS + os.pathsep + os.environ.get("LD_LIBRARY_PATH", "")
print("tensorrt libs:", TRT_LIBS or "not installed")

check = subprocess.run([sys.executable, "-c",
                        "import onnxruntime as ort\\n"
                        "getattr(ort, 'preload_dlls', lambda: None)()\\n"
                        "print(ort.__version__, ort.get_available_providers())"],
                       capture_output=True, text=True, env=DEPLOY_ENV)
print(check.stdout.strip() or check.stderr.strip()[-800:])
assert check.returncode == 0, "onnxruntime does not import: see the pip output above"
'''),
        md("## 4. Calibration crops (RSTPReid val, Hugging Face Hub)"),
        code('''
DATA = Path("/tmp/finetune_data") if ON_KAGGLE else ROOT / "finetune_data"
CALIB = DATA / "rstpreid" / "val.jsonl"
if not CALIB.is_file():
    run([sys.executable, "scripts/prepare_finetune_kaggle.py", "--out", DATA, "--skip-tvpreid"], cwd=ROOT)
assert CALIB.is_file(), CALIB
print("calibration rows:", sum(1 for _ in CALIB.open(encoding="utf-8")))
'''),
        md("""
## 5. Deploy cost, one family at a time

Sequential on GPU 0, so no two timings share a GPU. A run is skipped if its `deploy_cost.json` already
has ONNX Runtime numbers and no errors (set `FORCE = True` to re-time it).
"""),
        code('''
from huggingface_hub import HfApi, hf_hub_download

from shawaf_vlm.finetune.families import family_info
from shawaf_vlm.protocol import shipped_alpha

ALPHA = shipped_alpha()
HUB_USER = HfApi(token=HF_TOKEN).whoami()["name"]
REPORTS = {}

for family, run_id in RUNS.items():
    info = family_info(family)
    rel = f"results_public/{family}/{run_id}"
    run_dir = WORK / rel
    pull_existing_results(rel, run_dir)
    out = run_dir / "compression" / "deploy_cost.json"
    if out.is_file() and not FORCE:
        old = json.loads(out.read_text(encoding="utf-8"))
        if "ort_cuda_fp32" in old.get("ms_per_frame", {}) and not old.get("errors"):
            print(f"== {family}: already complete, skipped")
            REPORTS[family] = old
            continue
    ckpt_dir = WORK / "train" / run_id
    hf_hub_download(repo_id=f"{HUB_USER}/{info.hub_repo_name}", filename="best.pt",
                    local_dir=str(ckpt_dir), token=HF_TOKEN)
    env = dict(DEPLOY_ENV, SHAWAF_FT_ALPHA=str(ALPHA), **{info.ft_env: str(ckpt_dir / "best.pt")})
    out.unlink(missing_ok=True)  # never re-label the old file if this run writes nothing
    print(f"== {family} ({run_id}), alpha {ALPHA}", flush=True)
    rc = subprocess.call([sys.executable, "scripts/deploy_compress.py", "--model", info.ft_registry_key,
                          "--calib", str(CALIB), "--out", str(out)], cwd=str(ROOT), env=env)
    print("deploy_compress exit", rc)
    if out.is_file():
        rep = json.loads(out.read_text(encoding="utf-8"))
        if rc != 0:  # crashed or killed (-9 = out of RAM); the script saves after every stage
            rep.setdefault("errors", {})["process"] = f"deploy_compress exited with {rc}; later stages missing"
        rep.update(family=family, run_id=run_id, alpha=ALPHA, calibration="rstpreid val")
        out.write_text(json.dumps(rep, indent=2), encoding="utf-8")
        REPORTS[family] = rep
        push_results(run_dir, rel, f"{family} {run_id}: deploy cost (ONNX Runtime / TensorRT)")
'''),
        md("## 6. Summary (ms per frame, lower is better)"),
        code('''
keys = ["torch_fp16", "torch_fp16_compile", "ort_cuda_fp32", "ort_trt_fp16", "ort_trt_int8"]
print(f"{'family':15s}" + "".join(f"{k:>20s}" for k in keys))
for family, rep in REPORTS.items():
    ms = rep.get("ms_per_frame", {})
    print(f"{family:15s}" + "".join(f"{str(ms.get(k, '-')):>20s}" for k in keys))
for family, rep in REPORTS.items():
    for k, v in rep.get("errors", {}).items():
        print(f"{family} error {k}: {v}")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())
    print("wrote", OUT)


if __name__ == "__main__":
    main()

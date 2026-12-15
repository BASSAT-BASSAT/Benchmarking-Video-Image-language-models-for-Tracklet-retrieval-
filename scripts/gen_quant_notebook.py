#!/usr/bin/env python3
"""Generate notebooks/quant_pe_b16_kaggle.ipynb: PTQ vs QAT for the shipped PE-B, and real low-bit ONNX.

1. PTQ accuracy: ModelOpt fake-quant of the vision tower (INT8 SmoothQuant, INT4 weight-only, INT4 AWQ,
   W4A8 AWQ), calibrated on RSTPReid val crops, every protocol dataset.
2. QAT: ``scripts/qat_vision.py`` (quantization-aware distillation from the full-precision shipped model on
   RSTPReid train), then the same evaluation from the saved state.
3. Deployable files: ``scripts/export_quant_onnx.py`` writes real INT8 (QDQ) and INT4 (MatMulNBits) ONNX
   graphs, checks them against PyTorch, reports file size and ONNX Runtime CUDA / CPU speed.
4. Accuracy of those exported files under the protocol (``eval_protocol.py --ort-vision``).

    python scripts/gen_quant_notebook.py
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

OUT = ROOT / "notebooks" / "quant_pe_b16_kaggle.ipynb"
MODELOPT = "nvidia-modelopt==0.49.0"  # the version the local smoke test ran (needs torch >= 2.10)


def build() -> list[dict]:
    version = package_version()
    return [
        md(f"""
# PE-B: post-training quantization (PTQ) vs quantization-aware training (QAT), and real low-bit files

Starts from the shipped fine-tuned PE-B (Hugging Face `best.pt`, fixed WiSE alpha). Only the vision tower is
quantized (it encodes every gallery frame); the text tower stays FP16. Tools: NVIDIA ModelOpt for
quantization, ONNX Runtime for the deployable files.

| Step | What | Output (`results_public/pe_core_b16/<run>/` on `kaggle-results`) |
|---|---|---|
| PTQ | Fake-quant INT8 W8A8 (SmoothQuant), INT4 weight-only, INT4 AWQ, W4A8 AWQ; calibration = RSTPReid **val** | `compression/<dataset>__a0.50__ptq_<format>.json` |
| QAT | Quantized student distilled from the frozen FP16 model on RSTPReid **train** (`scripts/qat_vision.py`) | `quant/qat_<format>_history.json`, `compression/*__qat_<format>.json` |
| Export | Real INT8 (QDQ) and INT4 (MatMulNBits) ONNX; size, cosine vs PyTorch, ORT CUDA / CPU ms per frame | `quant/export_<tag>.json` |
| Deployed accuracy | Every dataset with the vision tower running the exported file in ONNX Runtime (CUDA) | `compression/*__onnx_<tag>.json` |

Fake-quant files measure accuracy only (weights stay FP32, so no size or speed gain); the export step is
where size and speed come from. W4A8 and INT4 AWQ are accuracy-only rows (their runtime is TensorRT).
If Kaggle stops it, Run All again: finished parts are skipped. Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"
FAMILY, RUN_ID = "pe_core_b16", "pe_core_b16_20261213"
PTQ_FORMATS = ["int8_sq", "int4", "int4_awq", "w4a8_awq"]
QAT_FORMATS = ["int4", "int8_sq"]      # one QAT job per GPU
QAT_ARGS = ["--epochs", "2", "--batch-size", "64", "--lr", "1e-5", "--kd-weight", "1.0", "--itc-weight", "0.0"]
# deployable files: tag -> (format, QAT format whose state to export or None for PTQ)
EXPORTS = {{"fp32": ("fp32", None), "int8_ptq": ("int8_sq", None), "int4_ptq": ("int4", None),
           "int8_qat": ("int8_sq", "int8_sq"), "int4_qat": ("int4", "int4")}}
ONNX_ACCURACY = ["fp32", "int8_ptq", "int4_ptq", "int8_qat", "int4_qat"]   # exported files scored on every dataset
UPLOAD_TO_HUB = True   # QAT states + exported ONNX -> <you>/<model repo>/quantized/ (needs a write HF_TOKEN)
FORCE = False          # True: redo every step even if its result is on kaggle-results
'''),
        md("## 2. Setup (clone `main`, install, protocol)"),
        code(SETUP_CELL),
        code(SECRETS_CELL),
        code(PUSH_CELL),
        code(SHARD_CELL),
        md("""
## 3. ModelOpt and ONNX Runtime (GPU)

pip output is shown, not hidden. The checks run in fresh processes, as the jobs do: ModelOpt must quantize a
small Linear model (a config that silently quantizes nothing fails here), and ONNX Runtime must list CUDA.
"""),
        code(f'''
def pip(*args):
    proc = subprocess.run([sys.executable, "-m", "pip", *args], capture_output=True, text=True)
    tail = (proc.stdout + proc.stderr).strip().splitlines()[-6:]
    print(f"pip {{' '.join(args)}} -> exit {{proc.returncode}}")
    for line in tail:
        print("   ", line)
    return proc.returncode


import torch
print("torch", torch.__version__)
assert pip("install", "{MODELOPT}", "omegaconf>=2.3.0") == 0, "ModelOpt did not install: see pip output"
pip("uninstall", "-y", "onnxruntime")  # the CPU wheel shadows the GPU one
for pkg in ("onnx>=1.17", "onnxscript", "onnxruntime-gpu>=1.21"):
    assert pip("install", pkg) == 0, pkg

CHECK = """
import torch, onnxruntime as ort
getattr(ort, 'preload_dlls', lambda: None)()
from shawaf_vlm.optim.quantize import quantize_vision
import modelopt
m = torch.nn.Sequential(torch.nn.Linear(256, 256), torch.nn.GELU(), torch.nn.Linear(256, 64)).cuda()
batches = [torch.randn(8, 256, device='cuda') for _ in range(4)]
for fmt in ('int8_sq', 'int4', 'int4_awq', 'w4a8_awq'):
    import copy
    print(fmt, quantize_vision(copy.deepcopy(m), fmt, batches)['weight_quantizers'], 'weight quantizers')
print('modelopt', modelopt.__version__, '| torch', torch.__version__, '| onnxruntime', ort.__version__,
      ort.get_available_providers())
assert 'CUDAExecutionProvider' in ort.get_available_providers()
"""
check = subprocess.run([sys.executable, "-c", CHECK], capture_output=True, text=True, cwd=str(ROOT))
print(check.stdout.strip() or check.stderr.strip()[-1500:])
assert check.returncode == 0, check.stderr[-1500:]
assert torch.__version__ == subprocess.run([sys.executable, "-c", "import torch; print(torch.__version__)"],
                                           capture_output=True, text=True).stdout.strip(), "pip changed torch: restart"
'''),
        md("## 4. Data: RSTPReid train/val (Hugging Face Hub) and the evaluation sets"),
        code('''
DATA = Path("/tmp/finetune_data") if ON_KAGGLE else ROOT / "finetune_data"
TRAIN, CALIB = DATA / "rstpreid" / "train.jsonl", DATA / "rstpreid" / "val.jsonl"
if not (TRAIN.is_file() and CALIB.is_file()):
    run([sys.executable, "scripts/prepare_finetune_kaggle.py", "--out", DATA, "--skip-tvpreid"], cwd=ROOT)
for p in (TRAIN, CALIB):
    assert p.is_file(), p
    print(p.name, sum(1 for _ in p.open(encoding="utf-8")), "rows")
sets = PROTOCOL["datasets"]
EVAL_DATASETS = [*sets["ood"], *sets["in_domain"]]
'''),
        code(EVAL_DATA_CELL),
        md("## 5. The shipped PE-B (Hugging Face) and results already on `kaggle-results`"),
        code('''
import importlib.util

from huggingface_hub import HfApi, hf_hub_download

from shawaf_vlm.finetune.families import family_info
from shawaf_vlm.protocol import shipped_alpha

_spec = importlib.util.spec_from_file_location("eval_protocol", ROOT / "scripts" / "eval_protocol.py")
eval_protocol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eval_protocol)

ALPHA = shipped_alpha()
INFO = family_info(FAMILY)
MODEL = INFO.ft_registry_key
API = HfApi(token=HF_TOKEN)
HUB_USER = API.whoami()["name"] if HF_TOKEN else None
HUB_REPO = f"{HUB_USER}/{INFO.hub_repo_name}" if HUB_USER else None
REL = f"results_public/{FAMILY}/{RUN_ID}"
RUN_DIR = WORK / REL
COMP, QDIR = RUN_DIR / "compression", RUN_DIR / "quant"
for d in (COMP, QDIR):
    d.mkdir(parents=True, exist_ok=True)
if not FORCE:
    pull_existing_results(REL, RUN_DIR)
CKPT = WORK / "train" / RUN_ID / "best.pt"
if not CKPT.is_file():
    hf_hub_download(repo_id=HUB_REPO or f"bassatbassat/{INFO.hub_repo_name}", filename="best.pt",
                    local_dir=str(CKPT.parent), token=HF_TOKEN)
os.environ[INFO.ft_env] = str(CKPT)
os.environ["SHAWAF_FT_ALPHA"] = str(ALPHA)
print(MODEL, "alpha", ALPHA, "checkpoint", CKPT, f"({CKPT.stat().st_size / 2**20:.0f} MB)")


def todo(variant):
    return [d for d in AVAILABLE
            if FORCE or not eval_protocol.result_path(COMP, d, ALPHA, "protocol", variant).is_file()]


def eval_job(variant, extra):
    sets_ = todo(variant)
    if not sets_:
        print(f"{variant}: done")
        return None
    return (variant, ["scripts/eval_protocol.py", "--model", MODEL, "--alpha", ALPHA, "--variant", variant,
                      "--out", COMP, "--datasets", *sets_, "--download", "--rerun", "--run-id", RUN_ID, *extra])


def hub_upload(path, name):
    if not (UPLOAD_TO_HUB and HUB_REPO and Path(path).is_file()):
        return
    try:
        API.upload_file(path_or_fileobj=str(path), path_in_repo=f"quantized/{name}", repo_id=HUB_REPO,
                        commit_message=f"quantized/{name} (notebook 9)")
        print("uploaded", f"{HUB_REPO}/quantized/{name}")
    except Exception as exc:  # fail-soft: results are on kaggle-results either way
        print("hub upload failed:", exc)


def push(label, ok=True):
    push_results(RUN_DIR, REL, f"{FAMILY} {RUN_ID}: {label}")
'''),
        md("""
## 6. QAT training and PTQ accuracy (both GPUs)

The QAT jobs go first (one per GPU); the PTQ evaluations fill the GPUs after them. A QAT state that already
exists (here or in the Hub repo under `quantized/`) is not trained again.
"""),
        code('''
QAT_DIR = WORK / "qat"


def qat_state(fmt):
    local = QAT_DIR / fmt / "qat_state.pt"
    if local.is_file() or FORCE:
        return local
    try:
        got = hf_hub_download(repo_id=HUB_REPO or f"bassatbassat/{INFO.hub_repo_name}",
                              filename=f"quantized/qat_{fmt}_state.pt", local_dir=str(QAT_DIR / "_hub"),
                              token=HF_TOKEN)
        local.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(got, local)
        print(f"qat {fmt}: state from the Hub")
    except Exception:
        pass
    return local


jobs = []
for fmt in QAT_FORMATS:
    if qat_state(fmt).is_file() and (QDIR / f"qat_{fmt}_history.json").is_file():
        print(f"qat {fmt}: done")
        continue
    jobs.append((f"qat_train/{fmt}", ["scripts/qat_vision.py", "--model", MODEL, "--alpha", ALPHA, "--format", fmt,
                                     "--train", TRAIN, "--val", CALIB, "--out", QAT_DIR / fmt, *QAT_ARGS]))
for fmt in PTQ_FORMATS:
    job = eval_job(f"ptq_{fmt}", ["--int8-fakequant", CALIB, "--quant-format", fmt])
    if job:
        jobs.append(job)


def on_done(label, ok):
    if label.startswith("qat_train/") and ok:
        fmt = label.split("/")[1]
        shutil.copy2(QAT_DIR / fmt / "qat_history.json", QDIR / f"qat_{fmt}_history.json")
        hub_upload(QAT_DIR / fmt / "qat_state.pt", f"qat_{fmt}_state.pt")
    push(f"quantization {label}")


print("failed:", run_sharded(jobs, on_done=on_done) or "none")
for fmt in QAT_FORMATS:
    h = QDIR / f"qat_{fmt}_history.json"
    if h.is_file():
        h = json.loads(h.read_text(encoding="utf-8"))
        print(f"qat {fmt}: val R1 teacher {h['teacher_val'].get('val_r1')} | PTQ {h['history'][0].get('val_r1')} "
              f"| best {h['best_val_r1']} ({h['seconds'] / 60:.0f} min)")
'''),
        md("## 7. QAT accuracy (frozen protocol, from the saved states)"),
        code('''
jobs = []
for fmt in QAT_FORMATS:
    state = qat_state(fmt)
    if not state.is_file():
        print(f"qat {fmt}: no state (training failed above), skipped")
        continue
    job = eval_job(f"qat_{fmt}", ["--quant-state", state])
    if job:
        jobs.append(job)
print("failed:", run_sharded(jobs, on_done=lambda label, ok: push(f"QAT accuracy {label}")) or "none")
'''),
        md("""
## 8. Real low-bit ONNX files: size, agreement with PyTorch, ONNX Runtime speed

Sequential on GPU 0 so no timing shares a GPU. `ort_cuda` / `ort_cpu` = ms per frame at batch 32;
the CPU is Kaggle's (few cores), so treat CPU numbers as relative.
"""),
        code('''
ONNX_DIR = WORK / "onnx_q"
EXPORT_ENV = dict(os.environ, CUDA_VISIBLE_DEVICES="0", PYTHONUNBUFFERED="1")


def export(tag):
    fmt, qat_fmt = EXPORTS[tag]
    report = QDIR / f"export_{tag}.json"
    onnx_file = ONNX_DIR / f"vision_{tag}.onnx"
    if report.is_file() and onnx_file.is_file() and not FORCE:
        return True
    argv = [sys.executable, "scripts/export_quant_onnx.py", "--model", MODEL, "--alpha", str(ALPHA), "--format", fmt,
            "--calib", str(CALIB), "--out-dir", str(ONNX_DIR), "--tag", tag, "--bench"]
    if qat_fmt:
        state = qat_state(qat_fmt)
        if not state.is_file():
            print(f"{tag}: no QAT state, skipped")
            return False
        argv += ["--quant-state", str(state)]
    print(f"== export {tag}", flush=True)
    rc = subprocess.call(argv, cwd=str(ROOT), env=EXPORT_ENV)
    if rc != 0 or not (ONNX_DIR / f"export_{tag}.json").is_file():
        print(f"{tag}: export failed (exit {rc})")
        return False
    shutil.copy2(ONNX_DIR / f"export_{tag}.json", report)
    push(f"export {tag}")
    if tag != "fp32":
        hub_upload(onnx_file, onnx_file.name)
    return True


EXPORTED = {tag: export(tag) for tag in EXPORTS}
print(EXPORTED)
'''),
        md("## 9. Accuracy of the exported files (vision tower in ONNX Runtime CUDA, text PyTorch FP16)"),
        code('''
jobs = []
for tag in ONNX_ACCURACY:
    onnx_file = ONNX_DIR / f"vision_{tag}.onnx"
    if not onnx_file.is_file():
        if todo(f"onnx_{tag}"):
            print(f"{tag}: no ONNX file (export failed or skipped)")
        continue
    job = eval_job(f"onnx_{tag}", ["--ort-vision", onnx_file, "--ort-precision", "cuda_fp32"])
    if job:
        jobs.append(job)
print("failed:", run_sharded(jobs, on_done=lambda label, ok: push(f"exported ONNX accuracy {label}")) or "none")
'''),
        md("## 10. Summary"),
        code('''
def r1(variant, d):
    path = eval_protocol.result_path(COMP if variant else RUN_DIR / "finetuned", d, ALPHA, "protocol", variant)
    if not path.is_file():
        return "-"
    res = json.loads(path.read_text(encoding="utf-8"))["results"]
    res = res.get("v2") or res.get("default")
    return f"{res[PROTOCOL['pool']]['tracklet']['R1']:.1f}"


cols = [("FP16", ""), ("int8fq(old)", "int8fq"), *[(f"ptq {f}", f"ptq_{f}") for f in PTQ_FORMATS],
        *[(f"qat {f}", f"qat_{f}") for f in QAT_FORMATS], *[(f"onnx {t}", f"onnx_{t}") for t in ONNX_ACCURACY]]
print("Rank-1 (tracklet, alpha", ALPHA, ")")
print(f"{'dataset':20s}" + "".join(f"{c:>15s}" for c, _ in cols))
for d in AVAILABLE:
    print(f"{d:20s}" + "".join(f"{r1(v, d):>15s}" for _, v in cols))

print("\\nExported files")
for tag in EXPORTS:
    p = QDIR / f"export_{tag}.json"
    if p.is_file():
        e = json.loads(p.read_text(encoding="utf-8"))
        b = e.get("bench", {})
        print(f"{tag:10s} {e['onnx_mb']:>8} MB | cos vs torch {e['min_cosine_vs_torch_cpu']} | "
              f"ORT CUDA {b.get('ort_cuda', {}).get('ms_per_frame', '-')} ms/frame | "
              f"ORT CPU {b.get('ort_cpu', {}).get('ms_per_frame', '-')} ms/frame")
'''),
    ]


def main() -> None:
    write_notebook(OUT, build())
    print("wrote", OUT)


if __name__ == "__main__":
    main()

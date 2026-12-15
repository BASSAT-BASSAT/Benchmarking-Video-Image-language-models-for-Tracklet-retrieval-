#!/usr/bin/env python3
"""Generate notebooks/deploy_cost_kaggle.ipynb: deployment cost and deployed-engine accuracy.

No training. For each finished fine-tuned run it downloads ``best.pt`` from the Hub, builds the shipped
model (fixed WiSE alpha) and runs ``scripts/deploy_compress.py``: ingestion speed of the vision tower
(PyTorch FP16 eager / compiled, ONNX Runtime CUDA, TensorRT FP16 / INT8) and retrieval speed (text
encoder + exact top-k search over 1k to 1M gallery vectors). It then evaluates the TensorRT FP16 and INT8
engines under the frozen protocol (``eval_protocol.py --ort-vision``), so speed and accuracy come from
the same engine. Results go to ``results_public/<family>/<run_id>/compression/`` on ``kaggle-results``.

    python scripts/gen_deploy_cost_notebook.py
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
# Deployment cost of the fine-tuned models: ingestion speed, retrieval speed, deployed accuracy

For each finished fine-tuned run: download `best.pt` from the Hugging Face Hub and build the shipped model
(fixed WiSE alpha). Then:

**Ingestion speed** (vision tower, batch 32, 224 px, ms per frame):

| Key | Backend |
|---|---|
| `torch_fp16` | PyTorch eager, FP16 autocast |
| `torch_fp16_compile` | The same after `torch.compile` |
| `ort_cuda_fp32` | ONNX Runtime, CUDA execution provider (FP32 reference) |
| `ort_trt_fp16` | ONNX Runtime, TensorRT execution provider, FP16 engine |
| `ort_trt_int8` | TensorRT INT8 engine from a QDQ graph calibrated on about 120 RSTPReid **val** crops |

**Retrieval speed** (`retrieval` in the same file): one text query at batch 1 (tokenize + text encoder,
PyTorch FP16) and exact top-10 search over 1k, 10k, 100k and 1M gallery vectors, on the GPU (FP16) and
on the CPU (FP32). Query latency = text + search.

**Deployed-engine accuracy:** every protocol dataset re-evaluated with the vision tower running through
the TensorRT FP16 and INT8 engines above (text tower stays PyTorch FP16). Same frames, letterbox, pooling
and metrics as the headline numbers, so the INT8 speed and the INT8 accuracy come from one engine
(the older `*__int8fq.json` files are ModelOpt fake-quant in PyTorch, a different INT8 model).

Every step is fail-soft; anything that cannot run is listed under `errors`. Output:
`results_public/<family>/<run_id>/compression/` on `kaggle-results`: `deploy_cost.json` (replaced) and
`<dataset>__a0.50__trt_fp16.json` / `__trt_int8.json`. Package version {version}, branch `{REPO_BRANCH}`.
"""),
        md("## 1. Configuration"),
        code(f'''
REPO_SLUG = "{REPO_SLUG}"
REPO_BRANCH = "{REPO_BRANCH}"
EXPECTED_VERSION = "{version}"
RUNS = {RUNS!r}
FORCE = False   # True: re-time a run even if its deploy_cost.json is already complete
ACCURACY = ["trt_int8", "trt_fp16"]   # deployed engines to evaluate under the protocol ([] = speed only)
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
if TRT_LIBS:  # in os.environ too: the accuracy jobs (section 7) inherit it
    os.environ["LD_LIBRARY_PATH"] = TRT_LIBS + os.pathsep + os.environ.get("LD_LIBRARY_PATH", "")
    DEPLOY_ENV["LD_LIBRARY_PATH"] = os.environ["LD_LIBRARY_PATH"]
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
## 5. Ingestion and retrieval speed, one family at a time

Sequential on GPU 0, so no two timings share a GPU. A run is skipped when its `deploy_cost.json` is
complete (TensorRT INT8 and retrieval present, no errors) and the ONNX graphs the accuracy step needs are
here; set `FORCE = True` to re-time it.
"""),
        code('''
from huggingface_hub import HfApi, hf_hub_download

from shawaf_vlm.finetune.families import family_info
from shawaf_vlm.optim.ort_vision import ENGINE_SPEC
from shawaf_vlm.protocol import shipped_alpha

ALPHA = shipped_alpha()
HUB_USER = HfApi(token=HF_TOKEN).whoami()["name"]
REPORTS, FAM = {}, {}
GRAPH = {"trt_fp16": "vision.onnx", "trt_int8": "vision_int8_qdq.onnx"}

for family, run_id in RUNS.items():
    info = family_info(family)
    rel = f"results_public/{family}/{run_id}"
    run_dir = WORK / rel
    pull_existing_results(rel, run_dir)
    ckpt = WORK / "train" / run_id / "best.pt"
    if not ckpt.is_file():
        hf_hub_download(repo_id=f"{HUB_USER}/{info.hub_repo_name}", filename="best.pt",
                        local_dir=str(ckpt.parent), token=HF_TOKEN)
    os.environ[info.ft_env] = str(ckpt)  # the accuracy jobs (section 7) need every family's checkpoint
    onnx_dir = run_dir / "compression" / f"_onnx_{info.ft_registry_key}"
    FAM[family] = dict(info=info, run_id=run_id, rel=rel, run_dir=run_dir, onnx_dir=onnx_dir)
    out = run_dir / "compression" / "deploy_cost.json"
    if out.is_file() and not FORCE:
        old = json.loads(out.read_text(encoding="utf-8"))
        text_path = ((old.get("retrieval") or {}).get("text_ms_per_query") or {}).get("path", "")
        spec = (old.get("int8_qdq") or {}).get("spec")
        complete = ("ort_trt_int8" in old.get("ms_per_frame", {}) and "serving path" in text_path
                    and spec == ENGINE_SPEC and not old.get("errors"))  # older files: progress bar / old INT8 graph
        graphs = all((onnx_dir / GRAPH[p]).is_file() for p in ACCURACY)
        if complete and graphs:
            print(f"== {family}: already complete, skipped")
            REPORTS[family] = old
            continue
    # DEPLOY_ENV was copied in section 3, before the checkpoint paths were set: pass this family's explicitly
    env = dict(DEPLOY_ENV, SHAWAF_FT_ALPHA=str(ALPHA), **{info.ft_env: str(ckpt)})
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
        push_results(run_dir, rel, f"{family} {run_id}: deploy cost (ingestion, retrieval)")
'''),
        md("## 6. Evaluation data (Alexandria from the attached dataset; everything else from the Hub)"),
        code('''
sets = PROTOCOL["datasets"]
EVAL_DATASETS = [*sets["ood"], *sets["in_domain"]]
'''),
        code(EVAL_DATA_CELL),
        md("""
## 7. Accuracy of the deployed TensorRT engines (frozen protocol)

The vision tower of the shipped model runs through the exact ONNX graph timed above (FP16 engine, and the
INT8 QDQ graph with its calibration); the text tower stays PyTorch FP16. Jobs are sharded over both GPUs,
each GPU builds its own engine once (cached), and files already on `kaggle-results` are skipped.
"""),
        code('''
import importlib.util

_spec = importlib.util.spec_from_file_location("eval_protocol", ROOT / "scripts" / "eval_protocol.py")
eval_protocol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eval_protocol)

jobs = []
for family, f in FAM.items():
    for prec in ACCURACY:
        graph = f["onnx_dir"] / GRAPH[prec]
        out_dir = f["run_dir"] / "compression"
        def current(d):  # result exists and was made with today's engine setup
            path = eval_protocol.result_path(out_dir, d, ALPHA, "protocol", prec)
            if not path.is_file():
                return False
            ort_info = (json.loads(path.read_text(encoding="utf-8")).get("compression") or {}).get("ort") or {}
            return ort_info.get("spec") == ENGINE_SPEC

        todo = [d for d in AVAILABLE if not current(d)]
        if not todo:
            print(f"{family} {prec}: done")
            continue
        if not graph.is_file():
            print(f"{family} {prec}: no {graph.name} (that engine did not run in section 5), skipped")
            continue
        jobs.append((f"{family}/{prec}", ["scripts/eval_protocol.py", "--model", f["info"].ft_registry_key,
                                          "--alpha", ALPHA, "--variant", prec, "--ort-vision", graph,
                                          "--ort-precision", prec, "--ort-cache", WORK / f"_trt_cache_{family}_{prec}",
                                          "--out", out_dir, "--datasets", *todo, "--download", "--rerun",
                                          "--run-id", f["run_id"]]))


def push_family(label, ok):
    f = FAM[label.split("/")[0]]
    push_results(f["run_dir"], f["rel"], f"{label.split('/')[0]} {f['run_id']}: deployed {label.split('/')[1]} accuracy")


print("failed:", run_sharded(jobs, on_done=push_family) or "none")
'''),
        md("## 8. Summary"),
        code('''
def r1(path):
    if not path.is_file():
        return "-"
    res = json.loads(path.read_text(encoding="utf-8"))["results"]
    res = res.get("v2") or res.get("default")
    return f"{res[PROTOCOL['pool']]['tracklet']['R1']:.1f}"


keys = ["torch_fp16", "torch_fp16_compile", "ort_cuda_fp32", "ort_trt_fp16", "ort_trt_int8"]
for rep in REPORTS.values():  # *_partial = TensorRT could not take every node; part ran on the CPU
    keys += [k for k in rep.get("ms_per_frame", {}) if k not in keys]
print("Ingestion, ms per frame (vision tower, batch 32)")
print(f"{'family':15s}" + "".join(f"{k:>20s}" for k in keys))
for family, rep in REPORTS.items():
    ms = rep.get("ms_per_frame", {})
    print(f"{family:15s}" + "".join(f"{str(ms.get(k, '-')):>20s}" for k in keys))

print("\\nRetrieval, ms per query (batch 1): text encoder + exact top-10 search on GPU / CPU")
for family, rep in REPORTS.items():
    r = rep.get("retrieval")
    if not r:
        continue
    print(f"{family:15s} text {r['text_ms_per_query']['median']} ms | dim {r['embedding_dim']}")
    for n, row in r["search"].items():
        print(f"{'':15s} gallery {int(n):>9,d}: GPU {row.get('gpu_fp16_ms', '-')} ms, CPU {row.get('cpu_fp32_ms', '-')} ms,"
              f" query total (GPU) {row.get('query_total_gpu_ms', '-')} ms")

print("\\nRank-1: PyTorch FP16 vs deployed TensorRT engines (alpha", ALPHA, ")")
cols = ["pytorch", "int8fq (torch)", *ACCURACY]
for family, f in FAM.items():
    print(f"== {family}")
    print(f"{'dataset':22s}" + "".join(f"{c:>16s}" for c in cols))
    for d in AVAILABLE:
        base = f["run_dir"] / "finetuned"
        comp = f["run_dir"] / "compression"
        cells = [r1(eval_protocol.result_path(base, d, ALPHA, "protocol")),
                 r1(eval_protocol.result_path(comp, d, ALPHA, "protocol", "int8fq")),
                 *[r1(eval_protocol.result_path(comp, d, ALPHA, "protocol", p)) for p in ACCURACY]]
        print(f"{d:22s}" + "".join(f"{c:>16s}" for c in cells))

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

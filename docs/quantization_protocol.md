# PE family quantization protocol (locked)

**Goal.** Measure architecture size and runtime precision as separate factors:

```text
PE size ∈ {T/16, S/16, B/16, L/14}
× precision ∈ {PyTorch FP16, TensorRT FP16, TensorRT FP8, TensorRT INT8}
```

Fine-tuned PE-B is an extra deployment candidate. Text-tower prune (t6) stays a
PE-B-only ablation, not a family-wide quantization control.

## “Lossless” definition (retrieval, not bit-exact)

Do **not** claim mathematical or bitwise losslessness. TensorRT may reorder
floating-point ops; embeddings need not be identical.

A quantized artifact is **retrieval-lossless** vs its FP16 baseline when **all**
of the following hold on the locked OOD sets:

| Gate | Threshold |
|---|---|
| Alexandria hard Rank-1 drop | ≤ 0.8 points (≈ one query on n=129) |
| Alexandria mAP drop | ≤ 1.0 point |
| GroOT combined Rank-1 / mAP drop | ≤ 1.0 point each |
| Paired bootstrap 95 % CI on Rank-1 difference | includes 0 |

Always report paired top-1 flips, embedding cosine / max-abs error, and the CI.
Never pick FP8 vs INT8 by which wins Alexandria after looking at the test set.

## Locked retrieval protocol

| Knob | Value |
|---|---|
| Frames | 16 (also report 8 for speed) |
| Window / stride / sample fps | 8 / 4 / 8.0 |
| Pool (primary) | `query_max` (report `mean` as secondary) |
| Precision (PyTorch path) | fp16 |
| Compile | off |
| Hardware | RTX 5070 Laptop, **AC power**, idle GPU |
| Timed reps | 5 after warm-up; report p50 / p95 |

### Datasets

| Split label | Dataset | Notes |
|---|---|---|
| OOD | `alexandria:all` | cleaned 129 queries; private |
| OOD | `groot:combined` | public reproducibility |
| In-domain (after FT on train) | `rstpreid:test` | held out of calibration |
| In-domain (after FT on train) | `tvpreid:prid`, `tvpreid:ilids`, `tvpreid:duke` | held out of calibration |

**Never** calibrate or train on Alexandria, GroOT, or any test split.

## Two reporting views

1. **Capacity control** — every PE size at **224×224**, identical stretch
   (`native`) preprocessing. Isolates model capacity from resolution.
2. **Deployment frontier** — each size at its native input (T/S 384, B 224,
   L 336). Preprocessing (native vs letterbox) may be chosen on **in-domain
   val only**, never on Alexandria/GroOT.

Publish both tables so resolution is not mistaken for a size effect.

## Calibration (PTQ)

- **500** identity-balanced crops from **RSTPReid train + TVPReid train** only.
- Same semantic sample IDs for every size; materialize tensors per H×W.
- Text calibration uses the paired train captions, fixed tokenizer length.
- Manifest fields: `source`, `person_id`, `image`, `caption`, `sha256`,
  `seed`, `revision`, `image_size`.
- Script: `scripts/prepare_pe_calibration.py`.

## Artifact matrix

For each frozen size `pe_core_{t16,s16,b16,l14}` and for `pe_core_b16_ft`:

| Precision | How | Speed comes from |
|---|---|---|
| PyTorch FP16 | eager / existing encoder | baseline |
| TensorRT FP16 | ONNX → TRT engine | real kernels |
| TensorRT FP8 PTQ | ModelOpt ONNX/PyTorch PTQ → TRT | Ada+ GPU (5070) |
| TensorRT INT8 PTQ | SmoothQuant / entropy calib → TRT | Ampere+ |
| TensorRT INT8 QAT | only PE-B FT + distill teacher | recovery if PTQ fails gate |

INT4 is **out of scope** for the primary study.

ModelOpt fake-quant in PyTorch alone is **not** a speed result. Publish ONNX +
calibration metadata; TensorRT `.plan` engines are GPU/stack-specific.

## Deployment metrics (required)

For every artifact, five warmed reps:

- Vision: ms/frame p50/p95 at batch 1 / 16 / 64
- End-to-end: s/person at 8 and 16 frames
- Text: query ms p50/p95 at batch 1 / 16 / 128
- Peak allocated / reserved VRAM (MB)
- Engine / ONNX / checkpoint size; embedding bytes/item
- GPU power (NVML) and energy per 16-frame tracklet
- Model load / engine build time reported separately from steady-state

## Quality metrics (required)

- Rank-1 / 5 / 10, mAP; Alexandria `sem_r1` when labels exist
- Paired top-1 flips vs FP16; embedding cosine and max-abs error
- Bootstrap 95 % CI on Rank-1
- Explicit **in-domain** vs **OOD** labels in every table

## Environment

Reproducible path: **WSL2 Ubuntu** on the RTX 5070 with pinned CUDA / TensorRT /
ModelOpt (see `requirements-optim.txt`, `scripts/setup_modelopt_wsl.sh`).
Native Windows ModelOpt/TensorRT is experimental and not the paper path.

Before any CUDA job: confirm the GPU is idle (`utilization.gpu` near 0 and no
foreign compute processes). If busy, wait::

```bash
python -m shawaf_vlm.optim.gpu_guard --check
python -m shawaf_vlm.optim.gpu_guard --wait --poll-seconds 30
```

Desktop / IDE processes (e.g. Cursor) are ignored; training `python.exe` jobs are not.

## Paper figures

1. PE family accuracy vs ingestion / query cost (FP16).
2. Precision shift per size (FP16 → FP8 → INT8).
3. Global Pareto: frozen family + PE-B FT + optional t6 + INT8-QAT.

Main claim: whether quantization **preserves retrieval ranking** while moving
the PE family Pareto frontier — not merely that INT8 files are smaller.

## Commands

```bash
# Calibration (CPU / light GPU preprocess only)
python scripts/prepare_pe_calibration.py --out results/optimization/calib --n 500

# Build ONNX / TRT artifacts (needs idle GPU + WSL2 stack)
python scripts/optimize_pe_family.py --models pe_core_t16,pe_core_s16,pe_core_b16,pe_core_l14 \
  --precisions fp16,fp8,int8 --out results/optimization/artifacts

# Quality + deploy bench (idle GPU)
python scripts/benchmark_pe_optimization.py --artifacts results/optimization/artifacts \
  --out results/optimization/bench
```

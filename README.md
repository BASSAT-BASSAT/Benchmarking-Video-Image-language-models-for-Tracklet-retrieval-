# SHAWAF: text-to-tracklet retrieval

Frozen **text ↔ tracklet** retrieval: encode a caption and each gallery tracklet
with a vision-language model, rank by cosine similarity. No Re-ID fusion in
Stage 1. Optional [Gradio demo](demo/app.py) and Qdrant indexing for search.

```text
text ──► text encoder ──► query vector ──► cosine rank ──► gallery tracklets
tracklet frames ──► image/video encoder ──► tracklet vector ──┘
```

Backend integration lives in `ai/packages` (`index_video`, `search`, `detect_events`).
Those calls use a local numpy index, not Qdrant. Search hits and event
detections do not carry a person id. The contract is
[`docs/backend_packages.md`](docs/backend_packages.md).

## At a glance

| Goal | Model to use |
|------|----------------|
| Best person-search accuracy | **IRRA** |
| Best general VLM on TVPReid (no IRRA) | **EmbeddingGemma 2** † |
| **Default demo / balanced baseline** | **Perception Encoder L/14** (`pe_core_l14`) |
| Same accuracy as PE-L, ~8× cheaper ingestion | **Fine-tuned PE-B/16** (`pe_core_b16_ft`, [below](#fine-tuning-pe-b16)) |
| Image / appearance-heavy queries | **SigLIP 2** |
| Long video, paragraph events | **InternVideo2 CLIP-S** |

† Separate install: `pip install -e ".[embeddinggemma2]"` and
[`notebooks/embeddinggemma2_tier_a_zero_shot.ipynb`](notebooks/embeddinggemma2_tier_a_zero_shot.ipynb).
Duke window protocol still in progress; see
[`results/checkpoints/embeddinggemma2_tier_a_v1.csv`](results/checkpoints/embeddinggemma2_tier_a_v1.csv).

All numbers below are **zero-shot**, **Rank-1 / mAP**, best protocol and pool
per cell unless noted. **How frames, windows, and pooling work:**
[`docs/retrieval_protocol_and_pooling.md`](docs/retrieval_protocol_and_pooling.md).

## Tier-A leaderboard (ranked)

### TVPReid (video tracklets)

Gallery: PRID 185 · iLIDS 75 · Duke 603 tracklets.

| Rank | Model | PRID | iLIDS | Duke |
|:---:|---|---:|---:|---:|
| 1 | **IRRA** | **66.55 / 76.09** | **30.00 / 41.29** | **38.06 / 50.79** |
| 2 | EmbeddingGemma 2 † | **42.25 / 55.52** | 20.67 / 32.48 | **29.77 / 39.48** |
| 3 | Perception Encoder L/14 | 38.38 / 52.04 | 19.33 / 32.55 | 17.66 / 28.12 |
| 4 | SigLIP 2 So400m | 35.56 / 50.84 | 18.67 / 28.88 | 21.97 / 33.03 |
| 5 | InternVideo2 CLIP-S | 32.39 / 43.77 | 13.33 / 24.14 | 18.49 / 28.36 |

IRRA is task-trained for text-to-person retrieval. General VLMs lag on identity
fine detail; EmbeddingGemma 2 leads that group on our Tier-A run.

![Rank-1 heatmap (top models)](assets/rank1_heatmap.png)

### RSTPReid (still images)

| Rank | Model | Rank-1 / mAP |
|:---:|---|---:|
| 1 | **IRRA** | **53.30 / 39.71** |
| 2 | SigLIP 2 So400m | 41.00 / 29.34 |
| 3 | Perception Encoder L/14 | 37.40 / 29.09 |
| 4 | EmbeddingGemma 2 † | 35.30 / 24.97 |
| 5 | InternVideo2 CLIP-S | 27.00 / 21.34 |

### GroOT-MOT17 (appearance · action · combined)

| Rank | Model | Appearance | Action | Combined |
|:---:|---|---:|---:|---:|
| 1 | Perception Encoder L/14 | 25.29 | 3.30 | **29.36** |
| 1 | IRRA | 24.71 | 2.20 | **29.36** |
| 2 | SigLIP 2 So400m | **25.58** | 2.20 | 27.91 |
| 3 | EmbeddingGemma 2 † | 21.80 | 1.98 | 26.45 |
| 4 | InternVideo2 CLIP-S | 19.19 | 2.64 | 24.71 |

Action scores stay low (repetitive captions — dataset ceiling, not model quality).

![GroOT by caption type](assets/groot_caption_types.png)

### ActivityNet Captions (transfer check, 1k `val1` sample)

| Model | Paragraph | Sentence | Mean Rank-1 |
|---|---:|---:|---:|
| InternVideo2 CLIP-S | **69.80 / 80.24** | 39.73 / 52.87 | 54.76 |
| Perception Encoder L/14 | 68.10 / 78.87 | **41.91 / 54.83** | **55.01** |
| SigLIP 2 So400m | 57.10 / 70.18 | 35.11 / 48.51 | 46.11 |

Not published ActivityNet numbers — frozen encoders on a fixed sample.

### Cost vs accuracy (Tier-A)

![Speed vs mean Rank-1](assets/speed_accuracy.png)

Mean Rank-1 over TVPReid (3), RSTPReid, GroOT appearance + combined (action
excluded). Regenerate figures: `python scripts/make_figures.py`.

**All models (including X-CLIP, LanguageBind, extended VLMs, and partial runs):**
[`docs/full_benchmark_scores.md`](docs/full_benchmark_scores.md) and the
checkpoint CSVs under `results/checkpoints/`.

## Demo (Gradio)

**Default encoder: Perception Encoder L/14** (`pe_core_l14`) — strong across
TVPReid, RSTPReid, and GroOT without a large drop on any one benchmark (unlike
specialists that win one split and collapse elsewhere). The UI picks the first
indexed model in this order: `pe_core_l14` → `irra` → `siglip2`, or set
`SHAWAF_DEMO_MODEL=pe_core_l14` explicitly.

```bash
pip install -e ".[demo]"
python scripts/download_tier_a.py
python scripts/prepare_local_annotations.py   # optional: repo Annotations/
python scripts/index_qdrant.py --model pe_core_l14 --dataset tvpreid:prid --skip-qdrant
python demo/app.py
```

Local annotations: `--dataset local:all` after indexing with the same `--model`.
Data download is CLI-only (not in the UI). See [docs/datasets_catalog.md](docs/datasets_catalog.md).

**Alexandria (our footage)** is the default demo dataset once prepared. The
recommended index uses padded crops:

```bash
python scripts/prepare_alexandria.py
python scripts/index_qdrant.py --model pe_core_l14 --dataset alexandria:all --skip-qdrant --no-download --fit letterbox
SHAWAF_DEMO_MODEL=pe_core_l14 python demo/app.py
```

## Alexandria benchmark and ingestion speed

Results, findings and commands: [docs/ingestion_speed.md](docs/ingestion_speed.md).
In short, padding person crops to a square (`--fit letterbox`) raises PE-L
Rank-1 on Alexandria from 46.6 to 52.7. The vision forward pass is 83 % of
ingestion time. `scripts/ingestion_sweep.py` runs any set of configs and writes
one CSV row each; `scripts/failure_analysis.py` explains the misses.

## Fine-tuning PE-B/16

**Story:** zero-shot models first → fine-tune PE-B → prune text for query time.
Full tables, GPU, and prune cuts: **[docs/results.html](docs/results.html)**.

LoRA on both towers (including text fused `in_proj`), ITC + SDM, lr 1e-4,
batch 64, early-stop on mixed val Rank-1. Trained on RSTPReid + TVPReid
**train** only. Alexandria, GroOT, and official test splits never used for
training or calibration.

| | |
|---|---|
| Checkpoint | `results/finetune/pe_b16_run_a2/best.pt` |
| Hub | [`bassatbassat/pe-core-b16-person-text-retrieval-a2`](https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2) |
| Text −6 Hub | [`…-a2-text-prune-t6`](https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6) (optional query path) |
| Registry | `pe_core_b16_ft` (defaults to that path if `SHAWAF_PE_B16_FT` is unset) |
| Fit | **`native`**. Letterbox drops Alexandria. |
| Mixed val | Rank-1 **46.75** · mAP **46.31** |
| Q1 Kaggle | [`notebooks/kaggle_q1_finalize.ipynb`](notebooks/kaggle_q1_finalize.ipynb) + private Alexandria zip `build/kaggle_datasets/shawaf-alexandria-ood.zip` |

### Held-out and in-domain (native, 16 frames)

| Split | Dataset | Rank-1 | mAP | Meaning R1 |
|---|---|---:|---:|---:|
| OOD | Alexandria | 51.2 | 66.3 | 62.8 |
| OOD | GroOT combined | 29.4 | 41.0 | — |
| In-domain | RSTPReid test | 52.8 | 43.0 | — |
| In-domain | TVPReid PRID | 65.9 | 77.0 | — |
| In-domain | TVPReid iLIDS | 46.7 | 59.5 | — |
| In-domain | TVPReid Duke | 40.6 | 54.3 | — |

On Alexandria, fine-tuned PE-B matches frozen PE-L hard Rank-1 (51.2) within
noise at ~PE-B ingestion cost (frozen PE-B was 47.3; PE-L ~0.34 s/person).

### Deploy cost (RTX 5070, 16-frame clip path)

| Model | Weights MB | s/person | Peak MB | Text ms |
|---|---:|---:|---:|---:|
| PE-T/16 | 133 | 0.055 | 218 | 7.8 |
| PE-S/16 | 166 | 0.076 | 290 | 6.3 |
| PE-B/16 frozen | 854 | 0.053 | 949 | 12.2 |
| **PE-B fine-tuned** | **854** | **0.060** | **949** | **8.3** |
| PE-B text −6 | 710 | 0.057 | 805 | 7.6 |
| PE-L/14 frozen | 1280 | 0.337 | 1523 | 9.9 |
| SigLIP 2 So400m | 2167 | 0.850 | 2557 | 17.4 |

### Vision INT8 PTQ

Accuracy holds (Alexandria / GroOT Rank-1 no drop). PyTorch fake-quant is
**slower** and uses more peak VRAM; ship FP16 until TensorRT. Numbers in
[docs/results.html](docs/results.html#finetune).

### Text prune (query time)

Drop 6 of 24 text blocks + distill: query **8.6 → 6.8 ms**, frames unchanged,
Alexandria hard **56.6** / meaning **65.1**. Text −12 and vision −2 failed
held-out. The ship stays the full fine-tuned PE-B; text −6 is the prune that
helps queries.

```bash
set SHAWAF_PE_B16_FT=results/finetune/pe_b16_run_a2/best.pt
python scripts/rescore.py --model pe_core_b16_ft --fit native --max-frames 16
```

Plan: [docs/finetuning_plan.md](docs/finetuning_plan.md) · Backend:
[docs/backend_packages.md](docs/backend_packages.md).

### Cheaper ingestion: fewer tokens and fewer frames

PE-B forward is compute-bound on the RTX 5070 laptop (~30 fp16 TFLOPS), so cost
scales with tokens × frames. Person crops are ~1:2 (median 150×322), so a tall
input drops tokens without squashing. GPU-only timings (fp16, batch 64):

| Input | Tokens | ms / frame | vs 224×224 |
|---|---:|---:|---:|
| 224×224 | 196 | 2.26 (2.04 with fp16 accumulation) | 1× |
| 256×128 | 128 | 1.27 | 1.8× |
| 224×112 | 98 | 0.91 | 2.5× |
| 192×96 | 72 | 0.64 | 3.5× |

Alexandria with an earlier LoRA checkpoint (Run A), before retraining at the new shape:

| Frames | Input | Rank-1 | mAP | s / person |
|---:|---|---:|---:|---:|
| 16 | 224×224 | 52.7 | 66.7 | 0.043 |
| 16 | 256×128 | 51.2 | 65.5 | — |
| 8 | 224×224 | 51.2 | 66.0 | 0.020 |
| **8** | **256×128** | **51.2** | **65.4** | **0.017** |

8 frames at 256×128 is 2.6× cheaper for 2 of 129 queries. Set
`SHAWAF_PE_HW=256x128` to use it with an older checkpoint. Checkpoints trained
with `input_hw` (notebook [`finetune_pe_v2_kaggle.ipynb`](notebooks/finetune_pe_v2_kaggle.ipynb))
store the size and use it automatically. fp16 accumulation is on by default for
PE (`SHAWAF_FP16_ACC=0` to disable). GPU JPEG decode + resize
(`SHAWAF_GPU_PREPROCESS=1`) saves only ~9% because the threaded CPU loader
already overlaps the GPU, so it is off by default.

## Install & evaluate

```bash
pip install -e ".[all]"          # base benchmark models
pip install -e ".[embeddinggemma2]"  # EmbeddingGemma 2 only (do not mix with [all] in one env)
```

On the local RTX 5070 machine there are two conda envs: `crowd-gpu` (everything
except EmbeddingGemma 2; transformers 4.x) and `gemma-gpu` (a clone with
transformers 5.23 and sentence-transformers 6.3, for `embeddinggemma2` only;
torch kept at the cu128 nightly).

```bash
python scripts/eval_encoder.py --model pe_core_l14 --windows --pools mean,query_max,global_local
```

Pooling (Type A / B / C): see
[`docs/retrieval_protocol_and_pooling.md`](docs/retrieval_protocol_and_pooling.md).

## Repository

| Path | Purpose |
|---|---|
| [`shawaf_vlm/`](shawaf_vlm/) | Library: data, models, retrieval, eval |
| [`ai/packages/`](docs/backend_packages.md) | Backend contract: `index_video`, `search`, `detect_events` |
| [`scripts/`](scripts/README.md) | Download, index, figures, annotations prep |
| [`notebooks/`](notebooks/README.md) | Kaggle/Colab benchmarks — [**what’s left to run**](notebooks/README.md) |
| [`docs/`](docs/ARCHITECTURE.md) | [Results HTML](docs/results.html), [backend](docs/backend_packages.md), [protocol](docs/retrieval_protocol_and_pooling.md), [full scores](docs/full_benchmark_scores.md) |

**Notebooks:** see [`notebooks/README.md`](notebooks/README.md) (handoff + pending jobs).
Main files: [`kaggle-zero-shot.ipynb`](notebooks/kaggle-zero-shot.ipynb),
[`embeddinggemma2_tier_a_zero_shot.ipynb`](notebooks/embeddinggemma2_tier_a_zero_shot.ipynb),
[`colab_extended_zero_shot.ipynb`](notebooks/colab_extended_zero_shot.ipynb).

## Limitations

Leaderboards are zero-shot unless marked fine-tuned. The shipped fine-tune is
**PE-B/16** (`pe_core_b16_ft`). Prune numbers and full GPU tables are in
[docs/results.html](docs/results.html). TVPReid/RSTPReid test scores for the
fine-tune are in-domain. Protocol and pool affect scores. GroOT action
captions are repetitive. EmbeddingGemma Duke `reid_8fps_n64` pending. TV-MARS
captions are gated — use the dataset agreement, do not commit caption files.

## License

See [`LICENSE`](LICENSE). Dataset and checkpoint licenses remain with their
providers.

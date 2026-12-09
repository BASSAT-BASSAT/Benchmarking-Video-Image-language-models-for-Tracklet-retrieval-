# SHAWAF: text-to-tracklet retrieval

Frozen **text ↔ tracklet** retrieval: encode a caption and each gallery tracklet
with a vision-language model, rank by cosine similarity. No Re-ID fusion in
Stage 1. Optional [Gradio demo](demo/app.py) and Qdrant indexing for search.

```text
text ──► text encoder ──► query vector ──► cosine rank ──► gallery tracklets
tracklet frames ──► image/video encoder ──► tracklet vector ──┘
```

## At a glance

| Goal | Model to use |
|------|----------------|
| Best person-search accuracy | **IRRA** |
| Best general VLM on TVPReid (no IRRA) | **EmbeddingGemma 2** † |
| **Default demo / balanced baseline** | **Perception Encoder L/14** (`pe_core_l14`) |
| Same accuracy as PE-L, ~8× cheaper ingestion | **PE-B/16 fine-tuned** (`pe_core_b16_ft`, [below](#fine-tuning-pe-b16-before-and-after)) |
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

## Fine-tuning: PE-B/16 before and after

PE-B/16 fine-tuned with LoRA on public person-description data (RSTPReid
train + TVPReid train). Alexandria, GroOT and the RSTPReid/TVPReid test splits
were not used. Recipe: LoRA rank 8 on the attention layers of both towers,
learning rate 1e-4, batch 64, identity-balanced batches, logit scale frozen,
padded crops at 224 px. Run on Kaggle, 10 epochs at about 14 minutes
each. Early stopping kept epoch 6.

Validation: 1,500 held-out identities from the RSTPReid + TVPReid val splits
(2,197 caption queries, 1,410 gallery items; a TVPReid video counts as one
tracklet). The rows were re-checked locally from the downloaded checkpoints.

| Model | Rank-1 | Rank-5 | mAP |
|---|---:|---:|---:|
| PE-B/16 zero-shot | 18.84 | 39.33 | 19.28 |
| **PE-B/16 + LoRA (`best.pt`, epoch 6)** | **45.56** | **69.82** | **45.47** |
| PE-B/16 + LoRA (`last.pt`, epoch 9) | 45.06 | 69.91 | 45.70 |

Rank-1 rises by 26.7 points. Ingestion cost does not change: LoRA is merged
into the weights, so the model has the same size and speed as stock PE-B
(1.65 ms per frame).

The val split comes from the same datasets as training, so those rows are
**in-domain**. The test that matters is on held-out data the model never saw:

**Alexandria** (cleaned, 129 queries, 16 frames, `query_max`;
`scripts/rescore.py`; 95 % bootstrap CI over queries):

| Model | Rank-1 [95 % CI] | Rank-5 | mAP | Meaning R1 | s / person | Query |
|---|---:|---:|---:|---:|---:|---:|
| PE-B/16 frozen | 47.3 [38.8, 55.8] | 82.2 | 61.9 | 58.9 | 0.044 | 11.9 ms |
| **PE-B/16 fine-tuned** | **52.7** [44.2, 61.2] | **86.8** | **66.7** | 63.6 | **0.036** | 11.9 ms |
| PE-L/14 frozen, padded | 51.2 [42.6, 59.7] | 84.5 | 65.8 | **64.3** | 0.293 | 12.5 ms |

**GroOT-MOT17** (16 frames, `query_max`, Rank-1 / mAP):

| Model | Combined | Appearance |
|---|---:|---:|
| PE-B/16 frozen | 24.4 / 35.6 | 24.1 / 34.0 |
| **PE-B/16 fine-tuned** | 27.9 / **39.6** | **26.7 / 37.5** |
| PE-L/14 frozen, padded | **29.4** / 39.2 | 25.9 / 37.3 |

**Takeaway:** fine-tuned PE-B matches frozen PE-L at about **8× lower
ingestion cost** (0.036 vs 0.293 s per person). On Alexandria it is
1.6 Rank-1 points ahead of PE-L; this is a tie within noise (paired difference
95 % CI [−7.0, +10.1]). It beats frozen PE-B by +5.4 Rank-1 on Alexandria and
+3.5 Rank-1 / +4.0 mAP on GroOT combined, so both held-out sets move the same
way. Use **stretched crops** (`--fit native`) for the fine-tuned model:
padding lowers it to 48.8 Rank-1 on Alexandria, the same as for frozen PE-B.

Checkpoint: `results/finetune/pe_b16_run_a/best.pt` (local, not in git).
Reproduce:

```bash
export SHAWAF_PE_B16_FT=results/finetune/pe_b16_run_a/best.pt
python scripts/rescore.py --model pe_core_b16_ft --fit native --max-frames 16
python scripts/ingestion_sweep.py pe_core_b16_ft/n16 --dataset groot:combined --out results/ingestion/groot_sweep.csv
```

Plan, data and code: [docs/finetuning_plan.md](docs/finetuning_plan.md).
Next models to fine-tune: [docs/next_lightweight_models.md](docs/next_lightweight_models.md).
The full attempt log, including the layer scan, is
[docs/results.html](docs/results.html).

### Depth pruning the fine-tuned PE-B

Same checkpoint, then whole transformer blocks removed and the smaller model
distilled back toward it. Vision stays frozen on the text cuts, so galleries
already encoded with `best.pt` stay valid. A vision cut does not: those
embeddings have to be recomputed. Ingestion time is the vision encoder.
Text pruning only shortens the query.

Recovery val is RSTPReid only (teacher 45.7 Rank-1). It is not the mixed
1,500-identity val in the table above.

| Cut | Val Rank-1 before → after | What got faster | Held-out |
|---|---|---|---|
| Text blocks 3, 6, 7, 9, 13, 18 | 35.8 → **46.0** | Query 8.6 → 6.8 ms. Checkpoint 1.71 → 1.42 GB. Frames unchanged. | Alexandria **56.6** (a tie with 52.7 on 129 queries) · GroOT 27.6 |
| Text, 12 of 24 blocks | 12.1 → **46.0** | Not re-timed | Alexandria **48.8** / mAP 64.5 · meaning Rank-1 59.7. Rank-5 still 86.1. About 4 points under the unpruned fine-tune. |
| Vision blocks 3 and 7 | 21.1 → 44.4 (still rising at epoch 8) | Frames 1.83 → **1.56 ms** on one paired bench (~15%) | Alexandria **40.3** / mAP 55.5 · meaning Rank-1 48.1. Below frozen PE-B (47.3). |

Without that distillation, vision layers are not optional: skipping the
cheapest one costs about 11 Rank-1, and skipping two drops the scan to 14.9.
Middle text blocks mostly cost under 5.

**Conclusion: depth pruning is not a useful speed lever.** Ingestion runs only
the vision tower, so text cuts do not change it. A 2-block vision cut saves 16%
of GPU time (2.26 → 1.89 ms/frame, CUDA events, batch 64), which is smaller than
the ±40% run-to-run spread of the end-to-end timer, and costs ~12 Rank-1.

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

Alexandria with the Run A checkpoint, before any retraining at the new shape:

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
| [`scripts/`](scripts/README.md) | Download, index, figures, annotations prep |
| [`notebooks/`](notebooks/README.md) | Kaggle/Colab benchmarks — [**what’s left to run**](notebooks/README.md) |
| [`docs/`](docs/ARCHITECTURE.md) | [Protocol & pooling](docs/retrieval_protocol_and_pooling.md), [ingestion speed](docs/ingestion_speed.md), [full scores](docs/full_benchmark_scores.md), [environments](docs/ENVIRONMENTS.md) |

**Notebooks:** see [`notebooks/README.md`](notebooks/README.md) (handoff + pending jobs).
Main files: [`kaggle-zero-shot.ipynb`](notebooks/kaggle-zero-shot.ipynb),
[`embeddinggemma2_tier_a_zero_shot.ipynb`](notebooks/embeddinggemma2_tier_a_zero_shot.ipynb),
[`colab_extended_zero_shot.ipynb`](notebooks/colab_extended_zero_shot.ipynb).

## Limitations

Leaderboards are zero-shot. The fine-tuned model is PE-B/16, plus three
pruned variants of it (text −6, text −12, vision −2); see
[docs/results.html](docs/results.html). TVPReid and RSTPReid numbers for these
checkpoints would be in-domain, because their train splits were used. Protocol and pool affect scores. GroOT action captions are
repetitive. EmbeddingGemma Duke `reid_8fps_n64` pending. TV-MARS captions are
gated — use the dataset agreement, do not commit caption files.

## License

See [`LICENSE`](LICENSE). Dataset and checkpoint licenses remain with their
providers.

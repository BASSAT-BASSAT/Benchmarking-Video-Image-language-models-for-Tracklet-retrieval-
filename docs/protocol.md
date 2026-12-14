# Evaluation protocol (`shawaf-protocol-1.0`)

The single source of truth is `configs/protocol.json`, which `shawaf_vlm/protocol.py` loads. Every result file
records `protocol_version` and the full protocol body. `scripts/build_leaderboard.py` refuses to mix versions.
If any value below changes, bump the version.

## Gallery and models

| Setting | Value |
|---|---|
| Gallery | sliding windows: 8 frames, stride 4, sampled at 8 fps, at most 16 frames per tracklet, uniform selection |
| Fit | **letterbox for every model**. Each crop is padded on disk to a square with RGB (127, 127, 127) before any model preprocessing, so all models see the same pixels. Native fit is only a labelled ablation (`--fit native`). |
| Pooling | `query_max`: the max over windows of the text-to-window cosine. `global_local` (alpha 0.5) and `mean` are labelled ablations. |
| Query text | `clean` mode |
| Precision | fp16 |
| Seed | 0 |
| Batch size | memory only; it does not change results |

## Instructions (instruction-tuned embedders only)

- Query, verbatim, for Qwen3-VL-Embedding, GME-Qwen2-VL, EmbeddingGemma 2 and Jina CLIP v2: *"Retrieve the image or
  video of the person that matches this description."* Qwen3-VL gets it as the system message. The others get it as
  a prompt prefix. EmbeddingGemma 2 does not use its built-in `SearchQuery` prompt.
- Gallery: *"Represent the user's input."* This applies only to Qwen3-VL and GME, whose input format has a mandatory
  instruction slot. Every other model gets the plain caption and no gallery instruction.

## Metrics and positives

Each result reports Rank-1/5/10/20, mAP, mINP, MRR, R-precision and nDCG@5/10. Rank-1 also gets a bootstrap 95% CI:
2000 resamples of the queries, seed 0. Ties are broken by gallery order (stable sort).

A `<result>.ranks.json` file stores the per-query rank of the first positive. The leaderboard uses it for paired tests:

- a paired bootstrap 95% CI of the Rank-1 difference (2000 resamples, seed 0);
- an exact two-sided McNemar test on per-query Rank-1 hits.

Positives:

- **Alexandria tracklet level:** the query's own tracklet only.
- **Alexandria person level:** every tracklet of the same `person_id` in `data/alexandria/captions.csv`.
- **Every other set:** every gallery item with the query's person id. Queries without a positive are dropped, and
  the drop is logged.

## Alexandria captions

Alexandria is evaluated **only with the audited captions (`caption_v2`)**. `caption_v1` (the original, flawed
captions) stays in `captions.csv` only for provenance. The protocol, the notebooks and the leaderboard never evaluate
or report it. The action gap adds two query sets built from `caption_v2` with `shawaf_vlm.action_split`:

- `v2_appearance`: the appearance part of the caption.
- `v2_action`: "a person <action>". Queries with no action are dropped from this set.

## Datasets

| Group | Sets |
|---|---|
| Held out (OOD) | Alexandria (`alexandria:all`) and GroOT-MOT17 (appearance, action, combined) |
| In-domain test | RSTPReid test, TVPReid PRID / iLIDS / Duke, ICFG-PEDES test (from the Hugging Face Hub) |
| General video (optional) | ActivityNet Captions val1, a seeded sample of 1000 videos, paragraph queries |
| Not evaluated | CUHK-PEDES test: the Hugging Face mirrors ship train shards only |

## Cost

All cost figures are measured on the same GPU as the accuracy run and recorded in each result. The paper tables use a
Kaggle T4.

| Field | Definition |
|---|---|
| ms/frame | gallery encode wall time (load + preprocess + forward, CUDA-synchronised) / unique frames encoded |
| s/tracklet | gallery encode time / number of gallery tracklets |
| text ms/query | text encode time / number of queries |
| peak VRAM | peak allocated CUDA memory |
| model load s | time to load the model |
| GPU name | the GPU the run used |

## Fine-tuning

- **Families:**
  - PE-Core-B/16
  - InternVideo2 CLIP-S (8-frame clips)
  - MobileCLIP2-B

  SigLIP2-B/16 is zero-shot only.
- **Training data:** Hugging Face Hub only. Alexandria, GroOT and test splits are never used.
- **Loss:**
  - identity-aware InfoNCE + SDM;
  - LoRA rank 16 on attention + MLP of both towers, merged at export;
  - the model's own temperature stays frozen. For InternVideo2, `temp` is mapped to `logit_scale = log(1/temp)`.
- **Clips:**
  - TVPReid tracklets are the only true frame sequences.
  - CUHK-PEDES, ICFG-PEDES, RSTPReid and SYNTH-PEDES are single person crops taken from surveillance/street video and
    released without temporal neighbours. Several images of one identity come from different times or cameras, so
    they must not be stacked into a fake clip. Each crop is repeated across the clip length.
  - HICO-DET is true stills and gets the same treatment.
  - AVA is keyframe crops from movies and gets the same treatment for now.
  - A clip is never built from different images of the same identity.
- **WiSE-FT:**
  - The blended weights are `base + alpha * (fine-tuned - base)`, with alpha in {0.0, 0.1, ..., 1.0}.
  - **Reported alpha is fixed at 0.5 for every family** (`wise_ft.shipped_alpha`): an equal blend that keeps
    the pretrained model's knowledge. Nothing is selected per model or per dataset.
  - Ablation: the alpha selected on validation (RSTPReid val + TVPReid val, mean Rank-1, ties to the larger
    alpha) and the full 0.0 to 1.0 curve on every test set.
  - Record: the fixed 0.5 rule was adopted on 2026-12-14, after the PE-B and MobileCLIP2-B curves were seen;
    before that the val-selected alpha was the reported one.
- **Top-3 family rule:**
  1. Group the zero-shot models by family.
  2. Score every model by its mean protocol Rank-1 over the four OOD sets.
  3. Keep only models at or below 10 ms/frame on a Kaggle T4.
  4. Keep the best model of each family.
  5. Pick the top 3 families.

## Where the numbers come from

1. `notebooks/zero_shot_all_kaggle.ipynb` evaluates every zero-shot model on every dataset.
2. `notebooks/finetune_families_kaggle.ipynb` runs once per family. It covers:
   - training;
   - alpha selection;
   - zero-shot, fine-tuned and WiSE evaluation;
   - action gap;
   - compression;
   - pruning.
3. `python scripts/build_leaderboard.py --fetch --write-site` builds `docs/leaderboard.md` and the tables in
   `docs/site/data.json`.
4. `python docs/site/build.py` regenerates the site.

A site number that this chain does not produce is null.

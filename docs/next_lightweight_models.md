# Next steps: lightweight models to fine-tune

**Goal:** an encoder that ingests fast, answers queries fast, and scores at
least as well as frozen PE-L/14 (51.2 Rank-1 on Alexandria, padded crops,
16 frames). Fine-tuning PE-B/16 with LoRA raised in-domain val Rank-1 from
18.8 to 45.6, and on held-out Alexandria it now ties frozen PE-L (52.7 vs
51.2) at about 8× lower ingestion cost (see the
[README](../README.md#fine-tuning-pe-b16-before-and-after)). PE-B still has
PE-L's large text tower, so queries are no faster. The same recipe should now
go to smaller models.

What "fast" means here:

| Cost | When it is paid | What sets it |
|---|---|---|
| Ingestion | Once per tracklet, offline | Vision tower: ms per frame × frames per tracklet |
| Query | Every search, online | Text tower: one forward pass per query |
| Search | Every search | Embedding dimension and index size (Qdrant int8 already in place) |

## Step 0: check that the gain transfers (done, 2026-12-06)

The +26.7 Rank-1 was in-domain, so `best.pt` was tested on the two held-out
sets (16 frames, `query_max`):

| Model | Alexandria R1 [95 % CI] | Alexandria mAP | GroOT combined R1 / mAP | s / person |
|---|---:|---:|---:|---:|
| PE-B/16 frozen | 47.3 [38.8, 55.8] | 61.9 | 24.4 / 35.6 | 0.044 |
| **PE-B/16 fine-tuned** | **52.7** [44.2, 61.2] | **66.7** | 27.9 / **39.6** | **0.036** |
| PE-L/14 frozen, padded | 51.2 [42.6, 59.7] | 65.8 | **29.4** / 39.2 | 0.293 |

**Gate passed.** Fine-tuned PE-B ties frozen PE-L (paired Alexandria
difference +1.6, 95 % CI [−7.0, +10.1]) at about 8× lower ingestion cost, and
both held-out sets improve over frozen PE-B in the same direction. The recipe
transfers, so steps 1–3 go ahead as written.

Two things to keep from this run:

- Use stretched crops for fine-tuned PE-B: padded crops drop it to 48.8. That
  matches the frozen PE-B finding (224 px leaves too few pixels on the person).
- With 129 queries, a ±5-point difference is within noise on Alexandria. Every
  later claim needs GroOT agreement and a paired bootstrap, not one Rank-1
  number.

## Step 1: fix the recipe once, on PE-B

These are cheap (one PE-B run is about 2.3 h on Kaggle: 10 epochs × 14 min)
and every later model inherits them.

1. **Text-tower LoRA bug.** In the open_clip text tower, attention is
   `nn.MultiheadAttention`. Its q/k/v weights sit in `in_proj_weight`, which is
   not an `nn.Linear`, so LoRA skips them. Only `out_proj` was adapted. On the
   local env (torch 2.12 nightly), wrapping `out_proj` also crashes:
   `'LoRALinear' object has no attribute 'weight'`. Fix: a LoRA wrapper for
   `MultiheadAttention` that adds a low-rank delta to `in_proj_weight`, and
   exposes `weight` / `bias` on `LoRALinear`. Then add a CPU test that runs
   `encode_text` after `apply_lora(on_text=True)`.
2. **Ablation, 3 runs:** vision-only LoRA / both towers with the fix / both
   towers with rank 16. This tells us which tower carries the gain, which
   matters for step 3: if only the vision tower needs tuning, smaller models
   can keep their stock text tower.
3. **More public data:** CUHK-PEDES and ICFG-PEDES train (see
   [finetuning_plan.md](finetuning_plan.md#1-data)). More caption styles should
   help transfer to Alexandria.

## Step 2: fine-tune ladder (same recipe, same data, same val split)

Run every candidate with identical settings so the results form one
accuracy-vs-speed Pareto front, frozen versus fine-tuned. That figure is the
paper's main result.

Vision cost: fp16, batch 64, measured alone on the RTX 5070 laptop
([ingestion_speed.md](ingestion_speed.md)). Zero-shot is Alexandria Rank-1.

| Priority | Model | Vision params | ms / frame | Zero-shot Alexandria R1 | Why try it |
|:---:|---|---:|---:|---:|---|
| 1 | **PE-S/16** (384) | 24 M | 2.3 (about 1 at 224, est.) | 36.6 | Same family and recipe as PE-B. At 224 px it is cheaper than PE-B, and its 63 M text tower halves query time (see below). Most likely candidate for "small and good" |
| 2 | **PE-T/16** (384) | 6 M | 0.9 | 26.7 | Cheapest model in the registry. Low zero-shot, but the largest room to gain. Shows the bottom of the Pareto front |
| 3 | **MobileCLIP2-B** | 86 M | about PE-B (4.2 vs 4.7 in the same battery sweep) | 42.0 (padded) | A second family, so the result is not "PE only". Already in the registry |
| 4 | **SigLIP 2 B/16** (224 / 256) | 86 M | about PE-B (to measure) | not run | SigLIP 2 So400m is the best general model on RSTPReid (41.0). The B/16 size is not in the registry yet |
| 5 | **MobileCLIP2-S0 / S2** | 11–35 M | to measure | invalid | Mobile-class speed. S2 / S4 currently fail a zero-shot sanity check under open_clip 3.3 / timm 1.0.27 (`fastvit_mci`). Fix the loading (try Apple's `ml-mobileclip` reparameterisation or a pinned timm) before fine-tuning |
| 6 | **PE-L/14** (Run B) | 317 M | 9.5 at 224, 17.0 at 336 | 52.7 | Not a deployment candidate. Used as the **teacher** for step 3 and as the accuracy ceiling |

Kaggle budget: about 30 GPU-hours per week. Rows 1–4 at about 2–3 h each fit
in one week, with time left for PE-L.

## Step 3: distil into the smallest model

If PE-S/T fine-tuned on its own still falls short of the target, distil:

- **Teacher:** fine-tuned PE-L (Run B), or fine-tuned PE-B if Run B does not
  beat it.
- **Student:** PE-S/16 or PE-T/16, initialised from the fine-tuned student of step 2.
- **Loss:** identity InfoNCE (as now) + cosine distance between student and
  teacher image embeddings on the same crops + KL between the teacher's and
  the student's text-to-image similarity matrices.
- **Data:** the same public training crops. Never Alexandria or GroOT, not
  even unlabelled.

The paper framing asks for exactly this comparison: an off-the-shelf small model
versus our own distilled student, on one Pareto plot.

## Step 4: speed stack on the winner

Applied after the model is chosen, so each step is a separate Pareto point.

| Lever | Expected effect | Status |
|---|---|---|
| 8 frames instead of 16 | Halves ingestion; matched 16 on GroOT for PE-B | Measured for frozen models; re-check after fine-tuning |
| TensorRT FP16 / INT8 for the vision tower | Typically 1.5–3× over eager PyTorch | Export code in `shawaf_vlm/optim/`, no runtime encoder yet |
| Resolution (PE-S/T at 224 instead of 384) | About 3× fewer tokens | `--image-size` works for PE-Core (`resize_timm_trunk`) |
| Qdrant int8 + rescoring | Smaller index, faster search | Done |
| Smaller text tower or cached query embeddings | Lower query latency | See the query cost table below |

### Query cost (measured)

One caption, fp16, RTX 5070 laptop, mean of 50 runs after warm-up:

| Model | Vision params | Text params | Embedding dim | Query latency |
|---|---:|---:|---:|---:|
| PE-L/14 | 317 M | 354 M | 1024 | 12.5 ms |
| PE-B/16 | 94 M | 354 M | 1024 | 11.9 ms |
| PE-S/16 | 24 M | 63 M | 512 | 6.4 ms |
| PE-T/16 | 6 M | 63 M | 512 | 7.6 ms |
| MobileCLIP2-B | 86 M | 63 M | 512 | 7.6 ms |

PE-B shares PE-L's 354 M text tower, so it is no faster than PE-L at query
time; it is cheaper only at ingestion. PE-S, PE-T and MobileCLIP2-B have a
63 M text tower and 512-dim embeddings, which means about half the query time
and half the index size. At batch 1 all five are limited by kernel-launch
overhead, so the gap grows on CPU or under concurrent queries. This is another
reason to put PE-S/16 first in step 2.

## Decision rules

- A model is "good enough" when fine-tuned Alexandria Rank-1 is within the
  bootstrap CI of 51.2 **and** GroOT combined does not drop below frozen PE-L
  (29.4).
- Among good-enough models, pick the lowest ingestion seconds per person.
- Never pick on the val split alone: it is in-domain and was used to select
  checkpoints.
- Label TVPReid results as in-domain for every fine-tuned model, because
  TVPReid train was in the training data.

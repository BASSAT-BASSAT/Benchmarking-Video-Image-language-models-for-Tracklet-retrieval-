<p align="center"><img src="assets/header.svg" alt="SHAWAF: a tuned small encoder ties the big one. Alexandria Rank-1 on audited captions: frozen PE-L 80.6, frozen PE-B 77.5, fine-tuned PE-B 80.6 (the model we ship), person level 93.0." width="100%"></p>

# SHAWAF: text-to-tracklet retrieval

Type one sentence ("a young woman in a black hijab is reading") and get back the
person's tracklet from CCTV footage. A vision-language model encodes the caption
and every gallery tracklet, and the gallery is ranked by cosine similarity.

This repository benchmarks frozen vision-language models on that task, fine-tunes
the most promising families on public person-description data, and measures what
it costs to run them on one consumer GPU. Training never sees the held-out sets
(our Alexandria campus footage and GroOT-MOT17).

**Results site:** [`docs/site/index.html`](docs/site/index.html), with every table, the
caveats, and two 3D views. Once GitHub Pages is enabled it is served at
<https://bassat-bassat.github.io/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-/site/>.

## Pipeline

```mermaid
flowchart LR
  P["Frozen protocol<br/>one setting for every model"] --> Z["Zero-shot sweep<br/>many VLMs<br/>held-out + in-domain test sets"]
  Z --> S["Pick top 3 families<br/>by the stated rule"]
  S --> F["Fine-tune<br/>LoRA, public person data only"]
  F --> R["Re-test<br/>on the same sets"]
  R --> C["Caption audit<br/>Alexandria"]
  R --> W["WiSE-FT blend<br/>alpha picked on val"]
  R --> K["Speed and compression<br/>frames, tokens, INT8, pruning"]
```

The three families are **PE-Core-B/16** (done), **InternVideo2 CLIP-S** (a video
encoder) and **MobileCLIP2-B** (both running). SigLIP 2 stays in the zero-shot
sweep only. The frozen protocol and its leaderboard are being re-run on Kaggle;
the zero-shot numbers below come from the previous protocol, which picked each
model's best temporal protocol and pooling per cell.

## Headline results

Alexandria has 129 queries: one query is 0.78 Rank-1 points, so gaps of a few
points are noise. Every Alexandria score uses the audited captions (the original
captions had errors; see [`data/alexandria/README.md`](data/alexandria/README.md)).
Blank cells were not run.

**Zero-shot leaders** (previous protocol, Rank-1 / mAP)

| Dataset | Best overall | Best general VLM | Perception Encoder L/14 |
|---|---|---|---|
| TVPReid PRID | IRRA 66.55 / 76.09 | EmbeddingGemma 2 42.25 / 55.52 | 38.38 / 52.04 |
| RSTPReid | IRRA 53.30 / 39.71 | SigLIP 2 So400m 41.00 / 29.34 | 37.40 / 29.09 |
| GroOT-MOT17 combined | PE-L/14 and IRRA, 29.36 | PE-L/14 29.36 | 29.36 |
| ActivityNet (1k sample, mean R1) | PE-L/14 55.01 | PE-L/14 55.01 | 55.01 |

IRRA is trained for text-to-person search. All models and datasets:
[`docs/full_benchmark_scores.md`](docs/full_benchmark_scores.md).

**Held-out Rank-1 after fine-tuning** (16 frames, `query_max`; Alexandria tracklet level)

| Model | Alexandria R1 [95% CI] | Alexandria mAP | Alexandria person R1 | GroOT combined R1 | s / person |
|---|---:|---:|---:|---:|---:|
| PE-B/16 frozen | 77.5 | | 89.1 | 24.42 | 0.044 |
| PE-L/14 frozen, padded crops | 80.6 [73.6, 86.8] | 88.5 | 91.5 | 29.65 | 0.293 |
| **Fine-tuned PE-B** (ship; WiSE alpha 1.0 selected on val) | **80.6** [72.9, 87.6] | **88.4** | **93.0** | **29.07** | 0.029 |
| WiSE alpha 0.75 (old pick, chosen on test sets; not used) | 82.2 [75.2, 88.4] | 89.3 | 93.8 | 31.40 | 0.030 |
| Fine-tuned InternVideo2 CLIP-S | | | | | |
| Fine-tuned MobileCLIP2-B | | | | | |

Fine-tuned PE-B ties frozen PE-L on Alexandria at a fraction of PE-L's ingestion
time. On GroOT none of the paired differences is significant; paired tests on
Alexandria are not run yet. The same checkpoint gave GroOT 29.36 and 29.65 in two
other runs.

**WiSE-FT: reported at a fixed alpha 0.5 for every model.** The val-selected alpha (mean of RSTPReid val and TVPReid val
Rank-1, alpha 0.0 to 1.0 in steps of 0.1, ties to the larger alpha). For PE-B the
val curve rises all the way to alpha 1.0 (25.13 at 0, 46.74 at 0.7, 48.63 at 1.0),
so validation alone would ship the plain fine-tune. Since 2026-12-14 every model is
reported at a fixed alpha 0.5 (val-selected alpha kept as an ablation; see
[docs/protocol.md](docs/protocol.md)). An earlier pick of 0.75 was made on
the test sets; it is shown only as a labelled point and is not used.

<p align="center"><img src="assets/wiseft_sweep.svg" alt="PE-B WiSE-FT curve. Val mean Rank-1 rises from 25.13 at alpha 0 to 48.63 at alpha 1.0, the selected alpha. Alexandria 77.5, 82.2 (old pick), 80.6 at alpha 0, 0.75, 1; GroOT 24.42, 28.20, 29.94, 31.40, 29.07 at alpha 0, 0.25, 0.5, 0.75, 1." width="400"></p>

**Alexandria in full** (fine-tuned PE-B, the shipped model)

| Level | Rank-1 [95% CI] | Rank-5 | mAP | mINP |
|---|---:|---:|---:|---:|
| Tracklet | 80.6 [72.9, 87.6] | 97.7 | 88.4 | 88.4 |
| Person | 93.0 [88.4, 96.9] | 99.2 | 92.4 | 89.0 |

Tracklet level counts only the query's own tracklet; person level counts any
tracklet of the same person (66 tracklets belong to multi-clip person groups,
51 of them high confidence). The caption audit checked all 129 captions against
the crops: 57 were fine, 34 needed a factual fix, 23 were reworded and 15 were
enriched. The audited captions were drafted by an AI model from three crops per
tracklet and approved by the authors.

<p align="center"><img src="assets/caption_audit.svg" alt="Alexandria tracklet and person Rank-1: frozen PE-L 80.6 and 91.5, frozen PE-B 77.5 and 89.1, fine-tuned PE-B 80.6 and 93.0, old WiSE 0.75 pick 82.2 and 93.8." width="560"></p>

## Speed and compression

<p align="center"><img src="assets/pareto_alexandria.svg" alt="Alexandria Rank-1 (audited captions) against ms per frame on a log scale: fine-tuned PE-B 80.6 at 1.81 ms, frozen PE-B 77.5 at 2.73 ms, frozen PE-L 80.6 at 18.3 ms." width="640"></p>

- **Ingestion is the vision tower** (83% of wall time). Deploy bench on the RTX 5070
  laptop, 16 frames with decode: fine-tuned PE-B 0.060 s/person and 949 MB peak,
  frozen PE-L 0.337 s/person and 1523 MB, SigLIP 2 So400m 0.850 s/person.
- **Fewer frames and tokens:** fine-tuned PE-B with 8 frames at 256 x 128 costs
  0.017 s/person against 0.029 for 16 square frames (accuracy on the audited
  captions not run yet).
- **Vision INT8 (ModelOpt fake-quant):** GroOT accuracy holds (29.07 to 29.65;
  Alexandria not run yet) but it is slower (3.2 to 7.4 ms/frame), so we ship FP16
  until a TensorRT engine exists. Protocol: [`docs/quantization_protocol.md`](docs/quantization_protocol.md).
- **Depth pruning:** dropping 6 of 24 text blocks cuts query time from 8.3 to 7.6 ms
  (17.1 to 14.4 ms on a T4) but drops GroOT from 29.65 to 23.55. Dropping two vision
  blocks saves about 15% per frame but failed the held-out check. Neither ships.

Details: [`docs/ingestion_speed.md`](docs/ingestion_speed.md) and the results site.

## Install and run

```bash
pip install -e ".[all,test]"          # base benchmark models
pip install -e ".[embeddinggemma2]"   # EmbeddingGemma 2 only, in a separate env
python -m pytest tests                # CPU tests
```

Evaluate a model (zero-shot) and the fine-tuned PE-B:

```bash
python scripts/download_tier_a.py
python scripts/eval_encoder.py --model pe_core_l14 --windows --pools mean,query_max,global_local
python scripts/prepare_alexandria.py  # needs the private Alexandria video
python scripts/rescore.py --model pe_core_b16_ft --fit native --max-frames 16
python scripts/bootstrap_ci.py --help
```

`pe_core_b16_ft` loads the Hub checkpoint
[`bassatbassat/pe-core-b16-person-text-retrieval`](https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval)
or the path in `SHAWAF_PE_B16_FT`. How frames, windows and pooling work:
[`docs/retrieval_protocol_and_pooling.md`](docs/retrieval_protocol_and_pooling.md).

**Kaggle notebooks** pull data from Hugging Face (no Kaggle-hosted inputs except
the private Alexandria dataset), run on both T4s, and push their results to the
GitHub branch `kaggle-results`. Fine-tuning for the three families is in
`notebooks/finetune_families_kaggle.ipynb` (being added); earlier runs are listed
in [`notebooks/README.md`](notebooks/README.md).

**Demo:** `pip install -e ".[demo]"`, index with `scripts/index_qdrant.py`, then
`python demo/app.py` ([`demo/app.py`](demo/app.py)). The backend contract
(`index_video`, `search`, `detect_events`) is in
[`docs/backend_packages.md`](docs/backend_packages.md).

**Rebuild the site** after changing numbers in `docs/site/data.json`:
`python docs/site/build.py` (also regenerates the SVG figures in `assets/`).

## Repository

| Path | What |
|---|---|
| [`shawaf_vlm/`](shawaf_vlm/) | Library: datasets, encoders, retrieval, eval, fine-tuning, optimisation |
| [`ai/packages/`](ai/packages/) | Backend contract: `index_video`, `search`, `detect_events` |
| [`scripts/`](scripts/README.md) | Download, eval, rescore, sweeps, figures, notebook generators |
| [`notebooks/`](notebooks/README.md) | Kaggle and Colab runs |
| [`tests/`](tests/) | CPU tests |
| [`docs/site/`](docs/site/index.html) | Results site (`data.json` holds every number, `build.py` renders it) |
| [`docs/`](docs/ARCHITECTURE.md) | [Full scores](docs/full_benchmark_scores.md), [fine-tuning plan](docs/finetuning_plan.md), [paper claim](docs/paper_claim.md), [next models](docs/next_lightweight_models.md) |
| [`data/alexandria/`](data/alexandria/README.md) | Public Alexandria captions and person groups |

## GitHub Pages

Enable Pages in the repository settings with source **Deploy from a branch**,
folder **`/docs`**. The site is then at `/site/` under the Pages URL above;
`docs/results.html` redirects there.

## Data and privacy

The Alexandria video and person crops are private and are not in this repo or on
the site. The Alexandria captions are public in
[`data/alexandria/`](data/alexandria/README.md). TV-MARS captions are gated: use
the dataset agreement and do not commit caption files. Public datasets keep their
own licences.

## License

See [`LICENSE`](LICENSE). Dataset and checkpoint licences remain with their providers.

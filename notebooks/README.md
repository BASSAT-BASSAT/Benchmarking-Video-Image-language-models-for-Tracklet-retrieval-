# Notebooks — what to run and what is left

Handoff for anyone continuing the benchmark after the Tier-A Kaggle/Colab runs.
Protocols and pooling are explained in
[`docs/retrieval_protocol_and_pooling.md`](../docs/retrieval_protocol_and_pooling.md).

**Where results live**

| Location | Contents |
|----------|----------|
| Kaggle `/kaggle/working/zero_shot_results/<group>/` | Per-job JSON (`status: complete`); attach as a Kaggle dataset to merge groups |
| Repo `results/checkpoints/*.csv` | Small **summaries** committed for README / docs (not full JSON) |
| Local `results/zero_shot_results/` | Same layout if you run notebooks locally (`WORK` path in config) |

Re-runs are **resume-safe**: finished JSON files are skipped automatically.

---

## Status at a glance (March 2026)

| Notebook | Platform | Status |
|----------|----------|--------|
| [`kaggle-zero-shot.ipynb`](kaggle-zero-shot.ipynb) | Kaggle T4 | **Done** for `base`, `extended_modern`, `extended_gme` (scores in README + [`docs/full_benchmark_scores.md`](../docs/full_benchmark_scores.md)) |
| [`colab_extended_zero_shot.ipynb`](colab_extended_zero_shot.ipynb) | Colab T4 | **Done** for TVPReid-only extended VLMs (checkpoint: `results/checkpoints/extended_zero_shot_4models_3datasets_v1.csv`) |
| [`embeddinggemma2_tier_a_zero_shot.ipynb`](embeddinggemma2_tier_a_zero_shot.ipynb) | Kaggle T4 | **Partial** — **5** jobs left: TVPReid **Duke** `reid_8fps_n64` only; §6 pushes JSON + checkpoint CSV to GitHub (`GH_TOKEN`) |
| [`activity-net-siglip-irra-xclip-perception.ipynb`](activity-net-siglip-irra-xclip-perception.ipynb) | Kaggle (archived) | **Done** — executed notebook with outputs; ActivityNet table in full scores |
| [`activity-net-languagebind-internvideo.ipynb`](activity-net-languagebind-internvideo.ipynb) | Kaggle (archived) | **Done** — same |
| [`pooling_methods_comparison.ipynb`](pooling_methods_comparison.ipynb) | Local / Colab | **Optional** — small TVPReid ablation (change `MODEL` / `DATASET_KEY`) |
| [`kaggle_finetuning.ipynb`](kaggle_finetuning.ipynb) | Kaggle | **Optional** — InternVideo2-1B-s2 fine-tune on TVPReid train; not part of zero-shot headline |
| [`finetune_pe_kaggle.ipynb`](finetune_pe_kaggle.ipynb) | Kaggle T4 | Fine-tuned PE-B LoRA + SDM; Hub upload; local eval via `scripts/eval_finetuned.py` |
| [`kaggle_deploy_cost_specialists.ipynb`](kaggle_deploy_cost_specialists.ipynb) | Kaggle T4 | **VRAM / ms** for InternVideo2, IRRA, EmbeddingGemma 2. Regen: `python scripts/gen_deploy_cost_kaggle_notebook.py` |
| [`kaggle_q1_finalize.ipynb`](kaggle_q1_finalize.ipynb) | Kaggle T4 | **Q1 close-out**: Hub FT + text −6 → Alexandria/GroOT metrics + specialist costs. Regen: `python scripts/gen_kaggle_q1_finalize_notebook.py` |
| [`kaggle_embeddinggemma_cost.ipynb`](kaggle_embeddinggemma_cost.ipynb) | Kaggle T4 | **EmbeddingGemma 2 VRAM/ms only** (fresh kernel, `.[embeddinggemma2]`). Regen: `python scripts/gen_kaggle_embeddinggemma_cost_notebook.py` |

**Not in this folder:** local demo indexing (`scripts/index_qdrant.py`), CLI eval (`scripts/eval_encoder.py`), local annotations (`scripts/prepare_local_annotations.py`).

### Q1 finalize (Hub weights + private Alexandria)

1. **Alexandria** (private Kaggle dataset already up):
   `mohamedbassat/shawaf-alexandria-dataset`
   mounts at
   `/kaggle/input/datasets/mohamedbassat/shawaf-alexandria-dataset/datasets/alexandria`
   (needs `prepared/` + `metadata/` + `actions.csv`).
   Local re-pack: `python scripts/pack_alexandria_kaggle.py`.
   GroOT is **not** a Kaggle dataset — the notebook pulls
   [`bassatbassat/GroOT-MOT17`](https://huggingface.co/datasets/bassatbassat/GroOT-MOT17).
2. **Hub models**
   - FT: [`bassatbassat/pe-core-b16-person-text-retrieval-a2`](https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2)
   - Text −6: [`…-a2-text-prune-t6`](https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6)
3. Run [`kaggle_q1_finalize.ipynb`](kaggle_q1_finalize.ipynb) with input
   `shawaf-alexandria-dataset` + secret `hugging_face`.
4. Download `/kaggle/working/q1_finalize/` → merge into `docs/results.html`.

### Deploy cost specialists (InternVideo2 · IRRA · Gemma)

Local `scripts/bench_deploy_cost.py` fails on these (IRRA is 384×128; InternVideo
pos-embed; Gemma needs transformers 5.x). Covered in Q1 finalize §4, or use
[`kaggle_deploy_cost_specialists.ipynb`](kaggle_deploy_cost_specialists.ipynb)
(Part B needs a kernel restart for EmbeddingGemma).

---

## Priority: finish EmbeddingGemma 2 Tier-A

Notebook: **`embeddinggemma2_tier_a_zero_shot.ipynb`**  
Regenerate from source after editing eval logic: `python scripts/gen_embeddinggemma2_notebook.py`

### Environment (separate from `base` Kaggle group)

1. GPU **T4**, Internet on.
2. Kaggle secret **`GH_TOKEN`** (repo write) so §6 can push JSON + `embeddinggemma2_tier_a_v1.csv`. Optional `hugging_face` for Hub downloads.
3. `pip install -e ".[embeddinggemma2]"` (needs **transformers ≥ 5.19**, **sentence-transformers ≥ 6.1**).
4. On Kaggle: uninstall **torchcodec** and **torchaudio** if the kernel pulled them in; **restart kernel** before importing `transformers`.
5. Do **not** reuse a session that already imported an older `transformers` from the `base` group.

### How to run (notebook is preconfigured)

§1 is already set to **Duke only** + `reid_8fps_n64` + `RESUME_COMPLETE = True`. **Run All** on a fresh Kaggle notebook.

1. Add a Kaggle **input dataset** that contains your prior `zero_shot_results/embeddinggemma2/` tree (optional but recommended so §1 seeds JSON and §4 does not redo GroOT/PRID).
2. Or set env `SHAWAF_PRIOR_RESULTS` to that folder path before §1.
3. §4 should print **1** pending job: `tvpreid/duke | reid_8fps_n64` (five pool JSON files from one encode pass).

To re-run the **full** Tier-A grid, uncomment the full `RUN_DATASETS` / filter block in §1 (see comments there).

### What is complete (38 / 43 Tier-A jobs)

- **TVPReid prid + ilids:** `uniform8` + full `reid_8fps_n64` (all 5 pools).
- **TVPReid duke:** `uniform8` only.
- **RSTPReid test:** `uniform8` (image gallery; no window protocol).
- **GroOT-MOT17** (`all`, `appearance`, `action`, `combined`): `uniform8` + **full** `reid_8fps_n64` grid (all 5 pools per subset). Your §5 summary table is the source of truth here.

The repo checkpoint [`results/checkpoints/embeddinggemma2_tier_a_v1.csv`](../results/checkpoints/embeddinggemma2_tier_a_v1.csv) was an **early export** that only listed a few GroOT window rows; it did **not** mean GroOT was unfinished on Kaggle. Trust complete JSON under `zero_shot_results/embeddinggemma2/` or the notebook summary table.

### Jobs still to run (5)

| Dataset | Subset | Protocol | Pools |
|---------|--------|----------|--------|
| TVPReid | **duke** | `reid_8fps_n64` | mean, mean_s8, max, query_max, global_local |

§4 skips any job whose JSON already has `status: complete`. If Duke windows finished after an interrupt, you are **done** — refresh the checkpoint CSV from JSON and update the Duke footnote in full scores.

**Duke windows** are the slowest remaining job (~8.5k clips, ~4.5 h on T4 for comparable models). Use `RUN_SUBSET_FILTER` above for a focused session.

### After EmbeddingGemma finishes

1. §6 (with `GH_TOKEN`) commits JSON under `results/zero_shot_results/embeddinggemma2/` and refreshes `results/checkpoints/embeddinggemma2_tier_a_v1.csv` on the branch. If push was skipped, export `/kaggle/working/zero_shot_results/embeddinggemma2/` + `/kaggle/working/publish/` manually.
2. Update Duke row in [`docs/full_benchmark_scores.md`](../docs/full_benchmark_scores.md) (remove ‡ footnote) and README limitations line.
3. Optional: add EmbeddingGemma **video_ms_per_item** to the T4 timing table in full scores (from JSON fields).
4. Re-run [`scripts/make_figures.py`](../scripts/make_figures.py) if headline figures should include updated Gemma numbers.

---

## `kaggle-zero-shot.ipynb` (main Tier-A grid)

**Purpose:** Frozen zero-shot on TVPReid, RSTPReid, GroOT-MOT17 for the model groups below.

| `ENV_GROUP` | Models | Kaggle session |
|-------------|--------|----------------|
| `base` | siglip2, pe_core_l14, irra, internvideo2_s2_1b, xclip, languagebind, internvideo2 | One session; HF secret `hugging_face` for gated InternVideo2-1B-s2 |
| `extended_modern` | openai_clip_vit_l14, jina_clip_v2, qwen3_vl_embed_2b | Separate session (transformers pin) |
| `extended_gme` | gme_qwen2_vl_2b | Separate session (different transformers pin) |

**EmbeddingGemma 2** is **not** in this notebook — use `embeddinggemma2_tier_a_zero_shot.ipynb`.

**If you re-run `base`:** older result JSON may omit `global_local`. Re-run **§4** only; §5.3b documents Type C pooling bars.

**If you combine groups:** publish each session’s `zero_shot_results/<group>/` and mount all folders before the summary cells.

---

## `colab_extended_zero_shot.ipynb`

**Purpose:** Same metrics as Kaggle, but **one model per runtime** and **TVPReid subsets only** (prid / ilids / duke).

- Start with `MODEL = "qwen3_vl_embed_2b"` and `SUBSETS = ["prid"]`; expand subsets after PRID `uniform8` passes the gate in §7.
- Switching between **modern** and **gme** profiles requires a **runtime restart** after the install cell.
- Results default to `/content/tvpreid_extended_results/` (or Drive if `MOUNT_DRIVE = True`).

**Left to run:** nothing required for the published extended checkpoint unless you add a new model or subset.

---

## ActivityNet notebooks (archived)

Large notebooks with **saved outputs** (papermill metadata). Use as reference or to reproduce the 1,000-video `val1` sample in [`docs/full_benchmark_scores.md`](../docs/full_benchmark_scores.md).

| File | Models covered |
|------|----------------|
| `activity-net-siglip-irra-xclip-perception.ipynb` | SigLIP 2, IRRA, X-CLIP, Perception Encoder |
| `activity-net-languagebind-internvideo.ipynb` | LanguageBind, InternVideo2 variants |

**Left to run:** none for the documented table unless you change the sample or add models.

---

## `pooling_methods_comparison.ipynb`

**Purpose:** Encode once, compare `mean` / `query_max` / `global_local` on a single dataset subset (default `pe_core_l14` + `tvpreid:prid`).

**Left to run:** only if you want new model/dataset ablations; not required for Tier-A publication.

---

## `kaggle_finetuning.ipynb`

**Purpose:** Partial fine-tune InternVideo2-1B-s2 on TVPReid **train**, then eval on test (different from zero-shot headline).

**Left to run:** entirely optional; needs HF gated checkpoint + `hugging_face` secret.

---

## Check pending jobs from JSON (any notebook)

From repo root, with results under `results/zero_shot_results/embeddinggemma2/`:

```python
import json
from pathlib import Path

RESULTS_DIR = Path("results/zero_shot_results/embeddinggemma2")
for path in sorted(RESULTS_DIR.rglob("*.json")):
    row = json.loads(path.read_text(encoding="utf-8"))
    if row.get("status") != "complete":
        print("incomplete:", path.relative_to(RESULTS_DIR))
```

The EmbeddingGemma notebook §5 summary cell lists all **complete** rows in a table.

---

## Next: ingestion speed (not run yet)

PE-Core L/14 indexing is the slow step. The code for a faster path is in the
repo and covered by unit tests. **No profile, Tier-A sweep, TensorRT build, or
distillation training has been run.** Do not quote a speedup until those jobs
exist.

Read [`docs/ingestion_speed.md`](../docs/ingestion_speed.md) and [`ingestion_speed.ipynb`](ingestion_speed.ipynb). In short, run later:

1. `python scripts/index_qdrant.py --model pe_core_l14 --dataset local:all --skip-qdrant --no-download --profile`
2. `scripts/eval_encoder.py` on `pe_core_b16`, `pe_core_s16`, `pe_core_t16`, `mobileclip2_s2`, `mobileclip2_s4`, `mobileclip2_b` (group `ingestion_fast`).
3. `python scripts/export_vision_onnx.py --model pe_core_l14 --image-size 336 --out vision.onnx --trt` and then the printed `trtexec` line yourself. INT8 is `shawaf_vlm.optim` after `pip install -e ".[optim]"`.
4. `python scripts/distill_pe.py --teacher pe_core_l14 --student pe_core_s16 --crops <person crops> --out runs/pe_student --dry-run` before any training.

Keep a smaller checkpoint if it is within about 2 Rank-1 of PE-L. Accept INT8
if the drop is under about 1 Rank-1. Distill only if that still is not enough.
Do not train on Tier-A test splits.

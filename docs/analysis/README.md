# Analysis experiments

These experiments answer reviewer questions. They are **labelled ablations, not headline numbers**.
Headline numbers come only from `scripts/eval_protocol.py` under the frozen `configs/protocol.json`.
The analysis code reuses the protocol code (gallery windows, letterbox fit, query sets, positives,
`query_max` pooling and metrics) and changes one factor at a time.

Every result file records `protocol_version` (`shawaf-protocol-1.0`), `analysis_version`
(`shawaf-analysis-1.0`), `protocol_hash`, `labelled_ablation: true` and `headline: false`.
The settings are in `configs/analysis.json`. The `stats` section is used by `scripts/paired_stats.py`.
The `temporal`, `frame_budget`, `native`, `specificity` and `models` sections are used by `scripts/eval_analysis.py`.

## Research questions

| RQ | Question | Experiment(s) | Script | Output (under `results_public/analysis/`) |
|---|---|---|---|---|
| RQ1 | Which encoder families generalise (out of domain vs in domain)? | Headline zero-shot and fine-tuned tables, plus paired tests | `eval_protocol.py` (headline), `paired_stats.py` | `paired_stats/<dataset>.{json,md}` |
| RQ2 | How much descriptive detail do the models use? | `specificity` | `eval_analysis.py --experiments specificity` (needs `shawaf_vlm/specificity.py`) | `specificity/<model>/<dataset>.json` |
| RQ3 | When does temporal evidence help? | `temporal`, `frame_budget` (and `native` for video encoders) | `eval_analysis.py --experiments temporal frame_budget native` | `temporal/…`, `frame_budget/…`, `native/…`, `paired_stats_analysis/<experiment>/<model>/` |
| RQ4 | What accuracy is possible under compute limits? | deploy cost, `frame_budget`, fine-tuned vs zero-shot | `bench_deploy.py` + `summarize_deploy.py`, `eval_analysis.py --experiments frame_budget` | `deploy/<gpu_slug>/<model>.json`, `deploy/summary.md`, `frame_budget/…` |

## Experiments

### `temporal` (RQ3)

Each gallery tracklet becomes one clip. The clip frames are sampled uniformly over the whole tracklet and letterboxed.

| Condition | Clip |
|---|---|
| `protocol` | Frozen protocol windows (reference) |
| `single` | The middle frame of the tracklet, alone |
| `repeat8` | The middle frame repeated 8 times (same pixels as `single`, video-shaped input) |
| `ordered8` | 8 uniform frames in time order |
| `shuffled8` | The same 8 frames, permuted with a fixed seed per tracklet (`crc32(track_id) ^ seed`) |
| `reversed8` | The same 8 frames in reverse order |

Each condition is scored on every query set:

- Alexandria: `v2`, `v2_appearance` and `v2_action`.
- GroOT: `groot:appearance`, `groot:action` and `groot:combined`. All three use the same gallery, which is cached once.
- TVPReid `prid`, `ilids` and `duke`: the default captions.

**Motion split.** The action-only query sets (Alexandria `v2_action` and `groot:action`) are also scored by `needs_motion`, from `data/analysis/action_motion_labels.csv` (rule v1, `shawaf_vlm.analysis_conditions.motion_label`). The rule was fixed before any temporal result was seen and is decided from the action phrase alone:

- `yes` (dynamic): the verb denotes body movement over time: locomotion (walk, cross, wander, pace, ride, push or pull while moving), gesture activities (fight, dance, play, talk, present or teach) or posture transitions (fall). A compound phrase with any dynamic verb is dynamic.
- `no` (static): a posture or an object state (stand, sit, look, watch, wait, hold, phone, laptop or reading, drink, eat, take photos). A phone call counts as an object state.
- `unclear`: no action is stated ("a person on the street"). These queries are excluded from the split.

A second column, `single_frame_cue` (`strong`, `partial` or `weak`), records how much one frame usually reveals a dynamic action. For example, walking is dynamic, but mid-stride gait shows in one frame, so its cue is `strong`. Crossing, pacing, falling and talking have a `weak` cue. Results report dynamic queries per cue as `yes_cue_<cue>`. That subset is where temporal order should matter most.

| Set | dynamic (`yes`) | static (`no`) | excluded |
|---|---|---|---|
| Alexandria `v2_action` (by `action_class`) | 62 queries | 67 | 0 |
| GroOT `groot:action` | 392 | 59 | 3 |

Alexandria rows are keyed by `action_class`. For 5 tracklets this class disagrees with the action written in the caption (see the notes column of `data/alexandria/caption_slots.csv`). GroOT rows are keyed by the normalised query text. `python scripts/eval_analysis.py --draft-motion-labels --rerun` regenerates the CSV from the rule, and `tests/test_eval_analysis.py` checks that the CSV and the rule agree.

**Sanity check.** Frame-averaging image encoders cannot see frame order. For these encoders, `sanity.passed` must be true:

- `ordered8` must equal `shuffled8` and `reversed8`.
- `single` must equal `repeat8`.

"Equal" means the same features (within 1e-3) and the same Rank-1. For video encoders, the differences are reported and `passed` is `null`.

### `frame_budget` (RQ3, RQ4)

This uses the protocol windowing (8-frame windows, stride 4, 8 fps), with at most 1, 2, 4, 8 or 16 frames per tracklet.

- 16 frames is the protocol itself.
- A window with fewer than 8 frames is padded by repeating its last frame, as in the protocol.
- Cost is measured as in `eval_protocol`: ms/frame and s/tracklet, CUDA-synchronised.
- One untimed warm-up batch runs first in each process.

### `frame_select` (RQ3, RQ4): is uniform sampling the right choice?

Same protocol windowing as `frame_budget`, but at a fixed budget (4, 8 or 16 frames per tracklet) the
experiment changes *which* frames are kept (`shawaf_vlm/frame_select.py`, all in temporal order):

- `uniform`: evenly spaced over the tracklet. This is the protocol.
- `quality`: the sharpest, largest crops (sharpness x box area on a small preview). Blurred or tiny crops are dropped first.
- `diverse`: the crops that look most different from each other (farthest-point on 16x32 thumbnails, starting from the sharpest). Consecutive 10 fps crops are near-duplicates; this spends the budget on different poses and views.

Example: a 60-crop tracklet with a budget of 8. `uniform` takes crops 1, 9, 17, …, 60 whatever they show. `quality` skips the frames where the person is half occluded or motion-blurred. `diverse` picks the frame where the person turns and shows the backpack, rather than eight near-identical frontal views.

`uniform_<k>` is exactly the `frame_budget` gallery with k frames and shares its cache. Previews for `quality` and `diverse` are charged to decode time. The reference for paired tests is `uniform_8`.

### `native` (labelled ablation, model subset in `configs/analysis.json`)

| Condition | Gallery |
|---|---|
| `protocol` | Frozen protocol windows (reference) |
| `native_fit` | The model's native preprocessing, with no letterbox pre-padding (`--fit native`) |
| `native_clip` | Video encoders only: one uniform clip of the model's native frame count over the whole tracklet, letterboxed |
| `native_clip_native_fit` | Both changes together |

### `specificity` (RQ2)

The queries come from `shawaf_vlm.specificity.build_specificity(dataset, splits)`. They range from "a young man" up to the full template. There are three positive rules: `strict`, `coarse` and `lenient`.

- Queries are scored with `query_max` on the **cached** protocol gallery features. If the protocol gallery is not cached, it is encoded once.
- If the temporal `single` and `ordered8` galleries are cached, the queries are also scored on them. This shows how query detail interacts with the amount of visual evidence.
- The target positives are the query's own tracklet plus every tracklet of the same person:
  - Alexandria: `person_id` from `data/alexandria/captions.csv`.
  - Other datasets: the same `person_id`.
- `specificity_metrics(...)` gives the per-rule summary. `target_metrics` gives the target Rank-1 and mAP for each `scheme:level`.

## Files and layout

```
results_public/analysis/
  <experiment>/<model>/<dataset>[__a<alpha>].json         metrics per condition x query set, cost, sanity
  <experiment>/<model>/<dataset>[__a<alpha>].ranks.json   per-query rank of the first positive
  _cache/<model>[__a<alpha>]/<gallery>/<condition>.npz    gallery features (not pushed; --cache)
  paired_stats/                                           headline zero-shot paired tests
  paired_stats_analysis/<experiment>/<model>/             condition-vs-reference paired tests
  deploy/<gpu_slug>/<model>.json, deploy/summary.md       deploy cost
```

The ranks files use `first_rank[condition][query_set] = {query_ids, tracklet: [...], person: [...]}`. For specificity, the query set key is `scheme:level`, and each entry has `target_tracklet`, `target_person` and one entry per rule.

`eval_analysis.py --export-paired-view VIEW` turns every condition into a pseudo-model `<model>@<condition>` in the layout that `paired_stats.py --root` reads.

Each cache `.npz` holds:

- the window features
- the windows per tracklet
- the track ids
- a JSON meta block with the model, alpha, condition, protocol hash and the cost of the encode

A cache file is reused only if the model, alpha, protocol hash and track ids all match.

## How to run

To run locally (Alexandria crops under `datasets/alexandria/`):

```bash
python scripts/eval_analysis.py --model pe_core_s16 --datasets alexandria:all --experiments temporal frame_budget
python scripts/eval_analysis.py --model internvideo2 --datasets alexandria:all --experiments temporal
python scripts/eval_analysis.py --model pe_core_b16 --experiments specificity   # uses the cache from the runs above
python scripts/eval_analysis.py --out results_public/analysis --export-paired-view /tmp/view
python scripts/paired_stats.py --root /tmp/view/temporal --datasets alexandria:all \
    --models pe_core_s16@single pe_core_s16@ordered8 pe_core_s16@protocol --reference pe_core_s16@ordered8 \
    --out results_public/analysis/paired_stats_analysis/temporal/pe_core_s16
```

The CLI flags are:

- `--model`
- `--experiments temporal frame_budget native specificity`
- `--datasets` (overrides the per-experiment lists in `configs/analysis.json`)
- `--out` (root, default `results_public/analysis`)
- `--cache` (default `<out>/_cache`)
- `--download`
- `--rerun` (recompute result files)
- `--rerun-cache` (ignore cached features)
- `--device`
- `--alpha` (for `*_ft` models)
- `--captions-file`
- `--pad-cache`

The script is resumable: result files that already exist are skipped.

A fine-tuned model is skipped with a message when its checkpoint environment variable (for example `SHAWAF_PE_B16_FT`) is not set.

To run on Kaggle, use `notebooks/analysis_kaggle.ipynb`, which is generated by `scripts/gen_analysis_notebook.py`. It runs these steps in order:

1. specificity
2. temporal
3. frame_budget
4. frame_select
5. native
6. deploy cost, on GPU 0 alone
7. paired statistics

It gets the fine-tuned checkpoints from the Hugging Face Hub and pushes the results to `results_public/analysis/` on `kaggle-results` after every model.

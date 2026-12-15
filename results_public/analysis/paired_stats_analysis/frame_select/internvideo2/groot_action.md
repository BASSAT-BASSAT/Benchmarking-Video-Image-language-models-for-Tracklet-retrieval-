# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 1.54, 49.412 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@quality_8 * | 2.64 | 48.893 | +1.1 [-0.2, +2.4] | +1.0 [+0.1, +2.1] | 7 / 2 | 0.18 (1) | +0.08 | 3.50 [0.67, 34.53] | +0.0 | equivalent |
| internvideo2@quality_4 * | 2.42 | 94.347 | +0.9 [+0.0, +2.0] | +0.5 [-0.3, +1.4] | 5 / 1 | 0.219 (1) | +0.06 | 5.00 [0.56, 236.49] | +0.0 | equivalent |
| internvideo2@diverse_8 * | 2.20 | 48.793 | +0.7 [-0.4, +1.8] | +0.4 [-0.3, +1.1] | 5 / 2 | 0.453 (1) | +0.05 | 2.50 [0.41, 26.25] | -0.2 | equivalent |
| internvideo2@quality_16 * | 1.98 | 71.394 | +0.4 [-0.9, +1.8] | +0.6 [-0.3, +1.5] | 5 / 3 | 0.727 (1) | +0.03 | 1.67 [0.32, 10.73] | -0.7 | equivalent |
| internvideo2@diverse_16 * | 1.76 | 71.642 | +0.2 [-0.9, +1.3] | +0.3 [-0.5, +1.1] | 4 / 3 | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -0.7 | equivalent |
| internvideo2@uniform_16 * | 1.76 | 69.439 | +0.2 [-0.9, +1.3] | +0.3 [-0.5, +1.1] | 4 / 3 | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -0.7 | equivalent |
| internvideo2@diverse_4 * | 0.88 | 95.165 | -0.7 [-1.8, +0.4] | -0.4 [-1.3, +0.4] | 2 / 5 | 0.453 (1) | -0.06 | 0.40 [0.04, 2.44] | -1.5 | equivalent |
| internvideo2@uniform_4 * | 0.88 | 94.298 | -0.7 [-1.8, +0.4] | -0.9 [-1.8, -0.0] | 2 / 5 | 0.453 (1) | -0.06 | 0.40 [0.04, 2.44] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@quality_8, internvideo2@quality_4, internvideo2@diverse_8, internvideo2@quality_16, internvideo2@diverse_16, internvideo2@uniform_16, internvideo2@diverse_4, internvideo2@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@quality_8 | internvideo2@quality_4 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@diverse_8 | +0.4 | - | 7 / 5 | 0.774 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@quality_16 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@diverse_16 | +0.9 | - | 8 / 4 | 0.388 (1) | - (-) |
| internvideo2@quality_4 | internvideo2@diverse_8 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| internvideo2@quality_4 | internvideo2@quality_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| internvideo2@quality_4 | internvideo2@diverse_16 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| internvideo2@diverse_8 | internvideo2@quality_16 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| internvideo2@diverse_8 | internvideo2@diverse_16 | +0.4 | - | 2 / 0 | 0.5 (1) | - (-) |
| internvideo2@quality_16 | internvideo2@diverse_16 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |

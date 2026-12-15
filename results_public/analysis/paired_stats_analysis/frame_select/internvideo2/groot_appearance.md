# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 19.19, 49.412 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@diverse_16 * | 21.22 | 71.642 | +2.0 [-1.2, +5.2] | +1.7 [-0.4, +3.8] | 20 / 13 | 0.296 (1) | +0.05 | 1.54 [0.73, 3.37] | -0.6 | equivalent |
| internvideo2@uniform_16 * | 20.93 | 69.439 | +1.7 [-0.9, +4.7] | +1.4 [-0.2, +3.0] | 14 / 8 | 0.286 (1) | +0.04 | 1.75 [0.69, 4.81] | -0.6 | equivalent |
| internvideo2@quality_8 * | 20.06 | 48.893 | +0.9 [-2.3, +4.4] | -0.2 [-2.3, +1.9] | 18 / 15 | 0.728 (1) | +0.02 | 1.20 [0.57, 2.56] | -1.7 | equivalent |
| internvideo2@quality_16 * | 19.77 | 71.394 | +0.6 [-2.3, +3.5] | +0.2 [-1.9, +2.2] | 15 / 13 | 0.851 (1) | +0.01 | 1.15 [0.51, 2.63] | -2.0 | equivalent |
| internvideo2@quality_4 * | 18.31 | 94.347 | -0.9 [-4.1, +2.3] | -1.7 [-3.9, +0.6] | 14 / 17 | 0.72 (1) | -0.02 | 0.82 [0.38, 1.78] | -3.5 | equivalent |
| internvideo2@diverse_8 * | 17.73 | 48.793 | -1.5 [-4.4, +1.2] | -0.9 [-2.8, +0.9] | 9 / 14 | 0.405 (1) | -0.04 | 0.64 [0.25, 1.59] | -3.8 | equivalent |
| internvideo2@diverse_4 * | 17.15 | 95.165 | -2.0 [-5.2, +1.2] | -3.3 [-5.8, -0.8] | 13 / 20 | 0.296 (1) | -0.05 | 0.65 [0.30, 1.37] | -4.9 | equivalent |
| internvideo2@uniform_4 * | 15.99 | 94.298 | -3.2 [-6.1, -0.3] | -3.7 [-5.9, -1.5] | 7 / 18 | 0.0433 (0.346) | -0.08 | 0.39 [0.14, 0.98] | -5.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@diverse_16, internvideo2@uniform_16, internvideo2@quality_8, internvideo2@quality_16, internvideo2@quality_4, internvideo2@diverse_8, internvideo2@diverse_4, internvideo2@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@diverse_16 | internvideo2@uniform_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| internvideo2@diverse_16 | internvideo2@quality_8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |
| internvideo2@diverse_16 | internvideo2@quality_16 | +1.5 | - | 13 / 8 | 0.383 (1) | - (-) |
| internvideo2@diverse_16 | internvideo2@uniform_8 | +2.0 | - | 20 / 13 | 0.296 (1) | - (-) |
| internvideo2@uniform_16 | internvideo2@quality_8 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| internvideo2@uniform_16 | internvideo2@quality_16 | +1.2 | - | 10 / 6 | 0.454 (1) | - (-) |
| internvideo2@uniform_16 | internvideo2@uniform_8 | +1.7 | - | 14 / 8 | 0.286 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@quality_16 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@uniform_8 | +0.9 | - | 18 / 15 | 0.728 (1) | - (-) |
| internvideo2@quality_16 | internvideo2@uniform_8 | +0.6 | - | 15 / 13 | 0.851 (1) | - (-) |

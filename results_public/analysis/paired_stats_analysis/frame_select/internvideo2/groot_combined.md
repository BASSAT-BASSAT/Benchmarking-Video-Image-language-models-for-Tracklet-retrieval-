# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 25.29, 49.412 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@quality_8 * | 26.16 | 48.893 | +0.9 [-2.3, +4.1] | +0.3 [-1.9, +2.6] | 17 / 14 | 0.72 (1) | +0.02 | 1.21 [0.56, 2.66] | -1.7 | equivalent |
| internvideo2@uniform_16 * | 25.00 | 69.439 | -0.3 [-3.5, +2.9] | +0.6 [-1.4, +2.6] | 15 / 16 | 1 (1) | -0.01 | 0.94 [0.43, 2.02] | -2.9 | equivalent |
| internvideo2@quality_16 * | 22.97 | 71.394 | -2.3 [-5.8, +1.2] | -1.1 [-3.4, +1.3] | 14 / 22 | 0.243 (0.972) | -0.05 | 0.64 [0.30, 1.30] | -5.2 | not shown |
| internvideo2@quality_4 * | 22.97 | 94.347 | -2.3 [-6.1, +1.5] | -2.3 [-4.9, +0.3] | 17 / 25 | 0.28 (0.972) | -0.05 | 0.68 [0.34, 1.31] | -5.2 | not shown |
| internvideo2@diverse_8 * | 22.67 | 48.793 | -2.6 [-5.2, +0.0] | -2.2 [-4.0, -0.4] | 6 / 15 | 0.0784 (0.453) | -0.06 | 0.40 [0.13, 1.09] | -4.9 | equivalent |
| internvideo2@diverse_16 * | 22.38 | 71.642 | -2.9 [-5.8, +0.0] | -1.0 [-3.1, +1.0] | 8 / 18 | 0.0755 (0.453) | -0.07 | 0.44 [0.17, 1.07] | -5.2 | not shown |
| internvideo2@uniform_4 * | 20.93 | 94.298 | -4.4 [-7.8, -0.9] | -4.6 [-7.3, -2.0] | 11 / 26 | 0.0201 (0.141) | -0.10 | 0.42 [0.19, 0.89] | -7.3 | not shown |
| internvideo2@diverse_4 | 19.19 | 95.165 | -6.1 [-9.6, -2.6] | -5.8 [-8.7, -3.0] | 10 / 31 | 0.00145 (0.0116) | -0.15 | 0.32 [0.14, 0.68] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@quality_8, internvideo2@uniform_16, internvideo2@quality_16, internvideo2@quality_4, internvideo2@diverse_8, internvideo2@diverse_16, internvideo2@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@quality_8 | internvideo2@uniform_8 | +0.9 | - | 17 / 14 | 0.72 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@uniform_16 | +1.2 | - | 14 / 10 | 0.541 (1) | - (-) |
| internvideo2@quality_8 | internvideo2@quality_16 | +3.2 | - | 18 / 7 | 0.0433 (0.433) | - (-) |
| internvideo2@quality_8 | internvideo2@quality_4 | +3.2 | - | 21 / 10 | 0.0708 (0.637) | - (-) |
| internvideo2@uniform_8 | internvideo2@uniform_16 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| internvideo2@uniform_8 | internvideo2@quality_16 | +2.3 | - | 22 / 14 | 0.243 (1) | - (-) |
| internvideo2@uniform_8 | internvideo2@quality_4 | +2.3 | - | 25 / 17 | 0.28 (1) | - (-) |
| internvideo2@uniform_16 | internvideo2@quality_16 | +2.0 | - | 14 / 7 | 0.189 (1) | - (-) |
| internvideo2@uniform_16 | internvideo2@quality_4 | +2.0 | - | 21 / 14 | 0.311 (1) | - (-) |
| internvideo2@quality_16 | internvideo2@quality_4 | +0.0 | - | 15 / 15 | 1 (1) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference internvideo2@16 (R1 20.93, 69.439 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 19.19 | 49.412 | -1.7 [-4.7, +0.9] | -1.4 [-3.0, +0.2] | 8 / 14 | 0.286 (0.286) | -0.04 | 0.57 [0.21, 1.46] | -4.1 | equivalent |
| internvideo2@4 | 15.99 | 94.298 | -4.9 [-8.4, -1.5] | -5.1 [-7.7, -2.5] | 11 / 28 | 0.00948 (0.019) | -0.13 | 0.39 [0.18, 0.81] | -7.8 | not shown |
| internvideo2@2 | 11.34 | 187.54 | -9.6 [-14.0, -5.2] | -11.4 [-15.1, -7.7] | 14 / 47 | <1e-4 (0.000109) | -0.26 | 0.30 [0.15, 0.55] | -13.4 | not shown |
| internvideo2@1 | 11.34 | 370.523 | -9.6 [-14.0, -5.2] | -12.4 [-16.1, -8.7] | 15 / 48 | <1e-4 (0.000113) | -0.26 | 0.31 [0.16, 0.57] | -13.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +1.7 | - | 14 / 8 | 0.286 (0.573) | - (-) |
| internvideo2@16 | internvideo2@4 | +4.9 | - | 28 / 11 | 0.00948 (0.0542) | - (-) |
| internvideo2@16 | internvideo2@2 | +9.6 | - | 47 / 14 | <1e-4 (0.000272) | - (-) |
| internvideo2@16 | internvideo2@1 | +9.6 | - | 48 / 15 | <1e-4 (0.000338) | - (-) |
| internvideo2@8 | internvideo2@4 | +3.2 | - | 18 / 7 | 0.0433 (0.13) | - (-) |
| internvideo2@8 | internvideo2@2 | +7.8 | - | 39 / 12 | 0.000198 (0.00158) | - (-) |
| internvideo2@8 | internvideo2@1 | +7.8 | - | 42 / 15 | 0.00046 (0.00322) | - (-) |
| internvideo2@4 | internvideo2@2 | +4.7 | - | 25 / 9 | 0.00904 (0.0542) | - (-) |
| internvideo2@4 | internvideo2@1 | +4.7 | - | 30 / 14 | 0.0226 (0.0905) | - (-) |
| internvideo2@2 | internvideo2@1 | +0.0 | - | 21 / 21 | 1 (1) | - (-) |

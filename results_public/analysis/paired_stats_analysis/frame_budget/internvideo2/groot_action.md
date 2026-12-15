# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference internvideo2@16 (R1 1.76, 69.439 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 1.54 | 49.412 | -0.2 [-1.3, +0.9] | -0.3 [-1.1, +0.5] | 3 / 4 | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -1.1 | equivalent |
| internvideo2@4 * | 0.88 | 94.298 | -0.9 [-1.8, -0.2] | -1.2 [-2.1, -0.4] | 0 / 4 | 0.125 (0.5) | -0.08 | 0.11 [0.00, 1.51] | -1.5 | equivalent |
| internvideo2@1 * | 0.66 | 370.523 | -1.1 [-2.6, +0.2] | -1.7 [-3.2, -0.2] | 3 / 8 | 0.227 (0.5) | -0.10 | 0.38 [0.06, 1.56] | -2.4 | equivalent |
| internvideo2@2 * | 0.66 | 187.54 | -1.1 [-2.2, +0.0] | -1.9 [-3.1, -0.9] | 1 / 6 | 0.125 (0.5) | -0.10 | 0.17 [0.00, 1.37] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4, internvideo2@1, internvideo2@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| internvideo2@16 | internvideo2@4 | +0.9 | - | 4 / 0 | 0.125 (1) | - (-) |
| internvideo2@16 | internvideo2@1 | +1.1 | - | 8 / 3 | 0.227 (1) | - (-) |
| internvideo2@16 | internvideo2@2 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| internvideo2@8 | internvideo2@4 | +0.7 | - | 5 / 2 | 0.453 (1) | - (-) |
| internvideo2@8 | internvideo2@1 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |
| internvideo2@8 | internvideo2@2 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| internvideo2@4 | internvideo2@1 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| internvideo2@4 | internvideo2@2 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| internvideo2@1 | internvideo2@2 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |

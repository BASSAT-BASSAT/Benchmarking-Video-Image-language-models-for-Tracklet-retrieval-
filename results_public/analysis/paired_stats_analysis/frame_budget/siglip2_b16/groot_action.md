# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16@16 (R1 2.20, 4.909 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 2.20 | 2.917 | +0.0 [-0.7, +0.7] | -0.1 [-0.6, +0.5] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| siglip2_b16@4 * | 1.10 | 9.757 | -1.1 [-2.4, +0.2] | -1.2 [-2.4, -0.0] | 2 / 7 | 0.18 (0.359) | -0.09 | 0.29 [0.03, 1.50] | -2.2 | equivalent |
| siglip2_b16@1 * | 0.66 | 6.579 | -1.5 [-3.1, +0.0] | -1.6 [-3.0, -0.3] | 3 / 10 | 0.0923 (0.277) | -0.14 | 0.30 [0.05, 1.17] | -2.9 | equivalent |
| siglip2_b16@2 * | 0.66 | 16.717 | -1.5 [-3.1, -0.2] | -1.8 [-3.2, -0.5] | 2 / 9 | 0.0654 (0.262) | -0.14 | 0.22 [0.02, 1.07] | -2.6 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8, siglip2_b16@4, siglip2_b16@1, siglip2_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@16 | siglip2_b16@8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| siglip2_b16@16 | siglip2_b16@4 | +1.1 | - | 7 / 2 | 0.18 (1) | - (-) |
| siglip2_b16@16 | siglip2_b16@1 | +1.5 | - | 10 / 3 | 0.0923 (0.738) | - (-) |
| siglip2_b16@16 | siglip2_b16@2 | +1.5 | - | 9 / 2 | 0.0654 (0.654) | - (-) |
| siglip2_b16@8 | siglip2_b16@4 | +1.1 | - | 7 / 2 | 0.18 (1) | - (-) |
| siglip2_b16@8 | siglip2_b16@1 | +1.5 | - | 10 / 3 | 0.0923 (0.738) | - (-) |
| siglip2_b16@8 | siglip2_b16@2 | +1.5 | - | 9 / 2 | 0.0654 (0.654) | - (-) |
| siglip2_b16@4 | siglip2_b16@1 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| siglip2_b16@4 | siglip2_b16@2 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| siglip2_b16@1 | siglip2_b16@2 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |

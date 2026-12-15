# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 1.76, 3.264 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 2.42 | 2.68 | +0.7 [-0.2, +1.8] | +0.1 [-0.7, +0.8] | 4 / 1 | 0.375 (1) | +0.05 | 4.00 [0.40, 196.99] | +0.0 | equivalent |
| siglip2_b16_ft@2 * | 1.54 | 4.508 | -0.2 [-1.3, +0.9] | -1.4 [-2.7, -0.2] | 3 / 4 | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -1.1 | equivalent |
| siglip2_b16_ft@4 * | 1.10 | 3.623 | -0.7 [-1.8, +0.2] | -1.1 [-2.1, -0.2] | 1 / 4 | 0.375 (1) | -0.06 | 0.25 [0.01, 2.53] | -1.5 | equivalent |
| siglip2_b16_ft@1 * | 0.44 | 7.162 | -1.3 [-2.6, -0.2] | -2.4 [-3.8, -1.1] | 1 / 7 | 0.0703 (0.281) | -0.13 | 0.14 [0.00, 1.11] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8, siglip2_b16_ft@2, siglip2_b16_ft@4, siglip2_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 | siglip2_b16_ft@16 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +0.9 | - | 8 / 4 | 0.388 (1) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +1.3 | - | 8 / 2 | 0.109 (0.875) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +2.0 | - | 9 / 0 | 0.00391 (0.0391) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +1.3 | - | 7 / 1 | 0.0703 (0.633) | - (-) |
| siglip2_b16_ft@2 | siglip2_b16_ft@4 | +0.4 | - | 2 / 0 | 0.5 (1) | - (-) |
| siglip2_b16_ft@2 | siglip2_b16_ft@1 | +1.1 | - | 6 / 1 | 0.125 (0.875) | - (-) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |

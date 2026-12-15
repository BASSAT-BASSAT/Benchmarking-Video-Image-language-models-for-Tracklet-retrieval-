# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 29.65, 3.264 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 28.78 | 2.68 | -0.9 [-3.8, +2.0] | -1.0 [-3.0, +0.9] | 12 / 15 | 0.701 (0.701) | -0.02 | 0.80 [0.34, 1.83] | -3.5 | equivalent |
| siglip2_b16_ft@4 | 20.35 | 3.623 | -9.3 [-13.7, -4.9] | -11.2 [-14.7, -7.7] | 15 / 47 | <1e-4 (0.000116) | -0.22 | 0.32 [0.17, 0.58] | -13.1 | not shown |
| siglip2_b16_ft@1 | 18.02 | 7.162 | -11.6 [-16.3, -7.0] | -15.5 [-19.5, -11.6] | 16 / 56 | <1e-4 (<1e-4) | -0.27 | 0.29 [0.15, 0.51] | -15.4 | not shown |
| siglip2_b16_ft@2 | 16.28 | 4.508 | -13.4 [-17.7, -9.0] | -16.3 [-20.1, -12.6] | 10 / 56 | <1e-4 (<1e-4) | -0.32 | 0.18 [0.08, 0.35] | -17.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@16 | siglip2_b16_ft@8 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +9.3 | - | 47 / 15 | <1e-4 (0.000289) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +11.6 | - | 56 / 16 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +13.4 | - | 56 / 10 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +8.4 | - | 36 / 7 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +10.8 | - | 50 / 13 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +12.5 | - | 49 / 6 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +2.3 | - | 36 / 28 | 0.382 (1) | - (-) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +4.1 | - | 15 / 1 | 0.000519 (0.00208) | - (-) |
| siglip2_b16_ft@1 | siglip2_b16_ft@2 | +1.7 | - | 37 / 31 | 0.545 (1) | - (-) |

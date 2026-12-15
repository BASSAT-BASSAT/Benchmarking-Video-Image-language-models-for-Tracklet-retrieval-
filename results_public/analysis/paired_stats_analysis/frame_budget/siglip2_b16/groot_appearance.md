# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16@16 (R1 22.09, 4.909 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 22.09 | 2.917 | +0.0 [-2.6, +2.6] | -1.3 [-3.0, +0.4] | 10 / 10 | 1 (1) | +0.00 | 1.00 [0.37, 2.68] | -2.0 | equivalent |
| siglip2_b16@4 | 12.21 | 9.757 | -9.9 [-14.0, -5.8] | -11.4 [-14.5, -8.3] | 10 / 44 | <1e-4 (<1e-4) | -0.26 | 0.23 [0.10, 0.46] | -13.4 | not shown |
| siglip2_b16@1 | 10.17 | 6.579 | -11.9 [-16.6, -7.3] | -15.1 [-19.1, -11.1] | 15 / 56 | <1e-4 (<1e-4) | -0.33 | 0.27 [0.14, 0.48] | -16.0 | not shown |
| siglip2_b16@2 | 9.01 | 16.717 | -13.1 [-17.2, -9.0] | -16.5 [-20.1, -12.9] | 7 / 52 | <1e-4 (<1e-4) | -0.37 | 0.13 [0.05, 0.30] | -16.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@16 | siglip2_b16@8 | +0.0 | - | 10 / 10 | 1 (1) | - (-) |
| siglip2_b16@16 | siglip2_b16@4 | +9.9 | - | 44 / 10 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@16 | siglip2_b16@1 | +11.9 | - | 56 / 15 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@16 | siglip2_b16@2 | +13.1 | - | 52 / 7 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@8 | siglip2_b16@4 | +9.9 | - | 42 / 8 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@8 | siglip2_b16@1 | +11.9 | - | 57 / 16 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@8 | siglip2_b16@2 | +13.1 | - | 52 / 7 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@4 | siglip2_b16@1 | +2.0 | - | 27 / 20 | 0.382 (1) | - (-) |
| siglip2_b16@4 | siglip2_b16@2 | +3.2 | - | 13 / 2 | 0.00739 (0.0295) | - (-) |
| siglip2_b16@1 | siglip2_b16@2 | +1.2 | - | 24 / 20 | 0.652 (1) | - (-) |

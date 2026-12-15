# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 31.40, 3.264 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 32.56 | 2.68 | +1.2 [-1.7, +4.1] | +0.0 [-1.7, +1.8] | 15 / 11 | 0.557 (0.557) | +0.02 | 1.36 [0.59, 3.28] | -1.2 | equivalent |
| siglip2_b16_ft@4 | 25.29 | 3.623 | -6.1 [-10.2, -2.0] | -9.5 [-12.8, -6.4] | 16 / 37 | 0.00549 (0.011) | -0.14 | 0.43 [0.22, 0.80] | -9.6 | not shown |
| siglip2_b16_ft@2 | 18.60 | 4.508 | -12.8 [-17.4, -8.1] | -16.3 [-20.1, -12.7] | 13 / 57 | <1e-4 (<1e-4) | -0.30 | 0.23 [0.11, 0.42] | -16.6 | not shown |
| siglip2_b16_ft@1 | 14.53 | 7.162 | -16.9 [-21.8, -11.9] | -18.4 [-22.4, -14.5] | 13 / 71 | <1e-4 (<1e-4) | -0.41 | 0.18 [0.09, 0.33] | -21.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 | siglip2_b16_ft@16 | +1.2 | - | 15 / 11 | 0.557 (0.557) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +7.3 | - | 31 / 6 | <1e-4 (0.000165) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +14.0 | - | 54 / 6 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +18.0 | - | 71 / 9 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +6.1 | - | 37 / 16 | 0.00549 (0.0165) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +12.8 | - | 57 / 13 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +16.9 | - | 71 / 13 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +6.7 | - | 26 / 3 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +10.8 | - | 53 / 16 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16_ft@2 | siglip2_b16_ft@1 | +4.1 | - | 40 / 26 | 0.109 (0.218) | - (-) |

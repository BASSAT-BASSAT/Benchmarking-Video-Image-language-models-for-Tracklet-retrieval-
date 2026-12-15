# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:54+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_l14@16 (R1 25.87, 26.248 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 25.87 | 21.539 | +0.0 [-2.6, +2.9] | -1.0 [-3.0, +0.9] | 12 / 12 | 1 (1) | +0.00 | 1.00 [0.41, 2.43] | -2.3 | equivalent |
| pe_core_l14@4 | 16.86 | 33.734 | -9.0 [-13.1, -4.9] | -10.1 [-13.5, -6.9] | 12 / 43 | <1e-4 (<1e-4) | -0.22 | 0.28 [0.13, 0.54] | -12.5 | not shown |
| pe_core_l14@2 | 12.79 | 41.176 | -13.1 [-17.4, -8.7] | -15.8 [-19.5, -12.1] | 9 / 54 | <1e-4 (<1e-4) | -0.34 | 0.17 [0.07, 0.34] | -16.9 | not shown |
| pe_core_l14@1 | 12.21 | 25.13 | -13.7 [-18.3, -9.0] | -16.5 [-20.4, -12.7] | 13 / 60 | <1e-4 (<1e-4) | -0.35 | 0.22 [0.11, 0.40] | -17.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@16 | pe_core_l14@8 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_l14@16 | pe_core_l14@4 | +9.0 | - | 43 / 12 | <1e-4 (0.000165) | - (-) |
| pe_core_l14@16 | pe_core_l14@2 | +13.1 | - | 54 / 9 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@16 | pe_core_l14@1 | +13.7 | - | 60 / 13 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@4 | +9.0 | - | 37 / 6 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@2 | +13.1 | - | 50 / 5 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@1 | +13.7 | - | 59 / 12 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@4 | pe_core_l14@2 | +4.1 | - | 17 / 3 | 0.00258 (0.0103) | - (-) |
| pe_core_l14@4 | pe_core_l14@1 | +4.7 | - | 36 / 20 | 0.044 (0.132) | - (-) |
| pe_core_l14@2 | pe_core_l14@1 | +0.6 | - | 26 / 24 | 0.888 (1) | - (-) |

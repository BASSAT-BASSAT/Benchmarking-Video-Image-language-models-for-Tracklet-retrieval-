# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 28.20, 3.133 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 27.03 | 3.34 | -1.2 [-4.1, +1.7] | -1.1 [-3.0, +0.9] | 11 / 15 | 0.557 (0.557) | -0.03 | 0.73 [0.30, 1.71] | -3.8 | equivalent |
| pe_core_b16_ft@4 | 22.09 | 4.789 | -6.1 [-10.2, -2.0] | -7.5 [-10.7, -4.5] | 14 / 35 | 0.0038 (0.0076) | -0.14 | 0.40 [0.20, 0.76] | -9.6 | not shown |
| pe_core_b16_ft@2 | 16.86 | 5.197 | -11.3 [-15.7, -7.0] | -14.5 [-18.3, -10.8] | 13 / 52 | <1e-4 (<1e-4) | -0.27 | 0.25 [0.12, 0.47] | -15.1 | not shown |
| pe_core_b16_ft@1 | 16.86 | 9.96 | -11.3 [-16.0, -7.0] | -16.1 [-19.9, -12.4] | 14 / 53 | <1e-4 (<1e-4) | -0.27 | 0.26 [0.14, 0.48] | -15.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@16 | pe_core_b16_ft@8 | +1.2 | - | 15 / 11 | 0.557 (1) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +6.1 | - | 35 / 14 | 0.0038 (0.019) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +11.3 | - | 52 / 13 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +11.3 | - | 53 / 14 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +4.9 | - | 30 / 13 | 0.0137 (0.0549) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +10.2 | - | 46 / 11 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +10.2 | - | 50 / 15 | <1e-4 (0.00011) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +5.2 | - | 24 / 6 | 0.00143 (0.00859) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +5.2 | - | 40 / 22 | 0.03 (0.09) | - (-) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +0.0 | - | 29 / 29 | 1 (1) | - (-) |

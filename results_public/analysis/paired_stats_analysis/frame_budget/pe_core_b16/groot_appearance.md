# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16@16 (R1 24.13, 6.156 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 23.26 | 3.241 | -0.9 [-3.8, +1.7] | -0.9 [-2.9, +0.9] | 11 / 14 | 0.69 (0.69) | -0.02 | 0.79 [0.32, 1.86] | -3.2 | equivalent |
| pe_core_b16@4 | 17.73 | 12.272 | -6.4 [-10.8, -2.0] | -8.1 [-11.4, -4.7] | 18 / 40 | 0.00535 (0.0107) | -0.16 | 0.45 [0.24, 0.80] | -9.9 | not shown |
| pe_core_b16@2 | 13.37 | 19.366 | -10.8 [-15.1, -6.4] | -13.5 [-17.4, -9.8] | 13 / 50 | <1e-4 (<1e-4) | -0.28 | 0.26 [0.13, 0.49] | -14.5 | not shown |
| pe_core_b16@1 | 10.17 | 12.66 | -14.0 [-18.3, -9.9] | -18.4 [-22.2, -14.8] | 8 / 56 | <1e-4 (<1e-4) | -0.38 | 0.14 [0.06, 0.30] | -17.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@16 | pe_core_b16@8 | +0.9 | - | 14 / 11 | 0.69 (0.69) | - (-) |
| pe_core_b16@16 | pe_core_b16@4 | +6.4 | - | 40 / 18 | 0.00535 (0.0214) | - (-) |
| pe_core_b16@16 | pe_core_b16@2 | +10.8 | - | 50 / 13 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@16 | pe_core_b16@1 | +14.0 | - | 56 / 8 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@8 | pe_core_b16@4 | +5.5 | - | 37 / 18 | 0.0145 (0.0434) | - (-) |
| pe_core_b16@8 | pe_core_b16@2 | +9.9 | - | 48 / 14 | <1e-4 (0.000122) | - (-) |
| pe_core_b16@8 | pe_core_b16@1 | +13.1 | - | 56 / 11 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@4 | pe_core_b16@2 | +4.4 | - | 20 / 5 | 0.00408 (0.0204) | - (-) |
| pe_core_b16@4 | pe_core_b16@1 | +7.6 | - | 39 / 13 | 0.00041 (0.00246) | - (-) |
| pe_core_b16@2 | pe_core_b16@1 | +3.2 | - | 24 / 13 | 0.0989 (0.198) | - (-) |

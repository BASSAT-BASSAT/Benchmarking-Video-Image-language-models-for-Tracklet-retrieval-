# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16@16 (R1 27.03, 6.156 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 26.16 | 3.241 | -0.9 [-3.5, +1.5] | -1.7 [-3.2, -0.1] | 8 / 11 | 0.648 (0.648) | -0.02 | 0.73 [0.25, 1.99] | -2.9 | equivalent |
| pe_core_b16@4 | 19.19 | 12.272 | -7.8 [-11.6, -4.1] | -10.5 [-13.5, -7.5] | 9 / 36 | <1e-4 (0.000131) | -0.19 | 0.25 [0.11, 0.53] | -11.0 | not shown |
| pe_core_b16@2 | 14.53 | 19.366 | -12.5 [-16.9, -8.1] | -15.8 [-19.4, -12.3] | 10 / 53 | <1e-4 (<1e-4) | -0.31 | 0.19 [0.09, 0.37] | -16.0 | not shown |
| pe_core_b16@1 | 9.30 | 12.66 | -17.7 [-22.4, -13.1] | -21.3 [-25.5, -17.3] | 10 / 71 | <1e-4 (<1e-4) | -0.47 | 0.14 [0.06, 0.27] | -21.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@16 | pe_core_b16@8 | +0.9 | - | 11 / 8 | 0.648 (0.648) | - (-) |
| pe_core_b16@16 | pe_core_b16@4 | +7.8 | - | 36 / 9 | <1e-4 (0.000329) | - (-) |
| pe_core_b16@16 | pe_core_b16@2 | +12.5 | - | 53 / 10 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@16 | pe_core_b16@1 | +17.7 | - | 71 / 10 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@8 | pe_core_b16@4 | +7.0 | - | 32 / 8 | 0.000182 (0.000729) | - (-) |
| pe_core_b16@8 | pe_core_b16@2 | +11.6 | - | 49 / 9 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@8 | pe_core_b16@1 | +16.9 | - | 67 / 9 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16@4 | pe_core_b16@2 | +4.7 | - | 20 / 4 | 0.00154 (0.00463) | - (-) |
| pe_core_b16@4 | pe_core_b16@1 | +9.9 | - | 48 / 14 | <1e-4 (0.000105) | - (-) |
| pe_core_b16@2 | pe_core_b16@1 | +5.2 | - | 36 / 18 | 0.0198 (0.0397) | - (-) |

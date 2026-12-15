# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:10+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_l14@16 (R1 29.94, 26.248 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 29.94 | 21.539 | +0.0 [-2.6, +2.6] | -0.6 [-2.4, +1.2] | 11 / 11 | 1 (1) | +0.00 | 1.00 [0.39, 2.54] | -2.3 | equivalent |
| pe_core_l14@4 | 20.93 | 33.734 | -9.0 [-12.8, -5.5] | -10.2 [-13.3, -7.3] | 6 / 37 | <1e-4 (<1e-4) | -0.21 | 0.16 [0.06, 0.39] | -12.2 | not shown |
| pe_core_l14@2 | 17.44 | 41.176 | -12.5 [-16.6, -8.4] | -14.5 [-18.1, -11.0] | 8 / 51 | <1e-4 (<1e-4) | -0.30 | 0.16 [0.06, 0.33] | -16.0 | not shown |
| pe_core_l14@1 | 12.79 | 25.13 | -17.2 [-21.8, -12.5] | -17.9 [-21.9, -14.2] | 10 / 69 | <1e-4 (<1e-4) | -0.43 | 0.14 [0.07, 0.28] | -21.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@16 | pe_core_l14@8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_l14@16 | pe_core_l14@4 | +9.0 | - | 37 / 6 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@16 | pe_core_l14@2 | +12.5 | - | 51 / 8 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@16 | pe_core_l14@1 | +17.2 | - | 69 / 10 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@4 | +9.0 | - | 34 / 3 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@2 | +12.5 | - | 49 / 6 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@8 | pe_core_l14@1 | +17.2 | - | 70 / 11 | <1e-4 (<1e-4) | - (-) |
| pe_core_l14@4 | pe_core_l14@2 | +3.5 | - | 16 / 4 | 0.0118 (0.0355) | - (-) |
| pe_core_l14@4 | pe_core_l14@1 | +8.1 | - | 48 / 20 | 0.000914 (0.00366) | - (-) |
| pe_core_l14@2 | pe_core_l14@1 | +4.7 | - | 41 / 25 | 0.064 (0.128) | - (-) |

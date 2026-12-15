# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_l14@16 (R1 3.30, 26.248 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 3.08 | 21.539 | -0.2 [-1.1, +0.7] | -0.1 [-0.9, +0.6] | 2 / 3 | 1 (1) | -0.01 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| pe_core_l14@4 * | 2.42 | 33.734 | -0.9 [-2.4, +0.7] | -1.4 [-2.9, -0.0] | 5 / 9 | 0.424 (0.848) | -0.05 | 0.56 [0.15, 1.85] | -2.2 | equivalent |
| pe_core_l14@1 * | 1.76 | 25.13 | -1.5 [-3.5, +0.2] | -2.4 [-4.2, -0.8] | 6 / 13 | 0.167 (0.501) | -0.10 | 0.46 [0.14, 1.30] | -3.1 | equivalent |
| pe_core_l14@2 * | 1.76 | 41.176 | -1.5 [-3.3, +0.0] | -2.6 [-4.3, -1.1] | 4 / 11 | 0.118 (0.474) | -0.10 | 0.36 [0.08, 1.23] | -2.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8, pe_core_l14@4, pe_core_l14@1, pe_core_l14@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@16 | pe_core_l14@8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@16 | pe_core_l14@4 | +0.9 | - | 9 / 5 | 0.424 (1) | - (-) |
| pe_core_l14@16 | pe_core_l14@1 | +1.5 | - | 13 / 6 | 0.167 (1) | - (-) |
| pe_core_l14@16 | pe_core_l14@2 | +1.5 | - | 11 / 4 | 0.118 (1) | - (-) |
| pe_core_l14@8 | pe_core_l14@4 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| pe_core_l14@8 | pe_core_l14@1 | +1.3 | - | 11 / 5 | 0.21 (1) | - (-) |
| pe_core_l14@8 | pe_core_l14@2 | +1.3 | - | 10 / 4 | 0.18 (1) | - (-) |
| pe_core_l14@4 | pe_core_l14@1 | +0.7 | - | 9 / 6 | 0.607 (1) | - (-) |
| pe_core_l14@4 | pe_core_l14@2 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| pe_core_l14@1 | pe_core_l14@2 | +0.0 | - | 7 / 7 | 1 (1) | - (-) |

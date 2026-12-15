# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 29.94, 21.539 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@diverse_16 * | 30.23 | 21.321 | +0.3 [-2.3, +2.6] | +0.3 [-1.4, +1.9] | 10 / 9 | 1 (1) | +0.01 | 1.11 [0.41, 3.09] | -1.7 | equivalent |
| pe_core_l14@uniform_16 * | 29.94 | 26.248 | +0.0 [-2.6, +2.6] | +0.6 [-1.2, +2.4] | 11 / 11 | 1 (1) | +0.00 | 1.00 [0.39, 2.54] | -2.3 | equivalent |
| pe_core_l14@quality_16 * | 29.94 | 21.649 | +0.0 [-2.9, +2.9] | -0.2 [-2.3, +1.8] | 14 / 14 | 1 (1) | +0.00 | 1.00 [0.44, 2.26] | -2.6 | equivalent |
| pe_core_l14@diverse_8 * | 27.91 | 21.487 | -2.0 [-4.7, +0.6] | -2.0 [-3.8, -0.3] | 7 / 14 | 0.189 (0.757) | -0.04 | 0.50 [0.17, 1.32] | -4.4 | equivalent |
| pe_core_l14@quality_8 * | 26.45 | 30.722 | -3.5 [-6.4, -0.6] | -2.7 [-4.7, -0.8] | 7 / 19 | 0.029 (0.145) | -0.08 | 0.37 [0.13, 0.92] | -5.8 | not shown |
| pe_core_l14@quality_4 | 22.97 | 21.688 | -7.0 [-10.5, -3.5] | -5.6 [-8.1, -3.1] | 9 / 33 | 0.000272 (0.00163) | -0.16 | 0.27 [0.11, 0.58] | -9.9 | not shown |
| pe_core_l14@diverse_4 | 21.51 | 21.613 | -8.4 [-12.2, -4.9] | -8.6 [-11.5, -5.8] | 7 / 36 | <1e-4 (<1e-4) | -0.19 | 0.19 [0.07, 0.44] | -11.3 | not shown |
| pe_core_l14@uniform_4 | 20.93 | 33.734 | -9.0 [-12.5, -5.8] | -9.6 [-12.5, -6.9] | 3 / 34 | <1e-4 (<1e-4) | -0.21 | 0.09 [0.02, 0.28] | -11.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@diverse_16, pe_core_l14@uniform_16, pe_core_l14@quality_16, pe_core_l14@diverse_8, pe_core_l14@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@diverse_16 | pe_core_l14@uniform_16 | +0.3 | - | 9 / 8 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_8 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_16 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@diverse_8 | +2.3 | - | 13 / 5 | 0.0963 (0.963) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@uniform_8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_8 | +2.0 | - | 17 / 10 | 0.248 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_16 | +0.0 | - | 14 / 14 | 1 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_8 | +2.0 | - | 14 / 7 | 0.189 (1) | - (-) |
| pe_core_l14@quality_16 | pe_core_l14@diverse_8 | +2.0 | - | 20 / 13 | 0.296 (1) | - (-) |

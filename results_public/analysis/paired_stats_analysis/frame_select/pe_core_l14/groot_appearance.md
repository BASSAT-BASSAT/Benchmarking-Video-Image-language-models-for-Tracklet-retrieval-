# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:32+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 25.87, 21.539 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 * | 25.87 | 26.248 | +0.0 [-2.9, +2.6] | +1.0 [-0.9, +3.0] | 12 / 12 | 1 (1) | +0.00 | 1.00 [0.41, 2.43] | -2.3 | equivalent |
| pe_core_l14@diverse_16 * | 25.29 | 21.321 | -0.6 [-3.2, +2.0] | +0.9 [-1.0, +2.8] | 10 / 12 | 0.832 (1) | -0.01 | 0.83 [0.32, 2.10] | -2.9 | equivalent |
| pe_core_l14@quality_16 * | 25.29 | 21.649 | -0.6 [-3.5, +2.3] | +0.4 [-1.8, +2.4] | 12 / 14 | 0.845 (1) | -0.01 | 0.86 [0.36, 2.00] | -2.9 | equivalent |
| pe_core_l14@diverse_8 * | 25.00 | 21.487 | -0.9 [-3.8, +2.0] | -0.3 [-2.3, +1.8] | 12 / 15 | 0.701 (1) | -0.02 | 0.80 [0.34, 1.83] | -3.5 | equivalent |
| pe_core_l14@quality_8 * | 23.55 | 30.722 | -2.3 [-5.5, +0.9] | -1.9 [-4.2, +0.3] | 11 / 19 | 0.2 (1) | -0.05 | 0.58 [0.25, 1.28] | -4.9 | equivalent |
| pe_core_l14@diverse_4 | 19.77 | 21.613 | -6.1 [-9.9, -2.6] | -7.3 [-10.3, -4.4] | 11 / 32 | 0.00191 (0.0115) | -0.15 | 0.34 [0.16, 0.70] | -9.3 | not shown |
| pe_core_l14@quality_4 | 19.48 | 21.688 | -6.4 [-10.2, -2.6] | -5.7 [-8.4, -2.9] | 11 / 33 | 0.00126 (0.00882) | -0.15 | 0.33 [0.15, 0.68] | -9.6 | not shown |
| pe_core_l14@uniform_4 | 16.86 | 33.734 | -9.0 [-12.8, -5.5] | -9.1 [-12.1, -6.2] | 6 / 37 | <1e-4 (<1e-4) | -0.22 | 0.16 [0.06, 0.39] | -12.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@uniform_16, pe_core_l14@diverse_16, pe_core_l14@quality_16, pe_core_l14@diverse_8, pe_core_l14@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 | pe_core_l14@uniform_8 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_16 | +0.6 | - | 13 / 11 | 0.839 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_8 | +0.9 | - | 18 / 15 | 0.728 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_16 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_16 | +0.6 | - | 14 / 12 | 0.845 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_8 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_16 | +0.0 | - | 10 / 10 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@diverse_8 | +0.3 | - | 17 / 16 | 1 (1) | - (-) |
| pe_core_l14@quality_16 | pe_core_l14@diverse_8 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |

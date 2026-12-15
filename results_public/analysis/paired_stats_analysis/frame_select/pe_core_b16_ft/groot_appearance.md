# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:15+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 27.03, 3.34 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_16 * | 28.20 | 3.133 | +1.2 [-1.7, +4.1] | +1.1 [-0.9, +3.0] | 15 / 11 | 0.557 (1) | +0.03 | 1.36 [0.59, 3.28] | -1.2 | equivalent |
| pe_core_b16_ft@diverse_16 * | 27.62 | 3.479 | +0.6 [-2.0, +3.5] | +0.1 [-1.8, +2.0] | 13 / 11 | 0.839 (1) | +0.01 | 1.18 [0.49, 2.91] | -1.7 | equivalent |
| pe_core_b16_ft@quality_8 * | 27.03 | 4.009 | +0.0 [-3.5, +3.5] | -0.9 [-3.3, +1.5] | 18 / 18 | 1 (1) | +0.00 | 1.00 [0.49, 2.04] | -2.9 | equivalent |
| pe_core_b16_ft@diverse_8 * | 26.74 | 3.238 | -0.3 [-3.5, +2.9] | -0.2 [-2.3, +1.9] | 15 / 16 | 1 (1) | -0.01 | 0.94 [0.43, 2.02] | -2.9 | equivalent |
| pe_core_b16_ft@quality_16 * | 26.45 | 3.767 | -0.6 [-3.8, +2.6] | -0.7 [-2.8, +1.3] | 14 / 16 | 0.856 (1) | -0.01 | 0.88 [0.40, 1.91] | -3.2 | equivalent |
| pe_core_b16_ft@quality_4 * | 25.29 | 5.674 | -1.7 [-5.5, +2.0] | -3.0 [-5.9, -0.1] | 19 / 25 | 0.451 (1) | -0.04 | 0.76 [0.40, 1.44] | -4.9 | equivalent |
| pe_core_b16_ft@diverse_4 * | 23.84 | 3.544 | -3.2 [-6.7, +0.6] | -4.8 [-7.7, -1.9] | 15 / 26 | 0.117 (0.821) | -0.07 | 0.58 [0.28, 1.13] | -6.1 | not shown |
| pe_core_b16_ft@uniform_4 * | 22.09 | 4.789 | -4.9 [-8.7, -1.2] | -6.5 [-9.5, -3.5] | 13 / 30 | 0.0137 (0.11) | -0.11 | 0.43 [0.21, 0.86] | -8.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@uniform_16, pe_core_b16_ft@diverse_16, pe_core_b16_ft@quality_8, pe_core_b16_ft@diverse_8, pe_core_b16_ft@quality_16, pe_core_b16_ft@quality_4, pe_core_b16_ft@diverse_4, pe_core_b16_ft@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_16 | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@uniform_8 | +1.2 | - | 15 / 11 | 0.557 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_8 | +1.5 | - | 17 / 12 | 0.458 (1) | - (-) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@uniform_8 | +0.6 | - | 13 / 11 | 0.839 (1) | - (-) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@quality_8 | +0.6 | - | 13 / 11 | 0.839 (1) | - (-) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@diverse_8 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_8 | +0.0 | - | 18 / 18 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_8 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| pe_core_b16_ft@quality_8 | pe_core_b16_ft@diverse_8 | +0.3 | - | 19 / 18 | 1 (1) | - (-) |

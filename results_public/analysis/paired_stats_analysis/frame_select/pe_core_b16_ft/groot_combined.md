# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 31.10, 3.34 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@quality_16 * | 30.52 | 3.767 | -0.6 [-4.1, +2.9] | -1.1 [-3.6, +1.3] | 17 / 19 | 0.868 (1) | -0.01 | 0.89 [0.44, 1.82] | -3.5 | equivalent |
| pe_core_b16_ft@uniform_16 * | 29.94 | 3.133 | -1.2 [-4.1, +1.7] | -0.4 [-2.4, +1.6] | 12 / 16 | 0.572 (1) | -0.03 | 0.75 [0.32, 1.69] | -3.8 | equivalent |
| pe_core_b16_ft@diverse_16 * | 29.36 | 3.479 | -1.7 [-4.9, +1.7] | -1.0 [-3.1, +1.3] | 14 / 20 | 0.392 (1) | -0.04 | 0.70 [0.33, 1.46] | -4.7 | equivalent |
| pe_core_b16_ft@diverse_8 * | 29.36 | 3.238 | -1.7 [-4.7, +1.2] | -1.4 [-3.4, +0.6] | 10 / 16 | 0.327 (1) | -0.04 | 0.62 [0.25, 1.46] | -4.1 | equivalent |
| pe_core_b16_ft@quality_8 * | 29.07 | 4.009 | -2.0 [-5.5, +1.5] | -2.4 [-4.8, +0.1] | 16 / 23 | 0.337 (1) | -0.04 | 0.70 [0.34, 1.38] | -4.9 | equivalent |
| pe_core_b16_ft@diverse_4 * | 25.58 | 3.544 | -5.5 [-9.6, -1.5] | -7.7 [-10.8, -4.7] | 15 / 34 | 0.0094 (0.0658) | -0.12 | 0.44 [0.22, 0.83] | -8.7 | not shown |
| pe_core_b16_ft@quality_4 * | 25.29 | 5.674 | -5.8 [-10.2, -1.5] | -6.3 [-9.4, -3.1] | 19 / 39 | 0.0119 (0.0716) | -0.13 | 0.49 [0.27, 0.86] | -9.3 | not shown |
| pe_core_b16_ft@uniform_4 | 22.97 | 4.789 | -8.1 [-11.9, -4.4] | -9.8 [-12.8, -6.7] | 10 / 38 | <1e-4 (0.000494) | -0.18 | 0.26 [0.12, 0.54] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@quality_16, pe_core_b16_ft@uniform_16, pe_core_b16_ft@diverse_16, pe_core_b16_ft@diverse_8, pe_core_b16_ft@quality_8, pe_core_b16_ft@diverse_4, pe_core_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_16 | +0.6 | - | 19 / 17 | 0.868 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +1.2 | - | 16 / 12 | 0.572 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_16 | +1.7 | - | 20 / 14 | 0.392 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_8 | +1.7 | - | 16 / 10 | 0.327 (1) | - (-) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@uniform_16 | +0.6 | - | 18 / 16 | 0.864 (1) | - (-) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@diverse_16 | +1.2 | - | 15 / 11 | 0.557 (1) | - (-) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@diverse_8 | +1.2 | - | 20 / 16 | 0.618 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_16 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_8 | +0.6 | - | 15 / 13 | 0.851 (1) | - (-) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@diverse_8 | +0.0 | - | 15 / 15 | 1 (1) | - (-) |

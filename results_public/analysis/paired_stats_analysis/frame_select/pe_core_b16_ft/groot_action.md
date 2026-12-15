# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:12+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 2.42, 3.34 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_16 * | 2.20 | 3.133 | -0.2 [-1.3, +0.9] | -0.0 [-1.0, +1.0] | 3 / 4 | 1 (1) | -0.01 | 0.75 [0.11, 4.43] | -1.1 | equivalent |
| pe_core_b16_ft@quality_8 * | 2.20 | 4.009 | -0.2 [-1.1, +0.7] | -0.3 [-1.3, +0.5] | 2 / 3 | 1 (1) | -0.01 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| pe_core_b16_ft@quality_4 * | 2.20 | 5.674 | -0.2 [-1.5, +1.1] | -0.5 [-1.7, +0.7] | 4 / 5 | 1 (1) | -0.01 | 0.80 [0.16, 3.72] | -1.3 | equivalent |
| pe_core_b16_ft@diverse_16 * | 1.98 | 3.479 | -0.4 [-1.8, +0.9] | -0.2 [-1.2, +0.9] | 3 / 5 | 0.727 (1) | -0.03 | 0.60 [0.09, 3.08] | -1.5 | equivalent |
| pe_core_b16_ft@quality_16 * | 1.98 | 3.767 | -0.4 [-1.3, +0.4] | -0.4 [-1.3, +0.5] | 1 / 3 | 0.625 (1) | -0.03 | 0.33 [0.01, 4.15] | -1.1 | equivalent |
| pe_core_b16_ft@diverse_4 * | 1.98 | 3.544 | -0.4 [-1.8, +0.9] | -0.7 [-1.9, +0.6] | 4 / 6 | 0.754 (1) | -0.03 | 0.67 [0.14, 2.81] | -1.5 | equivalent |
| pe_core_b16_ft@diverse_8 * | 1.76 | 3.238 | -0.7 [-1.8, +0.2] | -0.4 [-1.2, +0.4] | 1 / 4 | 0.375 (1) | -0.05 | 0.25 [0.01, 2.53] | -1.5 | equivalent |
| pe_core_b16_ft@uniform_4 * | 1.76 | 4.789 | -0.7 [-2.2, +0.7] | -1.4 [-2.7, -0.1] | 4 / 7 | 0.549 (1) | -0.05 | 0.57 [0.12, 2.25] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@uniform_16, pe_core_b16_ft@quality_8, pe_core_b16_ft@quality_4, pe_core_b16_ft@diverse_16, pe_core_b16_ft@quality_16, pe_core_b16_ft@diverse_4, pe_core_b16_ft@diverse_8, pe_core_b16_ft@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_8 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_4 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_b16_ft@quality_8 | pe_core_b16_ft@quality_4 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |
| pe_core_b16_ft@quality_8 | pe_core_b16_ft@diverse_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_b16_ft@quality_4 | pe_core_b16_ft@diverse_16 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |

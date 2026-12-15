# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:54+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 23.26, 3.241 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@diverse_16 * | 24.71 | 3.267 | +1.5 [-1.5, +4.4] | +0.9 [-0.9, +2.6] | 15 / 10 | 0.424 (1) | +0.03 | 1.50 [0.63, 3.73] | -0.9 | equivalent |
| pe_core_b16@diverse_8 * | 24.42 | 3.252 | +1.2 [-1.5, +3.8] | +0.7 [-1.1, +2.4] | 13 / 9 | 0.523 (1) | +0.03 | 1.44 [0.57, 3.83] | -1.2 | equivalent |
| pe_core_b16@quality_8 * | 24.42 | 8.819 | +1.2 [-2.0, +4.7] | -0.2 [-2.4, +2.1] | 19 / 15 | 0.608 (1) | +0.03 | 1.27 [0.61, 2.68] | -1.7 | equivalent |
| pe_core_b16@uniform_16 * | 24.13 | 6.156 | +0.9 [-1.7, +3.8] | +0.9 [-0.9, +2.9] | 14 / 11 | 0.69 (1) | +0.02 | 1.27 [0.54, 3.10] | -1.5 | equivalent |
| pe_core_b16@quality_16 * | 23.55 | 3.579 | +0.3 [-3.2, +3.8] | -0.2 [-2.6, +2.3] | 20 / 19 | 1 (1) | +0.01 | 1.05 [0.53, 2.08] | -2.6 | equivalent |
| pe_core_b16@quality_4 * | 18.90 | 5.165 | -4.4 [-8.1, -0.6] | -4.9 [-7.5, -2.3] | 13 / 28 | 0.0275 (0.193) | -0.11 | 0.46 [0.22, 0.93] | -7.6 | not shown |
| pe_core_b16@diverse_4 * | 18.60 | 3.644 | -4.7 [-8.7, -0.6] | -6.5 [-9.7, -3.4] | 18 / 34 | 0.0365 (0.219) | -0.11 | 0.53 [0.28, 0.96] | -8.1 | not shown |
| pe_core_b16@uniform_4 * | 17.73 | 12.272 | -5.5 [-9.6, -1.5] | -7.1 [-10.3, -3.9] | 18 / 37 | 0.0145 (0.116) | -0.14 | 0.49 [0.26, 0.88] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@diverse_16, pe_core_b16@diverse_8, pe_core_b16@quality_8, pe_core_b16@uniform_16, pe_core_b16@quality_16, pe_core_b16@quality_4, pe_core_b16@diverse_4, pe_core_b16@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@diverse_16 | pe_core_b16@diverse_8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_8 | +0.3 | - | 15 / 14 | 1 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_16 | +0.6 | - | 10 / 8 | 0.815 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_16 | +1.2 | - | 16 / 12 | 0.572 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@quality_8 | +0.0 | - | 15 / 15 | 1 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@uniform_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@quality_16 | +0.9 | - | 18 / 15 | 0.728 (1) | - (-) |
| pe_core_b16@quality_8 | pe_core_b16@uniform_16 | +0.3 | - | 13 / 12 | 1 (1) | - (-) |
| pe_core_b16@quality_8 | pe_core_b16@quality_16 | +0.9 | - | 11 / 8 | 0.648 (1) | - (-) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_16 | +0.6 | - | 14 / 12 | 0.845 (1) | - (-) |

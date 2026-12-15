# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:53+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 15.70, 4.888 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@diverse_16 * | 16.57 | 5.41 | +0.9 [-1.5, +3.2] | +0.9 [-0.9, +2.6] | 10 / 7 | 0.629 (1) | +0.02 | 1.43 [0.49, 4.42] | -1.2 | equivalent |
| pe_core_s16@quality_16 * | 16.28 | 5.67 | +0.6 [-2.0, +3.5] | +1.3 [-0.7, +3.3] | 13 / 11 | 0.839 (1) | +0.02 | 1.18 [0.49, 2.91] | -1.7 | equivalent |
| pe_core_s16@quality_4 * | 15.99 | 7.075 | +0.3 [-2.9, +3.5] | -1.4 [-3.7, +1.0] | 15 / 14 | 1 (1) | +0.01 | 1.07 [0.48, 2.40] | -2.3 | equivalent |
| pe_core_s16@uniform_16 * | 15.70 | 8.224 | +0.0 [-2.3, +2.3] | +1.2 [-0.3, +2.9] | 8 / 8 | 1 (1) | +0.00 | 1.00 [0.33, 3.06] | -1.7 | equivalent |
| pe_core_s16@diverse_8 * | 15.41 | 5.368 | -0.3 [-2.3, +1.7] | -0.8 [-2.3, +0.6] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -2.0 | equivalent |
| pe_core_s16@quality_8 * | 15.12 | 10.533 | -0.6 [-3.2, +2.0] | +0.2 [-1.8, +2.3] | 10 / 12 | 0.832 (1) | -0.02 | 0.83 [0.32, 2.10] | -2.9 | equivalent |
| pe_core_s16@uniform_4 * | 11.63 | 13.642 | -4.1 [-7.6, -0.6] | -5.2 [-7.9, -2.5] | 13 / 27 | 0.0385 (0.269) | -0.12 | 0.48 [0.23, 0.97] | -7.0 | not shown |
| pe_core_s16@diverse_4 * | 11.34 | 5.796 | -4.4 [-7.6, -1.2] | -5.8 [-8.3, -3.3] | 10 / 25 | 0.0167 (0.133) | -0.13 | 0.40 [0.17, 0.86] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@diverse_16, pe_core_s16@quality_16, pe_core_s16@quality_4, pe_core_s16@uniform_16, pe_core_s16@diverse_8, pe_core_s16@quality_8, pe_core_s16@uniform_4, pe_core_s16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@diverse_16 | pe_core_s16@quality_16 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@quality_4 | +0.6 | - | 18 / 16 | 0.864 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@uniform_16 | +0.9 | - | 8 / 5 | 0.581 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@uniform_8 | +0.9 | - | 10 / 7 | 0.629 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@quality_4 | +0.3 | - | 13 / 12 | 1 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@uniform_16 | +0.6 | - | 10 / 8 | 0.815 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@uniform_8 | +0.6 | - | 13 / 11 | 0.839 (1) | - (-) |
| pe_core_s16@quality_4 | pe_core_s16@uniform_16 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| pe_core_s16@quality_4 | pe_core_s16@uniform_8 | +0.3 | - | 15 / 14 | 1 (1) | - (-) |
| pe_core_s16@uniform_16 | pe_core_s16@uniform_8 | +0.0 | - | 8 / 8 | 1 (1) | - (-) |

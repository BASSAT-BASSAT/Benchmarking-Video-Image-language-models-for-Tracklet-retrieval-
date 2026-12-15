# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:58+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 15.12, 4.888 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@quality_16 * | 15.12 | 5.67 | +0.0 [-2.9, +2.9] | -0.2 [-2.2, +1.8] | 12 / 12 | 1 (1) | +0.00 | 1.00 [0.41, 2.43] | -2.3 | equivalent |
| pe_core_s16@diverse_16 * | 15.12 | 5.41 | +0.0 [-2.3, +2.3] | -0.3 [-2.0, +1.4] | 8 / 8 | 1 (1) | +0.00 | 1.00 [0.33, 3.06] | -2.0 | equivalent |
| pe_core_s16@uniform_16 * | 14.83 | 8.224 | -0.3 [-2.3, +1.7] | +0.0 [-1.4, +1.5] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -2.0 | equivalent |
| pe_core_s16@quality_8 * | 13.95 | 10.533 | -1.2 [-4.1, +1.7] | -0.7 [-2.5, +1.1] | 10 / 14 | 0.541 (1) | -0.03 | 0.71 [0.28, 1.73] | -3.5 | equivalent |
| pe_core_s16@diverse_8 * | 13.08 | 5.368 | -2.0 [-4.1, +0.0] | -2.1 [-3.6, -0.7] | 3 / 10 | 0.0923 (0.461) | -0.06 | 0.30 [0.05, 1.17] | -3.8 | equivalent |
| pe_core_s16@quality_4 * | 11.05 | 7.075 | -4.1 [-7.0, -1.2] | -4.1 [-6.5, -1.8] | 6 / 20 | 0.00936 (0.0561) | -0.12 | 0.30 [0.10, 0.77] | -6.4 | not shown |
| pe_core_s16@diverse_4 | 9.59 | 5.796 | -5.5 [-8.7, -2.3] | -6.9 [-9.5, -4.4] | 7 / 26 | 0.00132 (0.00923) | -0.17 | 0.27 [0.10, 0.64] | -8.1 | not shown |
| pe_core_s16@uniform_4 | 9.01 | 13.642 | -6.1 [-9.6, -2.6] | -7.1 [-9.9, -4.4] | 8 / 29 | 0.000753 (0.00602) | -0.19 | 0.28 [0.11, 0.62] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@quality_16, pe_core_s16@diverse_16, pe_core_s16@uniform_16, pe_core_s16@quality_8, pe_core_s16@diverse_8, pe_core_s16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@uniform_8 | pe_core_s16@quality_16 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_16 | +0.0 | - | 8 / 8 | 1 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@uniform_16 | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@quality_8 | +1.2 | - | 14 / 10 | 0.541 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@diverse_16 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@uniform_16 | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@quality_16 | pe_core_s16@quality_8 | +1.2 | - | 10 / 6 | 0.454 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@uniform_16 | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@quality_8 | +1.2 | - | 13 / 9 | 0.523 (1) | - (-) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_8 | +0.9 | - | 8 / 5 | 0.581 (1) | - (-) |

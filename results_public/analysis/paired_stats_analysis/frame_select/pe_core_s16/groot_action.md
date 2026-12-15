# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:50+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 1.54, 4.888 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@diverse_4 * | 1.98 | 5.796 | +0.4 [-0.7, +1.8] | +0.2 [-0.9, +1.3] | 5 / 3 | 0.727 (1) | +0.03 | 1.67 [0.32, 10.73] | -0.7 | equivalent |
| pe_core_s16@diverse_16 * | 1.54 | 5.41 | +0.0 [+0.0, +0.0] | -0.2 [-0.5, +0.2] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@quality_8 * | 1.32 | 10.533 | -0.2 [-1.1, +0.4] | -0.3 [-1.0, +0.4] | 1 / 2 | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -0.9 | equivalent |
| pe_core_s16@uniform_4 * | 1.32 | 13.642 | -0.2 [-1.5, +1.1] | -0.3 [-1.5, +0.9] | 4 / 5 | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -1.3 | equivalent |
| pe_core_s16@uniform_16 * | 1.32 | 8.224 | -0.2 [-0.7, +0.0] | -0.4 [-1.0, +0.1] | 0 / 1 | 1 (1) | -0.02 | 0.33 [0.00, 39.00] | -0.7 | equivalent |
| pe_core_s16@diverse_8 * | 1.10 | 5.368 | -0.4 [-1.1, +0.0] | -0.3 [-1.0, +0.3] | 0 / 2 | 0.5 (1) | -0.04 | 0.20 [0.00, 5.32] | -1.1 | equivalent |
| pe_core_s16@quality_16 * | 1.10 | 5.67 | -0.4 [-1.1, +0.0] | -0.5 [-1.2, +0.0] | 0 / 2 | 0.5 (1) | -0.04 | 0.20 [0.00, 5.32] | -1.1 | equivalent |
| pe_core_s16@quality_4 * | 1.10 | 7.075 | -0.4 [-1.5, +0.7] | -0.7 [-1.8, +0.3] | 2 / 4 | 0.688 (1) | -0.04 | 0.50 [0.05, 3.49] | -1.3 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@diverse_4, pe_core_s16@diverse_16, pe_core_s16@quality_8, pe_core_s16@uniform_4, pe_core_s16@uniform_16, pe_core_s16@diverse_8, pe_core_s16@quality_16, pe_core_s16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@diverse_4 | pe_core_s16@uniform_8 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_s16@diverse_4 | pe_core_s16@diverse_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_s16@diverse_4 | pe_core_s16@quality_8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| pe_core_s16@diverse_4 | pe_core_s16@uniform_4 | +0.7 | - | 3 / 0 | 0.25 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_16 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@quality_8 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| pe_core_s16@uniform_8 | pe_core_s16@uniform_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@quality_8 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| pe_core_s16@diverse_16 | pe_core_s16@uniform_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_s16@quality_8 | pe_core_s16@uniform_4 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |

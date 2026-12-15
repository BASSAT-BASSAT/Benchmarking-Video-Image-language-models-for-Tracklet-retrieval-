# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 3.08, 21.539 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@quality_4 * | 3.52 | 21.688 | +0.4 [-0.9, +1.8] | -0.3 [-1.5, +0.9] | 5 / 3 | 0.727 (1) | +0.02 | 1.67 [0.32, 10.73] | -0.7 | equivalent |
| pe_core_l14@uniform_16 * | 3.30 | 26.248 | +0.2 [-0.7, +1.1] | +0.1 [-0.6, +0.9] | 3 / 2 | 1 (1) | +0.01 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| pe_core_l14@diverse_16 * | 3.30 | 21.321 | +0.2 [-0.7, +1.1] | +0.1 [-0.7, +0.9] | 3 / 2 | 1 (1) | +0.01 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| pe_core_l14@quality_16 * | 3.08 | 21.649 | +0.0 [-0.9, +0.9] | -0.2 [-1.0, +0.6] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| pe_core_l14@diverse_8 * | 3.08 | 21.487 | +0.0 [-0.7, +0.7] | -0.3 [-0.8, +0.3] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| pe_core_l14@quality_8 * | 2.86 | 30.722 | -0.2 [-1.3, +0.7] | -0.5 [-1.4, +0.4] | 2 / 3 | 1 (1) | -0.01 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| pe_core_l14@diverse_4 * | 2.42 | 21.613 | -0.7 [-2.0, +0.7] | -0.9 [-2.0, +0.1] | 3 / 6 | 0.508 (1) | -0.04 | 0.50 [0.08, 2.34] | -1.8 | equivalent |
| pe_core_l14@uniform_4 * | 2.42 | 33.734 | -0.7 [-2.2, +0.7] | -1.3 [-2.6, -0.1] | 4 / 7 | 0.549 (1) | -0.04 | 0.57 [0.12, 2.25] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@quality_4, pe_core_l14@uniform_16, pe_core_l14@diverse_16, pe_core_l14@quality_16, pe_core_l14@diverse_8, pe_core_l14@quality_8, pe_core_l14@diverse_4, pe_core_l14@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@quality_4 | pe_core_l14@uniform_16 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |
| pe_core_l14@quality_4 | pe_core_l14@diverse_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_l14@quality_4 | pe_core_l14@uniform_8 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_l14@quality_4 | pe_core_l14@quality_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@uniform_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_16 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |

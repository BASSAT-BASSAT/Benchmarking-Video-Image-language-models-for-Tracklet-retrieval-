# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:53+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 2.42, 3.241 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@diverse_8 * | 2.42 | 3.252 | +0.0 [-0.9, +0.9] | -0.1 [-0.9, +0.6] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| pe_core_b16@quality_4 * | 2.20 | 5.165 | -0.2 [-1.5, +1.1] | -0.8 [-2.0, +0.3] | 4 / 5 | 1 (1) | -0.01 | 0.80 [0.16, 3.72] | -1.3 | equivalent |
| pe_core_b16@quality_16 * | 1.98 | 3.579 | -0.4 [-1.1, +0.0] | -0.6 [-1.4, +0.0] | 0 / 2 | 0.5 (1) | -0.03 | 0.20 [0.00, 5.32] | -1.1 | equivalent |
| pe_core_b16@diverse_16 * | 1.76 | 3.267 | -0.7 [-1.5, +0.0] | -0.5 [-1.3, +0.1] | 0 / 3 | 0.25 (1) | -0.05 | 0.14 [0.00, 2.42] | -1.3 | equivalent |
| pe_core_b16@uniform_16 * | 1.54 | 6.156 | -0.9 [-1.8, -0.2] | -1.0 [-1.9, -0.2] | 0 / 4 | 0.125 (0.766) | -0.06 | 0.11 [0.00, 1.51] | -1.5 | equivalent |
| pe_core_b16@quality_8 * | 1.32 | 8.819 | -1.1 [-2.2, +0.0] | -0.9 [-1.9, -0.1] | 1 / 6 | 0.125 (0.766) | -0.08 | 0.17 [0.00, 1.37] | -2.0 | equivalent |
| pe_core_b16@uniform_4 * | 1.10 | 12.272 | -1.3 [-2.6, +0.0] | -1.8 [-3.2, -0.5] | 2 / 8 | 0.109 (0.766) | -0.10 | 0.25 [0.03, 1.25] | -2.4 | equivalent |
| pe_core_b16@diverse_4 * | 0.88 | 3.644 | -1.5 [-2.9, -0.4] | -1.7 [-2.9, -0.6] | 1 / 8 | 0.0391 (0.312) | -0.12 | 0.12 [0.00, 0.93] | -2.6 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@diverse_8, pe_core_b16@quality_4, pe_core_b16@quality_16, pe_core_b16@diverse_16, pe_core_b16@uniform_16, pe_core_b16@quality_8, pe_core_b16@uniform_4, pe_core_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@uniform_8 | pe_core_b16@diverse_8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| pe_core_b16@uniform_8 | pe_core_b16@quality_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_b16@uniform_8 | pe_core_b16@quality_16 | +0.4 | - | 2 / 0 | 0.5 (1) | - (-) |
| pe_core_b16@uniform_8 | pe_core_b16@diverse_16 | +0.7 | - | 3 / 0 | 0.25 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@quality_4 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@quality_16 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| pe_core_b16@diverse_8 | pe_core_b16@diverse_16 | +0.7 | - | 3 / 0 | 0.25 (1) | - (-) |
| pe_core_b16@quality_4 | pe_core_b16@quality_16 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| pe_core_b16@quality_4 | pe_core_b16@diverse_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| pe_core_b16@quality_16 | pe_core_b16@diverse_16 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |

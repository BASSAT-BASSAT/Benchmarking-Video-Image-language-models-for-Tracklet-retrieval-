# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:55+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 26.16, 3.241 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@diverse_16 * | 27.91 | 3.267 | +1.7 [-0.6, +4.1] | +1.4 [-0.2, +3.0] | 11 / 5 | 0.21 (1) | +0.04 | 2.20 [0.70, 8.08] | +0.0 | equivalent |
| pe_core_b16@uniform_16 * | 27.03 | 6.156 | +0.9 [-1.5, +3.5] | +1.7 [+0.1, +3.2] | 11 / 8 | 0.648 (1) | +0.02 | 1.38 [0.50, 3.94] | -1.2 | equivalent |
| pe_core_b16@quality_16 * | 26.74 | 3.579 | +0.6 [-2.0, +3.5] | +0.5 [-1.5, +2.5] | 13 / 11 | 0.839 (1) | +0.01 | 1.18 [0.49, 2.91] | -1.7 | equivalent |
| pe_core_b16@quality_8 * | 26.74 | 8.819 | +0.6 [-2.6, +3.8] | +0.1 [-2.0, +2.2] | 17 / 15 | 0.86 (1) | +0.01 | 1.13 [0.53, 2.44] | -2.0 | equivalent |
| pe_core_b16@diverse_8 * | 26.74 | 3.252 | +0.6 [-2.3, +3.5] | -0.5 [-2.5, +1.5] | 14 / 12 | 0.845 (1) | +0.01 | 1.17 [0.50, 2.76] | -2.0 | equivalent |
| pe_core_b16@quality_4 * | 22.67 | 5.165 | -3.5 [-7.3, +0.3] | -4.0 [-6.6, -1.4] | 15 / 27 | 0.0884 (0.531) | -0.08 | 0.56 [0.27, 1.08] | -6.7 | not shown |
| pe_core_b16@diverse_4 | 20.06 | 3.644 | -6.1 [-9.6, -2.6] | -7.7 [-10.4, -5.0] | 10 / 31 | 0.00145 (0.0102) | -0.15 | 0.32 [0.14, 0.68] | -9.0 | not shown |
| pe_core_b16@uniform_4 | 19.19 | 12.272 | -7.0 [-10.5, -3.5] | -8.8 [-11.5, -6.2] | 8 / 32 | 0.000182 (0.00146) | -0.17 | 0.25 [0.10, 0.55] | -9.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@diverse_16, pe_core_b16@uniform_16, pe_core_b16@quality_16, pe_core_b16@quality_8, pe_core_b16@diverse_8, pe_core_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@diverse_16 | pe_core_b16@uniform_16 | +0.9 | - | 8 / 5 | 0.581 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_16 | +1.2 | - | 15 / 11 | 0.557 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_8 | +1.2 | - | 14 / 10 | 0.541 (1) | - (-) |
| pe_core_b16@diverse_16 | pe_core_b16@diverse_8 | +1.2 | - | 13 / 9 | 0.523 (1) | - (-) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_16 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_8 | +0.3 | - | 13 / 12 | 1 (1) | - (-) |
| pe_core_b16@uniform_16 | pe_core_b16@diverse_8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_b16@quality_16 | pe_core_b16@quality_8 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_b16@quality_16 | pe_core_b16@diverse_8 | +0.0 | - | 12 / 12 | 1 (1) | - (-) |
| pe_core_b16@quality_8 | pe_core_b16@diverse_8 | +0.0 | - | 15 / 15 | 1 (1) | - (-) |

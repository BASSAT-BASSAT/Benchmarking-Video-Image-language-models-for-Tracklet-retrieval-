# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 19.19, 2.917 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@quality_16 * | 23.26 | 3.372 | +4.1 [+1.2, +7.3] | +3.6 [+1.5, +5.8] | 21 / 7 | 0.0125 (0.0906) | +0.10 | 3.00 [1.23, 8.35] | +1.7 | non-inferior |
| siglip2_b16@uniform_16 * | 22.67 | 4.909 | +3.5 [+0.9, +6.1] | +3.6 [+1.9, +5.4] | 17 / 5 | 0.0169 (0.101) | +0.09 | 3.40 [1.20, 11.79] | +1.5 | non-inferior |
| siglip2_b16@quality_8 * | 22.09 | 7.416 | +2.9 [+0.0, +5.8] | +1.9 [-0.2, +4.0] | 18 / 8 | 0.0755 (0.302) | +0.07 | 2.25 [0.93, 5.98] | +0.6 | non-inferior |
| siglip2_b16@diverse_16 * | 21.80 | 3.026 | +2.6 [+0.3, +4.9] | +1.7 [+0.1, +3.3] | 13 / 4 | 0.049 (0.245) | +0.06 | 3.25 [1.00, 13.68] | +0.9 | equivalent |
| siglip2_b16@diverse_8 * | 19.48 | 2.998 | +0.3 [-2.0, +2.3] | -1.3 [-2.9, +0.2] | 8 / 7 | 1 (1) | +0.01 | 1.14 [0.36, 3.70] | -1.5 | equivalent |
| siglip2_b16@quality_4 * | 19.19 | 3.956 | +0.0 [-3.2, +3.5] | -0.4 [-2.9, +2.2] | 17 / 17 | 1 (1) | +0.00 | 1.00 [0.48, 2.08] | -2.9 | equivalent |
| siglip2_b16@diverse_4 * | 16.86 | 3.138 | -2.3 [-5.8, +1.2] | -5.1 [-7.9, -2.4] | 16 / 24 | 0.268 (0.805) | -0.06 | 0.67 [0.33, 1.31] | -5.2 | not shown |
| siglip2_b16@uniform_4 * | 14.53 | 9.757 | -4.7 [-8.1, -1.5] | -7.0 [-9.7, -4.3] | 10 / 26 | 0.0113 (0.0906) | -0.12 | 0.38 [0.17, 0.82] | -7.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@quality_16, siglip2_b16@uniform_16, siglip2_b16@quality_8, siglip2_b16@diverse_16, siglip2_b16@diverse_8, siglip2_b16@quality_4, siglip2_b16@diverse_4, siglip2_b16@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@quality_16 | siglip2_b16@uniform_16 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| siglip2_b16@quality_16 | siglip2_b16@quality_8 | +1.2 | - | 11 / 7 | 0.481 (1) | - (-) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +1.5 | - | 14 / 9 | 0.405 (1) | - (-) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_8 | +3.8 | - | 22 / 9 | 0.0294 (0.294) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_8 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.9 | - | 9 / 6 | 0.607 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_8 | +3.2 | - | 19 / 8 | 0.0522 (0.47) | - (-) |
| siglip2_b16@quality_8 | siglip2_b16@diverse_16 | +0.3 | - | 8 / 7 | 1 (1) | - (-) |
| siglip2_b16@quality_8 | siglip2_b16@diverse_8 | +2.6 | - | 19 / 10 | 0.136 (0.952) | - (-) |
| siglip2_b16@diverse_16 | siglip2_b16@diverse_8 | +2.3 | - | 13 / 5 | 0.0963 (0.77) | - (-) |

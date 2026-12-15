# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:12+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 18.02, 2.758 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_16 | 22.09 | 4.374 | +4.1 [+1.7, +6.4] | +2.6 [+1.0, +4.2] | 16 / 2 | 0.00131 (0.0105) | +0.10 | 8.00 [1.88, 71.72] | +2.0 | non-inferior |
| mobileclip2_b@diverse_16 * | 20.93 | 2.857 | +2.9 [+0.3, +5.5] | +1.5 [-0.1, +3.3] | 16 / 6 | 0.0525 (0.301) | +0.07 | 2.67 [0.99, 8.32] | +0.6 | non-inferior |
| mobileclip2_b@quality_16 * | 20.06 | 3.892 | +2.0 [-0.9, +4.9] | +0.9 [-1.1, +3.0] | 16 / 9 | 0.23 (0.918) | +0.05 | 1.78 [0.74, 4.56] | -0.3 | equivalent |
| mobileclip2_b@diverse_8 * | 18.31 | 2.865 | +0.3 [-2.3, +2.9] | -0.9 [-2.6, +0.7] | 10 / 9 | 1 (1) | +0.01 | 1.11 [0.41, 3.09] | -1.7 | equivalent |
| mobileclip2_b@quality_8 * | 17.44 | 5.751 | -0.6 [-3.5, +2.3] | -1.0 [-3.0, +0.9] | 11 / 13 | 0.839 (1) | -0.02 | 0.85 [0.34, 2.05] | -2.9 | equivalent |
| mobileclip2_b@quality_4 * | 16.86 | 3.776 | -1.2 [-4.1, +1.7] | -2.6 [-4.8, -0.4] | 11 / 15 | 0.557 (1) | -0.03 | 0.73 [0.30, 1.71] | -3.5 | equivalent |
| mobileclip2_b@diverse_4 * | 14.53 | 2.888 | -3.5 [-6.7, -0.3] | -6.1 [-8.6, -3.6] | 10 / 22 | 0.0501 (0.301) | -0.09 | 0.45 [0.19, 1.00] | -6.1 | not shown |
| mobileclip2_b@uniform_4 | 12.50 | 7.366 | -5.5 [-9.0, -2.0] | -7.8 [-10.5, -5.3] | 9 / 28 | 0.00256 (0.0179) | -0.15 | 0.32 [0.13, 0.70] | -8.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@diverse_16, mobileclip2_b@quality_16, mobileclip2_b@diverse_8, mobileclip2_b@quality_8, mobileclip2_b@quality_4, mobileclip2_b@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_16 | +1.2 | - | 10 / 6 | 0.454 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_16 | +2.0 | - | 14 / 7 | 0.189 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_8 | +3.8 | - | 21 / 8 | 0.0241 (0.217) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@uniform_8 | +4.1 | - | 16 / 2 | 0.00131 (0.0131) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@quality_16 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@diverse_8 | +2.6 | - | 19 / 10 | 0.136 (0.952) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_8 | +2.9 | - | 16 / 6 | 0.0525 (0.42) | - (-) |
| mobileclip2_b@quality_16 | mobileclip2_b@diverse_8 | +1.7 | - | 22 / 16 | 0.418 (1) | - (-) |
| mobileclip2_b@quality_16 | mobileclip2_b@uniform_8 | +2.0 | - | 16 / 9 | 0.23 (1) | - (-) |
| mobileclip2_b@diverse_8 | mobileclip2_b@uniform_8 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |

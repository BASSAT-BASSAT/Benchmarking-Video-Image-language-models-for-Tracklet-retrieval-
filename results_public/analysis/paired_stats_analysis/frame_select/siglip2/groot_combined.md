# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 26.45, 53.525 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@quality_16 * | 29.65 | 53.883 | +3.2 [-0.3, +6.7] | +2.7 [+0.3, +5.1] | 25 / 14 | 0.108 (0.649) | +0.07 | 1.79 [0.89, 3.72] | +0.3 | non-inferior |
| siglip2@uniform_16 * | 28.20 | 56.499 | +1.7 [-1.2, +4.9] | +1.9 [-0.0, +4.0] | 18 / 12 | 0.362 (1) | +0.04 | 1.50 [0.68, 3.41] | -0.9 | equivalent |
| siglip2@diverse_16 * | 27.91 | 53.666 | +1.5 [-1.7, +4.7] | +1.2 [-0.9, +3.4] | 19 / 14 | 0.487 (1) | +0.03 | 1.36 [0.65, 2.93] | -1.2 | equivalent |
| siglip2@quality_8 * | 27.62 | 53.964 | +1.2 [-2.0, +4.4] | +0.8 [-1.3, +2.8] | 17 / 13 | 0.585 (1) | +0.03 | 1.31 [0.60, 2.93] | -1.5 | equivalent |
| siglip2@diverse_8 * | 25.29 | 53.858 | -1.2 [-3.8, +1.5] | -1.9 [-3.7, -0.2] | 9 / 13 | 0.523 (1) | -0.03 | 0.69 [0.26, 1.75] | -3.5 | equivalent |
| siglip2@quality_4 * | 24.42 | 54.264 | -2.0 [-5.8, +1.7] | -2.6 [-5.5, +0.1] | 20 / 27 | 0.382 (1) | -0.05 | 0.74 [0.39, 1.37] | -5.2 | not shown |
| siglip2@diverse_4 * | 22.38 | 54.312 | -4.1 [-7.8, -0.3] | -6.3 [-9.2, -3.4] | 15 / 29 | 0.0488 (0.341) | -0.09 | 0.52 [0.26, 1.00] | -7.3 | not shown |
| siglip2@uniform_4 * | 20.93 | 53.849 | -5.5 [-9.9, -1.2] | -7.6 [-10.8, -4.4] | 19 / 38 | 0.0163 (0.131) | -0.13 | 0.50 [0.27, 0.89] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@quality_16, siglip2@uniform_16, siglip2@diverse_16, siglip2@quality_8, siglip2@diverse_8, siglip2@quality_4, siglip2@diverse_4, siglip2@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@quality_16 | siglip2@uniform_16 | +1.5 | - | 15 / 10 | 0.424 (1) | - (-) |
| siglip2@quality_16 | siglip2@diverse_16 | +1.7 | - | 16 / 10 | 0.327 (1) | - (-) |
| siglip2@quality_16 | siglip2@quality_8 | +2.0 | - | 18 / 11 | 0.265 (1) | - (-) |
| siglip2@quality_16 | siglip2@uniform_8 | +3.2 | - | 25 / 14 | 0.108 (1) | - (-) |
| siglip2@uniform_16 | siglip2@diverse_16 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| siglip2@uniform_16 | siglip2@quality_8 | +0.6 | - | 15 / 13 | 0.851 (1) | - (-) |
| siglip2@uniform_16 | siglip2@uniform_8 | +1.7 | - | 18 / 12 | 0.362 (1) | - (-) |
| siglip2@diverse_16 | siglip2@quality_8 | +0.3 | - | 17 / 16 | 1 (1) | - (-) |
| siglip2@diverse_16 | siglip2@uniform_8 | +1.5 | - | 19 / 14 | 0.487 (1) | - (-) |
| siglip2@quality_8 | siglip2@uniform_8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |

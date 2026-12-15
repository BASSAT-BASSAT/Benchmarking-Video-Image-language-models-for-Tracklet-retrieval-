# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:11+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 24.13, 53.525 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@uniform_16 * | 27.62 | 56.499 | +3.5 [+0.3, +6.7] | +3.4 [+1.2, +5.6] | 23 / 11 | 0.0576 (0.346) | +0.08 | 2.09 [0.98, 4.75] | +0.9 | non-inferior |
| siglip2@quality_16 * | 26.74 | 53.883 | +2.6 [-0.9, +6.1] | +3.0 [+0.5, +5.4] | 24 / 15 | 0.2 (0.798) | +0.06 | 1.60 [0.81, 3.28] | -0.3 | non-inferior |
| siglip2@diverse_16 * | 26.74 | 53.666 | +2.6 [-0.6, +5.8] | +2.3 [+0.2, +4.4] | 20 / 11 | 0.15 (0.748) | +0.06 | 1.82 [0.83, 4.20] | +0.0 | non-inferior |
| siglip2@quality_8 * | 26.16 | 53.964 | +2.0 [-1.2, +5.2] | +1.1 [-1.2, +3.4] | 20 / 13 | 0.296 (0.889) | +0.05 | 1.54 [0.73, 3.37] | -0.6 | equivalent |
| siglip2@diverse_8 * | 22.97 | 53.858 | -1.2 [-3.8, +1.2] | -1.2 [-3.0, +0.5] | 8 / 12 | 0.503 (0.889) | -0.03 | 0.67 [0.24, 1.77] | -3.2 | equivalent |
| siglip2@quality_4 * | 22.09 | 54.264 | -2.0 [-6.1, +2.0] | -2.5 [-5.3, +0.4] | 22 / 29 | 0.401 (0.889) | -0.05 | 0.76 [0.42, 1.37] | -5.5 | not shown |
| siglip2@uniform_4 | 17.73 | 53.849 | -6.4 [-9.9, -2.9] | -7.8 [-10.7, -4.9] | 9 / 31 | 0.00068 (0.00476) | -0.16 | 0.29 [0.12, 0.62] | -9.3 | not shown |
| siglip2@diverse_4 | 16.86 | 54.312 | -7.3 [-11.0, -3.5] | -7.7 [-10.6, -4.8] | 10 / 35 | 0.000247 (0.00198) | -0.18 | 0.29 [0.13, 0.59] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@uniform_16, siglip2@quality_16, siglip2@diverse_16, siglip2@quality_8, siglip2@diverse_8, siglip2@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@uniform_16 | siglip2@quality_16 | +0.9 | - | 12 / 9 | 0.664 (1) | - (-) |
| siglip2@uniform_16 | siglip2@diverse_16 | +0.9 | - | 11 / 8 | 0.648 (1) | - (-) |
| siglip2@uniform_16 | siglip2@quality_8 | +1.5 | - | 16 / 11 | 0.442 (1) | - (-) |
| siglip2@uniform_16 | siglip2@uniform_8 | +3.5 | - | 23 / 11 | 0.0576 (0.576) | - (-) |
| siglip2@quality_16 | siglip2@diverse_16 | +0.0 | - | 13 / 13 | 1 (1) | - (-) |
| siglip2@quality_16 | siglip2@quality_8 | +0.6 | - | 10 / 8 | 0.815 (1) | - (-) |
| siglip2@quality_16 | siglip2@uniform_8 | +2.6 | - | 24 / 15 | 0.2 (1) | - (-) |
| siglip2@diverse_16 | siglip2@quality_8 | +0.6 | - | 17 / 15 | 0.86 (1) | - (-) |
| siglip2@diverse_16 | siglip2@uniform_8 | +2.6 | - | 20 / 11 | 0.15 (1) | - (-) |
| siglip2@quality_8 | siglip2@uniform_8 | +2.0 | - | 20 / 13 | 0.296 (1) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 22.09, 2.917 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 * | 22.09 | 4.909 | +0.0 [-2.6, +2.6] | +1.3 [-0.4, +3.0] | 10 / 10 | 1 (1) | +0.00 | 1.00 [0.37, 2.68] | -2.0 | equivalent |
| siglip2_b16@diverse_16 * | 22.09 | 3.026 | +0.0 [-2.6, +2.6] | +0.3 [-1.5, +2.2] | 11 / 11 | 1 (1) | +0.00 | 1.00 [0.39, 2.54] | -2.3 | equivalent |
| siglip2_b16@diverse_8 * | 21.80 | 2.998 | -0.3 [-2.6, +2.0] | -0.9 [-2.5, +0.7] | 8 / 9 | 1 (1) | -0.01 | 0.89 [0.30, 2.60] | -2.3 | equivalent |
| siglip2_b16@quality_16 * | 21.22 | 3.372 | -0.9 [-4.1, +2.3] | +0.4 [-1.8, +2.6] | 13 / 16 | 0.711 (1) | -0.02 | 0.81 [0.36, 1.80] | -3.5 | equivalent |
| siglip2_b16@quality_8 * | 19.77 | 7.416 | -2.3 [-5.5, +0.9] | -0.7 [-2.7, +1.4] | 11 / 19 | 0.2 (1) | -0.06 | 0.58 [0.25, 1.28] | -4.9 | equivalent |
| siglip2_b16@quality_4 * | 18.31 | 3.956 | -3.8 [-7.0, -0.6] | -2.9 [-5.4, -0.4] | 10 / 23 | 0.0351 (0.21) | -0.09 | 0.43 [0.18, 0.95] | -6.4 | not shown |
| siglip2_b16@diverse_4 | 14.83 | 3.138 | -7.3 [-11.0, -3.8] | -8.0 [-10.9, -5.3] | 9 / 34 | 0.00017 (0.00119) | -0.19 | 0.26 [0.11, 0.56] | -10.5 | not shown |
| siglip2_b16@uniform_4 | 12.21 | 9.757 | -9.9 [-14.0, -6.1] | -10.1 [-13.1, -7.2] | 8 / 42 | <1e-4 (<1e-4) | -0.26 | 0.19 [0.08, 0.41] | -13.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@uniform_16, siglip2_b16@diverse_16, siglip2_b16@diverse_8, siglip2_b16@quality_16, siglip2_b16@quality_8, siglip2_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.0 | - | 7 / 7 | 1 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@uniform_8 | +0.0 | - | 10 / 10 | 1 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_8 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_16 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| siglip2_b16@diverse_16 | siglip2_b16@uniform_8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| siglip2_b16@diverse_16 | siglip2_b16@diverse_8 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| siglip2_b16@diverse_16 | siglip2_b16@quality_16 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_8 | +0.3 | - | 9 / 8 | 1 (1) | - (-) |
| siglip2_b16@uniform_8 | siglip2_b16@quality_16 | +0.9 | - | 16 / 13 | 0.711 (1) | - (-) |
| siglip2_b16@diverse_8 | siglip2_b16@quality_16 | +0.6 | - | 18 / 16 | 0.864 (1) | - (-) |

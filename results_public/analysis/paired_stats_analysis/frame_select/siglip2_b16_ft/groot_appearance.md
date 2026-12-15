# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:49+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 28.78, 2.68 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_16 * | 29.65 | 3.264 | +0.9 [-2.0, +3.8] | +1.0 [-0.9, +3.0] | 15 / 12 | 0.701 (1) | +0.02 | 1.25 [0.55, 2.92] | -1.7 | equivalent |
| siglip2_b16_ft@quality_16 * | 29.36 | 4.41 | +0.6 [-2.9, +4.1] | +0.6 [-1.7, +2.8] | 19 / 17 | 0.868 (1) | +0.01 | 1.12 [0.55, 2.29] | -2.3 | equivalent |
| siglip2_b16_ft@diverse_16 * | 29.36 | 3.56 | +0.6 [-2.3, +3.5] | +0.3 [-1.6, +2.1] | 14 / 12 | 0.845 (1) | +0.01 | 1.17 [0.50, 2.76] | -1.7 | equivalent |
| siglip2_b16_ft@quality_8 * | 28.49 | 4.554 | -0.3 [-3.5, +2.9] | -0.1 [-2.2, +1.9] | 15 / 16 | 1 (1) | -0.01 | 0.94 [0.43, 2.02] | -2.9 | equivalent |
| siglip2_b16_ft@diverse_8 * | 27.03 | 3.869 | -1.7 [-4.9, +1.2] | -1.8 [-3.7, +0.1] | 11 / 17 | 0.345 (1) | -0.04 | 0.65 [0.27, 1.46] | -4.4 | equivalent |
| siglip2_b16_ft@quality_4 * | 25.87 | 5.166 | -2.9 [-7.0, +1.2] | -3.0 [-5.8, -0.2] | 20 / 30 | 0.203 (1) | -0.07 | 0.67 [0.36, 1.21] | -6.1 | not shown |
| siglip2_b16_ft@diverse_4 | 22.97 | 3.721 | -5.8 [-9.3, -2.3] | -7.9 [-10.6, -5.3] | 8 / 28 | 0.00119 (0.00835) | -0.13 | 0.29 [0.11, 0.64] | -8.7 | not shown |
| siglip2_b16_ft@uniform_4 | 20.35 | 3.623 | -8.4 [-12.2, -4.9] | -10.1 [-13.1, -7.3] | 7 / 36 | <1e-4 (<1e-4) | -0.20 | 0.19 [0.07, 0.44] | -11.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@uniform_16, siglip2_b16_ft@quality_16, siglip2_b16_ft@diverse_16, siglip2_b16_ft@quality_8, siglip2_b16_ft@diverse_8, siglip2_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_16 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_16 | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@uniform_8 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_8 | +1.2 | - | 14 / 10 | 0.541 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@diverse_16 | +0.0 | - | 9 / 9 | 1 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@uniform_8 | +0.6 | - | 19 / 17 | 0.868 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@quality_8 | +0.9 | - | 10 / 7 | 0.629 (1) | - (-) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_8 | +0.6 | - | 14 / 12 | 0.845 (1) | - (-) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@quality_8 | +0.9 | - | 12 / 9 | 0.664 (1) | - (-) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_8 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |

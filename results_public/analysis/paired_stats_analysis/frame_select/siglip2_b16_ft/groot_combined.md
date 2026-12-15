# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:50+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 32.56, 2.68 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@quality_16 * | 33.43 | 4.41 | +0.9 [-2.9, +4.4] | +0.8 [-1.7, +3.3] | 22 / 19 | 0.755 (1) | +0.02 | 1.16 [0.60, 2.26] | -2.3 | equivalent |
| siglip2_b16_ft@quality_8 * | 33.43 | 4.554 | +0.9 [-2.0, +3.8] | +0.4 [-1.7, +2.5] | 15 / 12 | 0.701 (1) | +0.02 | 1.25 [0.55, 2.92] | -1.7 | equivalent |
| siglip2_b16_ft@diverse_16 * | 33.14 | 3.56 | +0.6 [-2.6, +3.8] | +0.3 [-1.7, +2.4] | 18 / 16 | 0.864 (1) | +0.01 | 1.12 [0.54, 2.36] | -2.3 | equivalent |
| siglip2_b16_ft@uniform_16 * | 31.40 | 3.264 | -1.2 [-4.1, +1.7] | -0.0 [-1.8, +1.7] | 11 / 15 | 0.557 (1) | -0.02 | 0.73 [0.30, 1.71] | -3.5 | equivalent |
| siglip2_b16_ft@diverse_8 * | 31.10 | 3.869 | -1.5 [-4.1, +1.2] | -1.9 [-3.5, -0.2] | 8 / 13 | 0.383 (1) | -0.03 | 0.62 [0.22, 1.60] | -3.8 | equivalent |
| siglip2_b16_ft@quality_4 * | 28.78 | 5.166 | -3.8 [-7.6, +0.0] | -3.4 [-6.1, -0.8] | 16 / 29 | 0.0725 (0.435) | -0.08 | 0.55 [0.28, 1.05] | -7.0 | not shown |
| siglip2_b16_ft@diverse_4 | 25.87 | 3.721 | -6.7 [-10.2, -3.2] | -8.3 [-11.0, -5.7] | 9 / 32 | 0.000431 (0.00302) | -0.15 | 0.28 [0.12, 0.60] | -9.6 | not shown |
| siglip2_b16_ft@uniform_4 | 25.29 | 3.623 | -7.3 [-10.8, -4.1] | -9.5 [-12.3, -7.0] | 6 / 31 | <1e-4 (0.00033) | -0.16 | 0.19 [0.07, 0.47] | -10.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@quality_16, siglip2_b16_ft@quality_8, siglip2_b16_ft@diverse_16, siglip2_b16_ft@uniform_16, siglip2_b16_ft@diverse_8, siglip2_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@quality_8 | +0.0 | - | 15 / 15 | 1 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@diverse_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@uniform_8 | +0.9 | - | 22 / 19 | 0.755 (1) | - (-) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@uniform_16 | +2.0 | - | 20 / 13 | 0.296 (1) | - (-) |
| siglip2_b16_ft@quality_8 | siglip2_b16_ft@diverse_16 | +0.3 | - | 17 / 16 | 1 (1) | - (-) |
| siglip2_b16_ft@quality_8 | siglip2_b16_ft@uniform_8 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |
| siglip2_b16_ft@quality_8 | siglip2_b16_ft@uniform_16 | +2.0 | - | 21 / 14 | 0.311 (1) | - (-) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_8 | +0.6 | - | 18 / 16 | 0.864 (1) | - (-) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_16 | +1.7 | - | 17 / 11 | 0.345 (1) | - (-) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@uniform_16 | +1.2 | - | 15 / 11 | 0.557 (1) | - (-) |

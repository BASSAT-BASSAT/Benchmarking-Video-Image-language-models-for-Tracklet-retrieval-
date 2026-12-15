# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 2.42, 2.68 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@diverse_8 * | 2.42 | 3.869 | +0.0 [-0.9, +0.9] | +0.1 [-0.5, +0.9] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| siglip2_b16_ft@quality_4 * | 2.20 | 5.166 | -0.2 [-1.8, +1.1] | -0.2 [-1.4, +1.0] | 5 / 6 | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -1.5 | equivalent |
| siglip2_b16_ft@diverse_16 * | 1.98 | 3.56 | -0.4 [-1.5, +0.7] | +0.1 [-0.7, +1.0] | 2 / 4 | 0.688 (1) | -0.03 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| siglip2_b16_ft@quality_16 * | 1.98 | 4.41 | -0.4 [-1.3, +0.4] | +0.1 [-0.7, +0.9] | 1 / 3 | 0.625 (1) | -0.03 | 0.33 [0.01, 4.15] | -1.1 | equivalent |
| siglip2_b16_ft@uniform_16 * | 1.76 | 3.264 | -0.7 [-1.8, +0.2] | -0.1 [-0.8, +0.7] | 1 / 4 | 0.375 (1) | -0.05 | 0.25 [0.01, 2.53] | -1.5 | equivalent |
| siglip2_b16_ft@quality_8 * | 1.76 | 4.554 | -0.7 [-1.8, +0.2] | -0.1 [-0.9, +0.6] | 1 / 4 | 0.375 (1) | -0.05 | 0.25 [0.01, 2.53] | -1.5 | equivalent |
| siglip2_b16_ft@diverse_4 * | 1.32 | 3.721 | -1.1 [-2.4, +0.0] | -0.9 [-2.1, +0.1] | 2 / 7 | 0.18 (1) | -0.08 | 0.29 [0.03, 1.50] | -2.2 | equivalent |
| siglip2_b16_ft@uniform_4 * | 1.10 | 3.623 | -1.3 [-2.6, +0.0] | -1.2 [-2.4, -0.0] | 2 / 8 | 0.109 (0.875) | -0.10 | 0.25 [0.03, 1.25] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@diverse_8, siglip2_b16_ft@quality_4, siglip2_b16_ft@diverse_16, siglip2_b16_ft@quality_16, siglip2_b16_ft@uniform_16, siglip2_b16_ft@quality_8, siglip2_b16_ft@diverse_4, siglip2_b16_ft@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@uniform_8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@quality_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@diverse_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@quality_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_4 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_16 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| siglip2_b16_ft@quality_4 | siglip2_b16_ft@diverse_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| siglip2_b16_ft@quality_4 | siglip2_b16_ft@quality_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@quality_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |

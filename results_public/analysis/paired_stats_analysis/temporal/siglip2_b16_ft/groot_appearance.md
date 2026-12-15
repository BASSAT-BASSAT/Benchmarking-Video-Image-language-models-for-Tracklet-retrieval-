# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 28.49, 3.439 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol * | 29.65 | 3.264 | +1.2 [-2.0, +4.4] | +1.1 [-1.0, +3.3] | 17 / 13 | 0.585 (1) | +0.03 | 1.31 [0.60, 2.93] | -1.5 | equivalent |
| siglip2_b16_ft@reversed8 * | 28.49 | 2.987 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 28.49 | 3.029 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@repeat8 * | 26.45 | 3.397 | -2.0 [-5.8, +1.7] | -3.4 [-6.3, -0.7] | 20 / 27 | 0.382 (1) | -0.05 | 0.74 [0.39, 1.37] | -5.2 | not shown |
| siglip2_b16_ft@single * | 26.45 | 6.758 | -2.0 [-5.8, +1.7] | -3.4 [-6.3, -0.7] | 20 / 27 | 0.382 (1) | -0.05 | 0.74 [0.39, 1.37] | -5.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@protocol, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol | siglip2_b16_ft@ordered8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@reversed8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@shuffled8 | +1.2 | - | 17 / 13 | 0.585 (1) | - (-) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +3.2 | - | 28 / 17 | 0.135 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +2.0 | - | 27 / 20 | 0.382 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +2.0 | - | 27 / 20 | 0.382 (1) | - (-) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +2.0 | - | 27 / 20 | 0.382 (1) | - (-) |

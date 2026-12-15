# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:26+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 1.98, 3.439 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@reversed8 * | 1.98 | 2.987 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 1.98 | 3.029 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@protocol * | 1.76 | 3.264 | -0.2 [-1.1, +0.7] | +0.4 [-0.4, +1.2] | 2 / 3 | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| siglip2_b16_ft@repeat8 * | 1.76 | 3.397 | -0.2 [-1.1, +0.7] | -0.1 [-1.0, +0.8] | 2 / 3 | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| siglip2_b16_ft@single * | 1.76 | 6.758 | -0.2 [-1.1, +0.7] | -0.1 [-1.0, +0.8] | 2 / 3 | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -1.1 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@protocol, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@protocol | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@protocol | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@protocol | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |

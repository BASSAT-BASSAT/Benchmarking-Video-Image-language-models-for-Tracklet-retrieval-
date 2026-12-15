# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:02+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 2.20, 3.473 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@protocol * | 2.20 | 4.909 | +0.0 [-0.9, +0.9] | +0.0 [-0.7, +0.7] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| siglip2_b16@reversed8 * | 2.20 | 2.955 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 2.20 | 2.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@repeat8 * | 1.32 | 3.431 | -0.9 [-2.0, +0.0] | -0.8 [-1.8, +0.2] | 1 / 5 | 0.219 (1) | -0.07 | 0.20 [0.00, 1.79] | -1.8 | equivalent |
| siglip2_b16@single * | 1.32 | 32.131 | -0.9 [-2.0, +0.0] | -0.8 [-1.8, +0.2] | 1 / 5 | 0.219 (1) | -0.07 | 0.20 [0.00, 1.79] | -1.8 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@protocol, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@protocol | siglip2_b16@ordered8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@reversed8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@shuffled8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |

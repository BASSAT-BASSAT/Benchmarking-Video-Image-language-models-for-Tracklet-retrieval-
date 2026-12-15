# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 18.90, 3.473 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@protocol * | 22.67 | 4.909 | +3.8 [+0.9, +6.7] | +4.0 [+1.9, +6.1] | 20 / 7 | 0.0192 (0.0958) | +0.09 | 2.86 [1.16, 8.00] | +1.5 | non-inferior |
| siglip2_b16@reversed8 * | 18.90 | 2.955 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 18.90 | 2.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@repeat8 * | 16.57 | 3.431 | -2.3 [-5.5, +0.9] | -2.8 [-5.3, -0.4] | 11 / 19 | 0.2 (0.802) | -0.06 | 0.58 [0.25, 1.28] | -4.9 | equivalent |
| siglip2_b16@single * | 16.57 | 32.131 | -2.3 [-5.5, +0.9] | -2.8 [-5.3, -0.4] | 11 / 19 | 0.2 (0.802) | -0.06 | 0.58 [0.25, 1.28] | -4.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@protocol, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@protocol | siglip2_b16@ordered8 | +3.8 | - | 20 / 7 | 0.0192 (0.172) | - (-) |
| siglip2_b16@protocol | siglip2_b16@reversed8 | +3.8 | - | 20 / 7 | 0.0192 (0.172) | - (-) |
| siglip2_b16@protocol | siglip2_b16@shuffled8 | +3.8 | - | 20 / 7 | 0.0192 (0.172) | - (-) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +6.1 | - | 28 / 7 | 0.000508 (0.00508) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |

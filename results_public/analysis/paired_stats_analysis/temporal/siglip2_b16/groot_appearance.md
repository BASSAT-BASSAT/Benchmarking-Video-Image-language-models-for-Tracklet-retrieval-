# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:03+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 21.80, 3.473 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@protocol * | 22.09 | 4.909 | +0.3 [-2.3, +2.9] | +1.2 [-0.7, +3.0] | 12 / 11 | 1 (1) | +0.01 | 1.09 [0.44, 2.73] | -2.0 | equivalent |
| siglip2_b16@reversed8 * | 21.80 | 2.955 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 21.80 | 2.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@repeat8 * | 18.31 | 3.431 | -3.5 [-7.6, +0.3] | -3.0 [-5.9, -0.2] | 18 / 30 | 0.111 (0.557) | -0.09 | 0.60 [0.31, 1.11] | -6.7 | not shown |
| siglip2_b16@single * | 18.31 | 32.131 | -3.5 [-7.6, +0.3] | -3.0 [-5.9, -0.2] | 18 / 30 | 0.111 (0.557) | -0.09 | 0.60 [0.31, 1.11] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@protocol, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@protocol | siglip2_b16@ordered8 | +0.3 | - | 12 / 11 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@reversed8 | +0.3 | - | 12 / 11 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@shuffled8 | +0.3 | - | 12 / 11 | 1 (1) | - (-) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +3.8 | - | 31 / 18 | 0.0854 (0.854) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +3.5 | - | 30 / 18 | 0.111 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +3.5 | - | 30 / 18 | 0.111 (1) | - (-) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +3.5 | - | 30 / 18 | 0.111 (1) | - (-) |

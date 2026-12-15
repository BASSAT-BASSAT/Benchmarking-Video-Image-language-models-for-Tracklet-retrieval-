# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b@ordered8 (R1 1.98, 3.236 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@reversed8 * | 1.98 | 2.757 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 1.98 | 2.803 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@protocol * | 1.54 | 4.374 | -0.4 [-1.5, +0.7] | -0.2 [-0.9, +0.5] | 2 / 4 | 0.688 (1) | -0.03 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| mobileclip2_b@repeat8 * | 0.88 | 3.243 | -1.1 [-2.2, +0.0] | -0.9 [-2.0, +0.1] | 1 / 6 | 0.125 (0.625) | -0.09 | 0.17 [0.00, 1.37] | -2.0 | equivalent |
| mobileclip2_b@single * | 0.88 | 24.224 | -1.1 [-2.2, +0.0] | -0.9 [-2.0, +0.1] | 1 / 6 | 0.125 (0.625) | -0.09 | 0.17 [0.00, 1.37] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@protocol, mobileclip2_b@repeat8, mobileclip2_b@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@protocol | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@reversed8 | mobileclip2_b@protocol | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| mobileclip2_b@shuffled8 | mobileclip2_b@protocol | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |

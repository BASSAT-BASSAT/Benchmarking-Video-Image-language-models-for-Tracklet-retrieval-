# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:55+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 1.76, 3.225 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 1.98 | 3.065 | +0.2 [+0.0, +0.7] | +0.0 [-0.4, +0.5] | 1 / 0 | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| mobileclip2_b_ft@reversed8 * | 1.76 | 2.768 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 1.76 | 2.795 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 * | 1.10 | 3.188 | -0.7 [-1.8, +0.2] | -0.8 [-1.7, +0.1] | 1 / 4 | 0.375 (1) | -0.06 | 0.25 [0.01, 2.53] | -1.5 | equivalent |
| mobileclip2_b_ft@single * | 1.10 | 6.497 | -0.7 [-1.8, +0.2] | -0.8 [-1.7, +0.1] | 1 / 4 | 0.375 (1) | -0.06 | 0.25 [0.01, 2.53] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |

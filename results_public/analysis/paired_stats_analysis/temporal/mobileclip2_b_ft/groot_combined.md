# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:56+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 30.23, 3.225 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 30.52 | 3.065 | +0.3 [-2.6, +3.2] | +0.4 [-1.7, +2.4] | 14 / 13 | 1 (1) | +0.01 | 1.08 [0.47, 2.49] | -2.0 | equivalent |
| mobileclip2_b_ft@reversed8 * | 30.23 | 2.768 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 30.23 | 2.795 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 * | 26.45 | 3.188 | -3.8 [-7.8, +0.3] | -5.2 [-8.1, -2.2] | 18 / 31 | 0.0854 (0.427) | -0.08 | 0.58 [0.31, 1.07] | -7.3 | not shown |
| mobileclip2_b_ft@single * | 26.45 | 6.497 | -3.8 [-7.8, +0.3] | -5.2 [-8.1, -2.2] | 18 / 31 | 0.0854 (0.427) | -0.08 | 0.58 [0.31, 1.07] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +4.1 | - | 31 / 17 | 0.0595 (0.595) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +3.8 | - | 31 / 18 | 0.0854 (0.769) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +3.8 | - | 31 / 18 | 0.0854 (0.769) | - (-) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +3.8 | - | 31 / 18 | 0.0854 (0.769) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b@ordered8 (R1 18.31, 3.236 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | 22.09 | 4.374 | +3.8 [+1.2, +6.4] | +2.4 [+0.6, +4.3] | 17 / 4 | 0.0072 (0.036) | +0.09 | 4.25 [1.39, 17.36] | +1.7 | non-inferior |
| mobileclip2_b@repeat8 * | 18.90 | 3.243 | +0.6 [-2.6, +3.8] | -1.1 [-3.5, +1.3] | 17 / 15 | 0.86 (1) | +0.01 | 1.13 [0.53, 2.44] | -2.0 | equivalent |
| mobileclip2_b@single * | 18.90 | 24.224 | +0.6 [-2.6, +3.8] | -1.1 [-3.5, +1.3] | 17 / 15 | 0.86 (1) | +0.01 | 1.13 [0.53, 2.44] | -2.0 | equivalent |
| mobileclip2_b@reversed8 * | 18.31 | 2.757 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 18.31 | 2.803 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@repeat8, mobileclip2_b@single, mobileclip2_b@reversed8, mobileclip2_b@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +3.2 | - | 21 / 10 | 0.0708 (0.566) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@single | +3.2 | - | 21 / 10 | 0.0708 (0.566) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@ordered8 | +3.8 | - | 17 / 4 | 0.0072 (0.072) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@reversed8 | +3.8 | - | 17 / 4 | 0.0072 (0.072) | - (-) |
| mobileclip2_b@repeat8 | mobileclip2_b@single | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@repeat8 | mobileclip2_b@ordered8 | +0.6 | - | 17 / 15 | 0.86 (1) | - (-) |
| mobileclip2_b@repeat8 | mobileclip2_b@reversed8 | +0.6 | - | 17 / 15 | 0.86 (1) | - (-) |
| mobileclip2_b@single | mobileclip2_b@ordered8 | +0.6 | - | 17 / 15 | 0.86 (1) | - (-) |
| mobileclip2_b@single | mobileclip2_b@reversed8 | +0.6 | - | 17 / 15 | 0.86 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |

# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:23+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b@ordered8 (R1 19.77, 3.236 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@protocol * | 21.80 | 4.374 | +2.0 [-1.2, +5.2] | +2.0 [-0.1, +4.2] | 19 / 12 | 0.281 (0.843) | +0.05 | 1.58 [0.73, 3.58] | -0.6 | equivalent |
| mobileclip2_b@reversed8 * | 19.77 | 2.757 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 19.77 | 2.803 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@repeat8 * | 15.70 | 3.243 | -4.1 [-7.8, -0.3] | -3.8 [-6.6, -1.1] | 14 / 28 | 0.0436 (0.218) | -0.11 | 0.50 [0.24, 0.98] | -7.3 | not shown |
| mobileclip2_b@single * | 15.70 | 24.224 | -4.1 [-7.8, -0.3] | -3.8 [-6.6, -1.1] | 14 / 28 | 0.0436 (0.218) | -0.11 | 0.50 [0.24, 0.98] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@protocol, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@repeat8, mobileclip2_b@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | mobileclip2_b@ordered8 | +2.0 | - | 19 / 12 | 0.281 (1) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@reversed8 | +2.0 | - | 19 / 12 | 0.281 (1) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@shuffled8 | +2.0 | - | 19 / 12 | 0.281 (1) | - (-) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +6.1 | - | 29 / 8 | 0.000753 (0.00753) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +4.1 | - | 28 / 14 | 0.0436 (0.392) | - (-) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +4.1 | - | 28 / 14 | 0.0436 (0.392) | - (-) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +4.1 | - | 28 / 14 | 0.0436 (0.392) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:55+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 26.16, 3.225 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 28.78 | 3.065 | +2.6 [-0.3, +5.5] | +2.5 [+0.7, +4.4] | 18 / 9 | 0.122 (0.61) | +0.06 | 2.00 [0.85, 5.05] | +0.3 | non-inferior |
| mobileclip2_b_ft@reversed8 * | 26.16 | 2.768 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 26.16 | 2.795 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 * | 24.71 | 3.188 | -1.5 [-4.9, +2.0] | -3.0 [-5.6, -0.5] | 17 / 22 | 0.522 (1) | -0.03 | 0.77 [0.39, 1.52] | -4.7 | equivalent |
| mobileclip2_b_ft@single * | 24.71 | 6.497 | -1.5 [-4.9, +2.0] | -3.0 [-5.6, -0.5] | 17 / 22 | 0.522 (1) | -0.03 | 0.77 [0.39, 1.52] | -4.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +2.6 | - | 18 / 9 | 0.122 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +2.6 | - | 18 / 9 | 0.122 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +2.6 | - | 18 / 9 | 0.122 (1) | - (-) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +4.1 | - | 27 / 13 | 0.0385 (0.385) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +1.5 | - | 22 / 17 | 0.522 (1) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +1.5 | - | 22 / 17 | 0.522 (1) | - (-) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +1.5 | - | 22 / 17 | 0.522 (1) | - (-) |

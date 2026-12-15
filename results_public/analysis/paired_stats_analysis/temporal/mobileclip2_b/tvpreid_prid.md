# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b@ordered8 (R1 25.70, 2.876 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@reversed8 * | 25.70 | 2.92 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 25.70 | 2.907 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@protocol * | 25.35 | 6.653 | -0.4 [-2.8, +1.8] | -0.4 [-3.2, +2.1] | -0.4 [-2.1, +1.1] | 5 / 6 | 1 (1) | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -2.8 | equivalent |
| mobileclip2_b@repeat8 * | 22.54 | 3.754 | -3.2 [-6.7, +0.4] | -3.2 [-8.1, +1.4] | -2.5 [-5.5, +0.5] | 9 / 18 | 0.122 (0.61) | 0.238 (1) | -0.07 | 0.50 [0.20, 1.17] | -7.0 | not shown |
| mobileclip2_b@single * | 22.54 | 65.711 | -3.2 [-6.7, +0.4] | -3.2 [-8.1, +1.4] | -2.5 [-5.5, +0.5] | 9 / 18 | 0.122 (0.61) | 0.238 (1) | -0.07 | 0.50 [0.20, 1.17] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@protocol, mobileclip2_b@repeat8, mobileclip2_b@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@protocol | +0.4 | [-2.1, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +3.2 | [-1.4, +8.1] | 18 / 9 | 0.122 (1) | 0.238 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@protocol | +0.4 | [-2.1, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +3.2 | [-1.4, +8.1] | 18 / 9 | 0.122 (1) | 0.238 (1) |
| mobileclip2_b@shuffled8 | mobileclip2_b@protocol | +0.4 | [-2.1, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +3.2 | [-1.4, +8.1] | 18 / 9 | 0.122 (1) | 0.238 (1) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +2.8 | [-2.1, +7.7] | 20 / 12 | 0.215 (1) | 0.341 (1) |

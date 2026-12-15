# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:02+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 41.04, 2.924 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 41.46 | 3.619 | +0.4 [-1.4, +2.2] | +0.4 [-1.7, +2.7] | +0.7 [-0.7, +2.1] | 67 / 62 | 0.725 (1) | 0.774 (1) | +0.01 | 1.08 [0.75, 1.55] | -1.4 | equivalent |
| mobileclip2_b_ft@reversed8 * | 41.04 | 2.99 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 41.04 | 2.968 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 | 34.16 | 3.217 | -6.9 [-9.5, -4.3] | -6.9 [-10.1, -3.6] | -6.5 [-8.9, -4.1] | 95 / 178 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.14 | 0.53 [0.41, 0.69] | -9.6 | not shown |
| mobileclip2_b_ft@single | 34.16 | 3.129 | -6.9 [-9.5, -4.3] | -6.9 [-10.1, -3.6] | -6.5 [-8.9, -4.1] | 95 / 178 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.14 | 0.53 [0.41, 0.69] | -9.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +0.4 | [-1.7, +2.7] | 67 / 62 | 0.725 (1) | 0.774 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +0.4 | [-1.7, +2.7] | 67 / 62 | 0.725 (1) | 0.774 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +0.4 | [-1.7, +2.7] | 67 / 62 | 0.725 (1) | 0.774 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +7.3 | [+4.3, +10.4] | 162 / 74 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +6.9 | [+3.6, +10.1] | 178 / 95 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +6.9 | [+3.6, +10.1] | 178 / 95 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +6.9 | [+3.6, +10.1] | 178 / 95 | <1e-4 (<1e-4) | <1e-4 (0.001) |

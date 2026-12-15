# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:04+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 57.75, 2.93 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 60.92 | 3.93 | +3.2 [+0.0, +6.3] | +3.2 [+0.0, +6.7] | +2.2 [+0.0, +4.4] | 15 / 6 | 0.0784 (0.235) | 0.108 (0.531) | +0.06 | 2.50 [0.92, 7.86] | +0.4 | non-inferior |
| mobileclip2_b_ft@reversed8 * | 57.75 | 2.839 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 57.75 | 2.953 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 * | 52.46 | 4.042 | -5.3 [-10.2, -0.4] | -5.3 [-11.3, +0.7] | -3.8 [-7.5, -0.2] | 16 / 31 | 0.04 (0.2) | 0.106 (0.531) | -0.11 | 0.52 [0.26, 0.97] | -10.2 | not shown |
| mobileclip2_b_ft@single * | 52.46 | 17.274 | -5.3 [-10.2, -0.4] | -5.3 [-11.3, +0.7] | -3.8 [-7.5, -0.2] | 16 / 31 | 0.04 (0.2) | 0.106 (0.531) | -0.11 | 0.52 [0.26, 0.97] | -10.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +3.2 | [+0.0, +6.7] | 15 / 6 | 0.0784 (0.47) | 0.108 (0.957) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +3.2 | [+0.0, +6.7] | 15 / 6 | 0.0784 (0.47) | 0.108 (0.957) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +3.2 | [+0.0, +6.7] | 15 / 6 | 0.0784 (0.47) | 0.108 (0.957) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +8.5 | [+2.5, +14.8] | 38 / 14 | 0.0012 (0.012) | 0.0099 (0.099) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +5.3 | [-0.7, +11.3] | 31 / 16 | 0.04 (0.36) | 0.106 (0.957) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +5.3 | [-0.7, +11.3] | 31 / 16 | 0.04 (0.36) | 0.106 (0.957) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +5.3 | [-0.7, +11.3] | 31 / 16 | 0.04 (0.36) | 0.106 (0.957) |

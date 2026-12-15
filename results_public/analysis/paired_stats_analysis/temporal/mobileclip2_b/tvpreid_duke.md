# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b@ordered8 (R1 15.51, 3.041 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@protocol * | 16.75 | 2.886 | +1.2 [-0.4, +2.9] | +1.2 [-0.7, +3.2] | +2.4 [+0.9, +3.9] | 60 / 45 | 0.172 (0.515) | 0.242 (0.727) | +0.03 | 1.33 [0.89, 2.01] | -0.4 | equivalent |
| mobileclip2_b@reversed8 * | 15.51 | 2.873 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 15.51 | 2.934 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@repeat8 * | 11.86 | 3.104 | -3.6 [-5.7, -1.5] | -3.6 [-6.4, -0.9] | -4.4 [-6.7, -2.1] | 63 / 107 | 0.000919 (0.00459) | 0.0119 (0.0595) | -0.11 | 0.59 [0.42, 0.81] | -6.0 | not shown |
| mobileclip2_b@single * | 11.86 | 3.192 | -3.6 [-5.7, -1.5] | -3.6 [-6.4, -0.9] | -4.4 [-6.7, -2.1] | 63 / 107 | 0.000919 (0.00459) | 0.0119 (0.0595) | -0.11 | 0.59 [0.42, 0.81] | -6.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@protocol, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@repeat8, mobileclip2_b@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | mobileclip2_b@ordered8 | +1.2 | [-0.7, +3.2] | 60 / 45 | 0.172 (1) | 0.242 (1) |
| mobileclip2_b@protocol | mobileclip2_b@reversed8 | +1.2 | [-0.7, +3.2] | 60 / 45 | 0.172 (1) | 0.242 (1) |
| mobileclip2_b@protocol | mobileclip2_b@shuffled8 | +1.2 | [-0.7, +3.2] | 60 / 45 | 0.172 (1) | 0.242 (1) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +4.9 | [+2.2, +7.5] | 113 / 54 | <1e-4 (<1e-4) | 0.0005 (0.005) |
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +3.6 | [+0.9, +6.4] | 107 / 63 | 0.000919 (0.00827) | 0.0119 (0.107) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +3.6 | [+0.9, +6.4] | 107 / 63 | 0.000919 (0.00827) | 0.0119 (0.107) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +3.6 | [+0.9, +6.4] | 107 / 63 | 0.000919 (0.00827) | 0.0119 (0.107) |

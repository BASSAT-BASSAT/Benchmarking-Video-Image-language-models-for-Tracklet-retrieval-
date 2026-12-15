# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 16.75, 2.886 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 15.51 | 2.848 | -1.2 [-2.9, +0.4] | -1.2 [-3.2, +0.7] | -2.4 [-3.9, -0.9] | 45 / 60 | 0.172 (0.172) | 0.242 (0.242) | -0.03 | 0.75 [0.50, 1.12] | -2.9 | equivalent |
| mobileclip2_b@4 | 11.36 | 2.914 | -5.4 [-7.5, -3.4] | -5.4 [-8.0, -2.8] | -7.4 [-9.6, -5.2] | 48 / 113 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.16 | 0.42 [0.30, 0.60] | -7.6 | not shown |
| mobileclip2_b@2 | 9.95 | 2.998 | -6.8 [-9.0, -4.7] | -6.8 [-9.5, -4.1] | -10.6 [-13.1, -8.1] | 44 / 126 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.20 | 0.35 [0.24, 0.50] | -9.1 | not shown |
| mobileclip2_b@1 | 9.29 | 4.373 | -7.5 [-9.5, -5.5] | -7.5 [-10.0, -5.0] | -10.6 [-13.0, -8.3] | 35 / 125 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.22 | 0.28 [0.19, 0.41] | -9.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@16 | mobileclip2_b@8 | +1.2 | [-0.7, +3.2] | 60 / 45 | 0.172 (0.343) | 0.242 (0.485) |
| mobileclip2_b@16 | mobileclip2_b@4 | +5.4 | [+2.8, +8.0] | 113 / 48 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b@16 | mobileclip2_b@2 | +6.8 | [+4.1, +9.5] | 126 / 44 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b@16 | mobileclip2_b@1 | +7.5 | [+5.0, +10.0] | 125 / 35 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b@8 | mobileclip2_b@4 | +4.1 | [+1.8, +6.5] | 90 / 40 | <1e-4 (<1e-4) | 0.0007 (0.0035) |
| mobileclip2_b@8 | mobileclip2_b@2 | +5.6 | [+3.0, +8.1] | 108 / 41 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b@8 | mobileclip2_b@1 | +6.2 | [+3.7, +8.8] | 109 / 34 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b@4 | mobileclip2_b@2 | +1.4 | [+0.2, +2.6] | 26 / 9 | 0.00599 (0.024) | 0.0234 (0.0936) |
| mobileclip2_b@4 | mobileclip2_b@1 | +2.1 | [-0.3, +4.6] | 78 / 53 | 0.0356 (0.107) | 0.105 (0.316) |
| mobileclip2_b@2 | mobileclip2_b@1 | +0.7 | [-1.8, +3.2] | 69 / 61 | 0.539 (0.539) | 0.638 (0.638) |

# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:15+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 25.35, 6.653 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 25.70 | 2.832 | +0.4 [-1.8, +2.8] | +0.4 [-2.1, +3.2] | +0.4 [-1.1, +2.1] | 6 / 5 | 1 (1) | 1 (1) | +0.01 | 1.20 [0.31, 4.97] | -1.8 | equivalent |
| mobileclip2_b@4 * | 22.54 | 3.055 | -2.8 [-6.3, +0.7] | -2.8 [-7.0, +1.8] | -2.3 [-5.3, +0.8] | 9 / 17 | 0.169 (0.337) | 0.283 (0.566) | -0.07 | 0.53 [0.21, 1.26] | -6.3 | not shown |
| mobileclip2_b@2 * | 20.77 | 3.367 | -4.6 [-8.8, -0.4] | -4.6 [-9.9, +0.7] | -4.6 [-8.5, -0.7] | 12 / 25 | 0.047 (0.141) | 0.125 (0.376) | -0.11 | 0.48 [0.22, 0.99] | -9.2 | not shown |
| mobileclip2_b@1 | 18.31 | 3.881 | -7.0 [-10.9, -3.2] | -7.0 [-11.6, -2.5] | -7.4 [-11.2, -3.6] | 5 / 25 | 0.000325 (0.0013) | 0.005 (0.02) | -0.17 | 0.20 [0.06, 0.53] | -10.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8, mobileclip2_b@4, mobileclip2_b@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@8 | mobileclip2_b@16 | +0.4 | [-2.1, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@8 | mobileclip2_b@4 | +3.2 | [-0.7, +7.0] | 15 / 6 | 0.0784 (0.392) | 0.168 (0.974) |
| mobileclip2_b@8 | mobileclip2_b@2 | +4.9 | [+0.0, +9.9] | 23 / 9 | 0.0201 (0.16) | 0.0771 (0.617) |
| mobileclip2_b@8 | mobileclip2_b@1 | +7.4 | [+2.8, +12.3] | 25 / 4 | 0.000104 (0.00104) | 0.0035 (0.035) |
| mobileclip2_b@16 | mobileclip2_b@4 | +2.8 | [-1.8, +7.0] | 17 / 9 | 0.169 (0.675) | 0.283 (1) |
| mobileclip2_b@16 | mobileclip2_b@2 | +4.6 | [-0.7, +9.9] | 25 / 12 | 0.047 (0.329) | 0.125 (0.878) |
| mobileclip2_b@16 | mobileclip2_b@1 | +7.0 | [+2.5, +11.6] | 25 / 5 | 0.000325 (0.00292) | 0.005 (0.045) |
| mobileclip2_b@4 | mobileclip2_b@2 | +1.8 | [-1.1, +4.6] | 8 / 3 | 0.227 (0.68) | 0.336 (1) |
| mobileclip2_b@4 | mobileclip2_b@1 | +4.2 | [-1.1, +9.9] | 24 / 12 | 0.0652 (0.391) | 0.162 (0.974) |
| mobileclip2_b@2 | mobileclip2_b@1 | +2.5 | [-3.2, +8.1] | 23 / 16 | 0.337 (0.68) | 0.466 (1) |

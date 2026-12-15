# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:24+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 15.51, 2.848 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@quality_16 * | 17.25 | 2.952 | +1.7 [-0.1, +3.6] | +1.7 [-0.4, +4.0] | +2.1 [+0.3, +4.0] | 72 / 51 | 0.0709 (0.347) | 0.132 (0.661) | +0.05 | 1.41 [0.97, 2.06] | -0.1 | equivalent |
| mobileclip2_b@uniform_16 * | 16.75 | 2.886 | +1.2 [-0.4, +2.9] | +1.2 [-0.7, +3.2] | +2.4 [+0.9, +3.9] | 60 / 45 | 0.172 (0.515) | 0.242 (0.727) | +0.03 | 1.33 [0.89, 2.01] | -0.4 | equivalent |
| mobileclip2_b@quality_8 * | 16.67 | 2.926 | +1.2 [-0.7, +3.0] | +1.2 [-1.1, +3.4] | +1.2 [-0.7, +3.0] | 69 / 55 | 0.243 (0.515) | 0.344 (0.727) | +0.03 | 1.25 [0.87, 1.82] | -0.7 | equivalent |
| mobileclip2_b@diverse_16 * | 14.93 | 2.973 | -0.6 [-2.1, +0.9] | -0.6 [-2.4, +1.2] | -0.2 [-1.6, +1.3] | 39 / 46 | 0.515 (0.515) | 0.601 (0.727) | -0.02 | 0.85 [0.54, 1.33] | -2.1 | equivalent |
| mobileclip2_b@diverse_8 * | 14.01 | 2.987 | -1.5 [-3.0, +0.0] | -1.5 [-3.3, +0.2] | -1.9 [-3.4, -0.5] | 35 / 53 | 0.0693 (0.347) | 0.134 (0.661) | -0.04 | 0.66 [0.42, 1.03] | -3.0 | equivalent |
| mobileclip2_b@quality_4 * | 12.35 | 2.958 | -3.2 [-5.1, -1.2] | -3.2 [-5.5, -0.7] | -3.9 [-6.0, -1.9] | 48 / 86 | 0.0013 (0.00782) | 0.0115 (0.069) | -0.09 | 0.56 [0.38, 0.80] | -5.1 | not shown |
| mobileclip2_b@uniform_4 | 11.36 | 2.914 | -4.1 [-6.0, -2.3] | -4.1 [-6.5, -1.8] | -5.0 [-7.0, -3.0] | 40 / 90 | <1e-4 (<1e-4) | 0.0007 (0.0049) | -0.12 | 0.44 [0.30, 0.65] | -6.1 | not shown |
| mobileclip2_b@diverse_4 | 10.53 | 2.969 | -5.0 [-6.9, -3.2] | -5.0 [-7.4, -2.7] | -6.1 [-8.1, -4.1] | 38 / 98 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.15 | 0.39 [0.26, 0.57] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@quality_16, mobileclip2_b@uniform_16, mobileclip2_b@quality_8, mobileclip2_b@diverse_16, mobileclip2_b@diverse_8, mobileclip2_b@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@quality_16 | mobileclip2_b@uniform_16 | +0.5 | [-1.4, +2.5] | 51 / 45 | 0.61 (1) | 0.675 (1) |
| mobileclip2_b@quality_16 | mobileclip2_b@quality_8 | +0.6 | [-0.9, +2.1] | 36 / 29 | 0.457 (1) | 0.523 (1) |
| mobileclip2_b@quality_16 | mobileclip2_b@uniform_8 | +1.7 | [-0.4, +4.0] | 72 / 51 | 0.0709 (0.496) | 0.132 (1) |
| mobileclip2_b@quality_16 | mobileclip2_b@diverse_16 | +2.3 | [+0.2, +4.5] | 72 / 44 | 0.0118 (0.118) | 0.0443 (0.443) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_8 | +0.1 | [-1.8, +2.0] | 52 / 51 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@uniform_8 | +1.2 | [-0.7, +3.2] | 60 / 45 | 0.172 (1) | 0.242 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_16 | +1.8 | [+0.0, +3.6] | 57 / 35 | 0.028 (0.252) | 0.0661 (0.595) |
| mobileclip2_b@quality_8 | mobileclip2_b@uniform_8 | +1.2 | [-1.1, +3.4] | 69 / 55 | 0.243 (1) | 0.344 (1) |
| mobileclip2_b@quality_8 | mobileclip2_b@diverse_16 | +1.7 | [-0.3, +3.9] | 68 / 47 | 0.0617 (0.494) | 0.125 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@diverse_16 | +0.6 | [-1.2, +2.4] | 46 / 39 | 0.515 (1) | 0.601 (1) |

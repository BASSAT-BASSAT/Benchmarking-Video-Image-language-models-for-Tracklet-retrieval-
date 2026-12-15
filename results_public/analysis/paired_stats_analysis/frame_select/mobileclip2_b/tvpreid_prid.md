# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 25.70, 2.832 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_16 * | 25.35 | 6.653 | -0.4 [-2.8, +1.8] | -0.4 [-3.2, +2.1] | -0.4 [-2.1, +1.1] | 5 / 6 | 1 (1) | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -2.8 | equivalent |
| mobileclip2_b@quality_8 * | 25.35 | 2.975 | -0.4 [-2.5, +2.1] | -0.4 [-3.2, +2.5] | -1.2 [-3.1, +0.6] | 5 / 6 | 1 (1) | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -2.5 | equivalent |
| mobileclip2_b@quality_16 * | 25.00 | 2.916 | -0.7 [-3.5, +2.1] | -0.7 [-4.2, +2.8] | -1.0 [-3.1, +1.2] | 7 / 9 | 0.804 (1) | 0.851 (1) | -0.02 | 0.78 [0.25, 2.35] | -3.5 | equivalent |
| mobileclip2_b@diverse_16 * | 24.30 | 2.966 | -1.4 [-4.2, +1.4] | -1.4 [-4.9, +1.8] | -1.1 [-3.1, +0.8] | 6 / 10 | 0.454 (1) | 0.544 (1) | -0.03 | 0.60 [0.18, 1.82] | -4.2 | equivalent |
| mobileclip2_b@quality_4 * | 23.94 | 3.272 | -1.8 [-5.6, +2.1] | -1.8 [-6.7, +3.2] | -2.6 [-5.8, +0.6] | 13 / 18 | 0.473 (1) | 0.587 (1) | -0.04 | 0.72 [0.33, 1.56] | -6.0 | not shown |
| mobileclip2_b@diverse_8 * | 23.24 | 2.94 | -2.5 [-4.9, +0.0] | -2.5 [-5.6, +0.4] | -1.6 [-3.4, +0.1] | 3 / 10 | 0.0923 (0.646) | 0.172 (1) | -0.06 | 0.30 [0.05, 1.17] | -4.9 | equivalent |
| mobileclip2_b@diverse_4 * | 22.89 | 3.063 | -2.8 [-6.7, +0.7] | -2.8 [-7.7, +2.1] | -3.0 [-6.1, -0.1] | 10 / 18 | 0.185 (1) | 0.311 (1) | -0.07 | 0.56 [0.23, 1.27] | -6.7 | not shown |
| mobileclip2_b@uniform_4 * | 22.54 | 3.055 | -3.2 [-6.3, +0.0] | -3.2 [-7.0, +0.7] | -2.7 [-5.2, -0.1] | 6 / 15 | 0.0784 (0.627) | 0.168 (1) | -0.07 | 0.40 [0.13, 1.09] | -6.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@uniform_16, mobileclip2_b@quality_8, mobileclip2_b@quality_16, mobileclip2_b@diverse_16, mobileclip2_b@quality_4, mobileclip2_b@diverse_8, mobileclip2_b@diverse_4, mobileclip2_b@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_16 | +0.4 | [-2.1, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@quality_8 | +0.4 | [-2.5, +3.2] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@quality_16 | +0.7 | [-2.8, +4.2] | 9 / 7 | 0.804 (1) | 0.851 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@diverse_16 | +1.4 | [-1.8, +4.9] | 10 / 6 | 0.454 (1) | 0.544 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_8 | +0.0 | [-3.2, +2.8] | 8 / 8 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_16 | +0.4 | [-2.5, +3.2] | 7 / 6 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_16 | +1.1 | [-1.1, +3.5] | 6 / 3 | 0.508 (1) | 0.558 (1) |
| mobileclip2_b@quality_8 | mobileclip2_b@quality_16 | +0.4 | [-2.5, +2.8] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b@quality_8 | mobileclip2_b@diverse_16 | +1.1 | [-2.5, +4.9] | 12 / 9 | 0.664 (1) | 0.72 (1) |
| mobileclip2_b@quality_16 | mobileclip2_b@diverse_16 | +0.7 | [-2.5, +3.9] | 9 / 7 | 0.804 (1) | 0.826 (1) |

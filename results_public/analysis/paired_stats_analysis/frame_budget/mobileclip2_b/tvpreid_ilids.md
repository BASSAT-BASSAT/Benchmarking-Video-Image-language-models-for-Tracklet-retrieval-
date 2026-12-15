# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:32+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 15.33, 10.33 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@4 * | 18.00 | 3.102 | +2.7 [-1.3, +6.7] | +2.7 [-2.0, +8.0] | -0.6 [-4.5, +3.5] | 7 / 3 | 0.344 (1) | 0.475 (1) | +0.07 | 2.33 [0.53, 13.98] | -1.3 | non-inferior |
| mobileclip2_b@2 * | 18.00 | 3.612 | +2.7 [-2.0, +7.3] | +2.7 [-3.3, +9.3] | -0.8 [-5.2, +3.6] | 9 / 5 | 0.424 (1) | 0.534 (1) | +0.07 | 1.80 [0.54, 6.84] | -2.7 | non-inferior |
| mobileclip2_b@1 * | 14.67 | 4.485 | -0.7 [-6.7, +4.7] | -0.7 [-8.0, +6.7] | -2.9 [-8.2, +2.0] | 9 / 10 | 1 (1) | 1 (1) | -0.02 | 0.90 [0.32, 2.46] | -6.7 | not shown |
| mobileclip2_b@8 * | 14.00 | 3.112 | -1.3 [-4.7, +2.0] | -1.3 [-4.7, +2.0] | -2.1 [-4.2, -0.1] | 2 / 4 | 0.688 (1) | 0.689 (1) | -0.04 | 0.50 [0.05, 3.49] | -4.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@4, mobileclip2_b@2, mobileclip2_b@1, mobileclip2_b@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@4 | mobileclip2_b@2 | +0.0 | [-4.0, +4.0] | 3 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@4 | mobileclip2_b@16 | +2.7 | [-2.0, +8.0] | 7 / 3 | 0.344 (1) | 0.475 (1) |
| mobileclip2_b@4 | mobileclip2_b@1 | +3.3 | [-3.3, +10.7] | 11 / 6 | 0.332 (1) | 0.475 (1) |
| mobileclip2_b@4 | mobileclip2_b@8 | +4.0 | [+0.0, +8.7] | 7 / 1 | 0.0703 (0.703) | 0.157 (1) |
| mobileclip2_b@2 | mobileclip2_b@16 | +2.7 | [-3.3, +9.3] | 9 / 5 | 0.424 (1) | 0.534 (1) |
| mobileclip2_b@2 | mobileclip2_b@1 | +3.3 | [-4.0, +11.3] | 13 / 8 | 0.383 (1) | 0.513 (1) |
| mobileclip2_b@2 | mobileclip2_b@8 | +4.0 | [-2.0, +10.0] | 10 / 4 | 0.18 (1) | 0.292 (1) |
| mobileclip2_b@16 | mobileclip2_b@1 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| mobileclip2_b@16 | mobileclip2_b@8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.689 (1) |
| mobileclip2_b@1 | mobileclip2_b@8 | +0.7 | [-5.3, +6.7] | 8 / 7 | 1 (1) | 1 (1) |

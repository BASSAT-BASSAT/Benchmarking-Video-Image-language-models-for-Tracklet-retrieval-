# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 34.67, 4.315 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@2 * | 34.00 | 4.348 | -0.7 [-7.3, +6.0] | -0.7 [-8.7, +8.0] | -1.5 [-7.1, +4.2] | 12 / 13 | 1 (1) | 1 (1) | -0.01 | 0.92 [0.38, 2.19] | -7.3 | not shown |
| mobileclip2_b_ft@4 * | 33.33 | 3.732 | -1.3 [-6.7, +4.7] | -1.3 [-8.7, +6.0] | -0.7 [-5.2, +4.0] | 8 / 10 | 0.815 (1) | 0.852 (1) | -0.03 | 0.80 [0.27, 2.25] | -7.3 | not shown |
| mobileclip2_b_ft@8 * | 31.33 | 3.431 | -3.3 [-8.0, +0.7] | -3.3 [-8.7, +2.0] | -2.3 [-5.5, +0.9] | 3 / 8 | 0.227 (0.861) | 0.346 (1) | -0.07 | 0.38 [0.06, 1.56] | -8.0 | not shown |
| mobileclip2_b_ft@1 * | 29.33 | 5.135 | -5.3 [-12.7, +2.0] | -5.3 [-14.7, +4.0] | -6.8 [-14.0, +0.2] | 12 / 20 | 0.215 (0.861) | 0.319 (1) | -0.11 | 0.60 [0.27, 1.29] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@2, mobileclip2_b_ft@4, mobileclip2_b_ft@8, mobileclip2_b_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +0.7 | [-8.0, +8.7] | 13 / 12 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +1.3 | [-6.0, +8.7] | 10 / 8 | 0.815 (1) | 0.852 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@8 | +3.3 | [-2.0, +8.7] | 8 / 3 | 0.227 (1) | 0.346 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +5.3 | [-4.0, +14.7] | 20 / 12 | 0.215 (1) | 0.319 (1) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@4 | +0.7 | [-4.0, +5.3] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@8 | +2.7 | [-4.7, +10.0] | 12 / 8 | 0.503 (1) | 0.591 (1) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +4.7 | [-5.3, +14.7] | 22 / 15 | 0.324 (1) | 0.44 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@8 | +2.0 | [-3.3, +7.3] | 8 / 5 | 0.581 (1) | 0.64 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +4.0 | [-5.3, +14.0] | 21 / 15 | 0.405 (1) | 0.5 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +2.0 | [-8.0, +12.0] | 20 / 17 | 0.743 (1) | 0.792 (1) |

# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:05+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b@16 (R1 70.54, 12.859 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 71.32 | 4.038 | +0.8 [-3.1, +4.7] | +0.8 [-3.2, +4.8] | +0.8 [-2.4, +4.3] | -0.1 [-2.3, +2.2] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.5 | equivalent |
| mobileclip2_b@4 * | 67.44 | 20.853 | -3.1 [-8.5, +2.3] | -3.1 [-8.4, +2.2] | -3.1 [-8.3, +1.6] | -2.3 [-5.8, +1.0] | 4 / 8 | 0.388 (0.775) | 0.398 (0.796) | 0.403 (0.806) | -0.07 | 0.50 [0.11, 1.87] | -7.6 | not shown |
| mobileclip2_b@2 * | 65.12 | 40.308 | -5.4 [-12.4, +1.6] | -5.4 [-12.7, +1.5] | -5.4 [-12.3, +1.5] | -4.1 [-8.7, +0.4] | 8 / 15 | 0.21 (0.63) | 0.194 (0.581) | 0.189 (0.566) | -0.12 | 0.53 [0.20, 1.34] | -11.5 | not shown |
| mobileclip2_b@1 * | 62.02 | 37.44 | -8.5 [-16.3, -0.8] | -8.5 [-17.4, +0.0] | -8.5 [-17.4, +0.0] | -5.4 [-10.9, -0.2] | 9 / 20 | 0.0614 (0.246) | 0.0823 (0.329) | 0.111 (0.444) | -0.18 | 0.45 [0.18, 1.03] | -15.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8, mobileclip2_b@4, mobileclip2_b@2, mobileclip2_b@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@8 | mobileclip2_b@16 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@8 | mobileclip2_b@4 | +3.9 | [-0.7, +8.7] | 7 / 2 | 0.18 (1) | 0.181 (1) |
| mobileclip2_b@8 | mobileclip2_b@2 | +6.2 | [+0.7, +12.5] | 13 / 5 | 0.0963 (0.77) | 0.0782 (0.704) |
| mobileclip2_b@8 | mobileclip2_b@1 | +9.3 | [+1.5, +17.5] | 20 / 8 | 0.0357 (0.357) | 0.0431 (0.431) |
| mobileclip2_b@16 | mobileclip2_b@4 | +3.1 | [-2.2, +8.4] | 8 / 4 | 0.388 (1) | 0.398 (1) |
| mobileclip2_b@16 | mobileclip2_b@2 | +5.4 | [-1.5, +12.7] | 15 / 8 | 0.21 (1) | 0.194 (1) |
| mobileclip2_b@16 | mobileclip2_b@1 | +8.5 | [+0.0, +17.4] | 20 / 9 | 0.0614 (0.553) | 0.0823 (0.704) |
| mobileclip2_b@4 | mobileclip2_b@2 | +2.3 | [-2.2, +7.1] | 7 / 4 | 0.549 (1) | 0.508 (1) |
| mobileclip2_b@4 | mobileclip2_b@1 | +5.4 | [-3.0, +13.9] | 18 / 11 | 0.265 (1) | 0.282 (1) |
| mobileclip2_b@2 | mobileclip2_b@1 | +3.1 | [-6.1, +12.3] | 19 / 15 | 0.608 (1) | 0.619 (1) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b@16 (R1 80.62, 12.859 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 82.17 | 4.038 | +1.6 [-1.6, +4.7] | +1.6 [-1.5, +4.7] | +1.6 [-1.4, +4.7] | +0.8 [-0.7, +2.5] | 3 / 1 | 0.625 (1) | 0.621 (1) | 0.628 (1) | +0.04 | 3.00 [0.24, 157.49] | -0.8 | equivalent |
| mobileclip2_b@4 * | 79.07 | 20.853 | -1.6 [-6.2, +2.3] | -1.6 [-6.0, +2.5] | -1.6 [-6.4, +3.0] | -0.3 [-3.0, +2.3] | 3 / 5 | 0.727 (1) | 0.735 (1) | 0.768 (1) | -0.04 | 0.60 [0.09, 3.08] | -5.3 | not shown |
| mobileclip2_b@2 * | 76.74 | 40.308 | -3.9 [-10.1, +2.3] | -3.9 [-10.5, +2.2] | -3.9 [-10.5, +2.5] | -1.5 [-5.8, +2.7] | 6 / 11 | 0.332 (0.997) | 0.336 (1) | 0.363 (1) | -0.09 | 0.55 [0.17, 1.61] | -9.4 | not shown |
| mobileclip2_b@1 * | 74.42 | 37.44 | -6.2 [-13.2, +0.0] | -6.2 [-14.3, +1.5] | -6.2 [-13.1, +0.8] | -3.7 [-9.1, +1.4] | 6 / 14 | 0.115 (0.461) | 0.174 (0.694) | 0.149 (0.598) | -0.15 | 0.43 [0.13, 1.19] | -13.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8, mobileclip2_b@4, mobileclip2_b@2, mobileclip2_b@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@8 | mobileclip2_b@16 | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b@8 | mobileclip2_b@4 | +3.1 | [+0.0, +7.1] | 5 / 1 | 0.219 (1) | 0.221 (1) |
| mobileclip2_b@8 | mobileclip2_b@2 | +5.4 | [+0.0, +11.6] | 11 / 4 | 0.118 (1) | 0.12 (1) |
| mobileclip2_b@8 | mobileclip2_b@1 | +7.8 | [+0.7, +15.5] | 15 / 5 | 0.0414 (0.414) | 0.0632 (0.632) |
| mobileclip2_b@16 | mobileclip2_b@4 | +1.6 | [-2.5, +6.0] | 5 / 3 | 0.727 (1) | 0.735 (1) |
| mobileclip2_b@16 | mobileclip2_b@2 | +3.9 | [-2.2, +10.5] | 11 / 6 | 0.332 (1) | 0.336 (1) |
| mobileclip2_b@16 | mobileclip2_b@1 | +6.2 | [-1.5, +14.3] | 14 / 6 | 0.115 (1) | 0.174 (1) |
| mobileclip2_b@4 | mobileclip2_b@2 | +2.3 | [-2.2, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b@4 | mobileclip2_b@1 | +4.7 | [-3.1, +12.8] | 14 / 8 | 0.286 (1) | 0.33 (1) |
| mobileclip2_b@2 | mobileclip2_b@1 | +2.3 | [-5.7, +10.8] | 15 / 12 | 0.701 (1) | 0.713 (1) |

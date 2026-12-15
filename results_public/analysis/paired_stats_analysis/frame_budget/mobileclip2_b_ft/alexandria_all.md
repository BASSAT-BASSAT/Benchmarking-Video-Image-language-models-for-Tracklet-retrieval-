# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b_ft@16 (R1 76.74, 6.632 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 79.07 | 5.248 | +2.3 [-2.3, +7.0] | +2.3 [-2.3, +7.1] | +2.3 [-1.6, +6.3] | +1.5 [-1.0, +4.2] | 6 / 3 | 0.508 (1) | 0.506 (1) | 0.452 (1) | +0.06 | 2.00 [0.43, 12.36] | -1.6 | non-inferior |
| mobileclip2_b_ft@4 * | 77.52 | 10.105 | +0.8 [-5.4, +7.0] | +0.8 [-5.1, +6.5] | +0.8 [-4.6, +6.3] | +0.6 [-3.0, +4.1] | 9 / 8 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.12 [0.39, 3.35] | -4.1 | non-inferior |
| mobileclip2_b_ft@2 * | 72.87 | 12.99 | -3.9 [-11.6, +3.9] | -3.9 [-10.9, +3.1] | -3.9 [-10.7, +3.3] | -2.6 [-6.9, +1.8] | 10 / 15 | 0.424 (1) | 0.386 (1) | 0.416 (1) | -0.09 | 0.67 [0.27, 1.59] | -9.7 | not shown |
| mobileclip2_b_ft@1 * | 69.77 | 49.536 | -7.0 [-14.0, +0.0] | -7.0 [-13.9, +0.0] | -7.0 [-14.4, +0.7] | -3.9 [-8.3, +0.3] | 7 / 16 | 0.0931 (0.373) | 0.0803 (0.321) | 0.123 (0.492) | -0.16 | 0.44 [0.15, 1.12] | -12.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8, mobileclip2_b_ft@4, mobileclip2_b_ft@2, mobileclip2_b_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +1.6 | [-3.5, +6.9] | 8 / 6 | 0.791 (1) | 0.768 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@16 | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +6.2 | [+0.7, +12.1] | 14 / 6 | 0.115 (0.745) | 0.0768 (0.691) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +9.3 | [+3.3, +15.6] | 16 / 4 | 0.0118 (0.118) | 0.007 (0.07) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@16 | +0.8 | [-5.1, +6.5] | 9 / 8 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +4.7 | [+0.7, +9.4] | 7 / 1 | 0.0703 (0.633) | 0.111 (0.691) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +7.8 | [+0.0, +15.5] | 20 / 10 | 0.0987 (0.745) | 0.0868 (0.691) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +3.9 | [-3.1, +10.9] | 15 / 10 | 0.424 (1) | 0.386 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +7.0 | [+0.0, +13.9] | 16 / 7 | 0.0931 (0.745) | 0.0803 (0.691) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +3.1 | [-4.8, +11.2] | 18 / 14 | 0.597 (1) | 0.57 (1) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b_ft@16 (R1 87.60, 6.632 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 89.92 | 5.248 | +2.3 [-1.6, +6.2] | +2.3 [-1.6, +6.6] | +2.3 [-0.8, +5.8] | +1.6 [-0.5, +4.0] | 5 / 2 | 0.453 (1) | 0.455 (1) | 0.372 (1) | +0.07 | 2.50 [0.41, 26.25] | -0.8 | non-inferior |
| mobileclip2_b_ft@4 * | 87.60 | 10.105 | +0.0 [-4.7, +4.7] | +0.0 [-4.8, +4.9] | +0.0 [-4.3, +4.2] | +0.7 [-2.0, +3.7] | 5 / 5 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.23, 4.35] | -3.9 | equivalent |
| mobileclip2_b_ft@2 * | 84.50 | 12.99 | -3.1 [-9.3, +3.1] | -3.1 [-9.2, +3.0] | -3.1 [-8.6, +2.4] | -1.1 [-4.9, +2.6] | 6 / 10 | 0.454 (1) | 0.471 (1) | 0.429 (1) | -0.09 | 0.60 [0.18, 1.82] | -8.2 | not shown |
| mobileclip2_b_ft@1 * | 82.95 | 49.536 | -4.7 [-10.9, +1.6] | -4.7 [-11.1, +1.4] | -4.7 [-10.2, +1.4] | -2.8 [-6.9, +1.1] | 5 / 11 | 0.21 (0.84) | 0.208 (0.831) | 0.216 (0.863) | -0.13 | 0.45 [0.12, 1.42] | -9.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8, mobileclip2_b_ft@4, mobileclip2_b_ft@2, mobileclip2_b_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +2.3 | [-1.6, +6.3] | 5 / 2 | 0.453 (1) | 0.443 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@16 | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +5.4 | [+0.8, +10.6] | 9 / 2 | 0.0654 (0.589) | 0.065 (0.585) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +7.0 | [+1.5, +13.0] | 12 / 3 | 0.0352 (0.352) | 0.0326 (0.326) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@16 | +0.0 | [-4.8, +4.9] | 5 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +3.1 | [+0.0, +7.2] | 5 / 1 | 0.219 (1) | 0.227 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +4.7 | [-1.9, +11.7] | 13 / 7 | 0.263 (1) | 0.261 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +3.1 | [-3.0, +9.2] | 10 / 6 | 0.454 (1) | 0.471 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +4.7 | [-1.4, +11.1] | 11 / 5 | 0.21 (1) | 0.208 (1) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +1.6 | [-5.3, +8.5] | 11 / 9 | 0.824 (1) | 0.83 (1) |

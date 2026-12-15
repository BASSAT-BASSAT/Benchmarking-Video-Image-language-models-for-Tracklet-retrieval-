# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b_ft@uniform_8 (R1 79.07, 5.248 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_4 * | 77.52 | 10.105 | -1.6 [-7.8, +3.9] | -1.6 [-6.9, +3.5] | -1.6 [-6.2, +3.3] | -0.9 [-4.2, +2.1] | 6 / 8 | 0.791 (1) | 0.768 (1) | 0.758 (0.905) | -0.04 | 0.75 [0.21, 2.46] | -6.0 | not shown |
| mobileclip2_b_ft@uniform_16 * | 76.74 | 6.632 | -2.3 [-7.0, +2.3] | -2.3 [-7.1, +2.3] | -2.3 [-6.3, +1.6] | -1.5 [-4.2, +1.0] | 3 / 6 | 0.508 (1) | 0.506 (1) | 0.452 (0.905) | -0.06 | 0.50 [0.08, 2.34] | -6.3 | not shown |
| mobileclip2_b_ft@diverse_8 * | 75.19 | 4.978 | -3.9 [-7.8, +0.0] | -3.9 [-7.4, -0.8] | -3.9 [-7.3, -0.8] | -2.0 [-4.2, -0.3] | 1 / 6 | 0.125 (0.5) | 0.0585 (0.292) | 0.0608 (0.426) | -0.09 | 0.17 [0.00, 1.37] | -6.8 | not shown |
| mobileclip2_b_ft@diverse_16 * | 74.42 | 5.002 | -4.7 [-9.3, -0.8] | -4.7 [-9.1, -0.8] | -4.7 [-9.0, -0.7] | -2.4 [-5.1, -0.0] | 1 / 7 | 0.0703 (0.352) | 0.0706 (0.292) | 0.0661 (0.426) | -0.11 | 0.14 [0.00, 1.11] | -8.3 | not shown |
| mobileclip2_b_ft@quality_16 * | 74.42 | 7.072 | -4.7 [-10.1, +0.8] | -4.7 [-9.8, +0.7] | -4.7 [-11.3, +2.1] | -2.8 [-5.9, +0.1] | 4 / 10 | 0.18 (0.539) | 0.146 (0.438) | 0.298 (0.894) | -0.11 | 0.40 [0.09, 1.39] | -8.9 | not shown |
| mobileclip2_b_ft@quality_8 * | 71.32 | 8.408 | -7.8 [-14.0, -2.3] | -7.8 [-13.4, -2.4] | -7.8 [-14.6, -0.8] | -4.4 [-7.6, -1.6] | 3 / 13 | 0.0213 (0.149) | 0.0139 (0.0973) | 0.0714 (0.426) | -0.18 | 0.23 [0.04, 0.84] | -12.4 | not shown |
| mobileclip2_b_ft@diverse_4 * | 71.32 | 5.69 | -7.8 [-13.2, -2.3] | -7.8 [-12.9, -3.1] | -7.8 [-13.1, -2.5] | -4.8 [-7.9, -2.1] | 2 / 12 | 0.0129 (0.104) | 0.0065 (0.052) | 0.0171 (0.137) | -0.18 | 0.17 [0.02, 0.75] | -12.1 | not shown |
| mobileclip2_b_ft@quality_4 * | 71.32 | 18.617 | -7.8 [-14.7, -1.6] | -7.8 [-13.7, -2.1] | -7.8 [-15.5, +0.0] | -4.9 [-8.3, -1.6] | 5 / 15 | 0.0414 (0.248) | 0.0212 (0.127) | 0.12 (0.479) | -0.18 | 0.33 [0.09, 0.96] | -12.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@uniform_4, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@diverse_4, mobileclip2_b_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@uniform_4 | +1.6 | [-3.5, +6.9] | 8 / 6 | 0.791 (1) | 0.768 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@uniform_16 | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@diverse_8 | +3.9 | [+0.8, +7.4] | 6 / 1 | 0.125 (1) | 0.0585 (0.585) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@diverse_16 | +4.7 | [+0.8, +9.1] | 7 / 1 | 0.0703 (0.703) | 0.0706 (0.635) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@uniform_16 | +0.8 | [-5.1, +6.5] | 9 / 8 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@diverse_8 | +2.3 | [-3.1, +7.8] | 8 / 5 | 0.581 (1) | 0.576 (1) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@diverse_16 | +3.1 | [-2.3, +8.3] | 9 / 5 | 0.424 (1) | 0.387 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_8 | +1.6 | [-2.8, +6.1] | 6 / 4 | 0.754 (1) | 0.728 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_16 | +2.3 | [-0.8, +6.0] | 4 / 1 | 0.375 (1) | 0.377 (1) |
| mobileclip2_b_ft@diverse_8 | mobileclip2_b_ft@diverse_16 | +0.8 | [-1.7, +3.5] | 3 / 2 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b_ft@uniform_8 (R1 89.92, 5.248 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_4 * | 87.60 | 10.105 | -2.3 [-6.2, +1.6] | -2.3 [-6.3, +1.6] | -2.3 [-6.4, +1.6] | -0.9 [-3.2, +1.4] | 2 / 5 | 0.453 (0.906) | 0.443 (0.886) | 0.45 (1) | -0.07 | 0.40 [0.04, 2.44] | -5.7 | not shown |
| mobileclip2_b_ft@uniform_16 * | 87.60 | 6.632 | -2.3 [-6.2, +1.6] | -2.3 [-6.6, +1.6] | -2.3 [-5.8, +0.8] | -1.6 [-4.0, +0.5] | 2 / 5 | 0.453 (0.906) | 0.455 (0.886) | 0.372 (1) | -0.07 | 0.40 [0.04, 2.44] | -5.8 | not shown |
| mobileclip2_b_ft@quality_16 * | 86.82 | 7.072 | -3.1 [-7.8, +0.8] | -3.1 [-7.6, +0.8] | -3.1 [-7.8, +1.6] | -2.3 [-5.2, +0.1] | 2 / 6 | 0.289 (0.867) | 0.288 (0.865) | 0.354 (1) | -0.10 | 0.33 [0.03, 1.86] | -6.9 | not shown |
| mobileclip2_b_ft@diverse_16 * | 86.05 | 5.002 | -3.9 [-8.5, +0.0] | -3.9 [-8.1, +0.0] | -3.9 [-8.0, +0.0] | -2.3 [-4.7, -0.3] | 1 / 6 | 0.125 (0.5) | 0.126 (0.506) | 0.12 (0.58) | -0.12 | 0.17 [0.00, 1.37] | -7.4 | not shown |
| mobileclip2_b_ft@diverse_8 * | 86.05 | 4.978 | -3.9 [-7.8, -0.8] | -3.9 [-7.5, -0.8] | -3.9 [-7.3, -0.8] | -2.4 [-4.4, -0.8] | 0 / 5 | 0.0625 (0.312) | 0.0598 (0.299) | 0.0608 (0.396) | -0.12 | 0.09 [0.00, 1.09] | -6.8 | not shown |
| mobileclip2_b_ft@quality_8 * | 83.72 | 8.408 | -6.2 [-10.9, -1.6] | -6.2 [-11.5, -1.6] | -6.2 [-11.7, -1.4] | -3.6 [-6.4, -1.2] | 1 / 9 | 0.0215 (0.15) | 0.0238 (0.167) | 0.0566 (0.396) | -0.18 | 0.11 [0.00, 0.80] | -10.6 | not shown |
| mobileclip2_b_ft@quality_4 * | 83.72 | 18.617 | -6.2 [-11.6, -1.6] | -6.2 [-12.0, -1.4] | -6.2 [-12.7, +0.0] | -3.8 [-7.2, -1.1] | 2 / 10 | 0.0386 (0.231) | 0.0393 (0.236) | 0.116 (0.58) | -0.18 | 0.20 [0.02, 0.94] | -11.0 | not shown |
| mobileclip2_b_ft@diverse_4 | 82.17 | 5.69 | -7.8 [-12.4, -3.9] | -7.8 [-12.6, -3.5] | -7.8 [-12.3, -3.5] | -4.8 [-7.7, -2.3] | 0 / 10 | 0.00195 (0.0156) | 0.002 (0.016) | 0.0034 (0.0272) | -0.23 | 0.05 [0.00, 0.45] | -11.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@uniform_4, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@uniform_4 | +2.3 | [-1.6, +6.3] | 5 / 2 | 0.453 (1) | 0.443 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@uniform_16 | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@quality_16 | +3.1 | [-0.8, +7.6] | 6 / 2 | 0.289 (1) | 0.288 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@diverse_16 | +3.9 | [+0.0, +8.1] | 6 / 1 | 0.125 (1) | 0.126 (1) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@uniform_16 | +0.0 | [-4.8, +4.9] | 5 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@quality_16 | +0.8 | [-4.2, +5.9] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@uniform_4 | mobileclip2_b_ft@diverse_16 | +1.6 | [-2.6, +5.9] | 5 / 3 | 0.727 (1) | 0.73 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_16 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_16 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_16 | +0.8 | [-3.8, +5.5] | 5 / 4 | 1 (1) | 1 (1) |

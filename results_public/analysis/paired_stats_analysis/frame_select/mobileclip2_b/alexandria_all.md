# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b@uniform_8 (R1 71.32, 4.038 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@diverse_16 * | 72.09 | 4.234 | +0.8 [-3.1, +4.7] | +0.8 [-3.2, +4.8] | +0.8 [-2.6, +4.1] | +0.3 [-2.0, +2.4] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.5 | equivalent |
| mobileclip2_b@uniform_16 * | 70.54 | 12.859 | -0.8 [-4.7, +3.1] | -0.8 [-4.8, +3.2] | -0.8 [-4.3, +2.4] | +0.1 [-2.2, +2.3] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.1 | equivalent |
| mobileclip2_b@diverse_8 * | 68.22 | 4.184 | -3.1 [-7.8, +1.6] | -3.1 [-8.3, +1.5] | -3.1 [-8.7, +1.6] | -1.8 [-4.5, +0.6] | 3 / 7 | 0.344 (1) | 0.342 (1) | 0.404 (1) | -0.07 | 0.43 [0.07, 1.88] | -7.4 | not shown |
| mobileclip2_b@uniform_4 * | 67.44 | 20.853 | -3.9 [-8.5, +0.8] | -3.9 [-8.7, +0.7] | -3.9 [-8.0, +0.0] | -2.3 [-5.2, +0.5] | 2 / 7 | 0.18 (0.898) | 0.181 (0.904) | 0.127 (0.892) | -0.08 | 0.29 [0.03, 1.50] | -7.9 | not shown |
| mobileclip2_b@quality_16 * | 67.44 | 5.298 | -3.9 [-9.3, +0.8] | -3.9 [-8.8, +0.8] | -3.9 [-8.5, +0.8] | -2.9 [-5.7, -0.1] | 3 / 8 | 0.227 (0.906) | 0.227 (0.908) | 0.215 (1) | -0.08 | 0.38 [0.06, 1.56] | -8.0 | not shown |
| mobileclip2_b@diverse_4 * | 65.89 | 4.39 | -5.4 [-11.6, +0.8] | -5.4 [-11.6, +0.0] | -5.4 [-12.5, +1.5] | -3.6 [-7.3, -0.1] | 5 / 12 | 0.143 (0.861) | 0.121 (0.846) | 0.213 (1) | -0.12 | 0.42 [0.11, 1.27] | -10.6 | not shown |
| mobileclip2_b@quality_8 * | 65.89 | 5.815 | -5.4 [-11.6, +0.0] | -5.4 [-11.4, +0.7] | -5.4 [-11.0, +0.8] | -4.3 [-7.6, -1.0] | 4 / 11 | 0.118 (0.829) | 0.144 (0.863) | 0.138 (0.892) | -0.12 | 0.36 [0.08, 1.23] | -10.5 | not shown |
| mobileclip2_b@quality_4 * | 61.24 | 12.592 | -10.1 [-17.1, -3.9] | -10.1 [-17.7, -3.0] | -10.1 [-16.8, -3.2] | -6.9 [-11.3, -2.8] | 4 / 17 | 0.0072 (0.0576) | 0.0157 (0.126) | 0.0133 (0.106) | -0.21 | 0.24 [0.06, 0.72] | -16.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@diverse_16, mobileclip2_b@uniform_16, mobileclip2_b@diverse_8, mobileclip2_b@uniform_4, mobileclip2_b@quality_16, mobileclip2_b@diverse_4, mobileclip2_b@quality_8, mobileclip2_b@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_8 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_16 | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.624 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@diverse_8 | +3.9 | [-0.7, +8.9] | 7 / 2 | 0.18 (1) | 0.187 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_4 | +4.7 | [-0.7, +9.8] | 9 / 3 | 0.146 (1) | 0.154 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_16 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@diverse_8 | +3.1 | [-1.5, +8.3] | 7 / 3 | 0.344 (1) | 0.342 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_4 | +3.9 | [-0.7, +8.7] | 7 / 2 | 0.18 (1) | 0.181 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_8 | +2.3 | [-3.0, +8.2] | 8 / 5 | 0.581 (1) | 0.589 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@uniform_4 | +3.1 | [-2.2, +8.4] | 8 / 4 | 0.388 (1) | 0.398 (1) |
| mobileclip2_b@diverse_8 | mobileclip2_b@uniform_4 | +0.8 | [-5.1, +6.5] | 8 / 7 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b@uniform_8 (R1 82.17, 4.038 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@diverse_16 * | 81.40 | 4.234 | -0.8 [-3.1, +1.6] | -0.8 [-3.6, +1.6] | -0.8 [-3.6, +1.6] | -0.9 [-2.5, +0.5] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -3.1 | equivalent |
| mobileclip2_b@uniform_16 * | 80.62 | 12.859 | -1.6 [-4.7, +1.6] | -1.6 [-4.7, +1.5] | -1.6 [-4.7, +1.4] | -0.8 [-2.5, +0.7] | 1 / 3 | 0.625 (1) | 0.621 (1) | 0.628 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.1 | equivalent |
| mobileclip2_b@uniform_4 * | 79.07 | 20.853 | -3.1 [-7.0, +0.0] | -3.1 [-7.1, +0.0] | -3.1 [-6.2, -0.7] | -1.1 [-3.6, +1.2] | 1 / 5 | 0.219 (0.656) | 0.221 (0.662) | 0.126 (0.505) | -0.08 | 0.20 [0.00, 1.79] | -6.5 | not shown |
| mobileclip2_b@quality_16 * | 78.29 | 5.298 | -3.9 [-7.8, -0.8] | -3.9 [-7.6, -0.8] | -3.9 [-7.1, -0.8] | -2.5 [-4.7, -0.7] | 0 / 5 | 0.0625 (0.375) | 0.0636 (0.382) | 0.0584 (0.409) | -0.10 | 0.09 [0.00, 1.09] | -6.9 | not shown |
| mobileclip2_b@diverse_8 * | 77.52 | 4.184 | -4.7 [-9.3, -0.8] | -4.7 [-9.4, -0.8] | -4.7 [-10.1, +0.0] | -2.7 [-5.0, -0.7] | 1 / 7 | 0.0703 (0.375) | 0.0712 (0.382) | 0.159 (0.505) | -0.12 | 0.14 [0.00, 1.11] | -8.5 | not shown |
| mobileclip2_b@quality_8 * | 77.52 | 5.815 | -4.7 [-9.3, -0.8] | -4.7 [-9.0, -0.8] | -4.7 [-8.7, -0.8] | -3.5 [-6.1, -1.2] | 1 / 7 | 0.0703 (0.375) | 0.075 (0.382) | 0.0693 (0.416) | -0.12 | 0.14 [0.00, 1.11] | -8.3 | not shown |
| mobileclip2_b@diverse_4 * | 75.97 | 4.39 | -6.2 [-11.6, -1.6] | -6.2 [-11.9, -1.4] | -6.2 [-12.0, -0.8] | -3.8 [-7.2, -0.7] | 2 / 10 | 0.0386 (0.27) | 0.0433 (0.303) | 0.0718 (0.416) | -0.15 | 0.20 [0.02, 0.94] | -10.9 | not shown |
| mobileclip2_b@quality_4 | 72.09 | 12.592 | -10.1 [-16.3, -4.7] | -10.1 [-16.0, -4.8] | -10.1 [-16.2, -4.4] | -6.7 [-10.5, -3.6] | 1 / 14 | 0.000977 (0.00781) | 0.0007 (0.0056) | 0.0037 (0.0296) | -0.24 | 0.07 [0.00, 0.47] | -15.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@diverse_16, mobileclip2_b@uniform_16, mobileclip2_b@uniform_4, mobileclip2_b@quality_16, mobileclip2_b@diverse_8, mobileclip2_b@quality_8, mobileclip2_b@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_8 | mobileclip2_b@diverse_16 | +0.8 | [-1.6, +3.6] | 2 / 1 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_16 | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_4 | +3.1 | [+0.0, +7.1] | 5 / 1 | 0.219 (1) | 0.221 (1) |
| mobileclip2_b@uniform_8 | mobileclip2_b@quality_16 | +3.9 | [+0.8, +7.6] | 5 / 0 | 0.0625 (0.625) | 0.0636 (0.636) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_16 | +0.8 | [-1.7, +3.4] | 2 / 1 | 1 (1) | 1 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_4 | +2.3 | [-1.5, +6.5] | 5 / 2 | 0.453 (1) | 0.457 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@quality_16 | +3.1 | [-0.7, +7.0] | 5 / 1 | 0.219 (1) | 0.225 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@uniform_4 | +1.6 | [-2.5, +6.0] | 5 / 3 | 0.727 (1) | 0.735 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_16 | +2.3 | [-1.5, +6.5] | 5 / 2 | 0.453 (1) | 0.452 (1) |
| mobileclip2_b@uniform_4 | mobileclip2_b@quality_16 | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |

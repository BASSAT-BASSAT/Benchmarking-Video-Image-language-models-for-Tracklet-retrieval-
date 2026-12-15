# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:53+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference languagebind@16 (R1 61.24, 40.688 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 61.24 | 27.682 | +0.0 [-5.4, +5.4] | +0.0 [-5.7, +5.7] | +0.0 [-4.8, +4.8] | -0.4 [-3.5, +2.6] | 7 / 7 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.8 | equivalent |
| languagebind@4 * | 56.59 | 54.661 | -4.7 [-12.4, +3.1] | -4.7 [-11.9, +2.3] | -4.7 [-12.4, +2.3] | -4.4 [-9.0, +0.0] | 9 / 15 | 0.307 (0.615) | 0.289 (0.579) | 0.32 (0.641) | -0.09 | 0.60 [0.23, 1.46] | -10.7 | not shown |
| languagebind@2 * | 51.94 | 109.508 | -9.3 [-17.8, -1.6] | -9.3 [-16.8, -1.6] | -9.3 [-18.3, -1.5] | -7.7 [-12.3, -2.9] | 9 / 21 | 0.0428 (0.128) | 0.0362 (0.109) | 0.05 (0.15) | -0.19 | 0.43 [0.17, 0.98] | -15.7 | not shown |
| languagebind@1 * | 50.39 | 218.363 | -10.9 [-19.4, -2.3] | -10.9 [-18.7, -3.0] | -10.9 [-19.7, -2.1] | -8.7 [-14.3, -3.2] | 9 / 23 | 0.0201 (0.0802) | 0.0175 (0.07) | 0.0258 (0.103) | -0.22 | 0.39 [0.16, 0.88] | -17.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8, languagebind@4, languagebind@2, languagebind@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@16 | languagebind@8 | +0.0 | [-5.7, +5.7] | 7 / 7 | 1 (1) | 1 (1) |
| languagebind@16 | languagebind@4 | +4.7 | [-2.3, +11.9] | 15 / 9 | 0.307 (1) | 0.289 (1) |
| languagebind@16 | languagebind@2 | +9.3 | [+1.6, +16.8] | 21 / 9 | 0.0428 (0.299) | 0.0362 (0.253) |
| languagebind@16 | languagebind@1 | +10.9 | [+3.0, +18.7] | 23 / 9 | 0.0201 (0.181) | 0.0175 (0.157) |
| languagebind@8 | languagebind@4 | +4.7 | [-2.4, +11.8] | 14 / 8 | 0.286 (1) | 0.282 (1) |
| languagebind@8 | languagebind@2 | +9.3 | [+2.3, +16.5] | 19 / 7 | 0.029 (0.232) | 0.022 (0.176) |
| languagebind@8 | languagebind@1 | +10.9 | [+3.8, +18.0] | 22 / 8 | 0.0161 (0.161) | 0.0077 (0.077) |
| languagebind@4 | languagebind@2 | +4.7 | [-0.8, +10.1] | 10 / 4 | 0.18 (1) | 0.177 (1) |
| languagebind@4 | languagebind@1 | +6.2 | [-2.4, +14.6] | 21 / 13 | 0.229 (1) | 0.213 (1) |
| languagebind@2 | languagebind@1 | +1.6 | [-5.4, +8.4] | 15 / 13 | 0.851 (1) | 0.83 (1) |

### alexandria:all - person level - captions `v2` - reference languagebind@16 (R1 74.42, 40.688 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 72.87 | 27.682 | -1.6 [-7.8, +4.7] | -1.6 [-8.6, +5.4] | -1.6 [-7.0, +4.2] | -0.6 [-4.3, +3.1] | 7 / 9 | 0.804 (1) | 0.841 (1) | 0.795 (1) | -0.04 | 0.78 [0.25, 2.35] | -7.4 | not shown |
| languagebind@4 * | 71.32 | 54.661 | -3.1 [-10.1, +3.9] | -3.1 [-10.0, +3.6] | -3.1 [-10.2, +3.2] | -2.5 [-7.0, +1.8] | 8 / 12 | 0.503 (1) | 0.509 (1) | 0.519 (1) | -0.07 | 0.67 [0.24, 1.77] | -8.9 | not shown |
| languagebind@2 * | 66.67 | 109.508 | -7.8 [-14.7, -0.8] | -7.8 [-15.7, +0.7] | -7.8 [-15.2, -0.8] | -5.1 [-10.0, -0.2] | 7 / 17 | 0.0639 (0.256) | 0.1 (0.307) | 0.0538 (0.167) | -0.17 | 0.41 [0.14, 1.04] | -14.5 | not shown |
| languagebind@1 * | 66.67 | 218.363 | -7.8 [-14.7, -0.8] | -7.8 [-15.6, +0.0] | -7.8 [-14.4, -1.4] | -6.6 [-12.0, -1.4] | 7 / 17 | 0.0639 (0.256) | 0.0767 (0.307) | 0.0418 (0.167) | -0.17 | 0.41 [0.14, 1.04] | -14.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8, languagebind@4, languagebind@2, languagebind@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@16 | languagebind@8 | +1.6 | [-5.4, +8.6] | 9 / 7 | 0.804 (1) | 0.841 (1) |
| languagebind@16 | languagebind@4 | +3.1 | [-3.6, +10.0] | 12 / 8 | 0.503 (1) | 0.509 (1) |
| languagebind@16 | languagebind@2 | +7.8 | [-0.7, +15.7] | 17 / 7 | 0.0639 (0.639) | 0.1 (0.904) |
| languagebind@16 | languagebind@1 | +7.8 | [+0.0, +15.6] | 17 / 7 | 0.0639 (0.639) | 0.0767 (0.767) |
| languagebind@8 | languagebind@4 | +1.6 | [-6.8, +9.9] | 12 / 10 | 0.832 (1) | 0.857 (1) |
| languagebind@8 | languagebind@2 | +6.2 | [-1.5, +14.3] | 16 / 8 | 0.152 (1) | 0.167 (1) |
| languagebind@8 | languagebind@1 | +6.2 | [-2.3, +14.7] | 17 / 9 | 0.169 (1) | 0.205 (1) |
| languagebind@4 | languagebind@2 | +4.7 | [-0.8, +10.0] | 9 / 3 | 0.146 (1) | 0.185 (1) |
| languagebind@4 | languagebind@1 | +4.7 | [-4.0, +12.8] | 17 / 11 | 0.345 (1) | 0.368 (1) |
| languagebind@2 | languagebind@1 | +0.0 | [-8.8, +8.5] | 13 / 13 | 1 (1) | 1 (1) |

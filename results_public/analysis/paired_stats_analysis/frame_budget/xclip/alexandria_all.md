# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:53+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference xclip@16 (R1 18.60, 12.661 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@8 * | 20.93 | 8.803 | +2.3 [-3.9, +8.5] | +2.3 [-3.3, +8.4] | +2.3 [-4.0, +9.1] | +0.4 [-3.1, +4.2] | 9 / 6 | 0.607 (1) | 0.602 (1) | 0.653 (1) | +0.06 | 1.50 [0.48, 5.12] | -2.4 | non-inferior |
| xclip@4 * | 20.16 | 16.104 | +1.6 [-4.7, +7.8] | +1.6 [-4.5, +7.5] | +1.6 [-4.0, +7.6] | -0.5 [-5.2, +4.2] | 10 / 8 | 0.815 (1) | 0.794 (1) | 0.796 (1) | +0.04 | 1.25 [0.44, 3.64] | -3.5 | non-inferior |
| xclip@1 * | 17.83 | 64.295 | -0.8 [-8.5, +7.0] | -0.8 [-8.0, +6.5] | -0.8 [-9.2, +7.9] | -4.5 [-10.2, +1.2] | 11 / 12 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.92 [0.37, 2.27] | -6.8 | not shown |
| xclip@2 * | 15.50 | 34.401 | -3.1 [-10.1, +3.9] | -3.1 [-9.8, +3.5] | -3.1 [-9.7, +3.3] | -5.7 [-11.2, -0.1] | 8 / 12 | 0.503 (1) | 0.498 (1) | 0.536 (1) | -0.08 | 0.67 [0.24, 1.77] | -8.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@8, xclip@4, xclip@1, xclip@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@8 | xclip@4 | +0.8 | [-5.0, +6.7] | 9 / 8 | 1 (1) | 1 (1) |
| xclip@8 | xclip@16 | +2.3 | [-3.3, +8.4] | 9 / 6 | 0.607 (1) | 0.602 (1) |
| xclip@8 | xclip@1 | +3.1 | [-4.1, +10.5] | 13 / 9 | 0.523 (1) | 0.542 (1) |
| xclip@8 | xclip@2 | +5.4 | [-0.8, +12.2] | 13 / 6 | 0.167 (1) | 0.161 (1) |
| xclip@4 | xclip@16 | +1.6 | [-4.5, +7.5] | 10 / 8 | 0.815 (1) | 0.794 (1) |
| xclip@4 | xclip@1 | +2.3 | [-4.9, +9.3] | 13 / 10 | 0.678 (1) | 0.679 (1) |
| xclip@4 | xclip@2 | +4.7 | [+0.8, +9.2] | 7 / 1 | 0.0703 (0.703) | 0.068 (0.68) |
| xclip@16 | xclip@1 | +0.8 | [-6.5, +8.0] | 12 / 11 | 1 (1) | 1 (1) |
| xclip@16 | xclip@2 | +3.1 | [-3.5, +9.8] | 12 / 8 | 0.503 (1) | 0.498 (1) |
| xclip@1 | xclip@2 | +2.3 | [-5.6, +10.6] | 15 / 12 | 0.701 (1) | 0.707 (1) |

### alexandria:all - person level - captions `v2` - reference xclip@16 (R1 22.48, 12.661 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@8 * | 24.81 | 8.803 | +2.3 [-3.9, +9.3] | +2.3 [-4.9, +9.7] | +2.3 [-4.7, +9.9] | +1.4 [-3.3, +6.3] | 11 / 8 | 0.648 (1) | 0.679 (1) | 0.678 (1) | +0.05 | 1.38 [0.50, 3.94] | -3.8 | non-inferior |
| xclip@4 * | 24.03 | 16.104 | +1.6 [-5.4, +8.5] | +1.6 [-6.2, +9.0] | +1.6 [-4.3, +7.8] | +0.6 [-5.4, +6.5] | 11 / 9 | 0.824 (1) | 0.841 (1) | 0.811 (1) | +0.04 | 1.22 [0.46, 3.34] | -5.0 | not shown |
| xclip@1 * | 20.93 | 64.295 | -1.6 [-9.3, +6.2] | -1.6 [-10.2, +7.0] | -1.6 [-10.4, +7.8] | -4.8 [-11.8, +1.9] | 12 / 14 | 0.845 (1) | 0.862 (1) | 0.873 (1) | -0.04 | 0.86 [0.36, 2.00] | -8.7 | not shown |
| xclip@2 * | 17.05 | 34.401 | -5.4 [-13.2, +2.3] | -5.4 [-14.3, +3.2] | -5.4 [-13.8, +2.5] | -4.9 [-12.1, +1.9] | 10 / 17 | 0.248 (0.991) | 0.314 (1) | 0.325 (1) | -0.14 | 0.59 [0.24, 1.36] | -12.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@8, xclip@4, xclip@1, xclip@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@8 | xclip@4 | +0.8 | [-6.2, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| xclip@8 | xclip@16 | +2.3 | [-4.9, +9.7] | 11 / 8 | 0.648 (1) | 0.679 (1) |
| xclip@8 | xclip@1 | +3.9 | [-5.1, +13.2] | 16 / 11 | 0.442 (1) | 0.516 (1) |
| xclip@8 | xclip@2 | +7.8 | [+0.0, +15.9] | 17 / 7 | 0.0639 (0.575) | 0.0843 (0.759) |
| xclip@4 | xclip@16 | +1.6 | [-6.2, +9.0] | 11 / 9 | 0.824 (1) | 0.841 (1) |
| xclip@4 | xclip@1 | +3.1 | [-5.0, +11.1] | 13 / 9 | 0.523 (1) | 0.592 (1) |
| xclip@4 | xclip@2 | +7.0 | [+2.3, +12.5] | 10 / 1 | 0.0117 (0.117) | 0.0216 (0.216) |
| xclip@16 | xclip@1 | +1.6 | [-7.0, +10.2] | 14 / 12 | 0.845 (1) | 0.862 (1) |
| xclip@16 | xclip@2 | +5.4 | [-3.2, +14.3] | 17 / 10 | 0.248 (1) | 0.314 (1) |
| xclip@1 | xclip@2 | +3.9 | [-5.6, +13.4] | 18 / 13 | 0.473 (1) | 0.537 (1) |

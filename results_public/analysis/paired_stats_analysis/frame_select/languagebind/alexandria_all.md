# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference languagebind@uniform_8 (R1 61.24, 27.682 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@uniform_16 * | 61.24 | 40.688 | +0.0 [-5.4, +5.4] | +0.0 [-5.7, +5.7] | +0.0 [-4.8, +4.8] | +0.4 [-2.6, +3.5] | 7 / 7 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.8 | equivalent |
| languagebind@diverse_16 * | 59.69 | 40.882 | -1.6 [-7.0, +3.9] | -1.6 [-7.8, +4.3] | -1.6 [-5.8, +2.6] | -1.0 [-5.0, +2.7] | 6 / 8 | 0.791 (1) | 0.799 (1) | 0.731 (1) | -0.03 | 0.75 [0.21, 2.46] | -6.7 | not shown |
| languagebind@diverse_8 * | 58.14 | 26.968 | -3.1 [-10.1, +3.9] | -3.1 [-10.0, +3.5] | -3.1 [-8.2, +2.2] | -2.3 [-6.9, +1.9] | 8 / 12 | 0.503 (1) | 0.51 (1) | 0.387 (1) | -0.06 | 0.67 [0.24, 1.77] | -8.8 | not shown |
| languagebind@quality_16 * | 57.36 | 40.39 | -3.9 [-11.6, +3.9] | -3.9 [-11.0, +3.0] | -3.9 [-10.2, +2.6] | -2.7 [-7.4, +1.6] | 10 / 15 | 0.424 (1) | 0.39 (1) | 0.359 (1) | -0.08 | 0.67 [0.27, 1.59] | -9.8 | not shown |
| languagebind@uniform_4 * | 56.59 | 54.661 | -4.7 [-11.6, +2.3] | -4.7 [-11.8, +2.4] | -4.7 [-13.3, +3.3] | -4.0 [-8.7, +0.5] | 8 / 14 | 0.286 (1) | 0.282 (1) | 0.375 (1) | -0.09 | 0.57 [0.21, 1.46] | -10.7 | not shown |
| languagebind@quality_8 * | 56.59 | 26.808 | -4.7 [-12.4, +2.3] | -4.7 [-11.5, +2.2] | -4.7 [-10.5, +1.5] | -4.4 [-9.1, -0.0] | 9 / 15 | 0.307 (1) | 0.264 (1) | 0.201 (1) | -0.09 | 0.60 [0.23, 1.46] | -10.4 | not shown |
| languagebind@diverse_4 * | 55.04 | 53.46 | -6.2 [-13.2, +0.8] | -6.2 [-13.6, +0.8] | -6.2 [-12.1, +0.0] | -6.1 [-11.3, -1.4] | 7 / 15 | 0.134 (0.937) | 0.139 (0.974) | 0.0956 (0.669) | -0.13 | 0.47 [0.16, 1.22] | -12.3 | not shown |
| languagebind@quality_4 * | 51.94 | 54.446 | -9.3 [-17.8, -0.8] | -9.3 [-16.9, -1.8] | -9.3 [-16.2, -2.6] | -8.0 [-13.0, -3.1] | 10 / 22 | 0.0501 (0.401) | 0.0284 (0.227) | 0.0206 (0.165) | -0.19 | 0.45 [0.19, 1.00] | -15.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@uniform_16, languagebind@diverse_16, languagebind@diverse_8, languagebind@quality_16, languagebind@uniform_4, languagebind@quality_8, languagebind@diverse_4, languagebind@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@uniform_16 | languagebind@uniform_8 | +0.0 | [-5.7, +5.7] | 7 / 7 | 1 (1) | 1 (1) |
| languagebind@uniform_16 | languagebind@diverse_16 | +1.6 | [-4.2, +7.0] | 7 / 5 | 0.774 (1) | 0.797 (1) |
| languagebind@uniform_16 | languagebind@diverse_8 | +3.1 | [-2.9, +9.2] | 10 / 6 | 0.454 (1) | 0.466 (1) |
| languagebind@uniform_16 | languagebind@quality_16 | +3.9 | [-1.7, +9.8] | 11 / 6 | 0.332 (1) | 0.309 (1) |
| languagebind@uniform_8 | languagebind@diverse_16 | +1.6 | [-4.3, +7.8] | 8 / 6 | 0.791 (1) | 0.799 (1) |
| languagebind@uniform_8 | languagebind@diverse_8 | +3.1 | [-3.5, +10.0] | 12 / 8 | 0.503 (1) | 0.51 (1) |
| languagebind@uniform_8 | languagebind@quality_16 | +3.9 | [-3.0, +11.0] | 15 / 10 | 0.424 (1) | 0.39 (1) |
| languagebind@diverse_16 | languagebind@diverse_8 | +1.6 | [-4.1, +7.8] | 8 / 6 | 0.791 (1) | 0.803 (1) |
| languagebind@diverse_16 | languagebind@quality_16 | +2.3 | [-3.1, +7.9] | 10 / 7 | 0.629 (1) | 0.583 (1) |
| languagebind@diverse_8 | languagebind@quality_16 | +0.8 | [-5.8, +7.3] | 12 / 11 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference languagebind@uniform_8 (R1 72.87, 27.682 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@uniform_16 * | 74.42 | 40.688 | +1.6 [-4.7, +7.8] | +1.6 [-5.4, +8.6] | +1.6 [-4.2, +7.0] | +0.6 [-3.1, +4.3] | 9 / 7 | 0.804 (1) | 0.841 (1) | 0.795 (1) | +0.04 | 1.29 [0.43, 4.06] | -4.1 | non-inferior |
| languagebind@diverse_16 * | 73.64 | 40.882 | +0.8 [-5.4, +7.0] | +0.8 [-6.7, +8.3] | +0.8 [-4.1, +5.9] | -0.1 [-4.8, +4.3] | 9 / 8 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.12 [0.39, 3.35] | -5.5 | not shown |
| languagebind@uniform_4 * | 71.32 | 54.661 | -1.6 [-8.5, +5.4] | -1.6 [-9.9, +6.8] | -1.6 [-9.6, +6.3] | -1.9 [-7.4, +3.3] | 10 / 12 | 0.832 (1) | 0.857 (1) | 0.853 (1) | -0.03 | 0.83 [0.32, 2.10] | -8.6 | not shown |
| languagebind@diverse_8 * | 70.54 | 26.968 | -2.3 [-9.3, +4.7] | -2.3 [-10.7, +5.8] | -2.3 [-8.2, +4.0] | -2.4 [-7.7, +2.5] | 9 / 12 | 0.664 (1) | 0.722 (1) | 0.632 (1) | -0.05 | 0.75 [0.28, 1.94] | -9.3 | not shown |
| languagebind@quality_16 * | 68.99 | 40.39 | -3.9 [-11.6, +3.1] | -3.9 [-11.8, +3.4] | -3.9 [-10.6, +3.2] | -2.6 [-7.4, +1.7] | 9 / 14 | 0.405 (1) | 0.429 (1) | 0.386 (1) | -0.09 | 0.64 [0.25, 1.59] | -10.4 | not shown |
| languagebind@quality_8 * | 68.22 | 26.808 | -4.7 [-12.4, +3.1] | -4.7 [-11.8, +1.6] | -4.7 [-11.9, +2.7] | -4.1 [-9.0, +0.1] | 10 / 16 | 0.327 (1) | 0.264 (1) | 0.3 (1) | -0.10 | 0.62 [0.25, 1.46] | -10.7 | not shown |
| languagebind@diverse_4 * | 67.44 | 53.46 | -5.4 [-12.4, +1.6] | -5.4 [-13.7, +2.9] | -5.4 [-11.6, +0.8] | -5.7 [-11.5, -0.3] | 7 / 14 | 0.189 (1) | 0.275 (1) | 0.163 (1) | -0.12 | 0.50 [0.17, 1.32] | -12.3 | not shown |
| languagebind@quality_4 * | 61.24 | 54.446 | -11.6 [-19.4, -3.9] | -11.6 [-19.2, -4.4] | -11.6 [-18.5, -5.2] | -8.9 [-14.0, -4.3] | 7 / 22 | 0.00813 (0.065) | 0.0063 (0.0504) | 0.0025 (0.02) | -0.25 | 0.32 [0.11, 0.77] | -18.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@uniform_16, languagebind@diverse_16, languagebind@uniform_4, languagebind@diverse_8, languagebind@quality_16, languagebind@quality_8, languagebind@diverse_4, languagebind@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@uniform_16 | languagebind@diverse_16 | +0.8 | [-4.9, +6.2] | 6 / 5 | 1 (1) | 1 (1) |
| languagebind@uniform_16 | languagebind@uniform_8 | +1.6 | [-5.4, +8.6] | 9 / 7 | 0.804 (1) | 0.841 (1) |
| languagebind@uniform_16 | languagebind@uniform_4 | +3.1 | [-3.6, +10.0] | 12 / 8 | 0.503 (1) | 0.509 (1) |
| languagebind@uniform_16 | languagebind@diverse_8 | +3.9 | [-1.5, +9.6] | 9 / 4 | 0.267 (1) | 0.276 (1) |
| languagebind@diverse_16 | languagebind@uniform_8 | +0.8 | [-6.7, +8.3] | 9 / 8 | 1 (1) | 1 (1) |
| languagebind@diverse_16 | languagebind@uniform_4 | +2.3 | [-4.4, +9.0] | 11 / 8 | 0.648 (1) | 0.644 (1) |
| languagebind@diverse_16 | languagebind@diverse_8 | +3.1 | [-2.3, +9.0] | 8 / 4 | 0.388 (1) | 0.432 (1) |
| languagebind@uniform_8 | languagebind@uniform_4 | +1.6 | [-6.8, +9.9] | 12 / 10 | 0.832 (1) | 0.857 (1) |
| languagebind@uniform_8 | languagebind@diverse_8 | +2.3 | [-5.8, +10.7] | 12 / 9 | 0.664 (1) | 0.722 (1) |
| languagebind@uniform_4 | languagebind@diverse_8 | +0.8 | [-5.1, +6.8] | 8 / 7 | 1 (1) | 1 (1) |

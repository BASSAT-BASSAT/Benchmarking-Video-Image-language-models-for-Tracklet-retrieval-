# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:05+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference xclip@uniform_8 (R1 20.93, 8.803 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@diverse_16 * | 20.16 | 12.81 | -0.8 [-6.2, +4.7] | -0.8 [-6.8, +5.0] | -0.8 [-7.8, +5.9] | +1.1 [-2.9, +4.9] | 6 / 7 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.86 [0.24, 2.98] | -5.8 | not shown |
| xclip@diverse_8 * | 20.16 | 8.88 | -0.8 [-7.0, +5.4] | -0.8 [-6.7, +5.1] | -0.8 [-6.0, +4.8] | -0.7 [-4.8, +3.4] | 8 / 9 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.89 [0.30, 2.60] | -5.7 | not shown |
| xclip@uniform_4 * | 20.16 | 16.104 | -0.8 [-7.0, +5.4] | -0.8 [-6.7, +5.0] | -0.8 [-5.7, +4.4] | -0.9 [-5.6, +3.6] | 8 / 9 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.89 [0.30, 2.60] | -5.8 | not shown |
| xclip@uniform_16 * | 18.60 | 12.661 | -2.3 [-8.5, +3.9] | -2.3 [-8.4, +3.3] | -2.3 [-9.1, +4.0] | -0.4 [-4.2, +3.1] | 6 / 9 | 0.607 (1) | 0.602 (1) | 0.653 (1) | -0.06 | 0.67 [0.20, 2.10] | -7.4 | not shown |
| xclip@quality_4 * | 17.83 | 17.823 | -3.1 [-9.3, +3.1] | -3.1 [-9.9, +3.8] | -3.1 [-10.3, +3.9] | -3.7 [-8.8, +1.5] | 7 / 11 | 0.481 (1) | 0.507 (1) | 0.53 (1) | -0.08 | 0.64 [0.21, 1.80] | -8.8 | not shown |
| xclip@quality_8 * | 17.05 | 8.218 | -3.9 [-9.3, +1.6] | -3.9 [-9.2, +1.6] | -3.9 [-9.5, +1.4] | -2.4 [-6.6, +1.8] | 4 / 9 | 0.267 (1) | 0.259 (1) | 0.272 (1) | -0.10 | 0.44 [0.10, 1.59] | -8.4 | not shown |
| xclip@quality_16 * | 16.28 | 12.653 | -4.7 [-10.1, +0.8] | -4.7 [-10.8, +0.8] | -4.7 [-10.9, +1.6] | -3.4 [-7.7, +0.6] | 4 / 10 | 0.18 (1) | 0.205 (1) | 0.246 (1) | -0.12 | 0.40 [0.09, 1.39] | -9.7 | not shown |
| xclip@diverse_4 | 10.85 | 16.466 | -10.1 [-16.3, -4.7] | -10.1 [-16.1, -4.7] | -10.1 [-17.3, -3.3] | -7.6 [-12.3, -3.3] | 2 / 15 | 0.00235 (0.0188) | 0.0008 (0.0064) | 0.0139 (0.111) | -0.28 | 0.13 [0.01, 0.57] | -15.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@diverse_16, xclip@diverse_8, xclip@uniform_4, xclip@uniform_16, xclip@quality_4, xclip@quality_8, xclip@quality_16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@uniform_8 | xclip@diverse_16 | +0.8 | [-5.0, +6.8] | 7 / 6 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@diverse_8 | +0.8 | [-5.1, +6.7] | 9 / 8 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@uniform_4 | +0.8 | [-5.0, +6.7] | 9 / 8 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@uniform_16 | +2.3 | [-3.3, +8.4] | 9 / 6 | 0.607 (1) | 0.602 (1) |
| xclip@diverse_16 | xclip@diverse_8 | +0.0 | [-4.8, +4.8] | 6 / 6 | 1 (1) | 1 (1) |
| xclip@diverse_16 | xclip@uniform_4 | +0.0 | [-6.7, +6.8] | 10 / 10 | 1 (1) | 1 (1) |
| xclip@diverse_16 | xclip@uniform_16 | +1.6 | [-3.9, +7.4] | 8 / 6 | 0.791 (1) | 0.79 (1) |
| xclip@diverse_8 | xclip@uniform_4 | +0.0 | [-6.4, +6.5] | 9 / 9 | 1 (1) | 1 (1) |
| xclip@diverse_8 | xclip@uniform_16 | +1.6 | [-4.7, +8.1] | 11 / 9 | 0.824 (1) | 0.812 (1) |
| xclip@uniform_4 | xclip@uniform_16 | +1.6 | [-4.5, +7.5] | 10 / 8 | 0.815 (1) | 0.794 (1) |

### alexandria:all - person level - captions `v2` - reference xclip@uniform_8 (R1 24.81, 8.803 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@uniform_4 * | 24.03 | 16.104 | -0.8 [-7.8, +6.2] | -0.8 [-8.0, +6.2] | -0.8 [-6.2, +4.8] | -0.8 [-6.6, +4.8] | 9 / 10 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.90 [0.32, 2.46] | -6.7 | not shown |
| xclip@diverse_8 * | 24.03 | 8.88 | -0.8 [-7.0, +5.4] | -0.8 [-8.1, +6.5] | -0.8 [-6.6, +5.1] | -1.4 [-6.2, +3.5] | 9 / 10 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.90 [0.32, 2.46] | -6.9 | not shown |
| xclip@diverse_16 * | 23.26 | 12.81 | -1.6 [-7.8, +4.7] | -1.6 [-8.9, +5.2] | -1.6 [-9.2, +5.6] | -0.2 [-5.3, +4.6] | 7 / 9 | 0.804 (1) | 0.845 (1) | 0.84 (1) | -0.04 | 0.78 [0.25, 2.35] | -7.7 | not shown |
| xclip@uniform_16 * | 22.48 | 12.661 | -2.3 [-9.3, +3.9] | -2.3 [-9.7, +4.9] | -2.3 [-9.9, +4.7] | -1.4 [-6.3, +3.3] | 8 / 11 | 0.648 (1) | 0.679 (1) | 0.678 (1) | -0.05 | 0.73 [0.25, 1.99] | -8.5 | not shown |
| xclip@quality_16 * | 21.71 | 12.653 | -3.1 [-10.1, +3.9] | -3.1 [-11.6, +4.7] | -3.1 [-10.6, +4.4] | -3.1 [-9.6, +3.0] | 8 / 12 | 0.503 (1) | 0.591 (1) | 0.544 (1) | -0.07 | 0.67 [0.24, 1.77] | -10.3 | not shown |
| xclip@quality_8 * | 20.16 | 8.218 | -4.7 [-10.9, +1.6] | -4.7 [-12.1, +2.4] | -4.7 [-11.3, +1.5] | -3.7 [-9.4, +1.7] | 6 / 12 | 0.238 (1) | 0.301 (1) | 0.24 (1) | -0.11 | 0.50 [0.15, 1.44] | -10.9 | not shown |
| xclip@quality_4 * | 20.16 | 17.823 | -4.7 [-11.6, +2.3] | -4.7 [-13.4, +3.7] | -4.7 [-12.4, +3.3] | -5.3 [-12.4, +1.3] | 8 / 14 | 0.286 (1) | 0.38 (1) | 0.351 (1) | -0.11 | 0.57 [0.21, 1.46] | -11.9 | not shown |
| xclip@diverse_4 | 13.18 | 16.466 | -11.6 [-17.8, -6.2] | -11.6 [-18.3, -5.7] | -11.6 [-18.8, -5.2] | -8.6 [-14.1, -3.4] | 1 / 16 | 0.000275 (0.0022) | 0.0002 (0.0016) | 0.0031 (0.0248) | -0.30 | 0.06 [0.00, 0.40] | -17.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@uniform_4, xclip@diverse_8, xclip@diverse_16, xclip@uniform_16, xclip@quality_16, xclip@quality_8, xclip@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@uniform_8 | xclip@uniform_4 | +0.8 | [-6.2, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@diverse_8 | +0.8 | [-6.5, +8.1] | 10 / 9 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@diverse_16 | +1.6 | [-5.2, +8.9] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| xclip@uniform_8 | xclip@uniform_16 | +2.3 | [-4.9, +9.7] | 11 / 8 | 0.648 (1) | 0.679 (1) |
| xclip@uniform_4 | xclip@diverse_8 | +0.0 | [-8.1, +7.8] | 11 / 11 | 1 (1) | 1 (1) |
| xclip@uniform_4 | xclip@diverse_16 | +0.8 | [-7.0, +8.6] | 10 / 9 | 1 (1) | 1 (1) |
| xclip@uniform_4 | xclip@uniform_16 | +1.6 | [-6.2, +9.0] | 11 / 9 | 0.824 (1) | 0.841 (1) |
| xclip@diverse_8 | xclip@diverse_16 | +0.8 | [-4.6, +6.4] | 6 / 5 | 1 (1) | 1 (1) |
| xclip@diverse_8 | xclip@uniform_16 | +1.6 | [-5.8, +9.2] | 11 / 9 | 0.824 (1) | 0.84 (1) |
| xclip@diverse_16 | xclip@uniform_16 | +0.8 | [-5.0, +6.8] | 8 / 7 | 1 (1) | 1 (1) |

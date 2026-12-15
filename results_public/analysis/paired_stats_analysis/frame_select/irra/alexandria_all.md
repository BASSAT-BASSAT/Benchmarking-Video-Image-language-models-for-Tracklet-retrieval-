# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference irra@uniform_8 (R1 71.32, 5.764 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@uniform_16 * | 69.77 | 5.67 | -1.6 [-6.2, +3.1] | -1.6 [-5.9, +2.5] | -1.6 [-6.1, +3.4] | -0.9 [-3.4, +1.4] | 4 / 6 | 0.754 (1) | 0.722 (1) | 0.756 (1) | -0.03 | 0.67 [0.14, 2.81] | -5.1 | not shown |
| irra@uniform_4 * | 68.99 | 5.637 | -2.3 [-8.5, +3.9] | -2.3 [-7.4, +2.5] | -2.3 [-8.8, +4.9] | -2.0 [-5.1, +0.9] | 7 / 10 | 0.629 (1) | 0.551 (1) | 0.67 (1) | -0.05 | 0.70 [0.23, 2.04] | -6.6 | not shown |
| irra@diverse_16 * | 68.22 | 5.646 | -3.1 [-8.5, +2.3] | -3.1 [-8.1, +1.6] | -3.1 [-8.5, +2.5] | -1.7 [-4.6, +0.9] | 4 / 8 | 0.388 (1) | 0.343 (1) | 0.429 (1) | -0.07 | 0.50 [0.11, 1.87] | -7.2 | not shown |
| irra@diverse_8 * | 68.22 | 6.463 | -3.1 [-8.5, +2.3] | -3.1 [-8.0, +1.6] | -3.1 [-9.2, +3.4] | -1.8 [-4.7, +0.9] | 5 / 9 | 0.424 (1) | 0.34 (1) | 0.491 (1) | -0.07 | 0.56 [0.15, 1.85] | -7.1 | not shown |
| irra@quality_16 * | 68.22 | 5.532 | -3.1 [-10.1, +3.9] | -3.1 [-8.6, +2.5] | -3.1 [-11.4, +5.4] | -3.0 [-6.3, +0.3] | 8 / 12 | 0.503 (1) | 0.424 (1) | 0.613 (1) | -0.07 | 0.67 [0.24, 1.77] | -7.7 | not shown |
| irra@diverse_4 * | 65.12 | 6.291 | -6.2 [-14.0, +1.6] | -6.2 [-13.0, +0.0] | -6.2 [-13.9, +2.4] | -5.2 [-9.6, -1.1] | 10 / 18 | 0.185 (1) | 0.116 (0.697) | 0.235 (1) | -0.13 | 0.56 [0.23, 1.27] | -11.9 | not shown |
| irra@quality_8 * | 62.79 | 5.536 | -8.5 [-15.5, -2.3] | -8.5 [-14.3, -2.5] | -8.5 [-15.7, -0.9] | -5.3 [-8.6, -2.0] | 4 / 15 | 0.0192 (0.134) | 0.0126 (0.0882) | 0.0611 (0.428) | -0.18 | 0.27 [0.06, 0.84] | -13.4 | not shown |
| irra@quality_4 | 58.14 | 6.333 | -13.2 [-20.9, -5.4] | -13.2 [-19.6, -6.7] | -13.2 [-21.6, -4.2] | -8.9 [-12.9, -5.0] | 6 / 23 | 0.00232 (0.0185) | 0.0004 (0.0032) | 0.0145 (0.116) | -0.28 | 0.26 [0.09, 0.66] | -18.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@uniform_16, irra@uniform_4, irra@diverse_16, irra@diverse_8, irra@quality_16, irra@diverse_4, irra@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@uniform_8 | irra@uniform_16 | +1.6 | [-2.5, +5.9] | 6 / 4 | 0.754 (1) | 0.722 (1) |
| irra@uniform_8 | irra@uniform_4 | +2.3 | [-2.5, +7.4] | 10 / 7 | 0.629 (1) | 0.551 (1) |
| irra@uniform_8 | irra@diverse_16 | +3.1 | [-1.6, +8.1] | 8 / 4 | 0.388 (1) | 0.343 (1) |
| irra@uniform_8 | irra@diverse_8 | +3.1 | [-1.6, +8.0] | 9 / 5 | 0.424 (1) | 0.34 (1) |
| irra@uniform_16 | irra@uniform_4 | +0.8 | [-5.1, +6.6] | 10 / 9 | 1 (1) | 1 (1) |
| irra@uniform_16 | irra@diverse_16 | +1.6 | [-3.1, +6.5] | 6 / 4 | 0.754 (1) | 0.757 (1) |
| irra@uniform_16 | irra@diverse_8 | +1.6 | [-3.1, +6.5] | 7 / 5 | 0.774 (1) | 0.753 (1) |
| irra@uniform_4 | irra@diverse_16 | +0.8 | [-5.8, +7.5] | 11 / 10 | 1 (1) | 1 (1) |
| irra@uniform_4 | irra@diverse_8 | +0.8 | [-4.6, +6.5] | 8 / 7 | 1 (1) | 1 (1) |
| irra@diverse_16 | irra@diverse_8 | +0.0 | [-5.3, +5.2] | 6 / 6 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference irra@uniform_8 (R1 86.82, 5.764 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@uniform_16 * | 86.05 | 5.67 | -0.8 [-3.9, +2.3] | -0.8 [-4.1, +2.5] | -0.8 [-4.0, +2.6] | -0.6 [-2.5, +1.2] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.7 | equivalent |
| irra@quality_16 * | 86.05 | 5.532 | -0.8 [-5.4, +3.9] | -0.8 [-4.9, +3.1] | -0.8 [-6.0, +4.9] | -1.3 [-4.0, +1.1] | 4 / 5 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -4.1 | equivalent |
| irra@diverse_8 * | 84.50 | 6.463 | -2.3 [-7.0, +2.3] | -2.3 [-6.5, +1.6] | -2.3 [-7.3, +2.5] | -1.3 [-3.7, +0.9] | 3 / 6 | 0.508 (1) | 0.448 (1) | 0.557 (1) | -0.07 | 0.50 [0.08, 2.34] | -5.8 | not shown |
| irra@diverse_16 * | 84.50 | 5.646 | -2.3 [-7.0, +2.3] | -2.3 [-7.1, +2.3] | -2.3 [-6.7, +2.4] | -1.5 [-4.1, +0.8] | 3 / 6 | 0.508 (1) | 0.507 (1) | 0.499 (1) | -0.07 | 0.50 [0.08, 2.34] | -6.3 | not shown |
| irra@uniform_4 * | 83.72 | 5.637 | -3.1 [-7.8, +1.6] | -3.1 [-7.5, +0.8] | -3.1 [-8.7, +2.7] | -2.0 [-4.6, +0.4] | 3 / 7 | 0.344 (1) | 0.298 (1) | 0.46 (1) | -0.09 | 0.43 [0.07, 1.88] | -6.7 | not shown |
| irra@quality_8 * | 79.84 | 5.536 | -7.0 [-12.4, -1.6] | -7.0 [-12.4, -1.6] | -7.0 [-13.8, +0.0] | -4.3 [-7.6, -1.4] | 2 / 11 | 0.0225 (0.157) | 0.024 (0.157) | 0.109 (0.717) | -0.19 | 0.18 [0.02, 0.83] | -11.5 | not shown |
| irra@diverse_4 * | 79.84 | 6.291 | -7.0 [-13.2, -1.6] | -7.0 [-12.6, -1.6] | -7.0 [-13.4, +0.0] | -5.5 [-9.6, -1.8] | 3 / 12 | 0.0352 (0.211) | 0.0225 (0.157) | 0.102 (0.717) | -0.19 | 0.25 [0.05, 0.93] | -11.7 | not shown |
| irra@quality_4 * | 75.97 | 6.333 | -10.9 [-17.8, -3.9] | -10.9 [-18.0, -4.0] | -10.9 [-18.8, -2.5] | -7.2 [-11.7, -3.0] | 4 / 18 | 0.00434 (0.0347) | 0.0068 (0.0544) | 0.0324 (0.259) | -0.28 | 0.22 [0.05, 0.67] | -16.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@uniform_16, irra@quality_16, irra@diverse_8, irra@diverse_16, irra@uniform_4, irra@quality_8, irra@diverse_4, irra@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@uniform_8 | irra@uniform_16 | +0.8 | [-2.5, +4.1] | 3 / 2 | 1 (1) | 1 (1) |
| irra@uniform_8 | irra@quality_16 | +0.8 | [-3.1, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| irra@uniform_8 | irra@diverse_8 | +2.3 | [-1.6, +6.5] | 6 / 3 | 0.508 (1) | 0.448 (1) |
| irra@uniform_8 | irra@diverse_16 | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.507 (1) |
| irra@uniform_16 | irra@quality_16 | +0.0 | [-3.1, +3.1] | 3 / 3 | 1 (1) | 1 (1) |
| irra@uniform_16 | irra@diverse_8 | +1.6 | [-3.1, +6.5] | 7 / 5 | 0.774 (1) | 0.753 (1) |
| irra@uniform_16 | irra@diverse_16 | +1.6 | [-2.5, +6.0] | 5 / 3 | 0.727 (1) | 0.718 (1) |
| irra@quality_16 | irra@diverse_8 | +1.6 | [-3.2, +6.5] | 6 / 4 | 0.754 (1) | 0.757 (1) |
| irra@quality_16 | irra@diverse_16 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.734 (1) |
| irra@diverse_8 | irra@diverse_16 | +0.0 | [-4.8, +4.8] | 5 / 5 | 1 (1) | 1 (1) |

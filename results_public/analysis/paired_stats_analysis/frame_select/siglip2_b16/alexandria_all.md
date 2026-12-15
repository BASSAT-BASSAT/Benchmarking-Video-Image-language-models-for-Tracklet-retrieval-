# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:27+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16@uniform_8 (R1 72.87, 4.432 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@quality_8 * | 74.42 | 7.948 | +1.6 [-5.4, +8.5] | +1.6 [-4.1, +7.1] | +1.6 [-4.4, +8.0] | +0.2 [-3.1, +3.4] | 11 / 9 | 0.824 (1) | 0.791 (1) | 0.807 (1) | +0.04 | 1.22 [0.46, 3.34] | -3.2 | non-inferior |
| siglip2_b16@quality_16 * | 72.09 | 5.741 | -0.8 [-7.0, +5.4] | -0.8 [-6.3, +4.7] | -0.8 [-6.6, +5.3] | +0.2 [-2.8, +3.2] | 8 / 9 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.89 [0.30, 2.60] | -5.5 | not shown |
| siglip2_b16@uniform_16 * | 72.09 | 15.537 | -0.8 [-4.7, +3.1] | -0.8 [-4.9, +3.2] | -0.8 [-5.8, +3.4] | +0.2 [-2.4, +2.6] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.2 | equivalent |
| siglip2_b16@diverse_16 * | 72.09 | 4.677 | -0.8 [-5.4, +3.9] | -0.8 [-5.4, +3.8] | -0.8 [-5.2, +4.0] | +0.0 [-2.7, +2.6] | 4 / 5 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -4.7 | equivalent |
| siglip2_b16@diverse_8 * | 72.09 | 4.695 | -0.8 [-6.2, +4.7] | -0.8 [-6.3, +4.7] | -0.8 [-6.8, +5.0] | -1.7 [-5.2, +1.5] | 6 / 7 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.86 [0.24, 2.98] | -5.5 | not shown |
| siglip2_b16@uniform_4 * | 69.77 | 28.079 | -3.1 [-9.3, +3.1] | -3.1 [-8.8, +2.4] | -3.1 [-10.2, +4.0] | -2.3 [-5.7, +1.0] | 7 / 11 | 0.481 (1) | 0.419 (1) | 0.54 (1) | -0.07 | 0.64 [0.21, 1.80] | -7.9 | not shown |
| siglip2_b16@diverse_4 * | 67.44 | 4.802 | -5.4 [-11.6, +0.8] | -5.4 [-11.9, +0.7] | -5.4 [-12.9, +2.2] | -4.5 [-8.5, -0.7] | 6 / 13 | 0.167 (1) | 0.147 (1) | 0.252 (1) | -0.12 | 0.46 [0.14, 1.30] | -10.8 | not shown |
| siglip2_b16@quality_4 * | 65.12 | 14.33 | -7.8 [-15.5, -0.8] | -7.8 [-14.5, -1.5] | -7.8 [-15.0, +0.0] | -4.7 [-8.8, -0.9] | 7 / 17 | 0.0639 (0.511) | 0.0441 (0.353) | 0.0806 (0.645) | -0.17 | 0.41 [0.14, 1.04] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@quality_8, siglip2_b16@quality_16, siglip2_b16@uniform_16, siglip2_b16@diverse_16, siglip2_b16@diverse_8, siglip2_b16@uniform_4, siglip2_b16@diverse_4, siglip2_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@quality_8 | siglip2_b16@uniform_8 | +1.6 | [-4.1, +7.1] | 11 / 9 | 0.824 (1) | 0.791 (1) |
| siglip2_b16@quality_8 | siglip2_b16@quality_16 | +2.3 | [-1.6, +6.4] | 5 / 2 | 0.453 (1) | 0.453 (1) |
| siglip2_b16@quality_8 | siglip2_b16@uniform_16 | +2.3 | [-2.5, +7.3] | 10 / 7 | 0.629 (1) | 0.548 (1) |
| siglip2_b16@quality_8 | siglip2_b16@diverse_16 | +2.3 | [-2.5, +7.2] | 9 / 6 | 0.607 (1) | 0.547 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@quality_16 | +0.8 | [-4.7, +6.3] | 9 / 8 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@uniform_16 | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_16 | +0.8 | [-3.8, +5.4] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16@quality_16 | siglip2_b16@uniform_16 | +0.0 | [-4.9, +4.8] | 7 / 7 | 1 (1) | 1 (1) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +0.0 | [-4.4, +4.2] | 6 / 6 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16@uniform_8 (R1 88.37, 4.432 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@quality_8 * | 89.15 | 7.948 | +0.8 [-3.9, +5.4] | +0.8 [-4.6, +6.3] | +0.8 [-3.9, +5.4] | +0.1 [-3.2, +3.6] | 6 / 5 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.20 [0.31, 4.97] | -3.8 | non-inferior |
| siglip2_b16@quality_16 * | 86.82 | 5.741 | -1.6 [-6.2, +2.3] | -1.6 [-6.1, +2.5] | -1.6 [-5.9, +2.7] | -0.3 [-2.9, +2.1] | 3 / 5 | 0.727 (1) | 0.735 (1) | 0.726 (1) | -0.05 | 0.60 [0.09, 3.08] | -5.3 | not shown |
| siglip2_b16@diverse_16 * | 86.05 | 4.677 | -2.3 [-6.2, +0.8] | -2.3 [-5.4, +0.0] | -2.3 [-5.8, +0.8] | -1.0 [-3.1, +0.5] | 1 / 4 | 0.375 (1) | 0.261 (1) | 0.371 (1) | -0.07 | 0.25 [0.01, 2.53] | -4.8 | equivalent |
| siglip2_b16@uniform_4 * | 85.27 | 28.079 | -3.1 [-7.8, +1.6] | -3.1 [-8.1, +1.6] | -3.1 [-7.7, +1.7] | -1.5 [-4.5, +1.3] | 3 / 7 | 0.344 (1) | 0.347 (1) | 0.354 (1) | -0.09 | 0.43 [0.07, 1.88] | -7.3 | not shown |
| siglip2_b16@uniform_16 * | 85.27 | 15.537 | -3.1 [-7.0, +0.8] | -3.1 [-6.4, -0.7] | -3.1 [-7.6, +0.8] | -1.6 [-3.5, -0.1] | 1 / 5 | 0.219 (1) | 0.128 (0.638) | 0.307 (1) | -0.09 | 0.20 [0.00, 1.79] | -5.8 | not shown |
| siglip2_b16@diverse_8 * | 83.72 | 4.695 | -4.7 [-8.5, -1.6] | -4.7 [-8.7, -1.5] | -4.7 [-10.2, -0.8] | -3.2 [-6.1, -0.9] | 0 / 6 | 0.0312 (0.219) | 0.0306 (0.214) | 0.124 (0.746) | -0.13 | 0.08 [0.00, 0.85] | -8.0 | not shown |
| siglip2_b16@quality_4 * | 82.17 | 14.33 | -6.2 [-11.6, -0.8] | -6.2 [-12.2, -0.8] | -6.2 [-12.0, -0.8] | -3.8 [-7.4, -0.4] | 3 / 11 | 0.0574 (0.344) | 0.0573 (0.344) | 0.0749 (0.524) | -0.18 | 0.27 [0.05, 1.03] | -11.1 | not shown |
| siglip2_b16@diverse_4 | 78.29 | 4.802 | -10.1 [-15.5, -5.4] | -10.1 [-15.4, -5.3] | -10.1 [-16.8, -4.0] | -6.3 [-9.7, -3.3] | 0 / 13 | 0.000244 (0.00195) | 0.0003 (0.0024) | 0.003 (0.024) | -0.27 | 0.04 [0.00, 0.33] | -14.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@quality_8, siglip2_b16@quality_16, siglip2_b16@diverse_16, siglip2_b16@uniform_4, siglip2_b16@uniform_16, siglip2_b16@diverse_8, siglip2_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@quality_8 | siglip2_b16@uniform_8 | +0.8 | [-4.6, +6.3] | 6 / 5 | 1 (1) | 1 (1) |
| siglip2_b16@quality_8 | siglip2_b16@quality_16 | +2.3 | [-1.7, +7.0] | 5 / 2 | 0.453 (1) | 0.533 (1) |
| siglip2_b16@quality_8 | siglip2_b16@diverse_16 | +3.1 | [-1.7, +8.5] | 7 / 3 | 0.344 (1) | 0.396 (1) |
| siglip2_b16@quality_8 | siglip2_b16@uniform_4 | +3.9 | [-3.2, +11.3] | 10 / 5 | 0.302 (1) | 0.421 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@quality_16 | +1.6 | [-2.5, +6.1] | 5 / 3 | 0.727 (1) | 0.735 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_16 | +2.3 | [+0.0, +5.4] | 4 / 1 | 0.375 (1) | 0.261 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@uniform_4 | +3.1 | [-1.6, +8.1] | 7 / 3 | 0.344 (1) | 0.347 (1) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16@quality_16 | siglip2_b16@uniform_4 | +1.6 | [-4.5, +7.1] | 7 / 5 | 0.774 (1) | 0.793 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@uniform_4 | +0.8 | [-3.9, +5.4] | 5 / 4 | 1 (1) | 1 (1) |

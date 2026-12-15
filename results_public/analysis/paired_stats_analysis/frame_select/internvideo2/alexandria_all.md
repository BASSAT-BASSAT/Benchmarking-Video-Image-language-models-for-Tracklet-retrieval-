# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference internvideo2@uniform_8 (R1 71.32, 49.141 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@quality_16 * | 74.42 | 74.579 | +3.1 [-3.1, +9.3] | +3.1 [-2.9, +9.4] | +3.1 [-3.7, +9.5] | +0.6 [-2.6, +3.8] | 11 / 7 | 0.481 (1) | 0.461 (1) | 0.513 (1) | +0.07 | 1.57 [0.56, 4.78] | -1.6 | non-inferior |
| internvideo2@uniform_16 * | 73.64 | 71.17 | +2.3 [-2.3, +7.8] | +2.3 [-2.4, +7.5] | +2.3 [-3.1, +7.5] | +1.2 [-1.6, +4.1] | 7 / 4 | 0.549 (1) | 0.545 (1) | 0.587 (1) | +0.05 | 1.75 [0.44, 8.15] | -1.6 | non-inferior |
| internvideo2@diverse_16 * | 73.64 | 75.653 | +2.3 [-1.6, +6.2] | +2.3 [-1.5, +6.6] | +2.3 [-0.8, +5.8] | +0.6 [-1.7, +3.1] | 5 / 2 | 0.453 (1) | 0.45 (1) | 0.379 (1) | +0.05 | 2.50 [0.41, 26.25] | -0.8 | non-inferior |
| internvideo2@quality_4 * | 68.99 | 96.542 | -2.3 [-10.1, +5.4] | -2.3 [-9.5, +4.9] | -2.3 [-10.8, +5.7] | -2.7 [-6.9, +1.3] | 12 / 15 | 0.701 (1) | 0.681 (1) | 0.718 (1) | -0.05 | 0.80 [0.34, 1.83] | -8.4 | not shown |
| internvideo2@quality_8 * | 68.99 | 49.219 | -2.3 [-10.1, +5.4] | -2.3 [-9.7, +4.9] | -2.3 [-10.2, +5.0] | -2.9 [-7.2, +1.1] | 11 / 14 | 0.69 (1) | 0.676 (1) | 0.692 (1) | -0.05 | 0.79 [0.32, 1.86] | -8.4 | not shown |
| internvideo2@diverse_8 * | 68.22 | 49.947 | -3.1 [-7.0, +0.0] | -3.1 [-6.9, +0.0] | -3.1 [-7.0, +0.0] | -3.2 [-5.7, -0.9] | 1 / 5 | 0.219 (1) | 0.211 (1) | 0.222 (1) | -0.07 | 0.20 [0.00, 1.79] | -6.2 | not shown |
| internvideo2@uniform_4 * | 67.44 | 97.348 | -3.9 [-9.3, +1.6] | -3.9 [-9.2, +1.6] | -3.9 [-10.0, +1.6] | -2.5 [-5.2, +0.3] | 4 / 9 | 0.267 (1) | 0.265 (1) | 0.31 (1) | -0.08 | 0.44 [0.10, 1.59] | -8.3 | not shown |
| internvideo2@diverse_4 * | 67.44 | 95.329 | -3.9 [-10.1, +1.6] | -3.9 [-9.4, +1.6] | -3.9 [-9.3, +1.6] | -3.6 [-6.8, -0.6] | 5 / 10 | 0.302 (1) | 0.263 (1) | 0.263 (1) | -0.08 | 0.50 [0.13, 1.61] | -8.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@quality_16, internvideo2@uniform_16, internvideo2@diverse_16, internvideo2@quality_4, internvideo2@quality_8, internvideo2@diverse_8, internvideo2@uniform_4, internvideo2@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@quality_16 | internvideo2@uniform_16 | +0.8 | [-5.6, +7.1] | 10 / 9 | 1 (1) | 1 (1) |
| internvideo2@quality_16 | internvideo2@diverse_16 | +0.8 | [-5.8, +7.4] | 11 / 10 | 1 (1) | 1 (1) |
| internvideo2@quality_16 | internvideo2@uniform_8 | +3.1 | [-2.9, +9.4] | 11 / 7 | 0.481 (1) | 0.461 (1) |
| internvideo2@quality_16 | internvideo2@quality_4 | +5.4 | [+0.7, +10.7] | 10 / 3 | 0.0923 (0.923) | 0.0641 (0.641) |
| internvideo2@uniform_16 | internvideo2@diverse_16 | +0.0 | [-5.3, +5.4] | 6 / 6 | 1 (1) | 1 (1) |
| internvideo2@uniform_16 | internvideo2@uniform_8 | +2.3 | [-2.4, +7.5] | 7 / 4 | 0.549 (1) | 0.545 (1) |
| internvideo2@uniform_16 | internvideo2@quality_4 | +4.7 | [-2.4, +12.2] | 16 / 10 | 0.327 (1) | 0.286 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_8 | +2.3 | [-1.5, +6.6] | 5 / 2 | 0.453 (1) | 0.45 (1) |
| internvideo2@diverse_16 | internvideo2@quality_4 | +4.7 | [-3.1, +12.4] | 17 / 11 | 0.345 (1) | 0.33 (1) |
| internvideo2@uniform_8 | internvideo2@quality_4 | +2.3 | [-4.9, +9.5] | 15 / 12 | 0.701 (1) | 0.681 (1) |

### alexandria:all - person level - captions `v2` - reference internvideo2@uniform_8 (R1 81.40, 49.141 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@diverse_16 * | 83.72 | 75.653 | +2.3 [-1.6, +6.2] | +2.3 [-1.6, +6.6] | +2.3 [-0.8, +5.9] | +0.4 [-1.8, +2.9] | 5 / 2 | 0.453 (1) | 0.448 (1) | 0.379 (1) | +0.06 | 2.50 [0.41, 26.25] | -0.8 | non-inferior |
| internvideo2@uniform_16 * | 82.95 | 71.17 | +1.6 [-2.3, +6.2] | +1.6 [-2.5, +5.9] | +1.6 [-2.6, +5.7] | +1.0 [-1.3, +3.4] | 5 / 3 | 0.727 (1) | 0.722 (1) | 0.732 (1) | +0.04 | 1.67 [0.32, 10.73] | -1.8 | non-inferior |
| internvideo2@quality_16 * | 82.95 | 74.579 | +1.6 [-3.9, +7.0] | +1.6 [-3.8, +6.9] | +1.6 [-4.3, +6.9] | +0.1 [-2.9, +3.1] | 7 / 5 | 0.774 (1) | 0.772 (1) | 0.79 (1) | +0.04 | 1.40 [0.38, 5.59] | -2.9 | non-inferior |
| internvideo2@uniform_4 * | 79.84 | 97.348 | -1.6 [-5.4, +2.3] | -1.6 [-5.8, +2.6] | -1.6 [-6.1, +2.6] | -1.0 [-3.2, +1.2] | 3 / 5 | 0.727 (1) | 0.731 (1) | 0.73 (1) | -0.04 | 0.60 [0.09, 3.08] | -5.1 | not shown |
| internvideo2@quality_4 * | 79.07 | 96.542 | -2.3 [-9.3, +4.7] | -2.3 [-9.1, +4.2] | -2.3 [-9.5, +4.6] | -2.7 [-6.6, +1.1] | 9 / 12 | 0.664 (1) | 0.653 (1) | 0.661 (1) | -0.06 | 0.75 [0.28, 1.94] | -7.9 | not shown |
| internvideo2@diverse_8 * | 78.29 | 49.947 | -3.1 [-7.0, +0.0] | -3.1 [-7.0, +0.0] | -3.1 [-6.8, +0.0] | -2.9 [-5.2, -0.9] | 1 / 5 | 0.219 (1) | 0.21 (1) | 0.221 (1) | -0.08 | 0.20 [0.00, 1.79] | -6.3 | not shown |
| internvideo2@quality_8 * | 77.52 | 49.219 | -3.9 [-10.1, +2.3] | -3.9 [-10.5, +2.4] | -3.9 [-10.9, +2.4] | -3.1 [-6.7, +0.6] | 7 / 12 | 0.359 (1) | 0.355 (1) | 0.369 (1) | -0.10 | 0.58 [0.19, 1.61] | -9.4 | not shown |
| internvideo2@diverse_4 * | 77.52 | 95.329 | -3.9 [-10.1, +1.6] | -3.9 [-9.4, +1.6] | -3.9 [-9.4, +1.6] | -3.2 [-6.3, -0.3] | 5 / 10 | 0.302 (1) | 0.264 (1) | 0.265 (1) | -0.10 | 0.50 [0.13, 1.61] | -8.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@diverse_16, internvideo2@uniform_16, internvideo2@quality_16, internvideo2@uniform_4, internvideo2@quality_4, internvideo2@diverse_8, internvideo2@quality_8, internvideo2@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@diverse_16 | internvideo2@uniform_16 | +0.8 | [-4.3, +5.9] | 6 / 5 | 1 (1) | 1 (1) |
| internvideo2@diverse_16 | internvideo2@quality_16 | +0.8 | [-5.2, +6.7] | 8 / 7 | 1 (1) | 1 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_8 | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.448 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_4 | +3.9 | [-1.7, +10.0] | 10 / 5 | 0.302 (1) | 0.304 (1) |
| internvideo2@uniform_16 | internvideo2@quality_16 | +0.0 | [-5.6, +5.9] | 7 / 7 | 1 (1) | 1 (1) |
| internvideo2@uniform_16 | internvideo2@uniform_8 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.722 (1) |
| internvideo2@uniform_16 | internvideo2@uniform_4 | +3.1 | [-3.0, +9.4] | 10 / 6 | 0.454 (1) | 0.457 (1) |
| internvideo2@quality_16 | internvideo2@uniform_8 | +1.6 | [-3.8, +6.9] | 7 / 5 | 0.774 (1) | 0.772 (1) |
| internvideo2@quality_16 | internvideo2@uniform_4 | +3.1 | [-3.3, +9.4] | 11 / 7 | 0.481 (1) | 0.488 (1) |
| internvideo2@uniform_8 | internvideo2@uniform_4 | +1.6 | [-2.6, +5.8] | 5 / 3 | 0.727 (1) | 0.731 (1) |

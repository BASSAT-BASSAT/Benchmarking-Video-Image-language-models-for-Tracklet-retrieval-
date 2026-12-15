# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2@uniform_8 (R1 78.29, 54.511 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@diverse_16 * | 82.17 | 55.491 | +3.9 [+0.0, +7.8] | +3.9 [+0.0, +8.0] | +3.9 [+0.0, +8.3] | +2.1 [+0.2, +4.3] | 6 / 1 | 0.125 (1) | 0.125 (1) | 0.184 (1) | +0.10 | 6.00 [0.73, 275.99] | +0.8 | non-inferior |
| siglip2@uniform_16 * | 79.84 | 54.685 | +1.6 [-2.3, +6.2] | +1.6 [-2.5, +5.8] | +1.6 [-2.4, +5.9] | +0.9 [-1.2, +3.2] | 5 / 3 | 0.727 (1) | 0.721 (1) | 0.752 (1) | +0.04 | 1.67 [0.32, 10.73] | -2.1 | non-inferior |
| siglip2@diverse_8 * | 79.84 | 56.039 | +1.6 [-2.3, +6.2] | +1.6 [-2.2, +5.5] | +1.6 [-2.3, +5.1] | +0.3 [-1.6, +2.6] | 5 / 3 | 0.727 (1) | 0.687 (1) | 0.682 (1) | +0.04 | 1.67 [0.32, 10.73] | -1.5 | equivalent |
| siglip2@quality_16 * | 76.74 | 55.57 | -1.6 [-7.0, +3.9] | -1.6 [-6.8, +3.4] | -1.6 [-7.1, +3.4] | -0.7 [-3.5, +2.0] | 5 / 7 | 0.774 (1) | 0.781 (1) | 0.785 (1) | -0.04 | 0.71 [0.18, 2.61] | -5.9 | not shown |
| siglip2@uniform_4 * | 76.74 | 56.761 | -1.6 [-6.2, +3.1] | -1.6 [-6.5, +3.2] | -1.6 [-5.8, +2.5] | -2.0 [-4.7, +0.6] | 4 / 6 | 0.754 (1) | 0.753 (1) | 0.745 (1) | -0.04 | 0.67 [0.14, 2.81] | -5.7 | not shown |
| siglip2@quality_8 * | 75.97 | 56.448 | -2.3 [-7.8, +3.1] | -2.3 [-6.8, +2.2] | -2.3 [-8.9, +3.5] | -1.1 [-3.4, +1.1] | 5 / 8 | 0.581 (1) | 0.514 (1) | 0.638 (1) | -0.06 | 0.62 [0.16, 2.17] | -6.0 | not shown |
| siglip2@quality_4 * | 74.42 | 57.39 | -3.9 [-10.9, +3.1] | -3.9 [-9.9, +2.3] | -3.9 [-11.0, +2.6] | -2.0 [-5.7, +1.7] | 8 / 13 | 0.383 (1) | 0.332 (1) | 0.389 (1) | -0.09 | 0.62 [0.22, 1.60] | -9.0 | not shown |
| siglip2@diverse_4 * | 74.42 | 57.666 | -3.9 [-9.3, +1.6] | -3.9 [-8.3, +0.7] | -3.9 [-9.2, +0.9] | -2.7 [-5.1, -0.4] | 4 / 9 | 0.267 (1) | 0.178 (1) | 0.275 (1) | -0.09 | 0.44 [0.10, 1.59] | -7.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@diverse_16, siglip2@uniform_16, siglip2@diverse_8, siglip2@quality_16, siglip2@uniform_4, siglip2@quality_8, siglip2@quality_4, siglip2@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@diverse_16 | siglip2@uniform_16 | +2.3 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.254 (1) |
| siglip2@diverse_16 | siglip2@diverse_8 | +2.3 | [-0.8, +5.9] | 5 / 2 | 0.453 (1) | 0.39 (1) |
| siglip2@diverse_16 | siglip2@uniform_8 | +3.9 | [+0.0, +8.0] | 6 / 1 | 0.125 (1) | 0.125 (1) |
| siglip2@diverse_16 | siglip2@quality_16 | +5.4 | [+0.7, +10.7] | 10 / 3 | 0.0923 (0.923) | 0.0923 (0.923) |
| siglip2@uniform_16 | siglip2@diverse_8 | +0.0 | [-3.1, +3.1] | 3 / 3 | 1 (1) | 1 (1) |
| siglip2@uniform_16 | siglip2@uniform_8 | +1.6 | [-2.5, +5.8] | 5 / 3 | 0.727 (1) | 0.721 (1) |
| siglip2@uniform_16 | siglip2@quality_16 | +3.1 | [-2.4, +8.6] | 9 / 5 | 0.424 (1) | 0.434 (1) |
| siglip2@diverse_8 | siglip2@uniform_8 | +1.6 | [-2.2, +5.5] | 5 / 3 | 0.727 (1) | 0.687 (1) |
| siglip2@diverse_8 | siglip2@quality_16 | +3.1 | [-1.7, +8.3] | 9 / 5 | 0.424 (1) | 0.403 (1) |
| siglip2@uniform_8 | siglip2@quality_16 | +1.6 | [-3.4, +6.8] | 7 / 5 | 0.774 (1) | 0.781 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2@uniform_8 (R1 90.70, 54.511 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@diverse_16 * | 93.02 | 55.491 | +2.3 [+0.0, +5.4] | +2.3 [+0.0, +5.2] | +2.3 [+0.0, +5.1] | +1.2 [-0.1, +2.9] | 3 / 0 | 0.25 (1) | 0.242 (1) | 0.247 (1) | +0.09 | 7.00 [0.41, inf] | +0.0 | equivalent |
| siglip2@diverse_8 * | 93.02 | 56.039 | +2.3 [+0.0, +5.4] | +2.3 [+0.0, +5.3] | +2.3 [+0.0, +4.8] | +1.2 [-0.1, +2.9] | 3 / 0 | 0.25 (1) | 0.251 (1) | 0.244 (1) | +0.09 | 7.00 [0.41, inf] | +0.7 | equivalent |
| siglip2@uniform_16 * | 90.70 | 54.685 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-1.6, +1.8] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.5 | equivalent |
| siglip2@quality_16 * | 90.70 | 55.57 | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.0 [-2.4, +2.2] | -0.0 [-1.5, +1.3] | 1 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -1.7 | equivalent |
| siglip2@quality_8 * | 89.92 | 56.448 | -0.8 [-3.9, +1.6] | -0.8 [-2.5, +0.0] | -0.8 [-3.5, +1.6] | -0.6 [-1.6, +0.0] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.50 [0.01, 9.60] | -2.3 | equivalent |
| siglip2@diverse_4 * | 89.15 | 57.666 | -1.6 [-5.4, +2.3] | -1.6 [-5.5, +2.3] | -1.6 [-5.8, +2.5] | -0.8 [-2.9, +1.2] | 2 / 4 | 0.688 (1) | 0.687 (1) | 0.752 (1) | -0.05 | 0.50 [0.05, 3.49] | -4.8 | equivalent |
| siglip2@quality_4 * | 89.15 | 57.39 | -1.6 [-6.2, +3.1] | -1.6 [-5.9, +2.5] | -1.6 [-5.3, +2.2] | -0.9 [-3.8, +1.7] | 4 / 6 | 0.754 (1) | 0.73 (1) | 0.685 (1) | -0.05 | 0.67 [0.14, 2.81] | -5.3 | not shown |
| siglip2@uniform_4 * | 87.60 | 56.761 | -3.1 [-7.8, +0.8] | -3.1 [-7.6, +0.8] | -3.1 [-7.6, +1.6] | -1.6 [-4.0, +0.6] | 2 / 6 | 0.289 (1) | 0.291 (1) | 0.358 (1) | -0.10 | 0.33 [0.03, 1.86] | -6.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@diverse_16, siglip2@diverse_8, siglip2@uniform_16, siglip2@quality_16, siglip2@quality_8, siglip2@diverse_4, siglip2@quality_4, siglip2@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@diverse_16 | siglip2@diverse_8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@diverse_16 | siglip2@uniform_16 | +2.3 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.256 (1) |
| siglip2@diverse_16 | siglip2@uniform_8 | +2.3 | [+0.0, +5.2] | 3 / 0 | 0.25 (1) | 0.242 (1) |
| siglip2@diverse_16 | siglip2@quality_16 | +2.3 | [-0.8, +5.8] | 4 / 1 | 0.375 (1) | 0.367 (1) |
| siglip2@diverse_8 | siglip2@uniform_16 | +2.3 | [-0.8, +5.9] | 4 / 1 | 0.375 (1) | 0.378 (1) |
| siglip2@diverse_8 | siglip2@uniform_8 | +2.3 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.251 (1) |
| siglip2@diverse_8 | siglip2@quality_16 | +2.3 | [+0.0, +5.2] | 3 / 0 | 0.25 (1) | 0.25 (1) |
| siglip2@uniform_16 | siglip2@uniform_8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@uniform_16 | siglip2@quality_16 | +0.0 | [-3.8, +3.8] | 3 / 3 | 1 (1) | 1 (1) |
| siglip2@uniform_8 | siglip2@quality_16 | +0.0 | [-2.3, +2.3] | 1 / 1 | 1 (1) | 1 (1) |

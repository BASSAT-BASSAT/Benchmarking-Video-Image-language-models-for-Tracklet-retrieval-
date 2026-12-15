# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:54+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_s16@uniform_8 (R1 66.67, 7.087 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 * | 70.54 | 21.631 | +3.9 [-0.8, +8.5] | +3.9 [+0.0, +7.9] | +3.9 [+0.0, +7.9] | +1.8 [-0.4, +4.2] | 7 / 2 | 0.18 (1) | 0.119 (0.834) | 0.123 (0.898) | +0.08 | 3.50 [0.67, 34.53] | +0.8 | non-inferior |
| pe_core_s16@quality_16 * | 66.67 | 9.017 | +0.0 [-6.2, +6.2] | +0.0 [-6.1, +6.0] | +0.0 [-6.9, +7.1] | -1.3 [-4.8, +2.3] | 8 / 8 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.33, 3.06] | -5.2 | not shown |
| pe_core_s16@uniform_4 * | 66.67 | 37.002 | +0.0 [-6.2, +6.2] | +0.0 [-6.7, +6.8] | +0.0 [-6.2, +6.2] | -1.5 [-5.3, +2.4] | 9 / 9 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.35, 2.84] | -5.7 | not shown |
| pe_core_s16@diverse_16 * | 65.12 | 7.069 | -1.6 [-7.0, +3.9] | -1.6 [-6.4, +3.1] | -1.6 [-6.2, +3.3] | -1.3 [-4.3, +1.5] | 5 / 7 | 0.774 (1) | 0.75 (1) | 0.749 (1) | -0.03 | 0.71 [0.18, 2.61] | -5.6 | not shown |
| pe_core_s16@diverse_8 * | 65.12 | 7.18 | -1.6 [-6.2, +3.1] | -1.6 [-6.5, +3.1] | -1.6 [-5.8, +2.6] | -2.2 [-5.4, +0.8] | 4 / 6 | 0.754 (1) | 0.756 (1) | 0.722 (1) | -0.03 | 0.67 [0.14, 2.81] | -5.7 | not shown |
| pe_core_s16@quality_8 * | 62.02 | 11.534 | -4.7 [-10.9, +1.6] | -4.7 [-11.1, +1.6] | -4.7 [-11.9, +3.1] | -4.2 [-8.5, -0.1] | 6 / 12 | 0.238 (1) | 0.238 (1) | 0.341 (1) | -0.10 | 0.50 [0.15, 1.44] | -10.1 | not shown |
| pe_core_s16@diverse_4 * | 62.02 | 7.143 | -4.7 [-11.6, +2.3] | -4.7 [-11.3, +1.6] | -4.7 [-12.6, +2.6] | -5.5 [-9.8, -1.5] | 7 / 13 | 0.263 (1) | 0.237 (1) | 0.382 (1) | -0.10 | 0.54 [0.18, 1.45] | -10.1 | not shown |
| pe_core_s16@quality_4 * | 58.91 | 20.03 | -7.8 [-14.7, -0.8] | -7.8 [-14.8, -0.8] | -7.8 [-15.6, +0.8] | -5.9 [-10.5, -1.4] | 6 / 16 | 0.0525 (0.42) | 0.0545 (0.436) | 0.112 (0.898) | -0.16 | 0.38 [0.12, 1.01] | -13.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@uniform_16, pe_core_s16@quality_16, pe_core_s16@uniform_4, pe_core_s16@diverse_16, pe_core_s16@diverse_8, pe_core_s16@quality_8, pe_core_s16@diverse_4, pe_core_s16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 | pe_core_s16@uniform_8 | +3.9 | [+0.0, +7.9] | 7 / 2 | 0.18 (1) | 0.119 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_16 | +3.9 | [-0.8, +9.0] | 8 / 3 | 0.227 (1) | 0.229 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@uniform_4 | +3.9 | [-1.7, +9.8] | 12 / 7 | 0.359 (1) | 0.301 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_16 | +5.4 | [+2.1, +9.4] | 7 / 0 | 0.0156 (0.156) | 0.0171 (0.171) |
| pe_core_s16@uniform_8 | pe_core_s16@quality_16 | +0.0 | [-6.0, +6.1] | 8 / 8 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@uniform_4 | +0.0 | [-6.8, +6.7] | 9 / 9 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_16 | +1.6 | [-3.1, +6.4] | 7 / 5 | 0.774 (1) | 0.75 (1) |
| pe_core_s16@quality_16 | pe_core_s16@uniform_4 | +0.0 | [-6.0, +6.2] | 9 / 9 | 1 (1) | 1 (1) |
| pe_core_s16@quality_16 | pe_core_s16@diverse_16 | +1.6 | [-3.8, +6.9] | 7 / 5 | 0.774 (1) | 0.773 (1) |
| pe_core_s16@uniform_4 | pe_core_s16@diverse_16 | +1.6 | [-4.1, +7.3] | 9 / 7 | 0.804 (1) | 0.785 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_s16@uniform_8 (R1 82.17, 7.087 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 * | 83.72 | 21.631 | +1.6 [-1.6, +4.7] | +1.6 [-1.5, +4.8] | +1.6 [-1.5, +4.6] | +0.2 [-1.5, +2.1] | 3 / 1 | 0.625 (1) | 0.618 (1) | 0.627 (1) | +0.04 | 3.00 [0.24, 157.49] | -0.8 | equivalent |
| pe_core_s16@diverse_8 * | 80.62 | 7.18 | -1.6 [-5.4, +2.3] | -1.6 [-5.6, +2.3] | -1.6 [-4.6, +1.5] | -1.7 [-4.7, +0.9] | 2 / 4 | 0.688 (1) | 0.691 (1) | 0.621 (1) | -0.04 | 0.50 [0.05, 3.49] | -4.8 | equivalent |
| pe_core_s16@uniform_4 * | 79.84 | 37.002 | -2.3 [-7.8, +3.1] | -2.3 [-7.9, +3.1] | -2.3 [-7.8, +3.2] | -1.8 [-5.1, +1.2] | 5 / 8 | 0.581 (1) | 0.583 (1) | 0.59 (1) | -0.06 | 0.62 [0.16, 2.17] | -7.0 | not shown |
| pe_core_s16@diverse_16 * | 79.84 | 7.069 | -2.3 [-6.2, +1.6] | -2.3 [-6.4, +1.6] | -2.3 [-6.2, +1.6] | -1.9 [-4.6, +0.5] | 2 / 5 | 0.453 (1) | 0.45 (1) | 0.454 (1) | -0.06 | 0.40 [0.04, 2.44] | -5.7 | not shown |
| pe_core_s16@quality_16 * | 78.29 | 9.017 | -3.9 [-10.1, +1.6] | -3.9 [-9.6, +1.7] | -3.9 [-10.2, +2.5] | -2.6 [-5.8, +0.7] | 5 / 10 | 0.302 (1) | 0.308 (1) | 0.368 (1) | -0.10 | 0.50 [0.13, 1.61] | -8.6 | not shown |
| pe_core_s16@diverse_4 * | 77.52 | 7.143 | -4.7 [-10.1, +0.8] | -4.7 [-10.3, +0.8] | -4.7 [-12.0, +1.7] | -4.7 [-8.5, -1.1] | 4 / 10 | 0.18 (1) | 0.182 (1) | 0.353 (1) | -0.12 | 0.40 [0.09, 1.39] | -9.4 | not shown |
| pe_core_s16@quality_8 * | 73.64 | 11.534 | -8.5 [-14.7, -2.3] | -8.5 [-15.3, -1.7] | -8.5 [-15.0, -2.3] | -5.6 [-9.7, -1.6] | 3 / 14 | 0.0127 (0.0891) | 0.0281 (0.208) | 0.0291 (0.204) | -0.21 | 0.21 [0.04, 0.77] | -14.3 | not shown |
| pe_core_s16@quality_4 * | 71.32 | 20.03 | -10.9 [-17.8, -3.9] | -10.9 [-20.3, -2.4] | -10.9 [-18.9, -3.0] | -7.5 [-12.6, -2.6] | 4 / 18 | 0.00434 (0.0347) | 0.026 (0.208) | 0.0203 (0.162) | -0.26 | 0.22 [0.05, 0.67] | -18.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@uniform_16, pe_core_s16@diverse_8, pe_core_s16@uniform_4, pe_core_s16@diverse_16, pe_core_s16@quality_16, pe_core_s16@diverse_4, pe_core_s16@quality_8, pe_core_s16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 | pe_core_s16@uniform_8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.618 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_8 | +3.1 | [-0.8, +7.7] | 6 / 2 | 0.289 (1) | 0.287 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@uniform_4 | +3.9 | [-0.8, +9.2] | 8 / 3 | 0.227 (1) | 0.228 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_16 | +3.9 | [+0.8, +7.5] | 5 / 0 | 0.0625 (0.625) | 0.0653 (0.653) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_8 | +1.6 | [-2.3, +5.6] | 4 / 2 | 0.688 (1) | 0.691 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@uniform_4 | +2.3 | [-3.1, +7.9] | 8 / 5 | 0.581 (1) | 0.583 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_16 | +2.3 | [-1.6, +6.4] | 5 / 2 | 0.453 (1) | 0.45 (1) |
| pe_core_s16@diverse_8 | pe_core_s16@uniform_4 | +0.8 | [-4.4, +5.7] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_s16@diverse_8 | pe_core_s16@diverse_16 | +0.8 | [-3.3, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_4 | pe_core_s16@diverse_16 | +0.0 | [-4.8, +4.9] | 5 / 5 | 1 (1) | 1 (1) |

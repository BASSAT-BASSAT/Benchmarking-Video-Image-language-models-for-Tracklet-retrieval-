# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16@uniform_8 (R1 79.07, 4.029 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@quality_16 * | 76.74 | 6.742 | -2.3 [-6.2, +0.8] | -2.3 [-5.7, +0.8] | -2.3 [-6.5, +0.9] | -1.8 [-3.6, +0.0] | 1 / 4 | 0.375 (1) | 0.373 (0.889) | 0.502 (1) | -0.06 | 0.25 [0.01, 2.53] | -5.1 | not shown |
| pe_core_b16@quality_8 * | 76.74 | 8.164 | -2.3 [-7.8, +2.3] | -2.3 [-7.3, +2.6] | -2.3 [-6.2, +1.6] | -2.4 [-5.4, +0.6] | 4 / 7 | 0.549 (1) | 0.547 (0.889) | 0.459 (1) | -0.06 | 0.57 [0.12, 2.25] | -6.6 | not shown |
| pe_core_b16@uniform_16 * | 75.97 | 18.74 | -3.1 [-6.2, -0.8] | -3.1 [-6.3, -0.7] | -3.1 [-6.4, -0.7] | -1.7 [-3.5, -0.2] | 0 / 4 | 0.125 (0.75) | 0.127 (0.762) | 0.128 (0.769) | -0.07 | 0.11 [0.00, 1.51] | -5.7 | not shown |
| pe_core_b16@diverse_16 * | 75.97 | 5.448 | -3.1 [-7.8, +0.8] | -3.1 [-7.5, +0.8] | -3.1 [-8.0, +1.5] | -2.2 [-5.0, +0.2] | 2 / 6 | 0.289 (1) | 0.292 (0.889) | 0.361 (1) | -0.07 | 0.33 [0.03, 1.86] | -6.8 | not shown |
| pe_core_b16@diverse_8 * | 75.19 | 5.051 | -3.9 [-8.5, +0.8] | -3.9 [-8.8, +0.0] | -3.9 [-8.9, +0.8] | -3.3 [-6.4, -0.6] | 2 / 7 | 0.18 (0.898) | 0.178 (0.889) | 0.239 (1) | -0.09 | 0.29 [0.03, 1.50] | -7.9 | not shown |
| pe_core_b16@uniform_4 * | 75.19 | 34.1 | -3.9 [-9.3, +1.6] | -3.9 [-8.9, +0.8] | -3.9 [-9.6, +1.7] | -3.4 [-6.5, -0.5] | 4 / 9 | 0.267 (1) | 0.222 (0.889) | 0.308 (1) | -0.09 | 0.44 [0.10, 1.59] | -8.1 | not shown |
| pe_core_b16@quality_4 * | 72.09 | 17.356 | -7.0 [-12.4, -1.6] | -7.0 [-12.2, -1.7] | -7.0 [-12.4, -1.5] | -5.1 [-8.4, -1.9] | 2 / 11 | 0.0225 (0.18) | 0.0211 (0.169) | 0.0479 (0.383) | -0.16 | 0.18 [0.02, 0.83] | -11.5 | not shown |
| pe_core_b16@diverse_4 * | 71.32 | 5.798 | -7.8 [-14.0, -1.6] | -7.8 [-13.8, -2.3] | -7.8 [-15.4, +0.0] | -6.1 [-10.0, -2.6] | 4 / 14 | 0.0309 (0.216) | 0.0221 (0.169) | 0.1 (0.701) | -0.18 | 0.29 [0.07, 0.91] | -12.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@quality_16, pe_core_b16@quality_8, pe_core_b16@uniform_16, pe_core_b16@diverse_16, pe_core_b16@diverse_8, pe_core_b16@uniform_4, pe_core_b16@quality_4, pe_core_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@uniform_8 | pe_core_b16@quality_16 | +2.3 | [-0.8, +5.7] | 4 / 1 | 0.375 (1) | 0.373 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@quality_8 | +2.3 | [-2.6, +7.3] | 7 / 4 | 0.549 (1) | 0.547 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@uniform_16 | +3.1 | [+0.7, +6.3] | 4 / 0 | 0.125 (1) | 0.127 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@diverse_16 | +3.1 | [-0.8, +7.5] | 6 / 2 | 0.289 (1) | 0.292 (1) |
| pe_core_b16@quality_16 | pe_core_b16@quality_8 | +0.0 | [-5.2, +5.1] | 5 / 5 | 1 (1) | 1 (1) |
| pe_core_b16@quality_16 | pe_core_b16@uniform_16 | +0.8 | [-2.4, +4.3] | 3 / 2 | 1 (1) | 1 (1) |
| pe_core_b16@quality_16 | pe_core_b16@diverse_16 | +0.8 | [-3.7, +5.6] | 5 / 4 | 1 (1) | 1 (1) |
| pe_core_b16@quality_8 | pe_core_b16@uniform_16 | +0.8 | [-4.2, +5.7] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16@quality_8 | pe_core_b16@diverse_16 | +0.8 | [-4.6, +6.1] | 7 / 6 | 1 (1) | 1 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@diverse_16 | +0.0 | [-4.3, +4.4] | 4 / 4 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16@uniform_8 (R1 89.92, 4.029 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@quality_16 * | 89.92 | 6.742 | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | -0.6 [-1.9, +0.8] | 1 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -1.6 | equivalent |
| pe_core_b16@uniform_16 * | 88.37 | 18.74 | -1.6 [-3.9, +0.0] | -1.6 [-3.9, +0.0] | -1.6 [-3.9, +0.0] | -1.0 [-2.4, +0.0] | 0 / 2 | 0.5 (1) | 0.503 (1) | 0.498 (1) | -0.05 | 0.20 [0.00, 5.32] | -3.4 | equivalent |
| pe_core_b16@quality_8 * | 88.37 | 8.164 | -1.6 [-4.7, +1.6] | -1.6 [-4.8, +1.5] | -1.6 [-4.7, +1.5] | -1.6 [-3.5, +0.2] | 1 / 3 | 0.625 (1) | 0.621 (1) | 0.631 (1) | -0.05 | 0.33 [0.01, 4.15] | -4.2 | equivalent |
| pe_core_b16@diverse_16 * | 87.60 | 5.448 | -2.3 [-5.4, +0.8] | -2.3 [-5.9, +0.8] | -2.3 [-5.7, +0.8] | -1.9 [-4.2, +0.1] | 1 / 4 | 0.375 (1) | 0.384 (1) | 0.381 (1) | -0.07 | 0.25 [0.01, 2.53] | -5.3 | not shown |
| pe_core_b16@uniform_4 * | 86.82 | 34.1 | -3.1 [-7.8, +0.8] | -3.1 [-7.0, +0.0] | -3.1 [-7.2, +0.9] | -2.2 [-4.6, -0.1] | 2 / 6 | 0.289 (1) | 0.222 (1) | 0.279 (1) | -0.10 | 0.33 [0.03, 1.86] | -6.3 | not shown |
| pe_core_b16@diverse_8 * | 85.27 | 5.051 | -4.7 [-9.3, -0.8] | -4.7 [-9.2, -0.8] | -4.7 [-9.4, -0.7] | -3.4 [-6.4, -0.9] | 1 / 7 | 0.0703 (0.523) | 0.0669 (0.519) | 0.112 (0.881) | -0.14 | 0.14 [0.00, 1.11] | -8.5 | not shown |
| pe_core_b16@quality_4 * | 85.27 | 17.356 | -4.7 [-9.3, -0.8] | -4.7 [-9.2, -0.8] | -4.7 [-9.1, +0.0] | -3.6 [-6.5, -1.0] | 1 / 7 | 0.0703 (0.523) | 0.0649 (0.519) | 0.11 (0.881) | -0.14 | 0.14 [0.00, 1.11] | -8.4 | not shown |
| pe_core_b16@diverse_4 * | 84.50 | 5.798 | -5.4 [-10.9, -0.8] | -5.4 [-11.1, +0.0] | -5.4 [-11.8, +0.0] | -4.0 [-7.9, -0.5] | 2 / 9 | 0.0654 (0.523) | 0.0908 (0.545) | 0.147 (0.881) | -0.16 | 0.22 [0.02, 1.07] | -10.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@quality_16, pe_core_b16@uniform_16, pe_core_b16@quality_8, pe_core_b16@diverse_16, pe_core_b16@uniform_4, pe_core_b16@diverse_8, pe_core_b16@quality_4, pe_core_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@uniform_8 | pe_core_b16@quality_16 | +0.0 | [-2.3, +2.3] | 1 / 1 | 1 (1) | 1 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@uniform_16 | +1.6 | [+0.0, +3.9] | 2 / 0 | 0.5 (1) | 0.503 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@quality_8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@diverse_16 | +2.3 | [-0.8, +5.9] | 4 / 1 | 0.375 (1) | 0.384 (1) |
| pe_core_b16@quality_16 | pe_core_b16@uniform_16 | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16@quality_16 | pe_core_b16@quality_8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| pe_core_b16@quality_16 | pe_core_b16@diverse_16 | +2.3 | [-0.8, +6.1] | 4 / 1 | 0.375 (1) | 0.377 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@diverse_16 | +0.8 | [-1.6, +3.6] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_b16@quality_8 | pe_core_b16@diverse_16 | +0.8 | [-2.5, +4.3] | 3 / 2 | 1 (1) | 1 (1) |

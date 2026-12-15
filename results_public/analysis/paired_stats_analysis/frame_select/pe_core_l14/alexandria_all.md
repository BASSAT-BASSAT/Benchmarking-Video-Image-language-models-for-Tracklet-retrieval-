# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_l14@uniform_8 (R1 81.40, 22.466 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 * | 80.62 | 45.501 | -0.8 [-4.7, +3.1] | -0.8 [-4.1, +2.5] | -0.8 [-4.2, +2.4] | -0.6 [-2.4, +1.2] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -3.6 | equivalent |
| pe_core_l14@diverse_8 * | 80.62 | 21.707 | -0.8 [-4.7, +2.3] | -0.8 [-4.3, +2.5] | -0.8 [-3.6, +1.6] | -0.7 [-2.7, +1.1] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.8 | equivalent |
| pe_core_l14@quality_8 * | 80.62 | 22.925 | -0.8 [-7.0, +5.4] | -0.8 [-5.9, +4.4] | -0.8 [-7.2, +5.5] | -0.8 [-3.8, +2.1] | 8 / 9 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.89 [0.30, 2.60] | -5.0 | not shown |
| pe_core_l14@quality_16 * | 79.07 | 22.564 | -2.3 [-8.5, +3.9] | -2.3 [-7.9, +3.1] | -2.3 [-7.8, +3.1] | -1.6 [-4.7, +1.4] | 7 / 10 | 0.629 (1) | 0.575 (1) | 0.59 (1) | -0.06 | 0.70 [0.23, 2.04] | -7.0 | not shown |
| pe_core_l14@diverse_16 * | 79.07 | 21.766 | -2.3 [-6.2, +1.6] | -2.3 [-6.5, +1.6] | -2.3 [-7.3, +1.8] | -1.6 [-3.8, +0.5] | 2 / 5 | 0.453 (1) | 0.457 (1) | 0.535 (1) | -0.06 | 0.40 [0.04, 2.44] | -5.8 | not shown |
| pe_core_l14@quality_4 * | 79.07 | 37.017 | -2.3 [-8.5, +3.9] | -2.3 [-7.9, +3.1] | -2.3 [-8.7, +3.8] | -2.5 [-6.1, +1.0] | 7 / 10 | 0.629 (1) | 0.587 (1) | 0.633 (1) | -0.06 | 0.70 [0.23, 2.04] | -7.0 | not shown |
| pe_core_l14@diverse_4 * | 75.97 | 22.824 | -5.4 [-10.9, +0.0] | -5.4 [-10.6, +0.0] | -5.4 [-11.1, +0.0] | -4.4 [-7.8, -1.0] | 3 / 10 | 0.0923 (0.646) | 0.0902 (0.631) | 0.147 (1) | -0.13 | 0.30 [0.05, 1.17] | -9.8 | not shown |
| pe_core_l14@uniform_4 * | 75.19 | 65.589 | -6.2 [-12.4, +0.0] | -6.2 [-11.7, -0.8] | -6.2 [-11.9, -0.8] | -4.5 [-7.8, -1.3] | 4 / 12 | 0.0768 (0.615) | 0.0538 (0.43) | 0.0742 (0.594) | -0.15 | 0.33 [0.08, 1.10] | -10.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@uniform_16, pe_core_l14@diverse_8, pe_core_l14@quality_8, pe_core_l14@quality_16, pe_core_l14@diverse_16, pe_core_l14@quality_4, pe_core_l14@diverse_4, pe_core_l14@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@uniform_8 | pe_core_l14@uniform_16 | +0.8 | [-2.5, +4.1] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_8 | +0.8 | [-2.5, +4.3] | 3 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_8 | +0.8 | [-4.4, +5.9] | 9 / 8 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_16 | +2.3 | [-3.1, +7.9] | 10 / 7 | 0.629 (1) | 0.575 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_8 | +0.0 | [-2.1, +2.4] | 2 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_8 | +0.0 | [-4.7, +4.9] | 6 / 6 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +1.6 | [-3.7, +6.8] | 7 / 5 | 0.774 (1) | 0.775 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@quality_8 | +0.0 | [-4.8, +4.9] | 7 / 7 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@quality_16 | +1.6 | [-3.1, +6.5] | 8 / 6 | 0.791 (1) | 0.745 (1) |
| pe_core_l14@quality_8 | pe_core_l14@quality_16 | +1.6 | [-2.5, +6.0] | 5 / 3 | 0.727 (1) | 0.727 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_l14@uniform_8 (R1 90.70, 22.466 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 * | 91.47 | 45.501 | +0.8 [-1.6, +3.9] | +0.8 [-1.6, +3.5] | +0.8 [+0.0, +2.5] | +0.3 [-1.0, +1.8] | 2 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.03 | 2.00 [0.10, 117.99] | -1.5 | equivalent |
| pe_core_l14@quality_8 * | 91.47 | 22.925 | +0.8 [-3.1, +4.7] | +0.8 [-3.2, +4.8] | +0.8 [-2.5, +4.2] | +0.1 [-2.6, +2.6] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.03 | 1.33 [0.23, 9.10] | -2.5 | equivalent |
| pe_core_l14@diverse_8 * | 90.70 | 21.707 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-2.3, +2.2] | -0.3 [-2.2, +1.4] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.4 | equivalent |
| pe_core_l14@diverse_16 * | 89.92 | 21.766 | -0.8 [-4.7, +2.3] | -0.8 [-4.2, +2.5] | -0.8 [-4.3, +2.5] | -0.7 [-2.6, +1.1] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.67 [0.06, 5.82] | -3.7 | equivalent |
| pe_core_l14@quality_4 * | 89.92 | 37.017 | -0.8 [-5.4, +3.9] | -0.8 [-5.5, +3.8] | -0.8 [-5.4, +3.6] | -1.5 [-4.7, +1.6] | 4 / 5 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.80 [0.16, 3.72] | -4.7 | equivalent |
| pe_core_l14@quality_16 * | 88.37 | 22.564 | -2.3 [-7.0, +2.3] | -2.3 [-7.6, +2.4] | -2.3 [-5.9, +0.8] | -1.4 [-4.6, +1.2] | 3 / 6 | 0.508 (1) | 0.563 (1) | 0.374 (1) | -0.08 | 0.50 [0.08, 2.34] | -6.7 | not shown |
| pe_core_l14@uniform_4 * | 88.37 | 65.589 | -2.3 [-7.0, +2.3] | -2.3 [-7.1, +2.3] | -2.3 [-6.9, +2.2] | -1.6 [-4.4, +0.9] | 3 / 6 | 0.508 (1) | 0.507 (1) | 0.502 (1) | -0.08 | 0.50 [0.08, 2.34] | -6.3 | not shown |
| pe_core_l14@diverse_4 * | 87.60 | 22.824 | -3.1 [-7.8, +0.8] | -3.1 [-7.5, +0.8] | -3.1 [-7.8, +1.5] | -2.5 [-5.4, +0.2] | 2 / 6 | 0.289 (1) | 0.292 (1) | 0.364 (1) | -0.10 | 0.33 [0.03, 1.86] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@uniform_16, pe_core_l14@quality_8, pe_core_l14@diverse_8, pe_core_l14@diverse_16, pe_core_l14@quality_4, pe_core_l14@quality_16, pe_core_l14@uniform_4, pe_core_l14@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 | pe_core_l14@quality_8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@uniform_8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_8 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_16 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.625 (1) |
| pe_core_l14@quality_8 | pe_core_l14@uniform_8 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@quality_8 | pe_core_l14@diverse_8 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@quality_8 | pe_core_l14@diverse_16 | +1.6 | [-2.3, +5.4] | 4 / 2 | 0.688 (1) | 0.688 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_16 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@diverse_16 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |

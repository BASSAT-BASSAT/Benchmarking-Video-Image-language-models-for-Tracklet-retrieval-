# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:46+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16@16 (R1 75.97, 18.74 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 79.07 | 4.029 | +3.1 [+0.8, +6.2] | +3.1 [+0.7, +6.3] | +3.1 [+0.7, +6.4] | +1.7 [+0.2, +3.5] | 4 / 0 | 0.125 (0.375) | 0.127 (0.381) | 0.128 (0.51) | +0.07 | 9.00 [0.66, inf] | +0.8 | non-inferior |
| pe_core_b16@4 * | 75.19 | 34.1 | -0.8 [-6.2, +4.7] | -0.8 [-6.4, +4.7] | -0.8 [-6.8, +5.1] | -1.7 [-5.0, +1.5] | 6 / 7 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.86 [0.24, 2.98] | -5.5 | not shown |
| pe_core_b16@1 * | 69.77 | 50.683 | -6.2 [-14.0, +1.6] | -6.2 [-13.6, +0.8] | -6.2 [-12.3, +0.9] | -4.5 [-8.7, -0.7] | 8 / 16 | 0.152 (0.375) | 0.13 (0.381) | 0.127 (0.51) | -0.14 | 0.50 [0.19, 1.24] | -12.3 | not shown |
| pe_core_b16@2 * | 68.99 | 70.598 | -7.0 [-14.0, +0.0] | -7.0 [-13.2, -0.8] | -7.0 [-15.3, +0.8] | -6.2 [-10.2, -2.5] | 6 / 15 | 0.0784 (0.313) | 0.0476 (0.19) | 0.172 (0.51) | -0.16 | 0.40 [0.13, 1.09] | -12.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8, pe_core_b16@4, pe_core_b16@1, pe_core_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@8 | pe_core_b16@16 | +3.1 | [+0.7, +6.3] | 4 / 0 | 0.125 (0.75) | 0.127 (0.762) |
| pe_core_b16@8 | pe_core_b16@4 | +3.9 | [-0.8, +8.9] | 9 / 4 | 0.267 (0.84) | 0.222 (0.762) |
| pe_core_b16@8 | pe_core_b16@1 | +9.3 | [+3.0, +16.2] | 17 / 5 | 0.0169 (0.152) | 0.0109 (0.0981) |
| pe_core_b16@8 | pe_core_b16@2 | +10.1 | [+5.1, +15.6] | 17 / 4 | 0.0072 (0.072) | 0.0018 (0.018) |
| pe_core_b16@16 | pe_core_b16@4 | +0.8 | [-4.7, +6.4] | 7 / 6 | 1 (1) | 1 (1) |
| pe_core_b16@16 | pe_core_b16@1 | +6.2 | [-0.8, +13.6] | 16 / 8 | 0.152 (0.758) | 0.13 (0.762) |
| pe_core_b16@16 | pe_core_b16@2 | +7.0 | [+0.8, +13.2] | 15 / 6 | 0.0784 (0.548) | 0.0476 (0.333) |
| pe_core_b16@4 | pe_core_b16@1 | +5.4 | [-1.5, +12.5] | 15 / 8 | 0.21 (0.84) | 0.186 (0.762) |
| pe_core_b16@4 | pe_core_b16@2 | +6.2 | [+1.7, +10.8] | 9 / 1 | 0.0215 (0.172) | 0.0204 (0.163) |
| pe_core_b16@1 | pe_core_b16@2 | +0.8 | [-6.3, +7.5] | 12 / 11 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16@16 (R1 88.37, 18.74 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 89.92 | 4.029 | +1.6 [+0.0, +3.9] | +1.6 [+0.0, +3.9] | +1.6 [+0.0, +3.9] | +1.0 [-0.0, +2.4] | 2 / 0 | 0.5 (1) | 0.503 (1) | 0.498 (0.996) | +0.05 | 5.00 [0.19, inf] | +0.0 | equivalent |
| pe_core_b16@4 * | 86.82 | 34.1 | -1.6 [-5.4, +2.3] | -1.6 [-5.5, +2.2] | -1.6 [-5.2, +2.3] | -1.2 [-3.5, +0.8] | 2 / 4 | 0.688 (1) | 0.687 (1) | 0.685 (0.996) | -0.05 | 0.50 [0.05, 3.49] | -4.8 | equivalent |
| pe_core_b16@2 * | 83.72 | 70.598 | -4.7 [-9.3, -0.8] | -4.7 [-9.2, -0.8] | -4.7 [-9.1, -0.7] | -3.5 [-6.7, -0.9] | 1 / 7 | 0.0703 (0.211) | 0.0692 (0.208) | 0.107 (0.321) | -0.13 | 0.14 [0.00, 1.11] | -8.5 | not shown |
| pe_core_b16@1 | 80.62 | 50.683 | -7.8 [-13.2, -3.1] | -7.8 [-13.1, -3.0] | -7.8 [-12.1, -3.9] | -5.5 [-8.7, -2.7] | 1 / 11 | 0.00635 (0.0254) | 0.0055 (0.022) | 0.0024 (0.0096) | -0.22 | 0.09 [0.00, 0.63] | -12.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8, pe_core_b16@4, pe_core_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@8 | pe_core_b16@16 | +1.6 | [+0.0, +3.9] | 2 / 0 | 0.5 (1) | 0.503 (1) |
| pe_core_b16@8 | pe_core_b16@4 | +3.1 | [+0.0, +7.0] | 6 / 2 | 0.289 (1) | 0.222 (0.888) |
| pe_core_b16@8 | pe_core_b16@2 | +6.2 | [+2.3, +10.8] | 9 / 1 | 0.0215 (0.172) | 0.0078 (0.0624) |
| pe_core_b16@8 | pe_core_b16@1 | +9.3 | [+4.7, +14.5] | 12 / 0 | 0.000488 (0.00488) | 0.0004 (0.004) |
| pe_core_b16@16 | pe_core_b16@4 | +1.6 | [-2.2, +5.5] | 4 / 2 | 0.688 (1) | 0.687 (1) |
| pe_core_b16@16 | pe_core_b16@2 | +4.7 | [+0.8, +9.2] | 7 / 1 | 0.0703 (0.422) | 0.0692 (0.415) |
| pe_core_b16@16 | pe_core_b16@1 | +7.8 | [+3.0, +13.1] | 11 / 1 | 0.00635 (0.0571) | 0.0055 (0.0495) |
| pe_core_b16@4 | pe_core_b16@2 | +3.1 | [+0.7, +6.6] | 4 / 0 | 0.125 (0.625) | 0.124 (0.62) |
| pe_core_b16@4 | pe_core_b16@1 | +6.2 | [+1.4, +11.5] | 10 / 2 | 0.0386 (0.27) | 0.035 (0.245) |
| pe_core_b16@2 | pe_core_b16@1 | +3.1 | [-2.5, +8.8] | 9 / 5 | 0.424 (1) | 0.416 (1) |

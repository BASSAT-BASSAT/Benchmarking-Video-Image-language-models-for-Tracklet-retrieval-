# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:41+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16_ft@16 (R1 82.17, 7.826 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 83.72 | 3.987 | +1.6 [-1.6, +4.7] | +1.6 [-1.4, +4.8] | +1.6 [-1.6, +4.5] | +0.5 [-1.1, +2.2] | 3 / 1 | 0.625 (0.625) | 0.623 (0.623) | 0.627 (0.627) | +0.04 | 3.00 [0.24, 157.49] | -0.8 | equivalent |
| pe_core_b16_ft@4 * | 77.52 | 9.703 | -4.7 [-9.3, -0.8] | -4.7 [-8.8, -0.8] | -4.7 [-9.1, +0.0] | -3.7 [-6.3, -1.4] | 1 / 7 | 0.0703 (0.211) | 0.0644 (0.171) | 0.106 (0.318) | -0.12 | 0.14 [0.00, 1.11] | -8.1 | not shown |
| pe_core_b16_ft@1 * | 75.97 | 45.56 | -6.2 [-12.4, +0.0] | -6.2 [-11.5, -0.8] | -6.2 [-14.4, +0.9] | -4.1 [-7.2, -0.8] | 5 / 13 | 0.0963 (0.211) | 0.0569 (0.171) | 0.215 (0.429) | -0.15 | 0.38 [0.11, 1.15] | -10.7 | not shown |
| pe_core_b16_ft@2 | 73.64 | 12.826 | -8.5 [-14.0, -3.1] | -8.5 [-13.5, -3.9] | -8.5 [-14.0, -2.8] | -6.4 [-9.7, -3.2] | 1 / 12 | 0.00342 (0.0137) | 0.0015 (0.006) | 0.0139 (0.0556) | -0.21 | 0.08 [0.00, 0.56] | -12.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8, pe_core_b16_ft@4, pe_core_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +1.6 | [-1.4, +4.8] | 3 / 1 | 0.625 (1) | 0.623 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +6.2 | [+2.4, +10.4] | 9 / 1 | 0.0215 (0.17) | 0.0085 (0.0616) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +7.8 | [+3.1, +12.9] | 13 / 3 | 0.0213 (0.17) | 0.0077 (0.0616) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +10.1 | [+5.4, +15.2] | 14 / 1 | 0.000977 (0.00977) | 0.0002 (0.002) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +4.7 | [+0.8, +8.8] | 7 / 1 | 0.0703 (0.375) | 0.0644 (0.341) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +6.2 | [+0.8, +11.5] | 13 / 5 | 0.0963 (0.385) | 0.0569 (0.341) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +8.5 | [+3.9, +13.5] | 12 / 1 | 0.00342 (0.0308) | 0.0015 (0.0135) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +1.6 | [-4.1, +7.3] | 8 / 6 | 0.791 (1) | 0.796 (1) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +3.9 | [+0.8, +7.4] | 5 / 0 | 0.0625 (0.375) | 0.0614 (0.341) |
| pe_core_b16_ft@1 | pe_core_b16_ft@2 | +2.3 | [-4.2, +8.9] | 11 / 8 | 0.648 (1) | 0.644 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16_ft@16 (R1 93.80, 7.826 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 95.35 | 3.987 | +1.6 [+0.0, +3.9] | +1.6 [+0.0, +4.0] | +1.6 [+0.0, +3.8] | +0.9 [+0.0, +2.1] | 2 / 0 | 0.5 (0.5) | 0.49 (0.49) | 0.495 (0.495) | +0.07 | 5.00 [0.19, inf] | +0.0 | equivalent |
| pe_core_b16_ft@4 * | 90.70 | 9.703 | -3.1 [-6.2, -0.8] | -3.1 [-6.5, -0.7] | -3.1 [-5.8, -0.8] | -1.7 [-3.8, -0.1] | 0 / 4 | 0.125 (0.375) | 0.125 (0.376) | 0.115 (0.346) | -0.12 | 0.11 [0.00, 1.51] | -5.9 | not shown |
| pe_core_b16_ft@1 * | 89.92 | 45.56 | -3.9 [-9.3, +0.8] | -3.9 [-9.0, +0.8] | -3.9 [-8.8, +0.8] | -2.2 [-5.1, +0.6] | 3 / 8 | 0.227 (0.453) | 0.227 (0.454) | 0.226 (0.451) | -0.14 | 0.38 [0.06, 1.56] | -8.2 | not shown |
| pe_core_b16_ft@2 * | 88.37 | 12.826 | -5.4 [-9.3, -1.6] | -5.4 [-9.8, -1.8] | -5.4 [-9.4, -1.7] | -2.9 [-5.6, -0.7] | 0 / 7 | 0.0156 (0.0625) | 0.015 (0.06) | 0.0289 (0.116) | -0.19 | 0.07 [0.00, 0.69] | -8.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8, pe_core_b16_ft@4, pe_core_b16_ft@1, pe_core_b16_ft@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +4.7 | [+1.5, +8.7] | 6 / 0 | 0.0312 (0.25) | 0.0302 (0.242) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +5.4 | [+1.4, +10.2] | 8 / 1 | 0.0391 (0.273) | 0.0387 (0.271) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +7.0 | [+3.0, +11.8] | 9 / 0 | 0.00391 (0.0391) | 0.0036 (0.036) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +3.1 | [+0.7, +6.5] | 4 / 0 | 0.125 (0.75) | 0.125 (0.752) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +3.9 | [-0.8, +9.0] | 8 / 3 | 0.227 (1) | 0.227 (1) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +5.4 | [+1.8, +9.8] | 7 / 0 | 0.0156 (0.141) | 0.015 (0.135) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +0.8 | [-3.9, +5.4] | 5 / 4 | 1 (1) | 1 (1) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +2.3 | [+0.0, +5.4] | 3 / 0 | 0.25 (1) | 0.245 (1) |
| pe_core_b16_ft@1 | pe_core_b16_ft@2 | +1.6 | [-3.8, +7.0] | 7 / 5 | 0.774 (1) | 0.778 (1) |

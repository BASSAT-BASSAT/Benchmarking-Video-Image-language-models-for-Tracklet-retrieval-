# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:08+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_l14@16 (R1 80.62, 45.501 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 81.40 | 22.466 | +0.8 [-3.1, +4.7] | +0.8 [-2.5, +4.1] | +0.8 [-2.4, +4.2] | +0.6 [-1.2, +2.4] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.3 | equivalent |
| pe_core_l14@4 * | 75.19 | 65.589 | -5.4 [-11.6, +0.0] | -5.4 [-10.5, -0.8] | -5.4 [-9.9, -0.8] | -3.9 [-7.0, -1.1] | 4 / 11 | 0.118 (0.237) | 0.0659 (0.132) | 0.062 (0.124) | -0.13 | 0.36 [0.08, 1.23] | -9.7 | not shown |
| pe_core_l14@1 | 71.32 | 108.698 | -9.3 [-16.3, -2.3] | -9.3 [-15.6, -3.8] | -9.3 [-15.5, -2.7] | -6.3 [-9.9, -3.1] | 4 / 16 | 0.0118 (0.0355) | 0.0038 (0.0114) | 0.0141 (0.0423) | -0.22 | 0.25 [0.06, 0.77] | -14.5 | not shown |
| pe_core_l14@2 | 69.77 | 130.165 | -10.9 [-17.8, -3.9] | -10.9 [-17.5, -4.7] | -10.9 [-16.0, -5.3] | -8.1 [-12.0, -4.3] | 5 / 19 | 0.00661 (0.0264) | 0.0024 (0.0096) | 0.0015 (0.006) | -0.25 | 0.26 [0.08, 0.73] | -16.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8, pe_core_l14@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@8 | pe_core_l14@16 | +0.8 | [-2.5, +4.1] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@8 | pe_core_l14@4 | +6.2 | [+0.8, +11.7] | 12 / 4 | 0.0768 (0.384) | 0.0538 (0.269) |
| pe_core_l14@8 | pe_core_l14@1 | +10.1 | [+5.4, +15.6] | 14 / 1 | 0.000977 (0.00977) | 0.0002 (0.002) |
| pe_core_l14@8 | pe_core_l14@2 | +11.6 | [+5.3, +18.1] | 19 / 4 | 0.0026 (0.0234) | 0.0015 (0.0135) |
| pe_core_l14@16 | pe_core_l14@4 | +5.4 | [+0.8, +10.5] | 11 / 4 | 0.118 (0.474) | 0.0659 (0.269) |
| pe_core_l14@16 | pe_core_l14@1 | +9.3 | [+3.8, +15.6] | 16 / 4 | 0.0118 (0.0827) | 0.0038 (0.0266) |
| pe_core_l14@16 | pe_core_l14@2 | +10.9 | [+4.7, +17.5] | 19 / 5 | 0.00661 (0.0529) | 0.0024 (0.0192) |
| pe_core_l14@4 | pe_core_l14@1 | +3.9 | [-2.3, +10.3] | 12 / 7 | 0.359 (1) | 0.332 (0.996) |
| pe_core_l14@4 | pe_core_l14@2 | +5.4 | [+1.4, +10.1] | 8 / 1 | 0.0391 (0.234) | 0.0405 (0.243) |
| pe_core_l14@1 | pe_core_l14@2 | +1.6 | [-5.5, +8.7] | 13 / 11 | 0.839 (1) | 0.836 (1) |

### alexandria:all - person level - captions `v2` - reference pe_core_l14@16 (R1 91.47, 45.501 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 90.70 | 22.466 | -0.8 [-3.9, +1.6] | -0.8 [-3.5, +1.6] | -0.8 [-2.5, +0.0] | -0.3 [-1.8, +1.0] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.50 [0.01, 9.60] | -3.1 | equivalent |
| pe_core_l14@4 * | 88.37 | 65.589 | -3.1 [-7.8, +0.8] | -3.1 [-7.6, +0.8] | -3.1 [-7.4, +0.8] | -2.0 [-4.6, +0.4] | 2 / 6 | 0.289 (0.578) | 0.288 (0.577) | 0.286 (0.571) | -0.10 | 0.33 [0.03, 1.86] | -6.9 | not shown |
| pe_core_l14@2 | 83.72 | 130.165 | -7.8 [-13.2, -2.3] | -7.8 [-13.7, -2.4] | -7.8 [-13.3, -1.8] | -5.2 [-8.8, -2.0] | 2 / 12 | 0.0129 (0.0388) | 0.0132 (0.0396) | 0.026 (0.078) | -0.24 | 0.17 [0.02, 0.75] | -12.6 | not shown |
| pe_core_l14@1 | 81.40 | 108.698 | -10.1 [-15.5, -5.4] | -10.1 [-16.0, -5.3] | -10.1 [-15.5, -5.0] | -6.4 [-10.1, -3.4] | 0 / 13 | 0.000244 (0.000977) | 0.0003 (0.0012) | 0.0004 (0.0016) | -0.30 | 0.04 [0.00, 0.33] | -15.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8, pe_core_l14@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@16 | pe_core_l14@8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_l14@16 | pe_core_l14@4 | +3.1 | [-0.8, +7.6] | 6 / 2 | 0.289 (1) | 0.288 (1) |
| pe_core_l14@16 | pe_core_l14@2 | +7.8 | [+2.4, +13.7] | 12 / 2 | 0.0129 (0.104) | 0.0132 (0.106) |
| pe_core_l14@16 | pe_core_l14@1 | +10.1 | [+5.3, +16.0] | 13 / 0 | 0.000244 (0.00244) | 0.0003 (0.003) |
| pe_core_l14@8 | pe_core_l14@4 | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.507 (1) |
| pe_core_l14@8 | pe_core_l14@2 | +7.0 | [+1.7, +12.6] | 11 / 2 | 0.0225 (0.157) | 0.0252 (0.151) |
| pe_core_l14@8 | pe_core_l14@1 | +9.3 | [+4.6, +15.0] | 12 / 0 | 0.000488 (0.00439) | 0.0006 (0.0054) |
| pe_core_l14@4 | pe_core_l14@2 | +4.7 | [+1.5, +8.7] | 6 / 0 | 0.0312 (0.157) | 0.0331 (0.165) |
| pe_core_l14@4 | pe_core_l14@1 | +7.0 | [+1.6, +12.9] | 11 / 2 | 0.0225 (0.157) | 0.0195 (0.136) |
| pe_core_l14@2 | pe_core_l14@1 | +2.3 | [-3.4, +8.3] | 9 / 6 | 0.607 (1) | 0.612 (1) |

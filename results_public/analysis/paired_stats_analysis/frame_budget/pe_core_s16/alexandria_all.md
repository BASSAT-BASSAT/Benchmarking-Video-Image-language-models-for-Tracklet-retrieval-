# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:05+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_s16@16 (R1 70.54, 21.631 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 66.67 | 7.087 | -3.9 [-8.5, +0.8] | -3.9 [-7.9, +0.0] | -3.9 [-7.9, +0.0] | -1.8 [-4.2, +0.4] | 2 / 7 | 0.18 (0.455) | 0.119 (0.356) | 0.123 (0.368) | -0.08 | 0.29 [0.03, 1.50] | -7.2 | not shown |
| pe_core_s16@4 * | 66.67 | 37.002 | -3.9 [-10.1, +2.3] | -3.9 [-9.8, +1.7] | -3.9 [-9.5, +1.8] | -3.3 [-6.8, +0.2] | 7 / 12 | 0.359 (0.455) | 0.301 (0.356) | 0.292 (0.368) | -0.08 | 0.58 [0.19, 1.61] | -8.9 | not shown |
| pe_core_s16@2 * | 64.34 | 70.387 | -6.2 [-13.2, +0.8] | -6.2 [-13.3, +0.7] | -6.2 [-13.4, +1.6] | -5.8 [-10.5, -1.4] | 8 / 16 | 0.152 (0.455) | 0.119 (0.356) | 0.16 (0.368) | -0.13 | 0.50 [0.19, 1.24] | -12.2 | not shown |
| pe_core_s16@1 | 54.26 | 57.468 | -16.3 [-24.0, -8.5] | -16.3 [-23.4, -9.4] | -16.3 [-24.1, -8.6] | -11.4 [-16.2, -7.0] | 4 / 25 | 0.000104 (0.000415) | <1e-4 (0.0004) | 0.0008 (0.0032) | -0.34 | 0.16 [0.04, 0.46] | -22.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4, pe_core_s16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@16 | pe_core_s16@8 | +3.9 | [+0.0, +7.9] | 7 / 2 | 0.18 (0.91) | 0.119 (0.712) |
| pe_core_s16@16 | pe_core_s16@4 | +3.9 | [-1.7, +9.8] | 12 / 7 | 0.359 (1) | 0.301 (1) |
| pe_core_s16@16 | pe_core_s16@2 | +6.2 | [-0.7, +13.3] | 16 / 8 | 0.152 (0.91) | 0.119 (0.712) |
| pe_core_s16@16 | pe_core_s16@1 | +16.3 | [+9.4, +23.4] | 25 / 4 | 0.000104 (0.00104) | <1e-4 (0.001) |
| pe_core_s16@8 | pe_core_s16@4 | +0.0 | [-6.8, +6.7] | 9 / 9 | 1 (1) | 1 (1) |
| pe_core_s16@8 | pe_core_s16@2 | +2.3 | [-5.3, +10.2] | 13 / 10 | 0.678 (1) | 0.694 (1) |
| pe_core_s16@8 | pe_core_s16@1 | +12.4 | [+4.5, +20.3] | 25 / 9 | 0.00904 (0.0723) | 0.0058 (0.0464) |
| pe_core_s16@4 | pe_core_s16@2 | +2.3 | [-2.2, +7.1] | 6 / 3 | 0.508 (1) | 0.509 (1) |
| pe_core_s16@4 | pe_core_s16@1 | +12.4 | [+5.4, +19.4] | 24 / 8 | 0.007 (0.063) | 0.0028 (0.0252) |
| pe_core_s16@2 | pe_core_s16@1 | +10.1 | [+1.6, +18.5] | 25 / 12 | 0.047 (0.329) | 0.041 (0.287) |

### alexandria:all - person level - captions `v2` - reference pe_core_s16@16 (R1 83.72, 21.631 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 82.17 | 7.087 | -1.6 [-4.7, +1.6] | -1.6 [-4.8, +1.5] | -1.6 [-4.6, +1.5] | -0.2 [-2.1, +1.5] | 1 / 3 | 0.625 (0.625) | 0.618 (0.618) | 0.627 (0.627) | -0.04 | 0.33 [0.01, 4.15] | -4.2 | equivalent |
| pe_core_s16@4 * | 79.84 | 37.002 | -3.9 [-9.3, +0.8] | -3.9 [-9.2, +0.8] | -3.9 [-8.6, +0.9] | -2.0 [-5.2, +0.9] | 3 / 8 | 0.227 (0.453) | 0.228 (0.457) | 0.222 (0.443) | -0.10 | 0.38 [0.06, 1.56] | -8.3 | not shown |
| pe_core_s16@2 | 75.19 | 70.387 | -8.5 [-14.7, -2.3] | -8.5 [-15.0, -2.8] | -8.5 [-14.5, -2.4] | -5.4 [-9.8, -1.5] | 3 / 14 | 0.0127 (0.0382) | 0.0126 (0.0378) | 0.0164 (0.0492) | -0.21 | 0.21 [0.04, 0.77] | -13.9 | not shown |
| pe_core_s16@1 | 65.12 | 57.468 | -18.6 [-26.4, -11.6] | -18.6 [-27.5, -10.3] | -18.6 [-25.9, -11.2] | -11.9 [-17.1, -6.9] | 2 / 26 | <1e-4 (<1e-4) | 0.0002 (0.0008) | <1e-4 (0.0004) | -0.43 | 0.08 [0.01, 0.31] | -26.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@16 | pe_core_s16@8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.618 (1) |
| pe_core_s16@16 | pe_core_s16@4 | +3.9 | [-0.8, +9.2] | 8 / 3 | 0.227 (0.68) | 0.228 (0.685) |
| pe_core_s16@16 | pe_core_s16@2 | +8.5 | [+2.8, +15.0] | 14 / 3 | 0.0127 (0.0891) | 0.0126 (0.0882) |
| pe_core_s16@16 | pe_core_s16@1 | +18.6 | [+10.3, +27.5] | 26 / 2 | <1e-4 (<1e-4) | 0.0002 (0.002) |
| pe_core_s16@8 | pe_core_s16@4 | +2.3 | [-3.1, +7.9] | 8 / 5 | 0.581 (1) | 0.583 (1) |
| pe_core_s16@8 | pe_core_s16@2 | +7.0 | [+0.8, +13.3] | 13 / 4 | 0.049 (0.245) | 0.0468 (0.281) |
| pe_core_s16@8 | pe_core_s16@1 | +17.1 | [+8.1, +26.5] | 27 / 5 | 0.000113 (0.00102) | 0.001 (0.009) |
| pe_core_s16@4 | pe_core_s16@2 | +4.7 | [+0.8, +9.1] | 7 / 1 | 0.0703 (0.281) | 0.0695 (0.347) |
| pe_core_s16@4 | pe_core_s16@1 | +14.7 | [+5.6, +24.5] | 25 / 6 | 0.000878 (0.00702) | 0.0052 (0.0416) |
| pe_core_s16@2 | pe_core_s16@1 | +10.1 | [+0.7, +20.1] | 23 / 10 | 0.0351 (0.21) | 0.0806 (0.347) |

# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:07+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16@ordered8 (R1 79.07, 5.989 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@reversed8 * | 79.07 | 4.216 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 79.07 | 5.122 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@protocol * | 75.97 | 18.74 | -3.1 [-6.2, -0.8] | -3.1 [-6.3, -0.7] | -3.1 [-6.4, -0.7] | -1.7 [-3.5, -0.2] | 0 / 4 | 0.125 (0.375) | 0.127 (0.381) | 0.128 (0.385) | -0.07 | 0.11 [0.00, 1.51] | -5.7 | not shown |
| pe_core_b16@repeat8 | 68.22 | 5.367 | -10.9 [-17.8, -3.9] | -10.9 [-18.0, -4.3] | -10.9 [-18.2, -3.8] | -8.7 [-13.5, -4.3] | 4 / 18 | 0.00434 (0.0217) | 0.0033 (0.0165) | 0.0135 (0.0675) | -0.25 | 0.22 [0.05, 0.67] | -16.7 | not shown |
| pe_core_b16@single | 68.22 | 165.822 | -10.9 [-17.8, -3.9] | -10.9 [-18.0, -4.3] | -10.9 [-18.2, -3.8] | -8.7 [-13.5, -4.3] | 4 / 18 | 0.00434 (0.0217) | 0.0033 (0.0165) | 0.0135 (0.0675) | -0.25 | 0.22 [0.05, 0.67] | -16.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@protocol | +3.1 | [+0.7, +6.3] | 4 / 0 | 0.125 (0.75) | 0.127 (0.762) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +10.9 | [+4.3, +18.0] | 18 / 4 | 0.00434 (0.0434) | 0.0033 (0.033) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@reversed8 | pe_core_b16@protocol | +3.1 | [+0.7, +6.3] | 4 / 0 | 0.125 (0.75) | 0.127 (0.762) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +10.9 | [+4.3, +18.0] | 18 / 4 | 0.00434 (0.0434) | 0.0033 (0.033) |
| pe_core_b16@shuffled8 | pe_core_b16@protocol | +3.1 | [+0.7, +6.3] | 4 / 0 | 0.125 (0.75) | 0.127 (0.762) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +10.9 | [+4.3, +18.0] | 18 / 4 | 0.00434 (0.0434) | 0.0033 (0.033) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +7.8 | [+0.7, +15.3] | 17 / 7 | 0.0639 (0.447) | 0.059 (0.413) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16@ordered8 (R1 89.92, 5.989 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@reversed8 * | 89.92 | 4.216 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 89.92 | 5.122 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@protocol * | 88.37 | 18.74 | -1.6 [-3.9, +0.0] | -1.6 [-3.9, +0.0] | -1.6 [-3.9, +0.0] | -1.0 [-2.4, +0.0] | 0 / 2 | 0.5 (1) | 0.503 (1) | 0.498 (1) | -0.05 | 0.20 [0.00, 5.32] | -3.4 | equivalent |
| pe_core_b16@repeat8 | 81.40 | 5.367 | -8.5 [-14.7, -3.1] | -8.5 [-14.5, -3.1] | -8.5 [-14.8, -2.5] | -5.9 [-10.0, -2.3] | 2 / 13 | 0.00739 (0.0369) | 0.0071 (0.0355) | 0.0198 (0.099) | -0.25 | 0.15 [0.02, 0.68] | -13.5 | not shown |
| pe_core_b16@single | 81.40 | 165.822 | -8.5 [-14.7, -3.1] | -8.5 [-14.5, -3.1] | -8.5 [-14.8, -2.5] | -5.9 [-10.0, -2.3] | 2 / 13 | 0.00739 (0.0369) | 0.0071 (0.0355) | 0.0198 (0.099) | -0.25 | 0.15 [0.02, 0.68] | -13.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@protocol | +1.6 | [+0.0, +3.9] | 2 / 0 | 0.5 (1) | 0.503 (1) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +8.5 | [+3.1, +14.5] | 13 / 2 | 0.00739 (0.0739) | 0.0071 (0.071) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@reversed8 | pe_core_b16@protocol | +1.6 | [+0.0, +3.9] | 2 / 0 | 0.5 (1) | 0.503 (1) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +8.5 | [+3.1, +14.5] | 13 / 2 | 0.00739 (0.0739) | 0.0071 (0.071) |
| pe_core_b16@shuffled8 | pe_core_b16@protocol | +1.6 | [+0.0, +3.9] | 2 / 0 | 0.5 (1) | 0.503 (1) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +8.5 | [+3.1, +14.5] | 13 / 2 | 0.00739 (0.0739) | 0.0071 (0.071) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +7.0 | [+0.8, +13.4] | 13 / 4 | 0.049 (0.343) | 0.0489 (0.342) |

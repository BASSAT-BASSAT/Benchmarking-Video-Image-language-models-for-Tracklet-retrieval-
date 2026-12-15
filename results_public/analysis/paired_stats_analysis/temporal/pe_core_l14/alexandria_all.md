# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_l14@ordered8 (R1 81.40, 20.949 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@reversed8 * | 81.40 | 22.077 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 81.40 | 21.838 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@protocol * | 80.62 | 45.501 | -0.8 [-4.7, +3.1] | -0.8 [-4.1, +2.5] | -0.8 [-4.2, +2.4] | -0.6 [-2.4, +1.2] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -3.6 | equivalent |
| pe_core_l14@repeat8 * | 72.09 | 22.025 | -9.3 [-16.3, -2.3] | -9.3 [-15.6, -3.1] | -9.3 [-19.1, -1.4] | -6.3 [-10.1, -2.7] | 6 / 18 | 0.0227 (0.113) | 0.0112 (0.056) | 0.068 (0.34) | -0.22 | 0.33 [0.11, 0.88] | -14.5 | not shown |
| pe_core_l14@single * | 72.09 | 254.401 | -9.3 [-16.3, -2.3] | -9.3 [-15.6, -3.1] | -9.3 [-19.1, -1.4] | -6.3 [-10.1, -2.7] | 6 / 18 | 0.0227 (0.113) | 0.0112 (0.056) | 0.068 (0.34) | -0.22 | 0.33 [0.11, 0.88] | -14.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@protocol, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@protocol | +0.8 | [-2.5, +4.1] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +9.3 | [+3.1, +15.6] | 18 / 6 | 0.0227 (0.227) | 0.0112 (0.112) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@protocol | +0.8 | [-2.5, +4.1] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +9.3 | [+3.1, +15.6] | 18 / 6 | 0.0227 (0.227) | 0.0112 (0.112) |
| pe_core_l14@shuffled8 | pe_core_l14@protocol | +0.8 | [-2.5, +4.1] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +9.3 | [+3.1, +15.6] | 18 / 6 | 0.0227 (0.227) | 0.0112 (0.112) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +8.5 | [+2.3, +15.4] | 16 / 5 | 0.0266 (0.227) | 0.0239 (0.167) |

### alexandria:all - person level - captions `v2` - reference pe_core_l14@ordered8 (R1 90.70, 20.949 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@protocol * | 91.47 | 45.501 | +0.8 [-1.6, +3.9] | +0.8 [-1.6, +3.5] | +0.8 [+0.0, +2.5] | +0.3 [-1.0, +1.8] | 2 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.03 | 2.00 [0.10, 117.99] | -1.5 | equivalent |
| pe_core_l14@reversed8 * | 90.70 | 22.077 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 90.70 | 21.838 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@repeat8 * | 84.50 | 22.025 | -6.2 [-11.6, -0.8] | -6.2 [-12.3, -0.7] | -6.2 [-12.0, -0.8] | -4.3 [-7.9, -0.9] | 3 / 11 | 0.0574 (0.287) | 0.0787 (0.393) | 0.0536 (0.268) | -0.19 | 0.27 [0.05, 1.03] | -11.3 | not shown |
| pe_core_l14@single * | 84.50 | 254.401 | -6.2 [-11.6, -0.8] | -6.2 [-12.3, -0.7] | -6.2 [-12.0, -0.8] | -4.3 [-7.9, -0.9] | 3 / 11 | 0.0574 (0.287) | 0.0787 (0.393) | 0.0536 (0.268) | -0.19 | 0.27 [0.05, 1.03] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@protocol, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@protocol | pe_core_l14@ordered8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_l14@protocol | pe_core_l14@reversed8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_l14@protocol | pe_core_l14@shuffled8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +7.0 | [+0.8, +13.8] | 12 / 3 | 0.0352 (0.352) | 0.0642 (0.642) |
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +6.2 | [+0.7, +12.3] | 11 / 3 | 0.0574 (0.516) | 0.0787 (0.708) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +6.2 | [+0.7, +12.3] | 11 / 3 | 0.0574 (0.516) | 0.0787 (0.708) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +6.2 | [+0.7, +12.3] | 11 / 3 | 0.0574 (0.516) | 0.0787 (0.708) |

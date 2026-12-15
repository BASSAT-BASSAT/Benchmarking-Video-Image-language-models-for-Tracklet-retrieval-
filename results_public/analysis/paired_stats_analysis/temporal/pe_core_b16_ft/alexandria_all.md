# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16_ft@ordered8 (R1 83.72, 4.101 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 83.72 | 4.078 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 83.72 | 4.173 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 82.17 | 7.826 | -1.6 [-4.7, +1.6] | -1.6 [-4.8, +1.4] | -1.6 [-4.5, +1.6] | -0.5 [-2.2, +1.1] | 1 / 3 | 0.625 (1) | 0.623 (1) | 0.627 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.1 | equivalent |
| pe_core_b16_ft@repeat8 | 72.09 | 5.3 | -11.6 [-17.8, -5.4] | -11.6 [-18.3, -5.3] | -11.6 [-18.9, -4.5] | -6.4 [-10.5, -2.4] | 2 / 17 | 0.000729 (0.00364) | 0.0017 (0.0085) | 0.0066 (0.033) | -0.28 | 0.12 [0.01, 0.50] | -17.2 | not shown |
| pe_core_b16_ft@single | 72.09 | 45.345 | -11.6 [-17.8, -5.4] | -11.6 [-18.3, -5.3] | -11.6 [-18.9, -4.5] | -6.4 [-10.5, -2.4] | 2 / 17 | 0.000729 (0.00364) | 0.0017 (0.0085) | 0.0066 (0.033) | -0.28 | 0.12 [0.01, 0.50] | -17.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +1.6 | [-1.4, +4.8] | 3 / 1 | 0.625 (1) | 0.623 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +11.6 | [+5.3, +18.3] | 17 / 2 | 0.000729 (0.00729) | 0.0017 (0.0153) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +1.6 | [-1.4, +4.8] | 3 / 1 | 0.625 (1) | 0.623 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +11.6 | [+5.3, +18.3] | 17 / 2 | 0.000729 (0.00729) | 0.0017 (0.0153) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +1.6 | [-1.4, +4.8] | 3 / 1 | 0.625 (1) | 0.623 (1) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +11.6 | [+5.3, +18.3] | 17 / 2 | 0.000729 (0.00729) | 0.0017 (0.0153) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +10.1 | [+4.9, +15.6] | 16 / 3 | 0.00443 (0.031) | 0.0009 (0.009) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16_ft@ordered8 (R1 95.35, 4.101 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 95.35 | 4.078 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 95.35 | 4.173 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 93.80 | 7.826 | -1.6 [-3.9, +0.0] | -1.6 [-4.0, +0.0] | -1.6 [-3.8, +0.0] | -0.9 [-2.1, -0.0] | 0 / 2 | 0.5 (1) | 0.49 (1) | 0.495 (1) | -0.07 | 0.20 [0.00, 5.32] | -3.4 | equivalent |
| pe_core_b16_ft@repeat8 | 87.60 | 5.3 | -7.8 [-12.4, -3.9] | -7.8 [-13.3, -3.1] | -7.8 [-12.9, -3.3] | -4.1 [-7.2, -1.6] | 0 / 10 | 0.00195 (0.00977) | 0.0058 (0.029) | 0.004 (0.02) | -0.29 | 0.05 [0.00, 0.45] | -12.4 | not shown |
| pe_core_b16_ft@single | 87.60 | 45.345 | -7.8 [-12.4, -3.9] | -7.8 [-13.3, -3.1] | -7.8 [-12.9, -3.3] | -4.1 [-7.2, -1.6] | 0 / 10 | 0.00195 (0.00977) | 0.0058 (0.029) | 0.004 (0.02) | -0.29 | 0.05 [0.00, 0.45] | -12.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +7.8 | [+3.1, +13.3] | 10 / 0 | 0.00195 (0.0195) | 0.0058 (0.058) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +7.8 | [+3.1, +13.3] | 10 / 0 | 0.00195 (0.0195) | 0.0058 (0.058) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +7.8 | [+3.1, +13.3] | 10 / 0 | 0.00195 (0.0195) | 0.0058 (0.058) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +6.2 | [+2.2, +11.5] | 9 / 1 | 0.0215 (0.15) | 0.0169 (0.118) |

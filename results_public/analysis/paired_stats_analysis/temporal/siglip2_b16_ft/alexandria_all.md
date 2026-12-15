# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:25+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16_ft@ordered8 (R1 82.95, 4.774 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol * | 83.72 | 8.817 | +0.8 [-3.9, +5.4] | +0.8 [-3.2, +4.9] | +0.8 [-3.7, +5.3] | +0.9 [-1.1, +3.1] | 5 / 4 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.25 [0.27, 6.30] | -2.4 | equivalent |
| siglip2_b16_ft@reversed8 * | 82.95 | 4.707 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 82.95 | 4.762 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@repeat8 * | 74.42 | 6.154 | -8.5 [-14.7, -2.3] | -8.5 [-14.6, -2.8] | -8.5 [-14.1, -2.7] | -4.6 [-7.9, -1.4] | 4 / 15 | 0.0192 (0.0961) | 0.0126 (0.063) | 0.0135 (0.0675) | -0.21 | 0.27 [0.06, 0.84] | -13.5 | not shown |
| siglip2_b16_ft@single * | 74.42 | 39.393 | -8.5 [-14.7, -2.3] | -8.5 [-14.6, -2.8] | -8.5 [-14.1, -2.7] | -4.6 [-7.9, -1.4] | 4 / 15 | 0.0192 (0.0961) | 0.0126 (0.063) | 0.0135 (0.0675) | -0.21 | 0.27 [0.06, 0.84] | -13.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@protocol, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol | siglip2_b16_ft@ordered8 | +0.8 | [-3.2, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@reversed8 | +0.8 | [-3.2, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@shuffled8 | +0.8 | [-3.2, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +9.3 | [+3.8, +15.2] | 14 / 2 | 0.00418 (0.0418) | 0.0042 (0.042) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +8.5 | [+2.8, +14.6] | 15 / 4 | 0.0192 (0.173) | 0.0126 (0.113) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +8.5 | [+2.8, +14.6] | 15 / 4 | 0.0192 (0.173) | 0.0126 (0.113) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +8.5 | [+2.8, +14.6] | 15 / 4 | 0.0192 (0.173) | 0.0126 (0.113) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16_ft@ordered8 (R1 94.57, 4.774 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol * | 94.57 | 8.817 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.2] | +0.0 [-3.1, +3.1] | +0.1 [-1.5, +1.9] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.5 | equivalent |
| siglip2_b16_ft@reversed8 * | 94.57 | 4.707 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 94.57 | 4.762 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@repeat8 * | 90.70 | 6.154 | -3.9 [-7.8, +0.0] | -3.9 [-8.2, +0.0] | -3.9 [-8.3, +0.0] | -2.2 [-4.6, -0.1] | 1 / 6 | 0.125 (0.625) | 0.119 (0.597) | 0.188 (0.94) | -0.15 | 0.17 [0.00, 1.37] | -7.5 | not shown |
| siglip2_b16_ft@single * | 90.70 | 39.393 | -3.9 [-7.8, +0.0] | -3.9 [-8.2, +0.0] | -3.9 [-8.3, +0.0] | -2.2 [-4.6, -0.1] | 1 / 6 | 0.125 (0.625) | 0.119 (0.597) | 0.188 (0.94) | -0.15 | 0.17 [0.00, 1.37] | -7.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@protocol, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol | siglip2_b16_ft@ordered8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@reversed8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@shuffled8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +3.9 | [+0.0, +8.3] | 6 / 1 | 0.125 (1) | 0.127 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +3.9 | [+0.0, +8.2] | 6 / 1 | 0.125 (1) | 0.119 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +3.9 | [+0.0, +8.2] | 6 / 1 | 0.125 (1) | 0.119 (1) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +3.9 | [+0.0, +8.2] | 6 / 1 | 0.125 (1) | 0.119 (1) |

# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16@ordered8 (R1 72.87, 4.649 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@reversed8 * | 72.87 | 5.197 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 72.87 | 5.577 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@protocol * | 72.09 | 15.537 | -0.8 [-4.7, +3.1] | -0.8 [-4.9, +3.2] | -0.8 [-5.8, +3.4] | +0.2 [-2.4, +2.6] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.2 | equivalent |
| siglip2_b16@repeat8 * | 66.67 | 5.932 | -6.2 [-14.0, +1.6] | -6.2 [-13.1, +0.8] | -6.2 [-14.3, +2.2] | -4.8 [-8.7, -0.9] | 9 / 17 | 0.169 (0.843) | 0.136 (0.679) | 0.199 (0.995) | -0.14 | 0.53 [0.21, 1.26] | -12.0 | not shown |
| siglip2_b16@single * | 66.67 | 117.605 | -6.2 [-14.0, +1.6] | -6.2 [-13.1, +0.8] | -6.2 [-14.3, +2.2] | -4.8 [-8.7, -0.9] | 9 / 17 | 0.169 (0.843) | 0.136 (0.679) | 0.199 (0.995) | -0.14 | 0.53 [0.21, 1.26] | -12.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@protocol, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@protocol | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +6.2 | [-0.8, +13.1] | 17 / 9 | 0.169 (1) | 0.136 (1) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@protocol | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +6.2 | [-0.8, +13.1] | 17 / 9 | 0.169 (1) | 0.136 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@protocol | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +6.2 | [-0.8, +13.1] | 17 / 9 | 0.169 (1) | 0.136 (1) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +5.4 | [-1.8, +12.7] | 17 / 10 | 0.248 (1) | 0.228 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16@ordered8 (R1 88.37, 4.649 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@reversed8 * | 88.37 | 5.197 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 88.37 | 5.577 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@protocol * | 85.27 | 15.537 | -3.1 [-7.0, +0.8] | -3.1 [-6.4, -0.7] | -3.1 [-7.6, +0.8] | -1.6 [-3.5, -0.1] | 1 / 5 | 0.219 (0.73) | 0.128 (0.541) | 0.307 (0.92) | -0.09 | 0.20 [0.00, 1.79] | -5.8 | not shown |
| siglip2_b16@repeat8 * | 83.72 | 5.932 | -4.7 [-10.1, +0.8] | -4.7 [-9.6, +0.0] | -4.7 [-10.1, +0.8] | -3.4 [-6.4, -0.7] | 3 / 9 | 0.146 (0.73) | 0.108 (0.541) | 0.173 (0.863) | -0.13 | 0.33 [0.06, 1.34] | -8.7 | not shown |
| siglip2_b16@single * | 83.72 | 117.605 | -4.7 [-10.1, +0.8] | -4.7 [-9.6, +0.0] | -4.7 [-10.1, +0.8] | -3.4 [-6.4, -0.7] | 3 / 9 | 0.146 (0.73) | 0.108 (0.541) | 0.173 (0.863) | -0.13 | 0.33 [0.06, 1.34] | -8.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@protocol, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@protocol | +3.1 | [+0.7, +6.4] | 5 / 1 | 0.219 (1) | 0.128 (1) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +4.7 | [+0.0, +9.6] | 9 / 3 | 0.146 (1) | 0.108 (1) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@protocol | +3.1 | [+0.7, +6.4] | 5 / 1 | 0.219 (1) | 0.128 (1) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +4.7 | [+0.0, +9.6] | 9 / 3 | 0.146 (1) | 0.108 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@protocol | +3.1 | [+0.7, +6.4] | 5 / 1 | 0.219 (1) | 0.128 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +4.7 | [+0.0, +9.6] | 9 / 3 | 0.146 (1) | 0.108 (1) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +1.6 | [-4.1, +7.3] | 8 / 6 | 0.791 (1) | 0.795 (1) |

# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b@ordered8 (R1 71.32, 4.21 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@reversed8 * | 71.32 | 4.236 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 71.32 | 4.13 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@protocol * | 70.54 | 12.859 | -0.8 [-4.7, +3.1] | -0.8 [-4.8, +3.2] | -0.8 [-4.3, +2.4] | +0.1 [-2.2, +2.3] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.1 | equivalent |
| mobileclip2_b@repeat8 | 58.91 | 5.254 | -12.4 [-19.4, -5.4] | -12.4 [-19.1, -5.7] | -12.4 [-19.4, -5.3] | -8.6 [-12.9, -4.3] | 3 / 19 | 0.000855 (0.00428) | 0.0007 (0.0035) | 0.0024 (0.012) | -0.26 | 0.16 [0.03, 0.54] | -18.0 | not shown |
| mobileclip2_b@single | 58.91 | 89.004 | -12.4 [-19.4, -5.4] | -12.4 [-19.1, -5.7] | -12.4 [-19.4, -5.3] | -8.6 [-12.9, -4.3] | 3 / 19 | 0.000855 (0.00428) | 0.0007 (0.0035) | 0.0024 (0.012) | -0.26 | 0.16 [0.03, 0.54] | -18.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@protocol | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +12.4 | [+5.7, +19.1] | 19 / 3 | 0.000855 (0.00855) | 0.0007 (0.007) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@protocol | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +12.4 | [+5.7, +19.1] | 19 / 3 | 0.000855 (0.00855) | 0.0007 (0.007) |
| mobileclip2_b@shuffled8 | mobileclip2_b@protocol | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +12.4 | [+5.7, +19.1] | 19 / 3 | 0.000855 (0.00855) | 0.0007 (0.007) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +11.6 | [+5.1, +18.2] | 18 / 3 | 0.00149 (0.0104) | 0.0017 (0.0119) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b@ordered8 (R1 82.17, 4.21 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@reversed8 * | 82.17 | 4.236 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@shuffled8 * | 82.17 | 4.13 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b@protocol * | 80.62 | 12.859 | -1.6 [-4.7, +1.6] | -1.6 [-4.7, +1.5] | -1.6 [-4.7, +1.4] | -0.8 [-2.5, +0.7] | 1 / 3 | 0.625 (1) | 0.621 (1) | 0.628 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.1 | equivalent |
| mobileclip2_b@repeat8 | 72.87 | 5.254 | -9.3 [-15.5, -3.1] | -9.3 [-15.9, -3.1] | -9.3 [-15.7, -3.1] | -6.2 [-10.6, -2.0] | 3 / 15 | 0.00754 (0.0377) | 0.0075 (0.0375) | 0.0115 (0.0575) | -0.22 | 0.20 [0.04, 0.71] | -14.7 | not shown |
| mobileclip2_b@single | 72.87 | 89.004 | -9.3 [-15.5, -3.1] | -9.3 [-15.9, -3.1] | -9.3 [-15.7, -3.1] | -6.2 [-10.6, -2.0] | 3 / 15 | 0.00754 (0.0377) | 0.0075 (0.0375) | 0.0115 (0.0575) | -0.22 | 0.20 [0.04, 0.71] | -14.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@ordered8, mobileclip2_b@reversed8, mobileclip2_b@shuffled8, mobileclip2_b@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@ordered8 | mobileclip2_b@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@protocol | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b@ordered8 | mobileclip2_b@repeat8 | +9.3 | [+3.1, +15.9] | 15 / 3 | 0.00754 (0.0754) | 0.0075 (0.075) |
| mobileclip2_b@reversed8 | mobileclip2_b@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@protocol | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b@reversed8 | mobileclip2_b@repeat8 | +9.3 | [+3.1, +15.9] | 15 / 3 | 0.00754 (0.0754) | 0.0075 (0.075) |
| mobileclip2_b@shuffled8 | mobileclip2_b@protocol | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.621 (1) |
| mobileclip2_b@shuffled8 | mobileclip2_b@repeat8 | +9.3 | [+3.1, +15.9] | 15 / 3 | 0.00754 (0.0754) | 0.0075 (0.075) |
| mobileclip2_b@protocol | mobileclip2_b@repeat8 | +7.8 | [+1.6, +14.0] | 13 / 3 | 0.0213 (0.149) | 0.0195 (0.136) |

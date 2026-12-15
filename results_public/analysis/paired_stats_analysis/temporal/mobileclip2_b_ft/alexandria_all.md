# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference mobileclip2_b_ft@ordered8 (R1 79.07, 4.24 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@reversed8 * | 79.07 | 4.175 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 79.07 | 4.182 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@protocol * | 76.74 | 6.632 | -2.3 [-7.0, +2.3] | -2.3 [-7.1, +2.3] | -2.3 [-6.3, +1.6] | -1.5 [-4.2, +1.0] | 3 / 6 | 0.508 (1) | 0.506 (1) | 0.452 (1) | -0.06 | 0.50 [0.08, 2.34] | -6.3 | not shown |
| mobileclip2_b_ft@repeat8 * | 72.09 | 5.31 | -7.0 [-12.4, -1.6] | -7.0 [-12.6, -1.6] | -7.0 [-12.8, -0.9] | -5.2 [-8.5, -2.0] | 3 / 12 | 0.0352 (0.176) | 0.0219 (0.109) | 0.0484 (0.242) | -0.16 | 0.25 [0.05, 0.93] | -11.6 | not shown |
| mobileclip2_b_ft@single * | 72.09 | 37.427 | -7.0 [-12.4, -1.6] | -7.0 [-12.6, -1.6] | -7.0 [-12.8, -0.9] | -5.2 [-8.5, -2.0] | 3 / 12 | 0.0352 (0.176) | 0.0219 (0.109) | 0.0484 (0.242) | -0.16 | 0.25 [0.05, 0.93] | -11.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@protocol | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +7.0 | [+1.6, +12.6] | 12 / 3 | 0.0352 (0.352) | 0.0219 (0.219) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@protocol | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +7.0 | [+1.6, +12.6] | 12 / 3 | 0.0352 (0.352) | 0.0219 (0.219) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@protocol | +2.3 | [-2.3, +7.1] | 6 / 3 | 0.508 (1) | 0.506 (1) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +7.0 | [+1.6, +12.6] | 12 / 3 | 0.0352 (0.352) | 0.0219 (0.219) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +4.7 | [-1.5, +10.9] | 11 / 5 | 0.21 (1) | 0.209 (1) |

### alexandria:all - person level - captions `v2` - reference mobileclip2_b_ft@ordered8 (R1 89.92, 4.24 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@reversed8 * | 89.92 | 4.175 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 89.92 | 4.182 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@protocol * | 87.60 | 6.632 | -2.3 [-6.2, +1.6] | -2.3 [-6.6, +1.6] | -2.3 [-5.8, +0.8] | -1.6 [-4.0, +0.5] | 2 / 5 | 0.453 (1) | 0.455 (1) | 0.372 (1) | -0.07 | 0.40 [0.04, 2.44] | -5.8 | not shown |
| mobileclip2_b_ft@repeat8 * | 85.27 | 5.31 | -4.7 [-10.1, +0.8] | -4.7 [-10.2, +0.0] | -4.7 [-9.5, +0.7] | -3.0 [-6.4, +0.1] | 3 / 9 | 0.146 (0.73) | 0.147 (0.736) | 0.145 (0.723) | -0.14 | 0.33 [0.06, 1.34] | -9.2 | not shown |
| mobileclip2_b_ft@single * | 85.27 | 37.427 | -4.7 [-10.1, +0.8] | -4.7 [-10.2, +0.0] | -4.7 [-9.5, +0.7] | -3.0 [-6.4, +0.1] | 3 / 9 | 0.146 (0.73) | 0.147 (0.736) | 0.145 (0.723) | -0.14 | 0.33 [0.06, 1.34] | -9.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@protocol | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +4.7 | [+0.0, +10.2] | 9 / 3 | 0.146 (1) | 0.147 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@protocol | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +4.7 | [+0.0, +10.2] | 9 / 3 | 0.146 (1) | 0.147 (1) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@protocol | +2.3 | [-1.6, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +4.7 | [+0.0, +10.2] | 9 / 3 | 0.146 (1) | 0.147 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +2.3 | [-3.9, +8.6] | 9 / 6 | 0.607 (1) | 0.63 (1) |

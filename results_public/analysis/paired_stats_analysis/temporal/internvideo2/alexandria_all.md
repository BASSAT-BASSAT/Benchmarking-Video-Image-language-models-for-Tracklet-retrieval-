# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference internvideo2@ordered8 (R1 71.32, 48.118 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@protocol * | 73.64 | 71.17 | +2.3 [-2.3, +7.8] | +2.3 [-2.4, +7.5] | +2.3 [-3.1, +7.5] | +1.2 [-1.6, +4.1] | 7 / 4 | 0.549 (1) | 0.545 (1) | 0.587 (1) | +0.05 | 1.75 [0.44, 8.15] | -1.6 | non-inferior |
| internvideo2@shuffled8 * | 72.09 | 48.629 | +0.8 [-3.1, +4.7] | +0.8 [-3.1, +4.9] | +0.8 [-3.2, +4.8] | -0.0 [-2.2, +2.2] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.4 | equivalent |
| internvideo2@reversed8 * | 70.54 | 48.641 | -0.8 [-3.1, +1.6] | -0.8 [-3.5, +1.6] | -0.8 [-3.6, +1.7] | -0.7 [-2.1, +0.6] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -3.1 | equivalent |
| internvideo2@repeat8 * | 67.44 | 388.17 | -3.9 [-11.6, +3.9] | -3.9 [-11.9, +4.0] | -3.9 [-13.5, +5.6] | -4.3 [-9.1, +0.4] | 12 / 17 | 0.458 (1) | 0.446 (1) | 0.539 (1) | -0.08 | 0.71 [0.31, 1.57] | -10.5 | not shown |
| internvideo2@single * | 67.44 | 377.61 | -3.9 [-11.6, +3.9] | -3.9 [-11.9, +4.0] | -3.9 [-13.5, +5.6] | -4.3 [-9.1, +0.4] | 12 / 17 | 0.458 (1) | 0.446 (1) | 0.539 (1) | -0.08 | 0.71 [0.31, 1.57] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@protocol, internvideo2@shuffled8, internvideo2@reversed8, internvideo2@repeat8, internvideo2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@shuffled8 | +1.6 | [-4.0, +7.2] | 8 / 6 | 0.791 (1) | 0.789 (1) |
| internvideo2@protocol | internvideo2@ordered8 | +2.3 | [-2.4, +7.5] | 7 / 4 | 0.549 (1) | 0.545 (1) |
| internvideo2@protocol | internvideo2@reversed8 | +3.1 | [-2.1, +8.3] | 8 / 4 | 0.388 (1) | 0.39 (1) |
| internvideo2@protocol | internvideo2@repeat8 | +6.2 | [+0.0, +12.8] | 15 / 7 | 0.134 (1) | 0.0959 (0.959) |
| internvideo2@shuffled8 | internvideo2@ordered8 | +0.8 | [-3.1, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| internvideo2@shuffled8 | internvideo2@reversed8 | +1.6 | [-1.7, +5.5] | 4 / 2 | 0.688 (1) | 0.694 (1) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +4.7 | [-3.1, +12.5] | 17 / 11 | 0.345 (1) | 0.321 (1) |
| internvideo2@ordered8 | internvideo2@reversed8 | +0.8 | [-1.6, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| internvideo2@ordered8 | internvideo2@repeat8 | +3.9 | [-4.0, +11.9] | 17 / 12 | 0.458 (1) | 0.446 (1) |
| internvideo2@reversed8 | internvideo2@repeat8 | +3.1 | [-4.6, +10.9] | 15 / 11 | 0.557 (1) | 0.562 (1) |

### alexandria:all - person level - captions `v2` - reference internvideo2@ordered8 (R1 81.40, 48.118 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@protocol * | 82.95 | 71.17 | +1.6 [-2.3, +6.2] | +1.6 [-2.5, +5.9] | +1.6 [-2.6, +5.7] | +1.0 [-1.3, +3.4] | 5 / 3 | 0.727 (1) | 0.722 (1) | 0.732 (1) | +0.04 | 1.67 [0.32, 10.73] | -1.8 | non-inferior |
| internvideo2@shuffled8 * | 82.17 | 48.629 | +0.8 [-2.3, +4.7] | +0.8 [-2.4, +4.4] | +0.8 [-2.4, +4.3] | +0.1 [-1.7, +2.0] | 3 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.50 [0.17, 17.96] | -1.8 | equivalent |
| internvideo2@reversed8 * | 81.40 | 48.641 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -0.1 [-0.5, +0.3] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| internvideo2@repeat8 * | 78.29 | 388.17 | -3.1 [-9.3, +3.1] | -3.1 [-9.8, +3.3] | -3.1 [-11.0, +4.2] | -3.2 [-7.3, +0.7] | 7 / 11 | 0.481 (1) | 0.481 (1) | 0.561 (1) | -0.08 | 0.64 [0.21, 1.80] | -8.6 | not shown |
| internvideo2@single * | 78.29 | 377.61 | -3.1 [-9.3, +3.1] | -3.1 [-9.8, +3.3] | -3.1 [-11.0, +4.2] | -3.2 [-7.3, +0.7] | 7 / 11 | 0.481 (1) | 0.481 (1) | 0.561 (1) | -0.08 | 0.64 [0.21, 1.80] | -8.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@protocol, internvideo2@shuffled8, internvideo2@reversed8, internvideo2@repeat8, internvideo2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@shuffled8 | +0.8 | [-4.3, +5.8] | 6 / 5 | 1 (1) | 1 (1) |
| internvideo2@protocol | internvideo2@ordered8 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.722 (1) |
| internvideo2@protocol | internvideo2@reversed8 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.722 (1) |
| internvideo2@protocol | internvideo2@repeat8 | +4.7 | [-0.8, +10.7] | 10 / 4 | 0.18 (1) | 0.179 (1) |
| internvideo2@shuffled8 | internvideo2@ordered8 | +0.8 | [-2.4, +4.4] | 3 / 2 | 1 (1) | 1 (1) |
| internvideo2@shuffled8 | internvideo2@reversed8 | +0.8 | [-2.4, +4.4] | 3 / 2 | 1 (1) | 1 (1) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +3.9 | [-3.1, +11.0] | 13 / 8 | 0.383 (1) | 0.383 (1) |
| internvideo2@ordered8 | internvideo2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| internvideo2@ordered8 | internvideo2@repeat8 | +3.1 | [-3.3, +9.8] | 11 / 7 | 0.481 (1) | 0.481 (1) |
| internvideo2@reversed8 | internvideo2@repeat8 | +3.1 | [-3.3, +9.8] | 11 / 7 | 0.481 (1) | 0.481 (1) |

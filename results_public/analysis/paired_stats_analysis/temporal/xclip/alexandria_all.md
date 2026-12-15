# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference xclip@ordered8 (R1 20.93, 7.573 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@reversed8 * | 21.71 | 8.206 | +0.8 [+0.0, +2.3] | +0.8 [+0.0, +2.5] | +0.8 [+0.0, +2.5] | +0.0 [-0.7, +1.1] | 1 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@shuffled8 * | 20.93 | 7.965 | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | -0.2 [-1.4, +1.1] | 1 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -1.7 | equivalent |
| xclip@protocol * | 18.60 | 12.285 | -2.3 [-8.5, +3.9] | -2.3 [-8.4, +3.3] | -2.3 [-9.1, +4.0] | -0.4 [-4.2, +3.1] | 6 / 9 | 0.607 (1) | 0.602 (1) | 0.653 (1) | -0.06 | 0.67 [0.20, 2.10] | -7.4 | not shown |
| xclip@repeat8 * | 17.05 | 62.967 | -3.9 [-10.9, +3.1] | -3.9 [-11.3, +3.1] | -3.9 [-12.3, +3.0] | -5.9 [-11.9, -0.1] | 9 / 14 | 0.405 (1) | 0.403 (1) | 0.438 (1) | -0.10 | 0.64 [0.25, 1.59] | -10.1 | not shown |
| xclip@single * | 17.05 | 63.718 | -3.9 [-10.9, +3.1] | -3.9 [-11.3, +3.1] | -3.9 [-12.3, +3.0] | -5.9 [-11.9, -0.1] | 9 / 14 | 0.405 (1) | 0.403 (1) | 0.438 (1) | -0.10 | 0.64 [0.25, 1.59] | -10.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@reversed8, xclip@shuffled8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@reversed8 | xclip@ordered8 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@shuffled8 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@protocol | +3.1 | [-2.3, +9.0] | 9 / 5 | 0.424 (1) | 0.415 (1) |
| xclip@reversed8 | xclip@repeat8 | +4.7 | [-2.4, +12.2] | 15 / 9 | 0.307 (1) | 0.306 (1) |
| xclip@ordered8 | xclip@shuffled8 | +0.0 | [-2.3, +2.3] | 1 / 1 | 1 (1) | 1 (1) |
| xclip@ordered8 | xclip@protocol | +2.3 | [-3.3, +8.4] | 9 / 6 | 0.607 (1) | 0.602 (1) |
| xclip@ordered8 | xclip@repeat8 | +3.9 | [-3.1, +11.3] | 14 / 9 | 0.405 (1) | 0.403 (1) |
| xclip@shuffled8 | xclip@protocol | +2.3 | [-3.4, +8.3] | 9 / 6 | 0.607 (1) | 0.598 (1) |
| xclip@shuffled8 | xclip@repeat8 | +3.9 | [-3.1, +11.3] | 14 / 9 | 0.405 (1) | 0.401 (1) |
| xclip@protocol | xclip@repeat8 | +1.6 | [-5.5, +8.5] | 12 / 10 | 0.832 (1) | 0.832 (1) |

### alexandria:all - person level - captions `v2` - reference xclip@ordered8 (R1 24.81, 7.573 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@reversed8 * | 25.58 | 8.206 | +0.8 [+0.0, +2.3] | +0.8 [+0.0, +2.5] | +0.8 [+0.0, +2.5] | -0.2 [-1.2, +0.9] | 1 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@shuffled8 * | 24.81 | 7.965 | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | -0.3 [-1.6, +1.1] | 1 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -1.7 | equivalent |
| xclip@protocol * | 22.48 | 12.285 | -2.3 [-9.3, +3.9] | -2.3 [-9.7, +4.9] | -2.3 [-9.9, +4.7] | -1.4 [-6.3, +3.3] | 8 / 11 | 0.648 (1) | 0.679 (1) | 0.678 (1) | -0.05 | 0.73 [0.25, 1.99] | -8.5 | not shown |
| xclip@repeat8 * | 19.38 | 62.967 | -5.4 [-12.4, +1.6] | -5.4 [-14.0, +2.4] | -5.4 [-13.7, +1.5] | -7.6 [-14.9, -0.7] | 8 / 15 | 0.21 (1) | 0.286 (1) | 0.243 (1) | -0.13 | 0.53 [0.20, 1.34] | -12.7 | not shown |
| xclip@single * | 19.38 | 63.718 | -5.4 [-12.4, +1.6] | -5.4 [-14.0, +2.4] | -5.4 [-13.7, +1.5] | -7.6 [-14.9, -0.7] | 8 / 15 | 0.21 (1) | 0.286 (1) | 0.243 (1) | -0.13 | 0.53 [0.20, 1.34] | -12.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@reversed8, xclip@shuffled8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@reversed8 | xclip@ordered8 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@shuffled8 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@protocol | +3.1 | [-3.9, +10.3] | 11 / 7 | 0.481 (1) | 0.518 (1) |
| xclip@reversed8 | xclip@repeat8 | +6.2 | [-1.6, +14.9] | 16 / 8 | 0.152 (1) | 0.218 (1) |
| xclip@ordered8 | xclip@shuffled8 | +0.0 | [-2.3, +2.3] | 1 / 1 | 1 (1) | 1 (1) |
| xclip@ordered8 | xclip@protocol | +2.3 | [-4.9, +9.7] | 11 / 8 | 0.648 (1) | 0.679 (1) |
| xclip@ordered8 | xclip@repeat8 | +5.4 | [-2.4, +14.0] | 15 / 8 | 0.21 (1) | 0.286 (1) |
| xclip@shuffled8 | xclip@protocol | +2.3 | [-4.9, +9.6] | 11 / 8 | 0.648 (1) | 0.668 (1) |
| xclip@shuffled8 | xclip@repeat8 | +5.4 | [-2.4, +14.0] | 15 / 8 | 0.21 (1) | 0.281 (1) |
| xclip@protocol | xclip@repeat8 | +3.1 | [-4.5, +10.7] | 13 / 9 | 0.523 (1) | 0.562 (1) |

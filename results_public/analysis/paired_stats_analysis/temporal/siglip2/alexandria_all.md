# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2@ordered8 (R1 78.29, 56.869 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 79.84 | 54.685 | +1.6 [-2.3, +6.2] | +1.6 [-2.5, +5.8] | +1.6 [-2.4, +5.9] | +0.9 [-1.2, +3.2] | 5 / 3 | 0.727 (1) | 0.721 (1) | 0.752 (1) | +0.04 | 1.67 [0.32, 10.73] | -2.1 | non-inferior |
| siglip2@reversed8 * | 78.29 | 58.291 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 78.29 | 53.899 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 | 68.22 | 59.132 | -10.1 [-17.1, -3.1] | -10.1 [-15.9, -4.5] | -10.1 [-17.7, -3.0] | -6.9 [-10.5, -3.5] | 6 / 19 | 0.0146 (0.0732) | 0.0021 (0.0105) | 0.0175 (0.0875) | -0.23 | 0.32 [0.10, 0.82] | -15.0 | not shown |
| siglip2@single | 68.22 | 65.778 | -10.1 [-17.1, -3.1] | -10.1 [-15.9, -4.5] | -10.1 [-17.7, -3.0] | -6.9 [-10.5, -3.5] | 6 / 19 | 0.0146 (0.0732) | 0.0021 (0.0105) | 0.0175 (0.0875) | -0.23 | 0.32 [0.10, 0.82] | -15.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +1.6 | [-2.5, +5.8] | 5 / 3 | 0.727 (1) | 0.721 (1) |
| siglip2@protocol | siglip2@reversed8 | +1.6 | [-2.5, +5.8] | 5 / 3 | 0.727 (1) | 0.721 (1) |
| siglip2@protocol | siglip2@shuffled8 | +1.6 | [-2.5, +5.8] | 5 / 3 | 0.727 (1) | 0.721 (1) |
| siglip2@protocol | siglip2@repeat8 | +11.6 | [+6.3, +17.3] | 19 / 4 | 0.0026 (0.026) | 0.0005 (0.005) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@repeat8 | +10.1 | [+4.5, +15.9] | 19 / 6 | 0.0146 (0.132) | 0.0021 (0.0189) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@repeat8 | +10.1 | [+4.5, +15.9] | 19 / 6 | 0.0146 (0.132) | 0.0021 (0.0189) |
| siglip2@shuffled8 | siglip2@repeat8 | +10.1 | [+4.5, +15.9] | 19 / 6 | 0.0146 (0.132) | 0.0021 (0.0189) |

### alexandria:all - person level - captions `v2` - reference siglip2@ordered8 (R1 90.70, 56.869 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 90.70 | 54.685 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-1.6, +1.8] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.5 | equivalent |
| siglip2@reversed8 * | 90.70 | 58.291 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 90.70 | 53.899 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 * | 83.72 | 59.132 | -7.0 [-11.6, -2.3] | -7.0 [-12.2, -2.3] | -7.0 [-12.5, -1.7] | -4.4 [-7.3, -1.9] | 1 / 10 | 0.0117 (0.0586) | 0.0126 (0.063) | 0.0307 (0.153) | -0.21 | 0.10 [0.00, 0.70] | -11.3 | not shown |
| siglip2@single * | 83.72 | 65.778 | -7.0 [-11.6, -2.3] | -7.0 [-12.2, -2.3] | -7.0 [-12.5, -1.7] | -4.4 [-7.3, -1.9] | 1 / 10 | 0.0117 (0.0586) | 0.0126 (0.063) | 0.0307 (0.153) | -0.21 | 0.10 [0.00, 0.70] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@protocol | siglip2@reversed8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@protocol | siglip2@shuffled8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@protocol | siglip2@repeat8 | +7.0 | [+2.0, +12.5] | 11 / 2 | 0.0225 (0.157) | 0.023 (0.161) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@repeat8 | +7.0 | [+2.3, +12.2] | 10 / 1 | 0.0117 (0.117) | 0.0126 (0.126) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@repeat8 | +7.0 | [+2.3, +12.2] | 10 / 1 | 0.0117 (0.117) | 0.0126 (0.126) |
| siglip2@shuffled8 | siglip2@repeat8 | +7.0 | [+2.3, +12.2] | 10 / 1 | 0.0117 (0.117) | 0.0126 (0.126) |

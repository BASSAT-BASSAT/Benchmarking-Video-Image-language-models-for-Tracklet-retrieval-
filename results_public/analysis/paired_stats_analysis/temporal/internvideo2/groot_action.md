# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:52+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 1.54, 45.797 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@shuffled8 * | 2.20 | 45.89 | +0.7 [-0.2, +1.5] | +0.5 [-0.1, +1.1] | 4 / 1 | 0.375 (1) | +0.05 | 4.00 [0.40, 196.99] | +0.0 | equivalent |
| internvideo2@protocol * | 1.76 | 69.439 | +0.2 [-0.9, +1.3] | +0.3 [-0.5, +1.1] | 4 / 3 | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -0.7 | equivalent |
| internvideo2@reversed8 * | 1.76 | 45.743 | +0.2 [-0.7, +1.3] | +0.1 [-0.5, +0.6] | 3 / 2 | 1 (1) | +0.02 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| internvideo2@repeat8 * | 1.76 | 366.536 | +0.2 [-1.1, +1.5] | -0.3 [-1.5, +0.9] | 5 / 4 | 1 (1) | +0.02 | 1.25 [0.27, 6.30] | -0.9 | equivalent |
| internvideo2@single * | 1.76 | 367.722 | +0.2 [-1.1, +1.5] | -0.3 [-1.5, +0.9] | 5 / 4 | 1 (1) | +0.02 | 1.25 [0.27, 6.30] | -0.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@shuffled8, internvideo2@protocol, internvideo2@reversed8, internvideo2@repeat8, internvideo2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@shuffled8 | internvideo2@protocol | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| internvideo2@shuffled8 | internvideo2@reversed8 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| internvideo2@shuffled8 | internvideo2@single | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| internvideo2@protocol | internvideo2@reversed8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@repeat8 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@single | +0.0 | - | 5 / 5 | 1 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@repeat8 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@single | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| internvideo2@repeat8 | internvideo2@single | +0.0 | - | 0 / 0 | 1 (1) | - (-) |

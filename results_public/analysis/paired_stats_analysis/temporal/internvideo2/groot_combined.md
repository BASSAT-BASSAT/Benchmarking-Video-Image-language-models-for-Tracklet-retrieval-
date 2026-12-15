# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:54+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 24.71, 45.797 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@reversed8 * | 25.29 | 45.743 | +0.6 [-1.5, +2.6] | +0.2 [-0.9, +1.4] | 7 / 5 | 0.774 (1) | +0.01 | 1.40 [0.38, 5.59] | -1.2 | equivalent |
| internvideo2@protocol * | 25.00 | 69.439 | +0.3 [-2.9, +3.5] | +0.8 [-1.2, +2.8] | 16 / 15 | 1 (1) | +0.01 | 1.07 [0.49, 2.32] | -2.3 | equivalent |
| internvideo2@shuffled8 * | 24.42 | 45.89 | -0.3 [-2.0, +1.7] | -0.7 [-1.9, +0.6] | 5 / 6 | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -1.7 | equivalent |
| internvideo2@repeat8 | 17.15 | 366.536 | -7.6 [-11.6, -3.8] | -7.4 [-10.6, -4.4] | 11 / 37 | 0.000222 (0.00111) | -0.19 | 0.30 [0.14, 0.60] | -10.8 | not shown |
| internvideo2@single | 17.15 | 367.722 | -7.6 [-11.6, -3.8] | -7.4 [-10.6, -4.4] | 11 / 37 | 0.000222 (0.00111) | -0.19 | 0.30 [0.14, 0.60] | -10.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@reversed8, internvideo2@protocol, internvideo2@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@reversed8 | internvideo2@protocol | +0.3 | - | 13 / 12 | 1 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@ordered8 | +0.6 | - | 7 / 5 | 0.774 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@shuffled8 | +0.9 | - | 7 / 4 | 0.549 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@repeat8 | +8.1 | - | 38 / 10 | <1e-4 (0.000617) | - (-) |
| internvideo2@protocol | internvideo2@ordered8 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@shuffled8 | +0.6 | - | 15 / 13 | 0.851 (1) | - (-) |
| internvideo2@protocol | internvideo2@repeat8 | +7.8 | - | 37 / 10 | <1e-4 (0.000886) | - (-) |
| internvideo2@ordered8 | internvideo2@shuffled8 | +0.3 | - | 6 / 5 | 1 (1) | - (-) |
| internvideo2@ordered8 | internvideo2@repeat8 | +7.6 | - | 37 / 11 | 0.000222 (0.00178) | - (-) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +7.3 | - | 37 / 12 | 0.00047 (0.00329) | - (-) |

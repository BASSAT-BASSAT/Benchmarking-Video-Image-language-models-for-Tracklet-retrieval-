# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference languagebind@ordered8 (R1 20.64, 28.602 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@protocol * | 21.51 | 43.307 | +0.9 [-1.7, +3.5] | +1.1 [-0.8, +3.1] | 13 / 10 | 0.678 (1) | +0.02 | 1.30 [0.53, 3.31] | -1.5 | equivalent |
| languagebind@reversed8 * | 19.77 | 28.171 | -0.9 [-3.2, +1.5] | -0.8 [-2.4, +0.7] | 7 / 10 | 0.629 (1) | -0.02 | 0.70 [0.23, 2.04] | -2.9 | equivalent |
| languagebind@shuffled8 * | 19.19 | 28.432 | -1.5 [-3.8, +0.9] | -0.6 [-2.0, +0.9] | 5 / 10 | 0.302 (0.905) | -0.04 | 0.50 [0.13, 1.61] | -3.2 | equivalent |
| languagebind@repeat8 | 13.37 | 227.177 | -7.3 [-11.0, -3.8] | -8.4 [-11.4, -5.6] | 9 / 34 | 0.00017 (0.000851) | -0.19 | 0.26 [0.11, 0.56] | -10.5 | not shown |
| languagebind@single | 13.37 | 228.273 | -7.3 [-11.0, -3.8] | -8.4 [-11.4, -5.6] | 9 / 34 | 0.00017 (0.000851) | -0.19 | 0.26 [0.11, 0.56] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@protocol, languagebind@reversed8, languagebind@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@ordered8 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| languagebind@protocol | languagebind@reversed8 | +1.7 | - | 17 / 11 | 0.345 (1) | - (-) |
| languagebind@protocol | languagebind@shuffled8 | +2.3 | - | 18 / 10 | 0.185 (1) | - (-) |
| languagebind@protocol | languagebind@repeat8 | +8.1 | - | 38 / 10 | <1e-4 (0.000617) | - (-) |
| languagebind@ordered8 | languagebind@reversed8 | +0.9 | - | 10 / 7 | 0.629 (1) | - (-) |
| languagebind@ordered8 | languagebind@shuffled8 | +1.5 | - | 10 / 5 | 0.302 (1) | - (-) |
| languagebind@ordered8 | languagebind@repeat8 | +7.3 | - | 34 / 9 | 0.00017 (0.00153) | - (-) |
| languagebind@reversed8 | languagebind@shuffled8 | +0.6 | - | 8 / 6 | 0.791 (1) | - (-) |
| languagebind@reversed8 | languagebind@repeat8 | +6.4 | - | 31 / 9 | 0.00068 (0.00544) | - (-) |
| languagebind@shuffled8 | languagebind@repeat8 | +5.8 | - | 30 / 10 | 0.00222 (0.0156) | - (-) |

# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:28+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference languagebind@ordered8 (R1 1.98, 28.602 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@shuffled8 * | 1.98 | 28.432 | +0.0 [-0.9, +0.9] | -0.0 [-0.6, +0.5] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| languagebind@protocol * | 1.98 | 43.307 | +0.0 [-0.9, +0.9] | -0.1 [-0.7, +0.4] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| languagebind@reversed8 * | 1.76 | 28.171 | -0.2 [-1.1, +0.7] | +0.0 [-0.7, +0.8] | 2 / 3 | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| languagebind@repeat8 * | 1.10 | 227.177 | -0.9 [-2.2, +0.4] | -1.2 [-2.5, -0.0] | 3 / 7 | 0.344 (1) | -0.07 | 0.43 [0.07, 1.88] | -2.0 | equivalent |
| languagebind@single * | 1.10 | 228.273 | -0.9 [-2.2, +0.4] | -1.2 [-2.5, -0.0] | 3 / 7 | 0.344 (1) | -0.07 | 0.43 [0.07, 1.88] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@shuffled8, languagebind@protocol, languagebind@reversed8, languagebind@repeat8, languagebind@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@ordered8 | languagebind@shuffled8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| languagebind@ordered8 | languagebind@protocol | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| languagebind@ordered8 | languagebind@reversed8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| languagebind@ordered8 | languagebind@repeat8 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |
| languagebind@shuffled8 | languagebind@protocol | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| languagebind@shuffled8 | languagebind@reversed8 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| languagebind@shuffled8 | languagebind@repeat8 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |
| languagebind@protocol | languagebind@reversed8 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| languagebind@protocol | languagebind@repeat8 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |
| languagebind@reversed8 | languagebind@repeat8 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |

# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:00+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2@ordered8 (R1 2.42, 56.576 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@reversed8 * | 2.42 | 56.264 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 2.42 | 56.658 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@protocol * | 2.20 | 56.499 | -0.2 [-1.8, +1.3] | -0.2 [-1.4, +1.0] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -1.5 | equivalent |
| siglip2@repeat8 * | 2.20 | 60.0 | -0.2 [-1.8, +1.3] | -1.0 [-2.4, +0.3] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -1.5 | equivalent |
| siglip2@single * | 2.20 | 56.588 | -0.2 [-1.8, +1.3] | -1.0 [-2.4, +0.3] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@reversed8, siglip2@shuffled8, siglip2@protocol, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@protocol | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@repeat8 | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@reversed8 | siglip2@protocol | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@reversed8 | siglip2@repeat8 | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@shuffled8 | siglip2@protocol | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@shuffled8 | siglip2@repeat8 | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@protocol | siglip2@repeat8 | +0.0 | - | 7 / 7 | 1 (1) | - (-) |

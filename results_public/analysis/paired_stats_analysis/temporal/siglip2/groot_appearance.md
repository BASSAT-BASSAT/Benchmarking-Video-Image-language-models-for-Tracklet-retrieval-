# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:49+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2@ordered8 (R1 23.55, 56.576 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 27.62 | 56.499 | +4.1 [+0.6, +7.6] | +3.7 [+1.3, +6.0] | 26 / 12 | 0.0336 (0.168) | +0.09 | 2.17 [1.06, 4.71] | +1.2 | non-inferior |
| siglip2@reversed8 * | 23.55 | 56.264 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 23.55 | 56.658 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 * | 22.97 | 60.0 | -0.6 [-4.4, +3.2] | -0.8 [-3.7, +2.1] | 22 / 24 | 0.883 (1) | -0.01 | 0.92 [0.49, 1.71] | -3.8 | equivalent |
| siglip2@single * | 22.97 | 56.588 | -0.6 [-4.4, +3.2] | -0.8 [-3.7, +2.1] | 22 / 24 | 0.883 (1) | -0.01 | 0.92 [0.49, 1.71] | -3.8 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +4.1 | - | 26 / 12 | 0.0336 (0.336) | - (-) |
| siglip2@protocol | siglip2@reversed8 | +4.1 | - | 26 / 12 | 0.0336 (0.336) | - (-) |
| siglip2@protocol | siglip2@shuffled8 | +4.1 | - | 26 / 12 | 0.0336 (0.336) | - (-) |
| siglip2@protocol | siglip2@repeat8 | +4.7 | - | 35 / 19 | 0.0402 (0.336) | - (-) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@repeat8 | +0.6 | - | 24 / 22 | 0.883 (1) | - (-) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@reversed8 | siglip2@repeat8 | +0.6 | - | 24 / 22 | 0.883 (1) | - (-) |
| siglip2@shuffled8 | siglip2@repeat8 | +0.6 | - | 24 / 22 | 0.883 (1) | - (-) |

# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2@ordered8 (R1 24.71, 56.576 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 28.20 | 56.499 | +3.5 [+0.0, +7.0] | +2.8 [+0.6, +5.1] | 25 / 13 | 0.073 (0.365) | +0.08 | 1.92 [0.95, 4.09] | +0.6 | non-inferior |
| siglip2@reversed8 * | 24.71 | 56.264 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 24.71 | 56.658 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 * | 23.84 | 60.0 | -0.9 [-4.7, +2.9] | -2.4 [-5.3, +0.4] | 20 / 23 | 0.761 (1) | -0.02 | 0.87 [0.45, 1.66] | -4.1 | equivalent |
| siglip2@single * | 23.84 | 56.588 | -0.9 [-4.7, +2.9] | -2.4 [-5.3, +0.4] | 20 / 23 | 0.761 (1) | -0.02 | 0.87 [0.45, 1.66] | -4.1 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +3.5 | - | 25 / 13 | 0.073 (0.657) | - (-) |
| siglip2@protocol | siglip2@reversed8 | +3.5 | - | 25 / 13 | 0.073 (0.657) | - (-) |
| siglip2@protocol | siglip2@shuffled8 | +3.5 | - | 25 / 13 | 0.073 (0.657) | - (-) |
| siglip2@protocol | siglip2@repeat8 | +4.4 | - | 27 / 12 | 0.0237 (0.237) | - (-) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@ordered8 | siglip2@repeat8 | +0.9 | - | 23 / 20 | 0.761 (1) | - (-) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2@reversed8 | siglip2@repeat8 | +0.9 | - | 23 / 20 | 0.761 (1) | - (-) |
| siglip2@shuffled8 | siglip2@repeat8 | +0.9 | - | 23 / 20 | 0.761 (1) | - (-) |

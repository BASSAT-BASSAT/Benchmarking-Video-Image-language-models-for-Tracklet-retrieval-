# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 32.85, 3.439 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@reversed8 * | 32.85 | 2.987 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 32.85 | 3.029 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@protocol * | 31.40 | 3.264 | -1.5 [-4.7, +1.7] | -0.1 [-2.0, +1.8] | 13 / 18 | 0.473 (1) | -0.03 | 0.72 [0.33, 1.56] | -4.1 | equivalent |
| siglip2_b16_ft@repeat8 | 26.16 | 3.397 | -6.7 [-10.5, -2.9] | -6.9 [-9.8, -4.0] | 12 / 35 | 0.00109 (0.00544) | -0.15 | 0.34 [0.16, 0.68] | -9.9 | not shown |
| siglip2_b16_ft@single | 26.16 | 6.758 | -6.7 [-10.5, -2.9] | -6.9 [-9.8, -4.0] | 12 / 35 | 0.00109 (0.00544) | -0.15 | 0.34 [0.16, 0.68] | -9.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@protocol | +1.5 | - | 18 / 13 | 0.473 (1) | - (-) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +6.7 | - | 35 / 12 | 0.00109 (0.0109) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@protocol | +1.5 | - | 18 / 13 | 0.473 (1) | - (-) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +6.7 | - | 35 / 12 | 0.00109 (0.0109) | - (-) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@protocol | +1.5 | - | 18 / 13 | 0.473 (1) | - (-) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +6.7 | - | 35 / 12 | 0.00109 (0.0109) | - (-) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +5.2 | - | 32 / 14 | 0.0114 (0.0795) | - (-) |

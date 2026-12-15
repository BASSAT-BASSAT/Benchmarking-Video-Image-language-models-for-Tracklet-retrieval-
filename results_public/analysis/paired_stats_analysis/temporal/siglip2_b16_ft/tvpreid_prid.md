# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 66.55, 3.128 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@reversed8 * | 66.55 | 3.168 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 66.55 | 3.098 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@protocol * | 64.44 | 4.045 | -2.1 [-5.6, +1.4] | -2.1 [-6.0, +1.8] | -0.8 [-3.1, +1.6] | 10 / 16 | 0.327 (0.981) | 0.375 (1) | -0.04 | 0.62 [0.25, 1.46] | -5.3 | not shown |
| siglip2_b16_ft@repeat8 * | 57.75 | 4.375 | -8.8 [-14.1, -3.9] | -8.8 [-15.1, -2.5] | -6.4 [-10.7, -2.0] | 15 / 40 | 0.00102 (0.00508) | 0.0102 (0.051) | -0.18 | 0.38 [0.19, 0.69] | -14.1 | not shown |
| siglip2_b16_ft@single * | 57.75 | 18.341 | -8.8 [-14.1, -3.9] | -8.8 [-15.1, -2.5] | -6.4 [-10.7, -2.0] | 15 / 40 | 0.00102 (0.00508) | 0.0102 (0.051) | -0.18 | 0.38 [0.19, 0.69] | -14.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@protocol, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@protocol | +2.1 | [-1.8, +6.0] | 16 / 10 | 0.327 (1) | 0.375 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +8.8 | [+2.5, +15.1] | 40 / 15 | 0.00102 (0.0102) | 0.0102 (0.102) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@protocol | +2.1 | [-1.8, +6.0] | 16 / 10 | 0.327 (1) | 0.375 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +8.8 | [+2.5, +15.1] | 40 / 15 | 0.00102 (0.0102) | 0.0102 (0.102) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@protocol | +2.1 | [-1.8, +6.0] | 16 / 10 | 0.327 (1) | 0.375 (1) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +8.8 | [+2.5, +15.1] | 40 / 15 | 0.00102 (0.0102) | 0.0102 (0.102) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +6.7 | [+0.4, +13.0] | 38 / 19 | 0.0163 (0.114) | 0.0469 (0.328) |

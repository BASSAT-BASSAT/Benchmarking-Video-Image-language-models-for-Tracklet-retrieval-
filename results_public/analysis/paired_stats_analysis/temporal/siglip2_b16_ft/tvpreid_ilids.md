# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:34+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 39.33, 3.247 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol * | 40.00 | 4.628 | +0.7 [-4.7, +5.3] | +0.7 [-6.0, +7.3] | +0.5 [-3.4, +4.4] | 8 / 7 | 1 (1) | 1 (1) | +0.01 | 1.14 [0.36, 3.70] | -4.7 | non-inferior |
| siglip2_b16_ft@reversed8 * | 39.33 | 3.293 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 39.33 | 3.257 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@repeat8 * | 32.67 | 5.576 | -6.7 [-13.3, +0.0] | -6.7 [-15.3, +1.3] | -5.9 [-11.9, +0.0] | 8 / 18 | 0.0755 (0.378) | 0.166 (0.831) | -0.14 | 0.44 [0.17, 1.07] | -13.3 | not shown |
| siglip2_b16_ft@single * | 32.67 | 25.716 | -6.7 [-13.3, +0.0] | -6.7 [-15.3, +1.3] | -5.9 [-11.9, +0.0] | 8 / 18 | 0.0755 (0.378) | 0.166 (0.831) | -0.14 | 0.44 [0.17, 1.07] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@protocol, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@repeat8, siglip2_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@protocol | siglip2_b16_ft@ordered8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@reversed8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@shuffled8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +7.3 | [-0.7, +16.0] | 19 / 8 | 0.0522 (0.522) | 0.128 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +6.7 | [-1.3, +15.3] | 18 / 8 | 0.0755 (0.68) | 0.166 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +6.7 | [-1.3, +15.3] | 18 / 8 | 0.0755 (0.68) | 0.166 (1) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +6.7 | [-1.3, +15.3] | 18 / 8 | 0.0755 (0.68) | 0.166 (1) |

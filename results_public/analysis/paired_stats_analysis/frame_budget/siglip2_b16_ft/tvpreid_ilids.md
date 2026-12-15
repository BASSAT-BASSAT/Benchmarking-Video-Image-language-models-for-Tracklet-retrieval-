# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 40.00, 4.628 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 39.33 | 2.905 | -0.7 [-5.3, +4.7] | -0.7 [-7.3, +6.0] | -0.5 [-4.4, +3.4] | 7 / 8 | 1 (1) | 1 (1) | -0.01 | 0.88 [0.27, 2.76] | -6.0 | not shown |
| siglip2_b16_ft@2 * | 37.33 | 3.572 | -2.7 [-9.3, +4.0] | -2.7 [-11.3, +5.3] | -3.3 [-9.3, +2.8] | 11 / 15 | 0.557 (1) | 0.637 (1) | -0.05 | 0.73 [0.30, 1.71] | -9.3 | not shown |
| siglip2_b16_ft@4 * | 36.67 | 3.068 | -3.3 [-9.3, +2.7] | -3.3 [-10.7, +4.0] | -2.0 [-7.1, +3.1] | 8 / 13 | 0.383 (1) | 0.493 (1) | -0.07 | 0.62 [0.22, 1.60] | -9.3 | not shown |
| siglip2_b16_ft@1 * | 33.33 | 4.381 | -6.7 [-13.3, -0.7] | -6.7 [-14.7, +1.3] | -7.6 [-12.8, -2.4] | 7 / 17 | 0.0639 (0.256) | 0.134 (0.536) | -0.14 | 0.41 [0.14, 1.04] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8, siglip2_b16_ft@2, siglip2_b16_ft@4, siglip2_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@16 | siglip2_b16_ft@8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +2.7 | [-5.3, +11.3] | 15 / 11 | 0.557 (1) | 0.637 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +3.3 | [-4.0, +10.7] | 13 / 8 | 0.383 (1) | 0.493 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +6.7 | [-1.3, +14.7] | 17 / 7 | 0.0639 (0.575) | 0.134 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +2.0 | [-5.3, +9.3] | 12 / 9 | 0.664 (1) | 0.733 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +2.7 | [-4.0, +9.3] | 10 / 6 | 0.454 (1) | 0.568 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +6.0 | [-0.7, +12.7] | 13 / 4 | 0.049 (0.49) | 0.124 (1) |
| siglip2_b16_ft@2 | siglip2_b16_ft@4 | +0.7 | [-2.0, +4.0] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@2 | siglip2_b16_ft@1 | +4.0 | [-4.7, +12.7] | 17 / 11 | 0.345 (1) | 0.477 (1) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +3.3 | [-4.7, +11.3] | 14 / 9 | 0.405 (1) | 0.531 (1) |

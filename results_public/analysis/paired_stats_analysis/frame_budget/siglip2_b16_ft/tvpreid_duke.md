# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:49+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 43.37, 2.724 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 43.62 | 2.751 | +0.2 [-1.6, +2.1] | +0.2 [-1.9, +2.4] | -0.9 [-2.4, +0.5] | 66 / 63 | 0.86 (0.86) | 0.884 (0.884) | +0.01 | 1.05 [0.73, 1.50] | -1.6 | equivalent |
| siglip2_b16_ft@4 | 37.31 | 2.784 | -6.1 [-8.5, -3.7] | -6.1 [-9.0, -3.1] | -6.7 [-8.8, -4.6] | 75 / 148 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.12 | 0.51 [0.38, 0.67] | -8.5 | not shown |
| siglip2_b16_ft@2 | 31.09 | 2.935 | -12.3 [-14.9, -9.5] | -12.3 [-15.6, -9.0] | -12.9 [-15.5, -10.4] | 69 / 217 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.25 | 0.32 [0.24, 0.42] | -15.0 | not shown |
| siglip2_b16_ft@1 | 29.52 | 3.069 | -13.8 [-16.7, -11.1] | -13.8 [-17.2, -10.4] | -14.6 [-17.3, -11.9] | 70 / 237 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.29 | 0.30 [0.22, 0.39] | -16.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 | siglip2_b16_ft@16 | +0.2 | [-1.9, +2.4] | 66 / 63 | 0.86 (0.86) | 0.884 (0.884) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +6.3 | [+3.6, +9.0] | 132 / 56 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +12.5 | [+9.4, +15.7] | 206 / 55 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +14.1 | [+10.7, +17.4] | 233 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +6.1 | [+3.1, +9.0] | 148 / 75 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +12.3 | [+9.0, +15.6] | 217 / 69 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +13.8 | [+10.4, +17.2] | 237 / 70 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +6.2 | [+4.4, +8.0] | 86 / 11 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +7.8 | [+4.2, +11.4] | 201 / 107 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@2 | siglip2_b16_ft@1 | +1.6 | [-2.1, +5.2] | 168 / 149 | 0.312 (0.624) | 0.436 (0.872) |

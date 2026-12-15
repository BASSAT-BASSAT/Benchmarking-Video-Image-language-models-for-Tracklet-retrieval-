# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:49+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16@16 (R1 15.33, 11.899 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@2 * | 18.00 | 3.89 | +2.7 [-2.0, +7.3] | +2.7 [-2.7, +8.7] | +0.3 [-4.3, +5.3] | 9 / 5 | 0.424 (1) | 0.519 (1) | +0.07 | 1.80 [0.54, 6.84] | -2.0 | non-inferior |
| siglip2_b16@4 * | 16.67 | 4.791 | +1.3 [-2.0, +5.3] | +1.3 [-2.7, +6.0] | +0.9 [-2.7, +4.9] | 5 / 3 | 0.727 (1) | 0.776 (1) | +0.04 | 1.67 [0.32, 10.73] | -2.0 | non-inferior |
| siglip2_b16@8 * | 16.00 | 3.639 | +0.7 [-1.3, +2.7] | +0.7 [-2.0, +4.0] | +0.8 [-1.4, +3.2] | 2 / 1 | 1 (1) | 1 (1) | +0.02 | 2.00 [0.10, 117.99] | -1.3 | equivalent |
| siglip2_b16@1 * | 13.33 | 4.622 | -2.0 [-8.0, +3.3] | -2.0 [-9.3, +5.3] | -3.6 [-9.4, +1.9] | 8 / 11 | 0.648 (1) | 0.727 (1) | -0.06 | 0.73 [0.25, 1.99] | -8.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@2, siglip2_b16@4, siglip2_b16@8, siglip2_b16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@2 | siglip2_b16@4 | +1.3 | [-2.7, +6.0] | 5 / 3 | 0.727 (1) | 0.766 (1) |
| siglip2_b16@2 | siglip2_b16@8 | +2.0 | [-4.0, +8.0] | 9 / 6 | 0.607 (1) | 0.692 (1) |
| siglip2_b16@2 | siglip2_b16@16 | +2.7 | [-2.7, +8.7] | 9 / 5 | 0.424 (1) | 0.519 (1) |
| siglip2_b16@2 | siglip2_b16@1 | +4.7 | [-3.3, +13.3] | 16 / 9 | 0.23 (1) | 0.334 (1) |
| siglip2_b16@4 | siglip2_b16@8 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| siglip2_b16@4 | siglip2_b16@16 | +1.3 | [-2.7, +6.0] | 5 / 3 | 0.727 (1) | 0.776 (1) |
| siglip2_b16@4 | siglip2_b16@1 | +3.3 | [-4.7, +11.3] | 14 / 9 | 0.405 (1) | 0.516 (1) |
| siglip2_b16@8 | siglip2_b16@16 | +0.7 | [-2.0, +4.0] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16@8 | siglip2_b16@1 | +2.7 | [-4.7, +10.7] | 12 / 8 | 0.503 (1) | 0.616 (1) |
| siglip2_b16@16 | siglip2_b16@1 | +2.0 | [-5.3, +9.3] | 11 / 8 | 0.648 (1) | 0.727 (1) |

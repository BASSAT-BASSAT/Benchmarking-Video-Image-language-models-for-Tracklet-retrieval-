# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:26+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2@16 (R1 37.32, 54.127 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@1 * | 39.08 | 58.26 | +1.8 [-3.5, +7.0] | +1.8 [-4.6, +8.1] | -2.4 [-7.2, +2.5] | 30 / 25 | 0.59 (1) | 0.646 (1) | +0.04 | 1.20 [0.68, 2.13] | -3.5 | non-inferior |
| siglip2@4 * | 36.97 | 54.551 | -0.4 [-4.2, +3.9] | -0.4 [-5.3, +4.6] | -0.8 [-4.1, +2.6] | 17 / 18 | 1 (1) | 1 (1) | -0.01 | 0.94 [0.46, 1.94] | -4.6 | equivalent |
| siglip2@8 * | 35.21 | 53.448 | -2.1 [-5.6, +1.1] | -2.1 [-6.0, +1.4] | -1.4 [-3.9, +0.9] | 9 / 15 | 0.307 (0.922) | 0.363 (1) | -0.04 | 0.60 [0.23, 1.46] | -5.3 | not shown |
| siglip2@2 * | 33.10 | 55.343 | -4.2 [-8.8, +0.4] | -4.2 [-9.9, +1.1] | -4.1 [-8.1, -0.3] | 16 / 28 | 0.0961 (0.385) | 0.178 (0.711) | -0.09 | 0.57 [0.29, 1.09] | -8.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@1, siglip2@4, siglip2@8, siglip2@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@1 | siglip2@16 | +1.8 | [-4.6, +8.1] | 30 / 25 | 0.59 (1) | 0.646 (1) |
| siglip2@1 | siglip2@4 | +2.1 | [-4.9, +9.2] | 35 / 29 | 0.532 (1) | 0.615 (1) |
| siglip2@1 | siglip2@8 | +3.9 | [-1.4, +9.5] | 29 / 18 | 0.144 (1) | 0.201 (1) |
| siglip2@1 | siglip2@2 | +6.0 | [-1.1, +13.4] | 46 / 29 | 0.0639 (0.576) | 0.133 (1) |
| siglip2@16 | siglip2@4 | +0.4 | [-4.6, +5.3] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2@16 | siglip2@8 | +2.1 | [-1.4, +6.0] | 15 / 9 | 0.307 (1) | 0.363 (1) |
| siglip2@16 | siglip2@2 | +4.2 | [-1.1, +9.9] | 28 / 16 | 0.0961 (0.769) | 0.178 (1) |
| siglip2@4 | siglip2@8 | +1.8 | [-3.5, +7.0] | 24 / 19 | 0.542 (1) | 0.6 (1) |
| siglip2@4 | siglip2@2 | +3.9 | [+0.4, +7.7] | 15 / 4 | 0.0192 (0.192) | 0.0506 (0.506) |
| siglip2@8 | siglip2@2 | +2.1 | [-3.9, +8.1] | 30 / 24 | 0.497 (1) | 0.564 (1) |

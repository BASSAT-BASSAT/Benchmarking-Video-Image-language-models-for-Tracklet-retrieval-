# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:33+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 35.21, 53.448 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@diverse_8 * | 38.03 | 54.502 | +2.8 [+0.0, +6.0] | +2.8 [-0.7, +6.3] | +1.3 [-0.7, +3.4] | 14 / 6 | 0.115 (0.923) | 0.174 (1) | +0.06 | 2.33 [0.84, 7.41] | +0.0 | non-inferior |
| siglip2@quality_16 * | 37.68 | 53.74 | +2.5 [-1.4, +6.3] | +2.5 [-2.1, +7.0] | +0.7 [-2.1, +3.6] | 19 / 12 | 0.281 (1) | 0.369 (1) | +0.05 | 1.58 [0.73, 3.58] | -1.4 | non-inferior |
| siglip2@uniform_16 * | 37.32 | 54.127 | +2.1 [-1.1, +5.6] | +2.1 [-1.4, +6.0] | +1.4 [-0.9, +3.9] | 15 / 9 | 0.307 (1) | 0.363 (1) | +0.04 | 1.67 [0.68, 4.32] | -1.1 | non-inferior |
| siglip2@uniform_4 * | 36.97 | 54.551 | +1.8 [-2.8, +6.3] | +1.8 [-3.5, +7.0] | +0.7 [-2.9, +4.3] | 24 / 19 | 0.542 (1) | 0.6 (1) | +0.04 | 1.26 [0.66, 2.44] | -2.8 | non-inferior |
| siglip2@quality_8 * | 36.97 | 54.038 | +1.8 [-2.1, +5.6] | +1.8 [-2.8, +6.3] | +0.1 [-2.6, +2.9] | 18 / 13 | 0.473 (1) | 0.544 (1) | +0.04 | 1.38 [0.64, 3.07] | -2.1 | non-inferior |
| siglip2@diverse_16 * | 35.92 | 54.138 | +0.7 [-2.5, +3.9] | +0.7 [-2.8, +4.2] | +1.2 [-1.0, +3.5] | 12 / 10 | 0.832 (1) | 0.842 (1) | +0.01 | 1.20 [0.48, 3.10] | -2.1 | equivalent |
| siglip2@diverse_4 * | 33.45 | 54.713 | -1.8 [-5.6, +2.1] | -1.8 [-6.3, +2.8] | -2.0 [-5.0, +1.1] | 13 / 18 | 0.473 (1) | 0.544 (1) | -0.04 | 0.72 [0.33, 1.56] | -5.6 | not shown |
| siglip2@quality_4 * | 32.75 | 55.249 | -2.5 [-7.0, +2.1] | -2.5 [-8.1, +3.2] | -2.9 [-6.4, +0.8] | 19 / 26 | 0.371 (1) | 0.463 (1) | -0.05 | 0.73 [0.38, 1.37] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@diverse_8, siglip2@quality_16, siglip2@uniform_16, siglip2@uniform_4, siglip2@quality_8, siglip2@diverse_16, siglip2@diverse_4, siglip2@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@diverse_8 | siglip2@quality_16 | +0.4 | [-4.6, +5.3] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2@diverse_8 | siglip2@uniform_16 | +0.7 | [-3.5, +4.9] | 14 / 12 | 0.845 (1) | 0.87 (1) |
| siglip2@diverse_8 | siglip2@uniform_4 | +1.1 | [-4.2, +6.3] | 21 / 18 | 0.749 (1) | 0.786 (1) |
| siglip2@diverse_8 | siglip2@quality_8 | +1.1 | [-2.5, +4.6] | 12 / 9 | 0.664 (1) | 0.701 (1) |
| siglip2@quality_16 | siglip2@uniform_16 | +0.4 | [-3.2, +3.9] | 10 / 9 | 1 (1) | 1 (1) |
| siglip2@quality_16 | siglip2@uniform_4 | +0.7 | [-4.9, +6.3] | 22 / 20 | 0.878 (1) | 0.901 (1) |
| siglip2@quality_16 | siglip2@quality_8 | +0.7 | [-3.9, +5.3] | 15 / 13 | 0.851 (1) | 0.881 (1) |
| siglip2@uniform_16 | siglip2@uniform_4 | +0.4 | [-4.6, +5.3] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2@uniform_16 | siglip2@quality_8 | +0.4 | [-4.2, +4.6] | 15 / 14 | 1 (1) | 1 (1) |
| siglip2@uniform_4 | siglip2@quality_8 | +0.0 | [-4.9, +4.9] | 17 / 17 | 1 (1) | 1 (1) |

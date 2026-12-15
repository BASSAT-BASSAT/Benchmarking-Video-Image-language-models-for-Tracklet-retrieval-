# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 23.24, 2.972 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 * | 27.11 | 7.749 | +3.9 [+1.1, +7.0] | +3.9 [+0.4, +7.4] | +2.8 [+0.5, +5.2] | 15 / 4 | 0.0192 (0.154) | 0.0509 (0.407) | +0.09 | 3.75 [1.19, 15.52] | +1.1 | non-inferior |
| siglip2_b16@quality_16 * | 26.41 | 3.081 | +3.2 [-0.4, +6.7] | +3.2 [-0.7, +7.0] | +2.8 [+0.2, +5.4] | 17 / 8 | 0.108 (0.652) | 0.151 (1) | +0.07 | 2.12 [0.87, 5.69] | +0.0 | non-inferior |
| siglip2_b16@diverse_16 * | 26.41 | 3.329 | +3.2 [+0.0, +6.3] | +3.2 [-1.1, +7.4] | +2.1 [-0.5, +4.7] | 16 / 7 | 0.0931 (0.652) | 0.187 (1) | +0.07 | 2.29 [0.89, 6.57] | -0.4 | non-inferior |
| siglip2_b16@quality_8 * | 25.35 | 3.109 | +2.1 [-1.1, +5.3] | +2.1 [-1.1, +5.3] | +0.9 [-1.4, +3.3] | 13 / 7 | 0.263 (1) | 0.313 (1) | +0.05 | 1.86 [0.69, 5.50] | -0.7 | equivalent |
| siglip2_b16@quality_4 * | 25.00 | 3.306 | +1.8 [-2.5, +6.0] | +1.8 [-2.8, +6.7] | -0.4 [-4.1, +3.2] | 20 / 15 | 0.5 (1) | 0.575 (1) | +0.04 | 1.33 [0.65, 2.80] | -2.1 | non-inferior |
| siglip2_b16@diverse_8 * | 23.59 | 3.112 | +0.4 [-2.8, +3.5] | +0.4 [-3.2, +3.9] | -0.3 [-2.6, +2.0] | 10 / 9 | 1 (1) | 1 (1) | +0.01 | 1.11 [0.41, 3.09] | -2.5 | equivalent |
| siglip2_b16@diverse_4 * | 21.83 | 3.246 | -1.4 [-5.3, +2.5] | -1.4 [-6.3, +3.5] | -2.6 [-6.4, +1.0] | 14 / 18 | 0.597 (1) | 0.674 (1) | -0.03 | 0.78 [0.36, 1.66] | -5.6 | not shown |
| siglip2_b16@uniform_4 * | 20.42 | 4.392 | -2.8 [-7.0, +1.1] | -2.8 [-7.7, +2.1] | -3.5 [-7.2, +0.2] | 13 / 21 | 0.229 (1) | 0.332 (1) | -0.07 | 0.62 [0.28, 1.30] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@uniform_16, siglip2_b16@quality_16, siglip2_b16@diverse_16, siglip2_b16@quality_8, siglip2_b16@quality_4, siglip2_b16@diverse_8, siglip2_b16@diverse_4, siglip2_b16@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 | siglip2_b16@quality_16 | +0.7 | [-3.2, +4.6] | 12 / 10 | 0.832 (1) | 0.863 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.7 | [-2.1, +3.5] | 6 / 4 | 0.754 (1) | 0.807 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_8 | +1.8 | [-2.1, +5.6] | 14 / 9 | 0.405 (1) | 0.491 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_4 | +2.1 | [-2.5, +6.7] | 19 / 13 | 0.377 (1) | 0.461 (1) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +0.0 | [-4.2, +4.2] | 11 / 11 | 1 (1) | 1 (1) |
| siglip2_b16@quality_16 | siglip2_b16@quality_8 | +1.1 | [-1.8, +4.2] | 9 / 6 | 0.607 (1) | 0.652 (1) |
| siglip2_b16@quality_16 | siglip2_b16@quality_4 | +1.4 | [-3.9, +6.3] | 21 / 17 | 0.627 (1) | 0.693 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@quality_8 | +1.1 | [-2.8, +4.9] | 12 / 9 | 0.664 (1) | 0.734 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@quality_4 | +1.4 | [-3.5, +6.3] | 18 / 14 | 0.597 (1) | 0.673 (1) |
| siglip2_b16@quality_8 | siglip2_b16@quality_4 | +0.4 | [-3.9, +4.9] | 15 / 14 | 1 (1) | 1 (1) |

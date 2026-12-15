# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:59+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 43.62, 2.751 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_16 * | 43.37 | 2.724 | -0.2 [-2.1, +1.6] | -0.2 [-2.4, +1.9] | +0.9 [-0.5, +2.4] | 63 / 66 | 0.86 (1) | 0.884 (1) | -0.01 | 0.95 [0.67, 1.37] | -2.1 | equivalent |
| siglip2_b16_ft@quality_16 * | 43.37 | 2.729 | -0.2 [-2.4, +2.0] | -0.2 [-2.8, +2.4] | +0.9 [-1.0, +2.8] | 89 / 92 | 0.882 (1) | 0.908 (1) | -0.01 | 0.97 [0.71, 1.31] | -2.4 | equivalent |
| siglip2_b16_ft@quality_8 * | 41.87 | 2.761 | -1.7 [-3.9, +0.4] | -1.7 [-4.3, +0.8] | -0.2 [-2.0, +1.7] | 77 / 98 | 0.13 (0.391) | 0.216 (0.647) | -0.04 | 0.79 [0.58, 1.07] | -3.9 | equivalent |
| siglip2_b16_ft@diverse_16 * | 40.71 | 2.698 | -2.9 [-4.7, -1.1] | -2.9 [-5.1, -0.7] | -1.3 [-2.8, +0.2] | 47 / 82 | 0.00262 (0.0105) | 0.0138 (0.0552) | -0.06 | 0.57 [0.39, 0.83] | -4.7 | equivalent |
| siglip2_b16_ft@diverse_8 | 38.06 | 2.676 | -5.6 [-7.5, -3.6] | -5.6 [-7.8, -3.3] | -4.2 [-5.7, -2.6] | 38 / 105 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.11 | 0.36 [0.24, 0.53] | -7.5 | not shown |
| siglip2_b16_ft@quality_4 | 37.48 | 3.075 | -6.1 [-8.5, -3.7] | -6.1 [-9.0, -3.2] | -4.9 [-7.0, -2.7] | 76 / 150 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.13 | 0.51 [0.38, 0.67] | -8.5 | not shown |
| siglip2_b16_ft@uniform_4 | 37.31 | 2.784 | -6.3 [-8.5, -4.1] | -6.3 [-9.0, -3.6] | -5.8 [-7.7, -3.9] | 56 / 132 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.13 | 0.42 [0.30, 0.58] | -8.5 | not shown |
| siglip2_b16_ft@diverse_4 | 35.66 | 3.024 | -8.0 [-10.3, -5.6] | -8.0 [-10.8, -5.1] | -7.9 [-10.0, -5.8] | 59 / 155 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.16 | 0.38 [0.28, 0.52] | -10.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@uniform_16, siglip2_b16_ft@quality_16, siglip2_b16_ft@quality_8, siglip2_b16_ft@diverse_16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@uniform_16 | +0.2 | [-1.9, +2.4] | 66 / 63 | 0.86 (1) | 0.884 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_16 | +0.2 | [-2.4, +2.8] | 92 / 89 | 0.882 (1) | 0.908 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_8 | +1.7 | [-0.8, +4.3] | 98 / 77 | 0.13 (0.782) | 0.216 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_16 | +2.9 | [+0.7, +5.1] | 82 / 47 | 0.00262 (0.0262) | 0.0138 (0.138) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_16 | +0.0 | [-2.3, +2.3] | 75 / 75 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_8 | +1.5 | [-0.8, +3.9] | 86 / 68 | 0.171 (0.853) | 0.251 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_16 | +2.7 | [+0.5, +4.8] | 81 / 49 | 0.00633 (0.057) | 0.0191 (0.172) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@quality_8 | +1.5 | [-0.4, +3.4] | 63 / 45 | 0.101 (0.71) | 0.147 (1) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@diverse_16 | +2.7 | [-0.1, +5.3] | 112 / 80 | 0.025 (0.2) | 0.0671 (0.537) |
| siglip2_b16_ft@quality_8 | siglip2_b16_ft@diverse_16 | +1.2 | [-1.4, +3.7] | 95 / 81 | 0.327 (1) | 0.415 (1) |

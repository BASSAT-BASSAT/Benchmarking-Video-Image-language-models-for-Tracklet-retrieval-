# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 66.55, 2.771 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@diverse_16 * | 64.44 | 3.771 | -2.1 [-5.6, +1.1] | -2.1 [-6.3, +2.1] | -0.5 [-3.0, +2.2] | 9 / 15 | 0.307 (0.615) | 0.408 (0.75) | -0.04 | 0.60 [0.23, 1.46] | -5.6 | not shown |
| siglip2_b16_ft@uniform_16 * | 64.44 | 4.045 | -2.1 [-5.6, +1.4] | -2.1 [-6.0, +1.8] | -0.8 [-3.1, +1.6] | 10 / 16 | 0.327 (0.615) | 0.375 (0.75) | -0.04 | 0.62 [0.25, 1.46] | -5.3 | not shown |
| siglip2_b16_ft@diverse_8 * | 63.03 | 3.767 | -3.5 [-6.7, -0.4] | -3.5 [-7.0, +0.0] | -1.4 [-3.5, +0.7] | 6 / 16 | 0.0525 (0.157) | 0.0896 (0.269) | -0.07 | 0.38 [0.12, 1.01] | -6.7 | not shown |
| siglip2_b16_ft@quality_16 * | 62.32 | 3.782 | -4.2 [-7.7, -1.1] | -4.2 [-8.5, -0.4] | -1.7 [-4.1, +0.7] | 6 / 18 | 0.0227 (0.0906) | 0.0541 (0.216) | -0.09 | 0.33 [0.11, 0.88] | -7.7 | not shown |
| siglip2_b16_ft@quality_8 | 60.56 | 4.302 | -6.0 [-9.5, -2.5] | -6.0 [-10.2, -2.1] | -2.8 [-5.3, -0.4] | 5 / 22 | 0.00151 (0.0106) | 0.0056 (0.0392) | -0.12 | 0.23 [0.07, 0.62] | -9.5 | not shown |
| siglip2_b16_ft@uniform_4 * | 59.86 | 2.884 | -6.7 [-10.9, -2.5] | -6.7 [-11.6, -1.8] | -4.3 [-7.5, -1.2] | 11 / 30 | 0.00432 (0.0216) | 0.014 (0.07) | -0.14 | 0.37 [0.17, 0.75] | -10.9 | not shown |
| siglip2_b16_ft@diverse_4 * | 59.86 | 4.394 | -6.7 [-10.9, -2.8] | -6.7 [-11.6, -2.1] | -4.5 [-7.8, -1.5] | 9 / 28 | 0.00256 (0.0154) | 0.0114 (0.0684) | -0.14 | 0.32 [0.13, 0.70] | -10.9 | not shown |
| siglip2_b16_ft@quality_4 | 58.10 | 4.397 | -8.5 [-12.7, -4.2] | -8.5 [-14.1, -3.2] | -5.5 [-8.9, -2.3] | 8 / 32 | 0.000182 (0.00146) | 0.0025 (0.02) | -0.17 | 0.25 [0.10, 0.55] | -13.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@diverse_16, siglip2_b16_ft@uniform_16, siglip2_b16_ft@diverse_8, siglip2_b16_ft@quality_16, siglip2_b16_ft@uniform_4, siglip2_b16_ft@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_16 | +2.1 | [-2.1, +6.3] | 15 / 9 | 0.307 (1) | 0.408 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@uniform_16 | +2.1 | [-1.8, +6.0] | 16 / 10 | 0.327 (1) | 0.375 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_8 | +3.5 | [+0.0, +7.0] | 16 / 6 | 0.0525 (0.472) | 0.0896 (0.806) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_16 | +4.2 | [+0.4, +8.5] | 18 / 6 | 0.0227 (0.227) | 0.0541 (0.541) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_16 | +0.0 | [-2.8, +2.8] | 7 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@diverse_8 | +1.4 | [-2.5, +5.3] | 13 / 9 | 0.523 (1) | 0.597 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@quality_16 | +2.1 | [-0.7, +4.9] | 10 / 4 | 0.18 (1) | 0.238 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_8 | +1.4 | [-2.5, +5.3] | 14 / 10 | 0.541 (1) | 0.583 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_16 | +2.1 | [-0.7, +5.3] | 10 / 4 | 0.18 (1) | 0.243 (1) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@quality_16 | +0.7 | [-3.5, +4.9] | 13 / 11 | 0.839 (1) | 0.865 (1) |

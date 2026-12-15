# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16_ft@uniform_8 (R1 39.33, 2.905 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@diverse_16 * | 40.67 | 4.331 | +1.3 [-3.3, +6.0] | +1.3 [-4.7, +7.3] | +1.1 [-2.7, +4.9] | 8 / 6 | 0.791 (1) | 0.839 (1) | +0.03 | 1.33 [0.41, 4.66] | -4.0 | non-inferior |
| siglip2_b16_ft@uniform_16 * | 40.00 | 4.628 | +0.7 [-4.7, +5.3] | +0.7 [-6.0, +7.3] | +0.5 [-3.4, +4.4] | 8 / 7 | 1 (1) | 1 (1) | +0.01 | 1.14 [0.36, 3.70] | -4.7 | non-inferior |
| siglip2_b16_ft@diverse_8 * | 36.67 | 4.266 | -2.7 [-7.3, +2.0] | -2.7 [-8.7, +2.7] | -0.8 [-4.3, +2.6] | 5 / 9 | 0.424 (1) | 0.516 (1) | -0.05 | 0.56 [0.15, 1.85] | -8.0 | not shown |
| siglip2_b16_ft@uniform_4 * | 36.67 | 3.068 | -2.7 [-8.0, +2.7] | -2.7 [-9.3, +4.0] | -1.6 [-5.9, +3.1] | 6 / 10 | 0.454 (1) | 0.568 (1) | -0.05 | 0.60 [0.18, 1.82] | -8.0 | not shown |
| siglip2_b16_ft@quality_16 * | 36.00 | 4.388 | -3.3 [-8.0, +0.7] | -3.3 [-8.7, +1.3] | -2.9 [-6.0, -0.0] | 3 / 8 | 0.227 (1) | 0.315 (1) | -0.07 | 0.38 [0.06, 1.56] | -8.0 | not shown |
| siglip2_b16_ft@quality_8 * | 36.00 | 3.801 | -3.3 [-7.3, +0.7] | -3.3 [-8.7, +2.0] | -3.0 [-6.3, +0.2] | 3 / 8 | 0.227 (1) | 0.341 (1) | -0.07 | 0.38 [0.06, 1.56] | -8.0 | not shown |
| siglip2_b16_ft@diverse_4 * | 35.33 | 4.116 | -4.0 [-9.3, +1.3] | -4.0 [-10.7, +2.7] | -3.1 [-7.2, +0.9] | 6 / 12 | 0.238 (1) | 0.335 (1) | -0.08 | 0.50 [0.15, 1.44] | -9.3 | not shown |
| siglip2_b16_ft@quality_4 * | 34.67 | 4.296 | -4.7 [-10.0, +0.0] | -4.7 [-11.3, +1.3] | -3.8 [-8.5, +0.7] | 4 / 11 | 0.118 (0.948) | 0.215 (1) | -0.10 | 0.36 [0.08, 1.23] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@diverse_16, siglip2_b16_ft@uniform_16, siglip2_b16_ft@diverse_8, siglip2_b16_ft@uniform_4, siglip2_b16_ft@quality_16, siglip2_b16_ft@quality_8, siglip2_b16_ft@diverse_4, siglip2_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_16 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_8 | +1.3 | [-4.7, +7.3] | 8 / 6 | 0.791 (1) | 0.839 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@diverse_8 | +4.0 | [+0.0, +8.0] | 8 / 2 | 0.109 (1) | 0.104 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@uniform_4 | +4.0 | [-2.7, +10.7] | 12 / 6 | 0.238 (1) | 0.35 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@uniform_8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_8 | +3.3 | [-0.7, +7.3] | 7 / 2 | 0.18 (1) | 0.177 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@uniform_4 | +3.3 | [-4.0, +10.7] | 13 / 8 | 0.383 (1) | 0.493 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_8 | +2.7 | [-2.7, +8.7] | 9 / 5 | 0.424 (1) | 0.516 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@uniform_4 | +2.7 | [-4.0, +9.3] | 10 / 6 | 0.454 (1) | 0.568 (1) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@uniform_4 | +0.0 | [-6.7, +6.7] | 8 / 8 | 1 (1) | 1 (1) |

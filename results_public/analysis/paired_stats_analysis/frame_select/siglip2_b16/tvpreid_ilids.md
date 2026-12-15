# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:41+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 16.00, 3.639 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@diverse_8 * | 17.33 | 4.784 | +1.3 [-2.0, +4.7] | +1.3 [-2.7, +5.3] | +1.1 [-1.6, +4.0] | 4 / 2 | 0.688 (1) | 0.752 (1) | +0.04 | 2.00 [0.29, 22.11] | -2.0 | equivalent |
| siglip2_b16@diverse_16 * | 17.33 | 3.2 | +1.3 [+0.0, +3.3] | +1.3 [+0.0, +4.0] | +1.0 [-1.0, +3.3] | 2 / 0 | 0.5 (1) | 1 (1) | +0.04 | 5.00 [0.19, inf] | +0.0 | equivalent |
| siglip2_b16@uniform_4 * | 16.67 | 4.791 | +0.7 [-3.3, +4.7] | +0.7 [-4.7, +6.0] | +0.0 [-3.5, +3.9] | 6 / 5 | 1 (1) | 1 (1) | +0.02 | 1.20 [0.31, 4.97] | -4.0 | non-inferior |
| siglip2_b16@diverse_4 * | 16.00 | 4.042 | +0.0 [-4.0, +4.0] | +0.0 [-4.7, +4.7] | -1.0 [-4.4, +2.7] | 4 / 4 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -4.0 | equivalent |
| siglip2_b16@uniform_16 * | 15.33 | 11.899 | -0.7 [-2.7, +1.3] | -0.7 [-4.0, +2.0] | -0.8 [-3.2, +1.4] | 1 / 2 | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -3.3 | equivalent |
| siglip2_b16@quality_8 * | 14.00 | 3.919 | -2.0 [-5.3, +1.3] | -2.0 [-6.0, +1.3] | -3.4 [-6.1, -0.8] | 2 / 5 | 0.453 (1) | 0.534 (1) | -0.06 | 0.40 [0.04, 2.44] | -5.3 | not shown |
| siglip2_b16@quality_16 * | 13.33 | 3.194 | -2.7 [-6.0, +0.7] | -2.7 [-7.3, +0.7] | -3.2 [-6.2, -0.6] | 1 / 5 | 0.219 (1) | 0.378 (1) | -0.08 | 0.20 [0.00, 1.79] | -6.0 | not shown |
| siglip2_b16@quality_4 * | 11.33 | 4.037 | -4.7 [-9.3, -0.7] | -4.7 [-10.0, +0.0] | -4.6 [-7.8, -1.6] | 2 / 9 | 0.0654 (0.523) | 0.122 (0.977) | -0.14 | 0.22 [0.02, 1.07] | -8.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@diverse_8, siglip2_b16@diverse_16, siglip2_b16@uniform_4, siglip2_b16@diverse_4, siglip2_b16@uniform_16, siglip2_b16@quality_8, siglip2_b16@quality_16, siglip2_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@diverse_8 | siglip2_b16@diverse_16 | +0.0 | [-3.3, +2.7] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16@diverse_8 | siglip2_b16@uniform_4 | +0.7 | [-5.3, +6.7] | 7 / 6 | 1 (1) | 1 (1) |
| siglip2_b16@diverse_8 | siglip2_b16@uniform_8 | +1.3 | [-2.7, +5.3] | 4 / 2 | 0.688 (1) | 0.752 (1) |
| siglip2_b16@diverse_8 | siglip2_b16@diverse_4 | +1.3 | [-4.0, +6.7] | 6 / 4 | 0.754 (1) | 0.812 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@uniform_4 | +0.7 | [-5.3, +6.7] | 7 / 6 | 1 (1) | 1 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@uniform_8 | +1.3 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 1 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@diverse_4 | +1.3 | [-4.0, +6.7] | 6 / 4 | 0.754 (1) | 0.812 (1) |
| siglip2_b16@uniform_4 | siglip2_b16@uniform_8 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_4 | siglip2_b16@diverse_4 | +0.7 | [-4.0, +6.0] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_4 | +0.0 | [-4.7, +4.7] | 4 / 4 | 1 (1) | 1 (1) |

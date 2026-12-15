# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 18.67, 54.179 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@diverse_16 * | 18.67 | 54.384 | +0.0 [-4.0, +3.3] | +0.0 [-4.7, +4.7] | +1.6 [-1.4, +4.8] | 4 / 4 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -4.0 | equivalent |
| siglip2@uniform_4 * | 18.67 | 54.468 | +0.0 [-2.7, +2.7] | +0.0 [-2.7, +2.7] | -0.0 [-2.1, +2.0] | 2 / 2 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.0 | equivalent |
| siglip2@uniform_16 * | 18.00 | 54.298 | -0.7 [-4.0, +2.7] | -0.7 [-4.7, +3.3] | +0.9 [-1.8, +3.7] | 3 / 4 | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.0 | equivalent |
| siglip2@diverse_8 * | 17.33 | 54.552 | -1.3 [-4.0, +1.3] | -1.3 [-4.0, +1.3] | -0.5 [-2.3, +1.1] | 1 / 3 | 0.625 (1) | 0.628 (1) | -0.03 | 0.33 [0.01, 4.15] | -3.3 | equivalent |
| siglip2@quality_16 * | 16.67 | 54.365 | -2.0 [-5.3, +1.3] | -2.0 [-6.7, +2.0] | -1.2 [-4.2, +1.9] | 2 / 5 | 0.453 (1) | 0.558 (1) | -0.05 | 0.40 [0.04, 2.44] | -6.0 | not shown |
| siglip2@quality_8 * | 16.67 | 55.119 | -2.0 [-6.7, +2.7] | -2.0 [-8.0, +3.3] | -1.8 [-6.5, +2.7] | 5 / 8 | 0.581 (1) | 0.658 (1) | -0.05 | 0.62 [0.16, 2.17] | -6.7 | not shown |
| siglip2@diverse_4 * | 14.67 | 56.404 | -4.0 [-8.0, -0.7] | -4.0 [-8.7, +0.0] | -2.8 [-5.9, +0.0] | 1 / 7 | 0.0703 (0.492) | 0.155 (1) | -0.11 | 0.14 [0.00, 1.11] | -8.0 | not shown |
| siglip2@quality_4 * | 13.33 | 55.105 | -5.3 [-9.3, -1.3] | -5.3 [-10.7, -1.3] | -3.9 [-7.8, -0.5] | 1 / 9 | 0.0215 (0.172) | 0.0536 (0.429) | -0.15 | 0.11 [0.00, 0.80] | -9.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@diverse_16, siglip2@uniform_4, siglip2@uniform_16, siglip2@diverse_8, siglip2@quality_16, siglip2@quality_8, siglip2@diverse_4, siglip2@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@diverse_16 | siglip2@uniform_8 | +0.0 | [-4.7, +4.7] | 4 / 4 | 1 (1) | 1 (1) |
| siglip2@diverse_16 | siglip2@uniform_4 | +0.0 | [-4.0, +4.0] | 4 / 4 | 1 (1) | 1 (1) |
| siglip2@diverse_16 | siglip2@uniform_16 | +0.7 | [-1.3, +3.3] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2@diverse_16 | siglip2@diverse_8 | +1.3 | [-2.0, +5.3] | 4 / 2 | 0.688 (1) | 0.75 (1) |
| siglip2@uniform_8 | siglip2@uniform_4 | +0.0 | [-2.7, +2.7] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@uniform_8 | siglip2@uniform_16 | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@uniform_8 | siglip2@diverse_8 | +1.3 | [-1.3, +4.0] | 3 / 1 | 0.625 (1) | 0.628 (1) |
| siglip2@uniform_4 | siglip2@uniform_16 | +0.7 | [-2.7, +4.0] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@uniform_4 | siglip2@diverse_8 | +1.3 | [-1.3, +4.0] | 3 / 1 | 0.625 (1) | 0.626 (1) |
| siglip2@uniform_16 | siglip2@diverse_8 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |

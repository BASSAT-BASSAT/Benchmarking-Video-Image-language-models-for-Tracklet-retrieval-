# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:52+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 12.44, 2.992 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 * | 13.68 | 2.913 | +1.2 [-0.2, +2.7] | +1.2 [-0.4, +2.9] | +2.2 [+0.8, +3.6] | 48 / 33 | 0.119 (0.596) | 0.181 (0.905) | +0.04 | 1.45 [0.91, 2.34] | -0.2 | equivalent |
| siglip2_b16@quality_16 * | 13.68 | 3.874 | +1.2 [-0.5, +3.0] | +1.2 [-0.7, +3.4] | +1.7 [+0.0, +3.4] | 64 / 49 | 0.188 (0.75) | 0.276 (1) | +0.04 | 1.31 [0.89, 1.94] | -0.4 | equivalent |
| siglip2_b16@quality_8 * | 13.60 | 3.117 | +1.2 [-0.6, +2.9] | +1.2 [-1.0, +3.3] | +1.3 [-0.4, +3.0] | 64 / 50 | 0.223 (0.75) | 0.329 (1) | +0.03 | 1.28 [0.87, 1.89] | -0.7 | equivalent |
| siglip2_b16@diverse_16 * | 13.10 | 3.107 | +0.7 [-0.8, +2.2] | +0.7 [-1.2, +2.5] | +0.4 [-0.9, +1.8] | 46 / 38 | 0.445 (0.75) | 0.526 (1) | +0.02 | 1.21 [0.77, 1.91] | -0.8 | equivalent |
| siglip2_b16@quality_4 * | 11.19 | 3.122 | -1.2 [-3.2, +0.6] | -1.2 [-3.6, +1.1] | -2.1 [-4.0, -0.2] | 58 / 73 | 0.221 (0.75) | 0.334 (1) | -0.04 | 0.79 [0.55, 1.14] | -3.2 | equivalent |
| siglip2_b16@diverse_8 * | 10.95 | 3.213 | -1.5 [-2.9, -0.2] | -1.5 [-3.1, +0.1] | -2.0 [-3.3, -0.8] | 27 / 45 | 0.0444 (0.266) | 0.0888 (0.533) | -0.05 | 0.60 [0.36, 0.99] | -2.8 | equivalent |
| siglip2_b16@diverse_4 * | 10.03 | 3.113 | -2.4 [-4.0, -0.8] | -2.4 [-4.3, -0.5] | -4.4 [-5.9, -2.8] | 33 / 62 | 0.00383 (0.0268) | 0.0153 (0.107) | -0.08 | 0.53 [0.34, 0.82] | -4.0 | equivalent |
| siglip2_b16@uniform_4 | 8.96 | 3.035 | -3.5 [-5.1, -1.8] | -3.5 [-5.4, -1.6] | -4.8 [-6.4, -3.1] | 30 / 72 | <1e-4 (0.000311) | 0.0003 (0.0024) | -0.11 | 0.42 [0.26, 0.65] | -5.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@uniform_16, siglip2_b16@quality_16, siglip2_b16@quality_8, siglip2_b16@diverse_16, siglip2_b16@quality_4, siglip2_b16@diverse_8, siglip2_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 | siglip2_b16@quality_16 | +0.0 | [-2.0, +1.9] | 51 / 51 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_8 | +0.1 | [-1.9, +2.1] | 51 / 50 | 1 (1) | 1 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.6 | [-1.1, +2.3] | 43 / 36 | 0.5 (1) | 0.564 (1) |
| siglip2_b16@uniform_16 | siglip2_b16@uniform_8 | +1.2 | [-0.4, +2.9] | 48 / 33 | 0.119 (1) | 0.181 (1) |
| siglip2_b16@quality_16 | siglip2_b16@quality_8 | +0.1 | [-1.4, +1.6] | 34 / 33 | 1 (1) | 1 (1) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +0.6 | [-1.4, +2.7] | 57 / 50 | 0.562 (1) | 0.627 (1) |
| siglip2_b16@quality_16 | siglip2_b16@uniform_8 | +1.2 | [-0.7, +3.4] | 64 / 49 | 0.188 (1) | 0.276 (1) |
| siglip2_b16@quality_8 | siglip2_b16@diverse_16 | +0.5 | [-1.6, +2.6] | 57 / 51 | 0.631 (1) | 0.699 (1) |
| siglip2_b16@quality_8 | siglip2_b16@uniform_8 | +1.2 | [-1.0, +3.3] | 64 / 50 | 0.223 (1) | 0.329 (1) |
| siglip2_b16@diverse_16 | siglip2_b16@uniform_8 | +0.7 | [-1.2, +2.5] | 46 / 38 | 0.445 (1) | 0.526 (1) |

# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 21.14, 53.256 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@quality_16 * | 22.80 | 52.959 | +1.7 [-0.3, +3.6] | +1.7 [-0.7, +4.1] | +2.3 [+0.4, +4.3] | 88 / 68 | 0.128 (0.512) | 0.211 (0.8) | +0.04 | 1.29 [0.93, 1.80] | -0.3 | equivalent |
| siglip2@uniform_16 * | 22.55 | 53.331 | +1.4 [-0.3, +3.2] | +1.4 [-0.6, +3.4] | +2.3 [+0.9, +3.7] | 66 / 49 | 0.135 (0.512) | 0.2 (0.8) | +0.03 | 1.35 [0.92, 1.99] | -0.2 | equivalent |
| siglip2@diverse_16 * | 21.89 | 53.032 | +0.7 [-1.0, +2.5] | +0.7 [-1.2, +2.7] | +0.8 [-0.7, +2.3] | 60 / 51 | 0.448 (0.896) | 0.502 (1) | +0.02 | 1.18 [0.80, 1.74] | -0.9 | equivalent |
| siglip2@quality_8 * | 21.14 | 53.694 | +0.0 [-2.0, +2.0] | +0.0 [-2.3, +2.3] | +0.9 [-0.9, +2.7] | 73 / 73 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.71, 1.40] | -1.9 | equivalent |
| siglip2@diverse_8 * | 19.24 | 53.44 | -1.9 [-3.6, -0.2] | -1.9 [-3.7, -0.2] | -2.2 [-3.6, -1.0] | 39 / 62 | 0.0281 (0.14) | 0.0482 (0.241) | -0.05 | 0.63 [0.41, 0.95] | -3.4 | equivalent |
| siglip2@quality_4 | 17.50 | 54.071 | -3.6 [-5.6, -1.7] | -3.6 [-6.1, -1.3] | -3.0 [-5.0, -1.0] | 52 / 96 | 0.000373 (0.00224) | 0.0031 (0.0186) | -0.09 | 0.54 [0.38, 0.77] | -5.7 | not shown |
| siglip2@uniform_4 | 15.67 | 53.41 | -5.5 [-7.5, -3.5] | -5.5 [-8.0, -3.0] | -6.0 [-7.9, -4.1] | 42 / 108 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.14 | 0.39 [0.27, 0.56] | -7.5 | not shown |
| siglip2@diverse_4 | 15.42 | 53.774 | -5.7 [-7.7, -3.8] | -5.7 [-8.0, -3.4] | -6.5 [-8.5, -4.6] | 39 / 108 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.15 | 0.36 [0.24, 0.53] | -7.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@quality_16, siglip2@uniform_16, siglip2@diverse_16, siglip2@quality_8, siglip2@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@quality_16 | siglip2@uniform_16 | +0.2 | [-2.1, +2.6] | 76 / 73 | 0.87 (1) | 0.887 (1) |
| siglip2@quality_16 | siglip2@diverse_16 | +0.9 | [-1.5, +3.3] | 80 / 69 | 0.413 (1) | 0.487 (1) |
| siglip2@quality_16 | siglip2@quality_8 | +1.7 | [-0.1, +3.5] | 56 / 36 | 0.047 (0.47) | 0.0817 (0.817) |
| siglip2@quality_16 | siglip2@uniform_8 | +1.7 | [-0.7, +4.1] | 88 / 68 | 0.128 (1) | 0.211 (1) |
| siglip2@uniform_16 | siglip2@diverse_16 | +0.7 | [-1.1, +2.4] | 50 / 42 | 0.466 (1) | 0.521 (1) |
| siglip2@uniform_16 | siglip2@quality_8 | +1.4 | [-0.9, +3.6] | 78 / 61 | 0.175 (1) | 0.251 (1) |
| siglip2@uniform_16 | siglip2@uniform_8 | +1.4 | [-0.6, +3.4] | 66 / 49 | 0.135 (1) | 0.2 (1) |
| siglip2@diverse_16 | siglip2@quality_8 | +0.7 | [-1.6, +3.1] | 74 / 65 | 0.498 (1) | 0.574 (1) |
| siglip2@diverse_16 | siglip2@uniform_8 | +0.7 | [-1.2, +2.7] | 60 / 51 | 0.448 (1) | 0.502 (1) |
| siglip2@quality_8 | siglip2@uniform_8 | +0.0 | [-2.3, +2.3] | 73 / 73 | 1 (1) | 1 (1) |

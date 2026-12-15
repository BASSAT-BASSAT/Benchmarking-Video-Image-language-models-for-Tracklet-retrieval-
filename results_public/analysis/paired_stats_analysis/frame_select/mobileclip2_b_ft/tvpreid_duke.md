# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:45+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 41.04, 3.376 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_16 * | 41.46 | 3.619 | +0.4 [-1.4, +2.2] | +0.4 [-1.7, +2.7] | +0.7 [-0.7, +2.1] | 67 / 62 | 0.725 (1) | 0.774 (1) | +0.01 | 1.08 [0.75, 1.55] | -1.4 | equivalent |
| mobileclip2_b_ft@diverse_16 * | 40.30 | 3.809 | -0.7 [-2.7, +1.2] | -0.7 [-3.0, +1.5] | -0.2 [-1.7, +1.2] | 64 / 73 | 0.494 (1) | 0.566 (1) | -0.02 | 0.88 [0.62, 1.24] | -2.7 | equivalent |
| mobileclip2_b_ft@quality_16 * | 39.97 | 3.674 | -1.1 [-3.2, +1.1] | -1.1 [-3.6, +1.5] | -0.8 [-2.6, +1.1] | 79 / 92 | 0.359 (1) | 0.449 (1) | -0.02 | 0.86 [0.63, 1.17] | -3.2 | equivalent |
| mobileclip2_b_ft@quality_8 * | 39.39 | 3.727 | -1.7 [-3.8, +0.5] | -1.7 [-4.1, +0.9] | -1.2 [-3.0, +0.5] | 79 / 99 | 0.154 (0.617) | 0.226 (0.906) | -0.03 | 0.80 [0.59, 1.08] | -3.8 | equivalent |
| mobileclip2_b_ft@diverse_8 * | 38.47 | 4.022 | -2.6 [-4.5, -0.7] | -2.6 [-4.9, -0.2] | -2.7 [-4.3, -1.2] | 53 / 84 | 0.0101 (0.0506) | 0.0364 (0.182) | -0.05 | 0.63 [0.44, 0.90] | -4.6 | equivalent |
| mobileclip2_b_ft@uniform_4 | 35.90 | 3.064 | -5.1 [-7.4, -2.9] | -5.1 [-7.9, -2.5] | -5.1 [-7.2, -3.1] | 64 / 126 | <1e-4 (<1e-4) | 0.0003 (0.0021) | -0.11 | 0.51 [0.37, 0.69] | -7.5 | not shown |
| mobileclip2_b_ft@quality_4 | 35.57 | 3.42 | -5.5 [-7.8, -3.2] | -5.5 [-8.4, -2.6] | -5.1 [-7.2, -3.0] | 70 / 136 | <1e-4 (<1e-4) | 0.0003 (0.0021) | -0.11 | 0.51 [0.38, 0.69] | -7.9 | not shown |
| mobileclip2_b_ft@diverse_4 | 33.00 | 3.93 | -8.0 [-10.4, -5.7] | -8.0 [-10.9, -5.2] | -7.3 [-9.6, -5.2] | 59 / 156 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.17 | 0.38 [0.28, 0.51] | -10.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@uniform_8 | +0.4 | [-1.7, +2.7] | 67 / 62 | 0.725 (1) | 0.774 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_16 | +1.2 | [-1.1, +3.4] | 72 / 58 | 0.254 (1) | 0.339 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_16 | +1.5 | [-1.0, +4.0] | 86 / 68 | 0.171 (1) | 0.264 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_8 | +2.1 | [-0.2, +4.4] | 81 / 56 | 0.0399 (0.399) | 0.0852 (0.852) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@diverse_16 | +0.7 | [-1.5, +3.0] | 73 / 64 | 0.494 (1) | 0.566 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@quality_16 | +1.1 | [-1.5, +3.6] | 92 / 79 | 0.359 (1) | 0.449 (1) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@quality_8 | +1.7 | [-0.9, +4.1] | 99 / 79 | 0.154 (1) | 0.226 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_16 | +0.3 | [-2.2, +2.8] | 82 / 78 | 0.813 (1) | 0.851 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_8 | +0.9 | [-1.4, +3.2] | 78 / 67 | 0.406 (1) | 0.481 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@quality_8 | +0.6 | [-1.4, +2.6] | 56 / 49 | 0.558 (1) | 0.625 (1) |

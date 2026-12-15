# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16@16 (R1 13.68, 2.913 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 12.44 | 2.992 | -1.2 [-2.7, +0.2] | -1.2 [-2.9, +0.4] | -2.2 [-3.6, -0.8] | 33 / 48 | 0.119 (0.119) | 0.181 (0.181) | -0.04 | 0.69 [0.43, 1.09] | -2.7 | equivalent |
| siglip2_b16@4 | 8.96 | 3.035 | -4.7 [-6.6, -2.9] | -4.7 [-6.9, -2.7] | -7.0 [-8.9, -5.1] | 35 / 92 | <1e-4 (<1e-4) | 0.0002 (0.0004) | -0.15 | 0.38 [0.25, 0.57] | -6.6 | not shown |
| siglip2_b16@2 | 8.29 | 3.175 | -5.4 [-7.5, -3.4] | -5.4 [-7.9, -2.9] | -9.4 [-11.6, -7.1] | 47 / 112 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.17 | 0.42 [0.29, 0.59] | -7.5 | not shown |
| siglip2_b16@1 | 7.13 | 3.267 | -6.6 [-8.6, -4.5] | -6.6 [-9.1, -4.1] | -10.0 [-12.3, -7.7] | 42 / 121 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.22 | 0.35 [0.24, 0.50] | -8.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@16 | siglip2_b16@8 | +1.2 | [-0.4, +2.9] | 48 / 33 | 0.119 (0.358) | 0.181 (0.543) |
| siglip2_b16@16 | siglip2_b16@4 | +4.7 | [+2.7, +6.9] | 92 / 35 | <1e-4 (<1e-4) | 0.0002 (0.0014) |
| siglip2_b16@16 | siglip2_b16@2 | +5.4 | [+2.9, +7.9] | 112 / 47 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16@16 | siglip2_b16@1 | +6.6 | [+4.1, +9.1] | 121 / 42 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16@8 | siglip2_b16@4 | +3.5 | [+1.6, +5.4] | 72 / 30 | <1e-4 (0.000198) | 0.0003 (0.0018) |
| siglip2_b16@8 | siglip2_b16@2 | +4.1 | [+1.7, +6.6] | 96 / 46 | <1e-4 (0.000198) | 0.0007 (0.0035) |
| siglip2_b16@8 | siglip2_b16@1 | +5.3 | [+2.9, +7.7] | 102 / 38 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16@4 | siglip2_b16@2 | +0.7 | [-0.5, +1.9] | 29 / 21 | 0.322 (0.486) | 0.356 (0.669) |
| siglip2_b16@4 | siglip2_b16@1 | +1.8 | [-0.3, +3.9] | 72 / 50 | 0.0568 (0.227) | 0.105 (0.422) |
| siglip2_b16@2 | siglip2_b16@1 | +1.2 | [-1.0, +3.3] | 69 / 55 | 0.243 (0.486) | 0.335 (0.669) |

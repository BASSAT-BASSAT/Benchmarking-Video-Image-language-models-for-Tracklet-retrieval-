# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 30.63, 3.779 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@uniform_16 * | 34.51 | 9.782 | +3.9 [+1.4, +6.3] | +3.9 [+1.1, +7.0] | +2.7 [+0.9, +4.6] | 12 / 1 | 0.00342 (0.0273) | 0.0146 (0.117) | +0.08 | 12.00 [1.78, 512.97] | +1.4 | non-inferior |
| pe_core_b16@diverse_16 * | 33.80 | 3.373 | +3.2 [+0.7, +5.6] | +3.2 [+0.7, +6.3] | +1.8 [+0.0, +3.7] | 11 / 2 | 0.0225 (0.157) | 0.0458 (0.321) | +0.07 | 5.50 [1.20, 51.07] | +1.1 | non-inferior |
| pe_core_b16@quality_16 * | 31.69 | 3.349 | +1.1 [-1.8, +3.9] | +1.1 [-2.5, +4.6] | +1.2 [-1.0, +3.5] | 10 / 7 | 0.629 (1) | 0.7 (1) | +0.02 | 1.43 [0.49, 4.42] | -1.8 | equivalent |
| pe_core_b16@uniform_4 * | 30.99 | 3.068 | +0.4 [-3.9, +4.2] | +0.4 [-4.6, +5.3] | -1.7 [-5.2, +1.8] | 18 / 17 | 1 (1) | 1 (1) | +0.01 | 1.06 [0.51, 2.19] | -3.9 | equivalent |
| pe_core_b16@diverse_8 * | 30.28 | 3.402 | -0.4 [-2.8, +2.1] | -0.4 [-3.5, +2.5] | -0.9 [-3.0, +1.1] | 6 / 7 | 1 (1) | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -2.8 | equivalent |
| pe_core_b16@quality_4 * | 28.87 | 3.754 | -1.8 [-5.6, +2.1] | -1.8 [-7.0, +3.2] | -3.8 [-7.5, -0.2] | 15 / 20 | 0.5 (1) | 0.598 (1) | -0.04 | 0.75 [0.36, 1.54] | -6.0 | not shown |
| pe_core_b16@quality_8 * | 28.52 | 3.358 | -2.1 [-5.3, +1.1] | -2.1 [-6.3, +1.8] | -2.1 [-4.8, +0.5] | 8 / 14 | 0.286 (1) | 0.399 (1) | -0.05 | 0.57 [0.21, 1.46] | -5.6 | not shown |
| pe_core_b16@diverse_4 * | 28.52 | 3.716 | -2.1 [-6.3, +2.1] | -2.1 [-7.4, +3.2] | -2.9 [-6.5, +0.7] | 16 / 22 | 0.418 (1) | 0.516 (1) | -0.05 | 0.73 [0.36, 1.45] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@uniform_16, pe_core_b16@diverse_16, pe_core_b16@quality_16, pe_core_b16@uniform_4, pe_core_b16@diverse_8, pe_core_b16@quality_4, pe_core_b16@quality_8, pe_core_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@uniform_16 | pe_core_b16@diverse_16 | +0.7 | [-1.4, +3.2] | 5 / 3 | 0.727 (1) | 0.767 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_16 | +2.8 | [-1.1, +6.7] | 14 / 6 | 0.115 (0.923) | 0.223 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@uniform_4 | +3.5 | [-1.4, +8.8] | 23 / 13 | 0.132 (0.927) | 0.229 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@uniform_8 | +3.9 | [+1.1, +7.0] | 12 / 1 | 0.00342 (0.0342) | 0.0146 (0.146) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_16 | +2.1 | [-1.4, +6.0] | 13 / 7 | 0.263 (1) | 0.371 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_4 | +2.8 | [-2.1, +8.1] | 22 / 14 | 0.243 (1) | 0.345 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_8 | +3.2 | [+0.7, +6.3] | 11 / 2 | 0.0225 (0.202) | 0.0458 (0.412) |
| pe_core_b16@quality_16 | pe_core_b16@uniform_4 | +0.7 | [-4.9, +6.3] | 23 / 21 | 0.88 (1) | 0.908 (1) |
| pe_core_b16@quality_16 | pe_core_b16@uniform_8 | +1.1 | [-2.5, +4.6] | 10 / 7 | 0.629 (1) | 0.7 (1) |
| pe_core_b16@uniform_4 | pe_core_b16@uniform_8 | +0.4 | [-4.6, +5.3] | 18 / 17 | 1 (1) | 1 (1) |

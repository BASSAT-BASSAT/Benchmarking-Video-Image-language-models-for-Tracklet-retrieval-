# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:06+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 13.43, 3.304 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@quality_16 * | 14.68 | 3.413 | +1.2 [-0.5, +3.0] | +1.2 [-0.7, +3.2] | +1.0 [-0.5, +2.6] | 64 / 49 | 0.188 (0.778) | 0.24 (1) | +0.04 | 1.31 [0.89, 1.94] | -0.4 | equivalent |
| pe_core_b16@uniform_16 * | 14.59 | 2.969 | +1.2 [-0.3, +2.7] | +1.2 [-0.5, +2.9] | +1.1 [-0.0, +2.3] | 49 / 35 | 0.156 (0.778) | 0.212 (1) | +0.03 | 1.40 [0.89, 2.23] | -0.2 | equivalent |
| pe_core_b16@diverse_16 * | 14.51 | 3.464 | +1.1 [-0.5, +2.7] | +1.1 [-0.7, +2.9] | +0.5 [-0.8, +1.9] | 52 / 39 | 0.208 (0.778) | 0.277 (1) | +0.03 | 1.33 [0.86, 2.07] | -0.4 | equivalent |
| pe_core_b16@quality_4 * | 13.10 | 3.918 | -0.3 [-2.0, +1.3] | -0.3 [-2.2, +1.7] | -1.7 [-3.3, +0.0] | 53 / 57 | 0.775 (0.778) | 0.808 (1) | -0.01 | 0.93 [0.63, 1.38] | -1.9 | equivalent |
| pe_core_b16@quality_8 * | 12.27 | 3.328 | -1.2 [-2.8, +0.5] | -1.2 [-3.0, +0.7] | -0.9 [-2.4, +0.5] | 43 / 57 | 0.193 (0.778) | 0.239 (1) | -0.03 | 0.75 [0.50, 1.14] | -2.7 | equivalent |
| pe_core_b16@uniform_4 * | 11.36 | 3.399 | -2.1 [-3.6, -0.6] | -2.1 [-3.9, -0.3] | -3.4 [-5.0, -1.8] | 34 / 59 | 0.0124 (0.0744) | 0.0257 (0.154) | -0.06 | 0.58 [0.37, 0.89] | -3.6 | equivalent |
| pe_core_b16@diverse_8 | 10.95 | 3.567 | -2.5 [-3.8, -1.2] | -2.5 [-4.0, -1.0] | -2.7 [-3.9, -1.5] | 17 / 47 | 0.000227 (0.00182) | 0.0011 (0.0088) | -0.08 | 0.36 [0.19, 0.64] | -3.7 | equivalent |
| pe_core_b16@diverse_4 * | 10.70 | 3.287 | -2.7 [-4.5, -1.0] | -2.7 [-4.8, -0.7] | -4.4 [-6.1, -2.6] | 40 / 73 | 0.00246 (0.0172) | 0.009 (0.063) | -0.08 | 0.55 [0.36, 0.82] | -4.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@quality_16, pe_core_b16@uniform_16, pe_core_b16@diverse_16, pe_core_b16@quality_4, pe_core_b16@quality_8, pe_core_b16@uniform_4, pe_core_b16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@quality_16 | pe_core_b16@uniform_16 | +0.1 | [-1.7, +1.8] | 44 / 43 | 1 (1) | 1 (1) |
| pe_core_b16@quality_16 | pe_core_b16@diverse_16 | +0.2 | [-1.8, +2.1] | 57 / 55 | 0.925 (1) | 0.939 (1) |
| pe_core_b16@quality_16 | pe_core_b16@uniform_8 | +1.2 | [-0.7, +3.2] | 64 / 49 | 0.188 (1) | 0.24 (1) |
| pe_core_b16@quality_16 | pe_core_b16@quality_4 | +1.6 | [-0.4, +3.6] | 63 / 44 | 0.0814 (0.814) | 0.152 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@diverse_16 | +0.1 | [-1.8, +1.9] | 47 / 46 | 1 (1) | 1 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@uniform_8 | +1.2 | [-0.5, +2.9] | 49 / 35 | 0.156 (1) | 0.212 (1) |
| pe_core_b16@uniform_16 | pe_core_b16@quality_4 | +1.5 | [-0.5, +3.5] | 63 / 45 | 0.101 (0.913) | 0.158 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_8 | +1.1 | [-0.7, +2.9] | 52 / 39 | 0.208 (1) | 0.277 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@quality_4 | +1.4 | [-0.6, +3.4] | 64 / 47 | 0.128 (1) | 0.2 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@quality_4 | +0.3 | [-1.7, +2.2] | 57 / 53 | 0.775 (1) | 0.808 (1) |

# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 16.58, 21.278 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@uniform_16 * | 16.17 | 21.403 | -0.4 [-1.8, +1.0] | -0.4 [-2.0, +1.2] | +0.5 [-0.7, +1.7] | 34 / 39 | 0.64 (0.959) | 0.69 (1) | -0.01 | 0.87 [0.53, 1.42] | -1.7 | equivalent |
| pe_core_l14@diverse_16 * | 15.92 | 21.388 | -0.7 [-2.2, +1.0] | -0.7 [-2.5, +1.2] | -0.1 [-1.5, +1.3] | 45 / 53 | 0.48 (0.959) | 0.544 (1) | -0.02 | 0.85 [0.56, 1.29] | -2.2 | equivalent |
| pe_core_l14@quality_16 * | 15.26 | 21.347 | -1.3 [-3.1, +0.5] | -1.3 [-3.4, +0.8] | -0.1 [-1.6, +1.6] | 54 / 70 | 0.178 (0.533) | 0.241 (0.724) | -0.04 | 0.77 [0.53, 1.12] | -3.1 | equivalent |
| pe_core_l14@quality_8 * | 15.09 | 21.327 | -1.5 [-3.1, +0.1] | -1.5 [-3.4, +0.3] | -0.8 [-2.3, +0.7] | 39 / 57 | 0.0822 (0.329) | 0.133 (0.534) | -0.04 | 0.68 [0.44, 1.05] | -3.1 | equivalent |
| pe_core_l14@quality_4 * | 14.18 | 21.894 | -2.4 [-4.2, -0.6] | -2.4 [-4.5, -0.2] | -2.7 [-4.4, -0.9] | 50 / 79 | 0.0134 (0.0669) | 0.0348 (0.174) | -0.07 | 0.63 [0.44, 0.91] | -4.2 | equivalent |
| pe_core_l14@diverse_8 | 13.76 | 21.363 | -2.8 [-4.3, -1.2] | -2.8 [-4.6, -1.1] | -2.6 [-4.0, -1.3] | 29 / 63 | 0.000509 (0.00305) | 0.0021 (0.0126) | -0.08 | 0.46 [0.29, 0.73] | -4.3 | equivalent |
| pe_core_l14@uniform_4 | 12.60 | 21.449 | -4.0 [-5.9, -2.1] | -4.0 [-6.3, -1.7] | -3.8 [-5.7, -2.0] | 46 / 94 | <1e-4 (0.000427) | 0.001 (0.007) | -0.11 | 0.49 [0.34, 0.70] | -6.0 | not shown |
| pe_core_l14@diverse_4 | 12.02 | 21.817 | -4.6 [-6.5, -2.7] | -4.6 [-6.9, -2.3] | -4.5 [-6.4, -2.7] | 41 / 96 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.13 | 0.43 [0.29, 0.62] | -6.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@uniform_16, pe_core_l14@diverse_16, pe_core_l14@quality_16, pe_core_l14@quality_8, pe_core_l14@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@uniform_8 | pe_core_l14@uniform_16 | +0.4 | [-1.2, +2.0] | 39 / 34 | 0.64 (1) | 0.69 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@diverse_16 | +0.7 | [-1.2, +2.5] | 53 / 45 | 0.48 (1) | 0.544 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_16 | +1.3 | [-0.8, +3.4] | 70 / 54 | 0.178 (1) | 0.241 (1) |
| pe_core_l14@uniform_8 | pe_core_l14@quality_8 | +1.5 | [-0.3, +3.4] | 57 / 39 | 0.0822 (0.822) | 0.133 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_16 | +0.2 | [-1.2, +1.7] | 36 / 33 | 0.81 (1) | 0.83 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +0.9 | [-1.1, +2.8] | 55 / 44 | 0.315 (1) | 0.399 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_8 | +1.1 | [-0.6, +2.8] | 44 / 31 | 0.165 (1) | 0.245 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_16 | +0.7 | [-1.5, +2.7] | 63 / 55 | 0.519 (1) | 0.591 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_8 | +0.8 | [-1.0, +2.7] | 54 / 44 | 0.363 (1) | 0.427 (1) |
| pe_core_l14@quality_16 | pe_core_l14@quality_8 | +0.2 | [-1.5, +1.8] | 38 / 36 | 0.908 (1) | 0.923 (1) |

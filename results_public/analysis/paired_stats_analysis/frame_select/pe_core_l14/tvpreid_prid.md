# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:45+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 34.86, 22.017 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@diverse_8 * | 37.68 | 21.7 | +2.8 [+0.0, +5.6] | +2.8 [+0.0, +6.0] | +1.2 [-0.5, +3.0] | 13 / 5 | 0.0963 (0.77) | 0.12 (0.958) | +0.06 | 2.60 [0.87, 9.31] | +0.4 | non-inferior |
| pe_core_l14@diverse_16 * | 37.32 | 21.595 | +2.5 [-0.7, +5.6] | +2.5 [-1.1, +6.0] | +1.0 [-1.2, +3.1] | 14 / 7 | 0.189 (1) | 0.258 (1) | +0.05 | 2.00 [0.76, 5.86] | -0.4 | non-inferior |
| pe_core_l14@uniform_16 * | 36.27 | 30.494 | +1.4 [-2.1, +4.9] | +1.4 [-2.5, +5.3] | +0.4 [-1.8, +2.6] | 15 / 11 | 0.557 (1) | 0.605 (1) | +0.03 | 1.36 [0.59, 3.28] | -1.8 | equivalent |
| pe_core_l14@quality_16 * | 35.56 | 21.621 | +0.7 [-3.2, +4.2] | +0.7 [-3.5, +4.9] | -0.9 [-3.6, +1.8] | 15 / 13 | 0.851 (1) | 0.875 (1) | +0.01 | 1.15 [0.51, 2.63] | -2.8 | equivalent |
| pe_core_l14@diverse_4 * | 35.56 | 22.427 | +0.7 [-3.2, +4.6] | +0.7 [-3.9, +5.3] | -1.6 [-4.9, +1.6] | 17 / 15 | 0.86 (1) | 0.88 (1) | +0.01 | 1.13 [0.53, 2.44] | -3.2 | equivalent |
| pe_core_l14@uniform_4 * | 34.86 | 22.002 | +0.0 [-3.9, +3.9] | +0.0 [-4.6, +4.6] | -0.6 [-3.5, +2.4] | 16 / 16 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.47, 2.14] | -3.9 | equivalent |
| pe_core_l14@quality_4 * | 34.86 | 22.055 | +0.0 [-3.9, +4.2] | +0.0 [-4.9, +4.9] | -1.1 [-4.4, +2.3] | 17 / 17 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.48, 2.08] | -3.9 | equivalent |
| pe_core_l14@quality_8 * | 34.51 | 22.123 | -0.4 [-3.9, +3.2] | -0.4 [-4.6, +3.9] | -1.1 [-3.5, +1.3] | 12 / 13 | 1 (1) | 1 (1) | -0.01 | 0.92 [0.38, 2.19] | -3.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@diverse_8, pe_core_l14@diverse_16, pe_core_l14@uniform_16, pe_core_l14@quality_16, pe_core_l14@diverse_4, pe_core_l14@uniform_4, pe_core_l14@quality_4, pe_core_l14@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@diverse_8 | pe_core_l14@diverse_16 | +0.4 | [-3.2, +3.9] | 9 / 8 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@uniform_16 | +1.4 | [-2.5, +5.6] | 13 / 9 | 0.523 (1) | 0.622 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@quality_16 | +2.1 | [-1.8, +6.0] | 14 / 8 | 0.286 (1) | 0.404 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@diverse_4 | +2.1 | [-2.1, +6.3] | 18 / 12 | 0.362 (1) | 0.456 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_16 | +1.1 | [-2.5, +4.6] | 10 / 7 | 0.629 (1) | 0.696 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@quality_16 | +1.8 | [-2.5, +6.0] | 15 / 10 | 0.424 (1) | 0.526 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@diverse_4 | +1.8 | [-3.2, +6.3] | 19 / 14 | 0.487 (1) | 0.571 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@quality_16 | +0.7 | [-3.2, +4.2] | 12 / 10 | 0.832 (1) | 0.852 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@diverse_4 | +0.7 | [-3.5, +4.9] | 16 / 14 | 0.856 (1) | 0.884 (1) |
| pe_core_l14@quality_16 | pe_core_l14@diverse_4 | +0.0 | [-4.6, +4.6] | 17 / 17 | 1 (1) | 1 (1) |

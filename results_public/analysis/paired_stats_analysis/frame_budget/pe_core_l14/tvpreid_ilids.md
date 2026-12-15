# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_l14@16 (R1 21.33, 36.073 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@2 * | 22.67 | 24.014 | +1.3 [-4.7, +7.3] | +1.3 [-6.0, +8.7] | -0.6 [-6.0, +4.5] | 12 / 10 | 0.832 (1) | 0.871 (1) | +0.03 | 1.20 [0.48, 3.10] | -4.7 | non-inferior |
| pe_core_l14@4 * | 22.00 | 22.83 | +0.7 [-5.3, +6.7] | +0.7 [-6.7, +8.0] | -0.2 [-5.1, +4.5] | 10 / 9 | 1 (1) | 1 (1) | +0.02 | 1.11 [0.41, 3.09] | -5.3 | not shown |
| pe_core_l14@8 * | 20.00 | 21.603 | -1.3 [-6.7, +4.0] | -1.3 [-8.7, +5.3] | -1.4 [-6.1, +2.8] | 8 / 10 | 0.815 (1) | 0.855 (1) | -0.03 | 0.80 [0.27, 2.25] | -7.3 | not shown |
| pe_core_l14@1 * | 18.67 | 26.258 | -2.7 [-8.7, +3.3] | -2.7 [-10.7, +4.7] | -3.4 [-8.6, +1.5] | 9 / 13 | 0.523 (1) | 0.619 (1) | -0.07 | 0.69 [0.26, 1.75] | -8.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@2, pe_core_l14@4, pe_core_l14@8, pe_core_l14@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@2 | pe_core_l14@4 | +0.7 | [-2.7, +4.7] | 3 / 2 | 1 (1) | 1 (1) |
| pe_core_l14@2 | pe_core_l14@16 | +1.3 | [-6.0, +8.7] | 12 / 10 | 0.832 (1) | 0.871 (1) |
| pe_core_l14@2 | pe_core_l14@8 | +2.7 | [-4.0, +10.0] | 11 / 7 | 0.481 (1) | 0.595 (1) |
| pe_core_l14@2 | pe_core_l14@1 | +4.0 | [-4.0, +12.7] | 18 / 12 | 0.362 (1) | 0.436 (1) |
| pe_core_l14@4 | pe_core_l14@16 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| pe_core_l14@4 | pe_core_l14@8 | +2.0 | [-4.0, +8.7] | 8 / 5 | 0.581 (1) | 0.688 (1) |
| pe_core_l14@4 | pe_core_l14@1 | +3.3 | [-4.0, +11.3] | 15 / 10 | 0.424 (1) | 0.508 (1) |
| pe_core_l14@16 | pe_core_l14@8 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |
| pe_core_l14@16 | pe_core_l14@1 | +2.7 | [-4.7, +10.7] | 13 / 9 | 0.523 (1) | 0.619 (1) |
| pe_core_l14@8 | pe_core_l14@1 | +1.3 | [-5.3, +8.0] | 10 / 8 | 0.815 (1) | 0.851 (1) |

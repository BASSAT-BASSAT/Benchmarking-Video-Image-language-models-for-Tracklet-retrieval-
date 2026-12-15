# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:44+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_l14@uniform_8 (R1 20.00, 21.603 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@diverse_8 * | 22.67 | 22.106 | +2.7 [-2.0, +7.3] | +2.7 [-2.0, +8.0] | +1.4 [-2.1, +5.3] | 8 / 4 | 0.388 (1) | 0.468 (1) | +0.07 | 2.00 [0.54, 9.08] | -1.3 | non-inferior |
| pe_core_l14@diverse_16 * | 22.00 | 21.552 | +2.0 [-2.0, +6.7] | +2.0 [-2.7, +7.3] | +1.7 [-1.7, +5.4] | 7 / 4 | 0.549 (1) | 0.625 (1) | +0.05 | 1.75 [0.44, 8.15] | -2.0 | non-inferior |
| pe_core_l14@uniform_4 * | 22.00 | 22.83 | +2.0 [-2.7, +6.7] | +2.0 [-4.0, +8.7] | +1.2 [-2.9, +5.8] | 8 / 5 | 0.581 (1) | 0.688 (1) | +0.05 | 1.60 [0.46, 6.22] | -3.3 | non-inferior |
| pe_core_l14@uniform_16 * | 21.33 | 36.073 | +1.3 [-4.0, +6.7] | +1.3 [-5.3, +8.7] | +1.4 [-2.8, +6.1] | 10 / 8 | 0.815 (1) | 0.855 (1) | +0.03 | 1.25 [0.44, 3.64] | -4.7 | non-inferior |
| pe_core_l14@diverse_4 * | 19.33 | 22.757 | -0.7 [-6.7, +4.7] | -0.7 [-8.7, +7.3] | -0.7 [-5.7, +4.6] | 9 / 10 | 1 (1) | 1 (1) | -0.02 | 0.90 [0.32, 2.46] | -7.3 | not shown |
| pe_core_l14@quality_16 * | 18.67 | 22.034 | -1.3 [-6.0, +3.3] | -1.3 [-6.7, +3.3] | -1.2 [-4.9, +2.1] | 5 / 7 | 0.774 (1) | 0.812 (1) | -0.03 | 0.71 [0.18, 2.61] | -6.0 | not shown |
| pe_core_l14@quality_8 * | 18.67 | 21.576 | -1.3 [-7.3, +4.7] | -1.3 [-9.3, +6.7] | -1.8 [-6.6, +3.2] | 10 / 12 | 0.832 (1) | 0.866 (1) | -0.03 | 0.83 [0.32, 2.10] | -8.0 | not shown |
| pe_core_l14@quality_4 * | 15.33 | 22.872 | -4.7 [-10.0, +0.7] | -4.7 [-11.3, +1.3] | -3.8 [-8.0, +0.1] | 5 / 12 | 0.143 (1) | 0.24 (1) | -0.12 | 0.42 [0.11, 1.27] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@uniform_8, pe_core_l14@diverse_8, pe_core_l14@diverse_16, pe_core_l14@uniform_4, pe_core_l14@uniform_16, pe_core_l14@diverse_4, pe_core_l14@quality_16, pe_core_l14@quality_8, pe_core_l14@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@diverse_8 | pe_core_l14@diverse_16 | +0.7 | [-2.7, +4.0] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@uniform_4 | +0.7 | [-5.3, +6.7] | 8 / 7 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@uniform_16 | +1.3 | [-3.3, +6.7] | 7 / 5 | 0.774 (1) | 0.793 (1) |
| pe_core_l14@diverse_8 | pe_core_l14@uniform_8 | +2.7 | [-2.0, +8.0] | 8 / 4 | 0.388 (1) | 0.468 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_4 | +0.0 | [-6.7, +6.7] | 8 / 8 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_16 | +0.7 | [-3.3, +5.3] | 4 / 3 | 1 (1) | 1 (1) |
| pe_core_l14@diverse_16 | pe_core_l14@uniform_8 | +2.0 | [-2.7, +7.3] | 7 / 4 | 0.549 (1) | 0.625 (1) |
| pe_core_l14@uniform_4 | pe_core_l14@uniform_16 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| pe_core_l14@uniform_4 | pe_core_l14@uniform_8 | +2.0 | [-4.0, +8.7] | 8 / 5 | 0.581 (1) | 0.688 (1) |
| pe_core_l14@uniform_16 | pe_core_l14@uniform_8 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |

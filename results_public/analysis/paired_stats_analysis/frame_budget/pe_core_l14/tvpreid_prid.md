# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_l14@16 (R1 36.27, 30.494 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 34.86 | 22.017 | -1.4 [-4.9, +2.1] | -1.4 [-5.3, +2.5] | -0.4 [-2.6, +1.8] | 11 / 15 | 0.557 (1) | 0.605 (1) | -0.03 | 0.73 [0.30, 1.71] | -4.6 | equivalent |
| pe_core_l14@4 * | 34.86 | 22.002 | -1.4 [-4.6, +1.8] | -1.4 [-4.9, +2.1] | -1.0 [-3.3, +1.3] | 8 / 12 | 0.503 (1) | 0.548 (1) | -0.03 | 0.67 [0.24, 1.77] | -4.2 | equivalent |
| pe_core_l14@2 * | 34.15 | 22.131 | -2.1 [-6.0, +1.8] | -2.1 [-6.3, +2.1] | -2.2 [-5.3, +0.8] | 13 / 19 | 0.377 (1) | 0.436 (1) | -0.04 | 0.68 [0.31, 1.46] | -5.6 | not shown |
| pe_core_l14@1 * | 29.58 | 23.119 | -6.7 [-11.3, -2.1] | -6.7 [-12.3, -1.4] | -5.8 [-9.9, -1.9] | 14 / 33 | 0.00794 (0.0318) | 0.0233 (0.0932) | -0.14 | 0.42 [0.21, 0.81] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8, pe_core_l14@4, pe_core_l14@2, pe_core_l14@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@16 | pe_core_l14@8 | +1.4 | [-2.5, +5.3] | 15 / 11 | 0.557 (1) | 0.605 (1) |
| pe_core_l14@16 | pe_core_l14@4 | +1.4 | [-2.1, +4.9] | 12 / 8 | 0.503 (1) | 0.548 (1) |
| pe_core_l14@16 | pe_core_l14@2 | +2.1 | [-2.1, +6.3] | 19 / 13 | 0.377 (1) | 0.436 (1) |
| pe_core_l14@16 | pe_core_l14@1 | +6.7 | [+1.4, +12.3] | 33 / 14 | 0.00794 (0.0794) | 0.0233 (0.233) |
| pe_core_l14@8 | pe_core_l14@4 | +0.0 | [-4.6, +4.6] | 16 / 16 | 1 (1) | 1 (1) |
| pe_core_l14@8 | pe_core_l14@2 | +0.7 | [-4.6, +6.0] | 22 / 20 | 0.878 (1) | 0.903 (1) |
| pe_core_l14@8 | pe_core_l14@1 | +5.3 | [+0.4, +10.6] | 29 / 14 | 0.0315 (0.284) | 0.0531 (0.478) |
| pe_core_l14@4 | pe_core_l14@2 | +0.7 | [-2.5, +3.9] | 10 / 8 | 0.815 (1) | 0.832 (1) |
| pe_core_l14@4 | pe_core_l14@1 | +5.3 | [-0.7, +11.6] | 35 / 20 | 0.0581 (0.465) | 0.114 (0.91) |
| pe_core_l14@2 | pe_core_l14@1 | +4.6 | [-2.1, +11.3] | 38 / 25 | 0.13 (0.909) | 0.22 (1) |

# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_l14@16 (R1 16.17, 21.403 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@8 * | 16.58 | 21.278 | +0.4 [-1.0, +1.8] | +0.4 [-1.2, +2.0] | -0.5 [-1.7, +0.7] | 39 / 34 | 0.64 (0.64) | 0.69 (0.69) | +0.01 | 1.15 [0.71, 1.87] | -0.9 | equivalent |
| pe_core_l14@4 | 12.60 | 21.449 | -3.6 [-5.6, -1.7] | -3.6 [-6.0, -1.2] | -4.3 [-6.2, -2.4] | 49 / 92 | 0.000368 (0.000736) | 0.0031 (0.0062) | -0.10 | 0.53 [0.37, 0.76] | -5.6 | not shown |
| pe_core_l14@1 | 12.02 | 21.696 | -4.1 [-6.1, -2.2] | -4.1 [-6.4, -1.9] | -5.9 [-7.9, -4.0] | 45 / 95 | <1e-4 (<1e-4) | 0.0008 (0.0024) | -0.12 | 0.47 [0.32, 0.68] | -6.1 | not shown |
| pe_core_l14@2 | 10.61 | 21.756 | -5.6 [-7.6, -3.5] | -5.6 [-8.2, -3.0] | -6.8 [-9.0, -4.6] | 49 / 116 | <1e-4 (<1e-4) | 0.0002 (0.0008) | -0.16 | 0.42 [0.30, 0.59] | -7.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@16, pe_core_l14@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@8 | pe_core_l14@16 | +0.4 | [-1.2, +2.0] | 39 / 34 | 0.64 (1) | 0.69 (1) |
| pe_core_l14@8 | pe_core_l14@4 | +4.0 | [+1.7, +6.3] | 94 / 46 | <1e-4 (0.000366) | 0.001 (0.006) |
| pe_core_l14@8 | pe_core_l14@1 | +4.6 | [+2.2, +7.0] | 100 / 45 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_l14@8 | pe_core_l14@2 | +6.0 | [+3.5, +8.5] | 116 / 44 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_l14@16 | pe_core_l14@4 | +3.6 | [+1.2, +6.0] | 92 / 49 | 0.000368 (0.00184) | 0.0031 (0.0155) |
| pe_core_l14@16 | pe_core_l14@1 | +4.1 | [+1.9, +6.4] | 95 / 45 | <1e-4 (0.000201) | 0.0008 (0.0056) |
| pe_core_l14@16 | pe_core_l14@2 | +5.6 | [+3.0, +8.2] | 116 / 49 | <1e-4 (<1e-4) | 0.0002 (0.0016) |
| pe_core_l14@4 | pe_core_l14@1 | +0.6 | [-2.0, +3.2] | 87 / 80 | 0.643 (1) | 0.705 (1) |
| pe_core_l14@4 | pe_core_l14@2 | +2.0 | [+0.7, +3.4] | 39 / 15 | 0.0015 (0.00599) | 0.0068 (0.0272) |
| pe_core_l14@1 | pe_core_l14@2 | +1.4 | [-1.2, +4.1] | 94 / 77 | 0.221 (0.663) | 0.326 (0.978) |

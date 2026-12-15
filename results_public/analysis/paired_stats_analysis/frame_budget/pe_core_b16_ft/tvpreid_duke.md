# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:04+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 37.65, 2.624 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | 35.32 | 3.693 | -2.3 [-4.1, -0.5] | -2.3 [-4.3, -0.3] | -1.7 [-3.1, -0.3] | 48 / 76 | 0.015 (0.015) | 0.0349 (0.0349) | -0.05 | 0.63 [0.43, 0.92] | -4.1 | equivalent |
| pe_core_b16_ft@4 | 33.00 | 3.456 | -4.6 [-7.0, -2.3] | -4.6 [-7.5, -1.8] | -5.3 [-7.4, -3.2] | 75 / 131 | 0.000116 (0.000233) | 0.0027 (0.0054) | -0.10 | 0.57 [0.43, 0.77] | -7.0 | not shown |
| pe_core_b16_ft@2 | 27.69 | 3.27 | -10.0 [-12.6, -7.4] | -10.0 [-13.3, -6.6] | -10.6 [-13.1, -8.2] | 77 / 197 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.21 | 0.39 [0.30, 0.51] | -12.8 | not shown |
| pe_core_b16_ft@1 | 27.28 | 4.344 | -10.4 [-13.0, -7.8] | -10.4 [-13.7, -7.0] | -10.9 [-13.5, -8.3] | 78 / 203 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.22 | 0.38 [0.29, 0.50] | -13.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@16 | pe_core_b16_ft@8 | +2.3 | [+0.3, +4.3] | 76 / 48 | 0.015 (0.045) | 0.0349 (0.105) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +4.6 | [+1.8, +7.5] | 131 / 75 | 0.000116 (0.000465) | 0.0027 (0.0108) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +10.0 | [+6.6, +13.3] | 197 / 77 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +10.4 | [+7.0, +13.7] | 203 / 78 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +2.3 | [-0.2, +5.1] | 106 / 78 | 0.0462 (0.0925) | 0.103 (0.206) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +7.6 | [+4.5, +10.9] | 175 / 83 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +8.0 | [+4.9, +11.2] | 177 / 80 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +5.3 | [+3.5, +7.2] | 85 / 21 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +5.7 | [+2.4, +8.9] | 170 / 101 | <1e-4 (0.000165) | 0.0008 (0.004) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +0.4 | [-3.0, +3.7] | 141 / 136 | 0.81 (0.81) | 0.845 (0.845) |

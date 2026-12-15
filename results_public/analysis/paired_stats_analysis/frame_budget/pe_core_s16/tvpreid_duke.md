# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:27+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_s16@16 (R1 7.46, 4.808 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 5.89 | 4.719 | -1.6 [-2.8, -0.3] | -1.6 [-3.1, -0.1] | -1.8 [-3.0, -0.6] | 21 / 40 | 0.0204 (0.0408) | 0.055 (0.11) | -0.06 | 0.53 [0.29, 0.91] | -2.9 | equivalent |
| pe_core_s16@1 * | 5.72 | 5.139 | -1.7 [-3.3, -0.2] | -1.7 [-3.5, +0.1] | -4.0 [-5.7, -2.2] | 33 / 54 | 0.0314 (0.0408) | 0.0672 (0.11) | -0.07 | 0.61 [0.38, 0.96] | -3.2 | equivalent |
| pe_core_s16@4 | 5.14 | 4.848 | -2.3 [-3.8, -0.8] | -2.3 [-4.2, -0.5] | -3.9 [-5.6, -2.3] | 29 / 57 | 0.00335 (0.0101) | 0.0152 (0.0456) | -0.10 | 0.51 [0.31, 0.81] | -3.8 | equivalent |
| pe_core_s16@2 | 3.65 | 5.303 | -3.8 [-5.4, -2.2] | -3.8 [-5.8, -1.9] | -5.9 [-7.8, -4.1] | 24 / 70 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.17 | 0.34 [0.21, 0.55] | -5.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@16 | pe_core_s16@8 | +1.6 | [+0.1, +3.1] | 40 / 21 | 0.0204 (0.102) | 0.055 (0.275) |
| pe_core_s16@16 | pe_core_s16@1 | +1.7 | [-0.1, +3.5] | 54 / 33 | 0.0314 (0.126) | 0.0672 (0.275) |
| pe_core_s16@16 | pe_core_s16@4 | +2.3 | [+0.5, +4.2] | 57 / 29 | 0.00335 (0.0235) | 0.0152 (0.106) |
| pe_core_s16@16 | pe_core_s16@2 | +3.8 | [+1.9, +5.8] | 70 / 24 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_s16@8 | pe_core_s16@1 | +0.2 | [-1.7, +2.1] | 43 / 41 | 0.913 (1) | 0.931 (1) |
| pe_core_s16@8 | pe_core_s16@4 | +0.7 | [-0.7, +2.2] | 35 / 26 | 0.306 (0.917) | 0.386 (1) |
| pe_core_s16@8 | pe_core_s16@2 | +2.2 | [+0.7, +3.9] | 48 / 21 | 0.00155 (0.0124) | 0.008 (0.064) |
| pe_core_s16@1 | pe_core_s16@4 | +0.6 | [-1.2, +2.4] | 48 / 41 | 0.525 (1) | 0.585 (1) |
| pe_core_s16@1 | pe_core_s16@2 | +2.1 | [+0.3, +3.8] | 54 / 29 | 0.00804 (0.0482) | 0.0266 (0.16) |
| pe_core_s16@4 | pe_core_s16@2 | +1.5 | [+0.6, +2.5] | 23 / 5 | 0.000912 (0.00821) | 0.0019 (0.0171) |

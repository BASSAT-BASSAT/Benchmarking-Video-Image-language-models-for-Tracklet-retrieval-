# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_s16@16 (R1 15.49, 12.057 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 15.49 | 4.875 | +0.0 [-2.5, +2.5] | +0.0 [-3.2, +3.2] | +0.2 [-1.8, +2.2] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -2.5 | equivalent |
| pe_core_s16@4 * | 14.79 | 5.038 | -0.7 [-3.9, +2.5] | -0.7 [-4.6, +3.2] | -1.4 [-4.4, +1.3] | 10 / 12 | 0.832 (1) | 0.864 (1) | -0.02 | 0.83 [0.32, 2.10] | -3.9 | equivalent |
| pe_core_s16@2 * | 12.32 | 5.434 | -3.2 [-6.7, +0.4] | -3.2 [-7.7, +1.1] | -3.3 [-6.8, +0.1] | 10 / 19 | 0.136 (0.408) | 0.229 (0.686) | -0.09 | 0.53 [0.22, 1.19] | -7.0 | not shown |
| pe_core_s16@1 * | 11.62 | 5.818 | -3.9 [-7.7, +0.0] | -3.9 [-8.5, +0.7] | -4.4 [-8.1, -0.7] | 9 / 20 | 0.0614 (0.246) | 0.145 (0.58) | -0.11 | 0.45 [0.18, 1.03] | -7.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4, pe_core_s16@2, pe_core_s16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@8 | pe_core_s16@16 | +0.0 | [-3.2, +3.2] | 7 / 7 | 1 (1) | 1 (1) |
| pe_core_s16@8 | pe_core_s16@4 | +0.7 | [-3.2, +4.6] | 11 / 9 | 0.824 (1) | 0.865 (1) |
| pe_core_s16@8 | pe_core_s16@2 | +3.2 | [-1.1, +7.7] | 17 / 8 | 0.108 (0.754) | 0.209 (1) |
| pe_core_s16@8 | pe_core_s16@1 | +3.9 | [-0.4, +8.1] | 18 / 7 | 0.0433 (0.433) | 0.116 (1) |
| pe_core_s16@16 | pe_core_s16@4 | +0.7 | [-3.2, +4.6] | 12 / 10 | 0.832 (1) | 0.864 (1) |
| pe_core_s16@16 | pe_core_s16@2 | +3.2 | [-1.1, +7.7] | 19 / 10 | 0.136 (0.816) | 0.229 (1) |
| pe_core_s16@16 | pe_core_s16@1 | +3.9 | [-0.7, +8.5] | 20 / 9 | 0.0614 (0.553) | 0.145 (1) |
| pe_core_s16@4 | pe_core_s16@2 | +2.5 | [+0.0, +5.6] | 9 / 2 | 0.0654 (0.553) | 0.148 (1) |
| pe_core_s16@4 | pe_core_s16@1 | +3.2 | [-1.8, +8.1] | 20 / 11 | 0.15 (0.816) | 0.27 (1) |
| pe_core_s16@2 | pe_core_s16@1 | +0.7 | [-4.2, +5.6] | 17 / 15 | 0.86 (1) | 0.888 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:13+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_s16@16 (R1 14.00, 18.122 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 15.33 | 4.867 | +1.3 [-1.3, +4.0] | +1.3 [-1.3, +4.7] | +0.5 [-1.6, +2.9] | 3 / 1 | 0.625 (1) | 0.751 (1) | +0.04 | 3.00 [0.24, 157.49] | -1.3 | equivalent |
| pe_core_s16@4 * | 12.00 | 5.816 | -2.0 [-7.3, +2.7] | -2.0 [-8.7, +4.0] | -2.8 [-7.8, +1.9] | 6 / 9 | 0.607 (1) | 0.684 (1) | -0.06 | 0.67 [0.20, 2.10] | -7.3 | not shown |
| pe_core_s16@2 * | 9.33 | 5.923 | -4.7 [-9.3, +0.0] | -4.7 [-10.0, +0.0] | -5.4 [-10.3, -0.9] | 3 / 10 | 0.0923 (0.277) | 0.141 (0.446) | -0.15 | 0.30 [0.05, 1.17] | -9.3 | not shown |
| pe_core_s16@1 * | 8.00 | 9.828 | -6.0 [-11.3, -1.3] | -6.0 [-12.7, +0.0] | -6.7 [-12.6, -1.3] | 3 / 12 | 0.0352 (0.141) | 0.111 (0.446) | -0.19 | 0.25 [0.05, 0.93] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4, pe_core_s16@2, pe_core_s16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@8 | pe_core_s16@16 | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.751 (1) |
| pe_core_s16@8 | pe_core_s16@4 | +3.3 | [-2.7, +10.0] | 10 / 5 | 0.302 (1) | 0.418 (1) |
| pe_core_s16@8 | pe_core_s16@2 | +6.0 | [+0.7, +12.0] | 11 / 2 | 0.0225 (0.202) | 0.0592 (0.533) |
| pe_core_s16@8 | pe_core_s16@1 | +7.3 | [+2.0, +13.3] | 12 / 1 | 0.00342 (0.0342) | 0.0227 (0.227) |
| pe_core_s16@16 | pe_core_s16@4 | +2.0 | [-4.0, +8.7] | 9 / 6 | 0.607 (1) | 0.684 (1) |
| pe_core_s16@16 | pe_core_s16@2 | +4.7 | [+0.0, +10.0] | 10 / 3 | 0.0923 (0.646) | 0.141 (0.891) |
| pe_core_s16@16 | pe_core_s16@1 | +6.0 | [+0.0, +12.7] | 12 / 3 | 0.0352 (0.281) | 0.111 (0.891) |
| pe_core_s16@4 | pe_core_s16@2 | +2.7 | [+0.7, +5.3] | 4 / 0 | 0.125 (0.75) | 0.12 (0.891) |
| pe_core_s16@4 | pe_core_s16@1 | +4.0 | [-2.7, +10.7] | 10 / 4 | 0.18 (0.898) | 0.328 (1) |
| pe_core_s16@2 | pe_core_s16@1 | +1.3 | [-4.7, +7.3] | 7 / 5 | 0.774 (1) | 0.826 (1) |

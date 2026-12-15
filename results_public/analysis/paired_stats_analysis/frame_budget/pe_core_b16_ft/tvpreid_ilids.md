# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:05+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 39.33, 5.397 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 40.00 | 4.217 | +0.7 [-3.3, +5.3] | +0.7 [-4.7, +6.0] | +0.6 [-2.9, +4.0] | 6 / 5 | 1 (1) | 1 (1) | +0.01 | 1.20 [0.31, 4.97] | -3.3 | equivalent |
| pe_core_b16_ft@4 * | 38.67 | 3.501 | -0.7 [-6.0, +5.3] | -0.7 [-8.0, +6.7] | +0.1 [-4.9, +5.1] | 9 / 10 | 1 (1) | 1 (1) | -0.01 | 0.90 [0.32, 2.46] | -6.7 | not shown |
| pe_core_b16_ft@2 * | 36.00 | 3.853 | -3.3 [-9.3, +2.7] | -3.3 [-10.7, +4.0] | -2.9 [-8.7, +2.8] | 8 / 13 | 0.383 (1) | 0.495 (1) | -0.07 | 0.62 [0.22, 1.60] | -9.3 | not shown |
| pe_core_b16_ft@1 * | 30.67 | 5.519 | -8.7 [-15.3, -2.0] | -8.7 [-16.7, -0.7] | -6.2 [-11.4, -1.2] | 6 / 19 | 0.0146 (0.0585) | 0.0446 (0.178) | -0.18 | 0.32 [0.10, 0.82] | -15.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8, pe_core_b16_ft@4, pe_core_b16_ft@2, pe_core_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +1.3 | [-4.7, +8.0] | 9 / 7 | 0.804 (1) | 0.846 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +4.0 | [-2.7, +10.7] | 12 / 6 | 0.238 (1) | 0.364 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +9.3 | [+2.0, +16.7] | 19 / 5 | 0.00661 (0.0661) | 0.0241 (0.241) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +3.3 | [-4.0, +10.7] | 13 / 8 | 0.383 (1) | 0.495 (1) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +8.7 | [+0.7, +16.7] | 19 / 6 | 0.0146 (0.132) | 0.0446 (0.401) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +2.7 | [-0.7, +6.0] | 5 / 1 | 0.219 (1) | 0.22 (1) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +8.0 | [-0.7, +16.7] | 22 / 10 | 0.0501 (0.401) | 0.113 (0.902) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +5.3 | [-2.7, +14.0] | 18 / 10 | 0.185 (1) | 0.288 (1) |

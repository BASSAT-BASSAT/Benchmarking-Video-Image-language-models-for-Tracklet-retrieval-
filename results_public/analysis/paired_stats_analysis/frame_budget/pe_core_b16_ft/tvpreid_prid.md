# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:50+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 56.34, 4.562 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 56.69 | 3.447 | +0.4 [-2.8, +3.5] | +0.4 [-3.5, +4.2] | +0.9 [-1.5, +3.2] | 11 / 10 | 1 (1) | 1 (1) | +0.01 | 1.10 [0.42, 2.89] | -2.8 | equivalent |
| pe_core_b16_ft@4 * | 54.93 | 3.65 | -1.4 [-5.3, +2.5] | -1.4 [-6.3, +3.5] | -0.9 [-4.1, +2.2] | 14 / 18 | 0.597 (1) | 0.679 (1) | -0.03 | 0.78 [0.36, 1.66] | -5.3 | not shown |
| pe_core_b16_ft@2 * | 53.17 | 3.211 | -3.2 [-7.7, +1.4] | -3.2 [-9.2, +2.8] | -2.5 [-6.7, +1.4] | 19 / 28 | 0.243 (0.729) | 0.364 (1) | -0.06 | 0.68 [0.36, 1.26] | -8.1 | not shown |
| pe_core_b16_ft@1 * | 48.94 | 3.897 | -7.4 [-12.7, -2.1] | -7.4 [-14.4, -0.4] | -6.3 [-11.2, -1.6] | 21 / 42 | 0.0111 (0.0446) | 0.0546 (0.218) | -0.15 | 0.50 [0.28, 0.86] | -13.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8, pe_core_b16_ft@4, pe_core_b16_ft@2, pe_core_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +1.8 | [-3.2, +6.7] | 19 / 14 | 0.487 (1) | 0.588 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +3.5 | [-2.1, +9.2] | 26 / 16 | 0.164 (1) | 0.266 (1) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +7.7 | [+0.7, +14.8] | 43 / 21 | 0.00815 (0.0815) | 0.0428 (0.428) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +1.4 | [-3.5, +6.3] | 18 / 14 | 0.597 (1) | 0.679 (1) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +3.2 | [-2.8, +9.2] | 28 / 19 | 0.243 (1) | 0.364 (1) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +7.4 | [+0.4, +14.4] | 42 / 21 | 0.0111 (0.1) | 0.0546 (0.491) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +1.8 | [-1.4, +4.9] | 10 / 5 | 0.302 (1) | 0.391 (1) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +6.0 | [-1.1, +13.4] | 43 / 26 | 0.0533 (0.426) | 0.135 (1) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +4.2 | [-3.2, +11.6] | 42 / 30 | 0.195 (1) | 0.306 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:25+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 40.00, 4.217 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@diverse_4 * | 40.00 | 3.834 | +0.0 [-4.7, +4.7] | +0.0 [-5.3, +4.7] | -0.8 [-4.5, +2.8] | 6 / 6 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.27, 3.74] | -4.0 | equivalent |
| pe_core_b16_ft@uniform_16 * | 39.33 | 5.397 | -0.7 [-5.3, +3.3] | -0.7 [-6.0, +4.7] | -0.6 [-4.0, +2.9] | 5 / 6 | 1 (1) | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -4.7 | equivalent |
| pe_core_b16_ft@uniform_4 * | 38.67 | 3.501 | -1.3 [-6.7, +4.0] | -1.3 [-8.0, +4.7] | -0.5 [-4.9, +3.6] | 7 / 9 | 0.804 (1) | 0.846 (1) | -0.03 | 0.78 [0.25, 2.35] | -6.7 | not shown |
| pe_core_b16_ft@diverse_8 * | 37.33 | 3.724 | -2.7 [-7.3, +2.0] | -2.7 [-8.0, +2.0] | -1.3 [-5.0, +2.2] | 4 / 8 | 0.388 (1) | 0.429 (1) | -0.05 | 0.50 [0.11, 1.87] | -6.7 | not shown |
| pe_core_b16_ft@diverse_16 * | 37.33 | 3.562 | -2.7 [-7.3, +2.0] | -2.7 [-8.0, +2.0] | -1.4 [-4.8, +1.9] | 4 / 8 | 0.388 (1) | 0.43 (1) | -0.05 | 0.50 [0.11, 1.87] | -6.7 | not shown |
| pe_core_b16_ft@quality_16 * | 37.33 | 3.537 | -2.7 [-7.3, +2.0] | -2.7 [-8.0, +2.7] | -2.6 [-6.6, +1.3] | 5 / 9 | 0.424 (1) | 0.459 (1) | -0.05 | 0.56 [0.15, 1.85] | -7.3 | not shown |
| pe_core_b16_ft@quality_8 * | 37.33 | 3.673 | -2.7 [-7.3, +2.0] | -2.7 [-8.0, +2.7] | -3.1 [-7.1, +0.8] | 5 / 9 | 0.424 (1) | 0.494 (1) | -0.05 | 0.56 [0.15, 1.85] | -7.3 | not shown |
| pe_core_b16_ft@quality_4 * | 35.33 | 4.054 | -4.7 [-10.0, +0.0] | -4.7 [-10.7, +1.3] | -4.2 [-8.3, -0.4] | 4 / 11 | 0.118 (0.948) | 0.191 (1) | -0.10 | 0.36 [0.08, 1.23] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@diverse_4, pe_core_b16_ft@uniform_16, pe_core_b16_ft@uniform_4, pe_core_b16_ft@diverse_8, pe_core_b16_ft@diverse_16, pe_core_b16_ft@quality_16, pe_core_b16_ft@quality_8, pe_core_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_4 | +0.0 | [-4.7, +5.3] | 6 / 6 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_4 | +1.3 | [-4.7, +8.0] | 9 / 7 | 0.804 (1) | 0.846 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_8 | +2.7 | [-2.0, +8.0] | 8 / 4 | 0.388 (1) | 0.429 (1) |
| pe_core_b16_ft@diverse_4 | pe_core_b16_ft@uniform_16 | +0.7 | [-5.3, +6.7] | 8 / 7 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_4 | pe_core_b16_ft@uniform_4 | +1.3 | [-4.7, +8.0] | 9 / 7 | 0.804 (1) | 0.841 (1) |
| pe_core_b16_ft@diverse_4 | pe_core_b16_ft@diverse_8 | +2.7 | [-2.7, +8.0] | 8 / 4 | 0.388 (1) | 0.47 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@uniform_4 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_8 | +2.0 | [-2.7, +6.7] | 6 / 3 | 0.508 (1) | 0.592 (1) |
| pe_core_b16_ft@uniform_4 | pe_core_b16_ft@diverse_8 | +1.3 | [-6.0, +8.7] | 11 / 9 | 0.824 (1) | 0.872 (1) |

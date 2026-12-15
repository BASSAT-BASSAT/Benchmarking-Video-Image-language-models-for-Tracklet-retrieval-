# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:30:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 56.69, 3.447 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@diverse_16 * | 56.34 | 3.379 | -0.4 [-3.9, +3.2] | -0.4 [-4.6, +3.9] | -0.5 [-2.9, +1.9] | 12 / 13 | 1 (1) | 1 (1) | -0.01 | 0.92 [0.38, 2.19] | -3.9 | equivalent |
| pe_core_b16_ft@uniform_16 * | 56.34 | 4.562 | -0.4 [-3.5, +2.8] | -0.4 [-4.2, +3.5] | -0.9 [-3.2, +1.5] | 10 / 11 | 1 (1) | 1 (1) | -0.01 | 0.91 [0.35, 2.36] | -3.5 | equivalent |
| pe_core_b16_ft@diverse_8 * | 55.63 | 3.329 | -1.1 [-4.2, +2.1] | -1.1 [-5.3, +3.2] | -0.9 [-3.3, +1.4] | 10 / 13 | 0.678 (1) | 0.74 (1) | -0.02 | 0.77 [0.30, 1.90] | -4.6 | equivalent |
| pe_core_b16_ft@quality_16 * | 54.93 | 3.456 | -1.8 [-4.9, +1.4] | -1.8 [-5.6, +2.1] | -1.0 [-3.3, +1.4] | 9 / 14 | 0.405 (1) | 0.494 (1) | -0.04 | 0.64 [0.25, 1.59] | -4.9 | equivalent |
| pe_core_b16_ft@uniform_4 * | 54.93 | 3.65 | -1.8 [-5.6, +2.1] | -1.8 [-6.7, +3.2] | -1.8 [-4.9, +1.3] | 14 / 19 | 0.487 (1) | 0.588 (1) | -0.04 | 0.74 [0.34, 1.55] | -6.0 | not shown |
| pe_core_b16_ft@quality_8 * | 53.87 | 3.586 | -2.8 [-6.7, +1.1] | -2.8 [-7.7, +2.1] | -1.9 [-4.8, +1.0] | 13 / 21 | 0.229 (1) | 0.323 (1) | -0.06 | 0.62 [0.28, 1.30] | -7.0 | not shown |
| pe_core_b16_ft@diverse_4 * | 52.82 | 3.797 | -3.9 [-8.1, +0.4] | -3.9 [-9.2, +1.4] | -2.9 [-6.2, +0.3] | 13 / 24 | 0.0989 (0.692) | 0.188 (1) | -0.08 | 0.54 [0.25, 1.11] | -8.1 | not shown |
| pe_core_b16_ft@quality_4 * | 49.65 | 3.917 | -7.0 [-11.6, -2.8] | -7.0 [-12.7, -1.8] | -5.7 [-9.6, -2.2] | 11 / 31 | 0.00289 (0.0231) | 0.0185 (0.148) | -0.14 | 0.35 [0.16, 0.73] | -12.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@diverse_16, pe_core_b16_ft@uniform_16, pe_core_b16_ft@diverse_8, pe_core_b16_ft@quality_16, pe_core_b16_ft@uniform_4, pe_core_b16_ft@quality_8, pe_core_b16_ft@diverse_4, pe_core_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_16 | +0.4 | [-3.9, +4.6] | 13 / 12 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_8 | +1.1 | [-3.2, +5.3] | 13 / 10 | 0.678 (1) | 0.74 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_16 | +1.8 | [-2.1, +5.6] | 14 / 9 | 0.405 (1) | 0.494 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@uniform_16 | +0.0 | [-2.1, +2.1] | 4 / 4 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@diverse_8 | +0.7 | [-2.8, +4.2] | 10 / 8 | 0.815 (1) | 0.84 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@quality_16 | +1.4 | [-2.1, +5.3] | 11 / 7 | 0.481 (1) | 0.576 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_8 | +0.7 | [-3.2, +4.6] | 12 / 10 | 0.832 (1) | 0.871 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_16 | +1.4 | [-1.8, +4.9] | 10 / 6 | 0.454 (1) | 0.55 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@quality_16 | +0.7 | [-3.5, +5.3] | 14 / 12 | 0.845 (1) | 0.865 (1) |

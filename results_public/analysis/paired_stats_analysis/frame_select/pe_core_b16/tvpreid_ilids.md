# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:06+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16@uniform_8 (R1 23.33, 3.57 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@diverse_16 * | 22.00 | 2.965 | -1.3 [-5.3, +2.7] | -1.3 [-7.3, +4.0] | +0.6 [-3.1, +4.1] | 4 / 6 | 0.754 (0.754) | 0.807 (1) | -0.03 | 0.67 [0.14, 2.81] | -6.0 | not shown |
| pe_core_b16@diverse_8 * | 21.33 | 3.714 | -2.0 [-4.7, +0.0] | -2.0 [-4.7, +0.0] | -0.0 [-1.8, +1.6] | 0 / 3 | 0.25 (0.75) | 0.254 (1) | -0.05 | 0.14 [0.00, 2.42] | -4.0 | equivalent |
| pe_core_b16@uniform_4 * | 20.67 | 3.859 | -2.7 [-6.7, +0.7] | -2.7 [-7.3, +1.3] | -1.5 [-5.2, +2.1] | 2 / 6 | 0.289 (0.75) | 0.406 (1) | -0.06 | 0.33 [0.03, 1.86] | -6.7 | not shown |
| pe_core_b16@uniform_16 * | 19.33 | 16.45 | -4.0 [-8.7, +0.7] | -4.0 [-10.7, +2.0] | -1.7 [-6.0, +2.4] | 4 / 10 | 0.18 (0.73) | 0.323 (1) | -0.10 | 0.40 [0.09, 1.39] | -9.3 | not shown |
| pe_core_b16@diverse_4 * | 19.33 | 3.847 | -4.0 [-8.7, +0.7] | -4.0 [-10.0, +1.3] | -2.3 [-6.8, +2.4] | 3 / 9 | 0.146 (0.73) | 0.276 (1) | -0.10 | 0.33 [0.06, 1.34] | -8.7 | not shown |
| pe_core_b16@quality_16 * | 18.67 | 3.201 | -4.7 [-8.7, -1.3] | -4.7 [-10.0, +0.0] | -2.9 [-6.1, +0.2] | 1 / 8 | 0.0391 (0.234) | 0.126 (0.759) | -0.11 | 0.12 [0.00, 0.93] | -9.3 | not shown |
| pe_core_b16@quality_8 * | 16.67 | 3.65 | -6.7 [-12.7, -1.3] | -6.7 [-14.0, +0.0] | -4.4 [-9.6, +0.9] | 4 / 14 | 0.0309 (0.216) | 0.1 (0.701) | -0.17 | 0.29 [0.07, 0.91] | -12.7 | not shown |
| pe_core_b16@quality_4 * | 16.00 | 4.076 | -7.3 [-12.7, -2.0] | -7.3 [-14.0, -1.3] | -5.1 [-10.1, -0.1] | 4 / 15 | 0.0192 (0.154) | 0.052 (0.416) | -0.19 | 0.27 [0.06, 0.84] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@uniform_8, pe_core_b16@diverse_16, pe_core_b16@diverse_8, pe_core_b16@uniform_4, pe_core_b16@uniform_16, pe_core_b16@diverse_4, pe_core_b16@quality_16, pe_core_b16@quality_8, pe_core_b16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@uniform_8 | pe_core_b16@diverse_16 | +1.3 | [-4.0, +7.3] | 6 / 4 | 0.754 (1) | 0.807 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@diverse_8 | +2.0 | [+0.0, +4.7] | 3 / 0 | 0.25 (1) | 0.254 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@uniform_4 | +2.7 | [-1.3, +7.3] | 6 / 2 | 0.289 (1) | 0.406 (1) |
| pe_core_b16@uniform_8 | pe_core_b16@uniform_16 | +4.0 | [-2.0, +10.7] | 10 / 4 | 0.18 (1) | 0.323 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@diverse_8 | +0.7 | [-4.0, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_4 | +1.3 | [-6.0, +8.7] | 10 / 8 | 0.815 (1) | 0.859 (1) |
| pe_core_b16@diverse_16 | pe_core_b16@uniform_16 | +2.7 | [-1.3, +6.7] | 6 / 2 | 0.289 (1) | 0.356 (1) |
| pe_core_b16@diverse_8 | pe_core_b16@uniform_4 | +0.7 | [-3.3, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| pe_core_b16@diverse_8 | pe_core_b16@uniform_16 | +2.0 | [-3.3, +8.0] | 8 / 5 | 0.581 (1) | 0.66 (1) |
| pe_core_b16@uniform_4 | pe_core_b16@uniform_16 | +1.3 | [-6.0, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |

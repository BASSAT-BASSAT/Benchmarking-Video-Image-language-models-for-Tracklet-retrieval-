# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16@16 (R1 1.54, 6.156 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 2.42 | 3.241 | +0.9 [+0.2, +1.8] | +1.0 [+0.2, +1.9] | 4 / 0 | 0.125 (0.5) | +0.06 | 9.00 [0.66, inf] | +0.2 | equivalent |
| pe_core_b16@4 * | 1.10 | 12.272 | -0.4 [-1.5, +0.7] | -0.8 [-2.0, +0.3] | 2 / 4 | 0.688 (0.688) | -0.04 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| pe_core_b16@2 * | 0.44 | 19.366 | -1.1 [-2.2, +0.0] | -1.7 [-3.0, -0.5] | 1 / 6 | 0.125 (0.5) | -0.12 | 0.17 [0.00, 1.37] | -2.2 | equivalent |
| pe_core_b16@1 * | 0.44 | 12.66 | -1.1 [-2.4, +0.2] | -1.7 [-3.1, -0.4] | 2 / 7 | 0.18 (0.5) | -0.12 | 0.29 [0.03, 1.50] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8, pe_core_b16@4, pe_core_b16@2, pe_core_b16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@8 | pe_core_b16@16 | +0.9 | - | 4 / 0 | 0.125 (0.875) | - (-) |
| pe_core_b16@8 | pe_core_b16@4 | +1.3 | - | 8 / 2 | 0.109 (0.875) | - (-) |
| pe_core_b16@8 | pe_core_b16@2 | +2.0 | - | 10 / 1 | 0.0117 (0.117) | - (-) |
| pe_core_b16@8 | pe_core_b16@1 | +2.0 | - | 11 / 2 | 0.0225 (0.202) | - (-) |
| pe_core_b16@16 | pe_core_b16@4 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| pe_core_b16@16 | pe_core_b16@2 | +1.1 | - | 6 / 1 | 0.125 (0.875) | - (-) |
| pe_core_b16@16 | pe_core_b16@1 | +1.1 | - | 7 / 2 | 0.18 (0.898) | - (-) |
| pe_core_b16@4 | pe_core_b16@2 | +0.7 | - | 3 / 0 | 0.25 (1) | - (-) |
| pe_core_b16@4 | pe_core_b16@1 | +0.7 | - | 5 / 2 | 0.453 (1) | - (-) |
| pe_core_b16@2 | pe_core_b16@1 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |

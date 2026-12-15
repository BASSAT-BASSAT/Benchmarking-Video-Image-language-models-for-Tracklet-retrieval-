# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:58+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 2.20, 3.133 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 2.42 | 3.34 | +0.2 [-0.9, +1.3] | +0.0 [-1.0, +1.0] | 4 / 3 | 1 (1) | +0.01 | 1.33 [0.23, 9.10] | -0.7 | equivalent |
| pe_core_b16_ft@4 * | 1.76 | 4.789 | -0.4 [-1.8, +0.7] | -1.3 [-2.6, -0.2] | 3 / 5 | 0.727 (1) | -0.03 | 0.60 [0.09, 3.08] | -1.5 | equivalent |
| pe_core_b16_ft@2 * | 0.88 | 5.197 | -1.3 [-2.6, -0.2] | -2.4 [-3.8, -1.2] | 1 / 7 | 0.0703 (0.211) | -0.11 | 0.14 [0.00, 1.11] | -2.4 | equivalent |
| pe_core_b16_ft@1 * | 0.66 | 9.96 | -1.5 [-2.9, -0.4] | -2.5 [-4.0, -1.1] | 1 / 8 | 0.0391 (0.156) | -0.14 | 0.12 [0.00, 0.93] | -2.6 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8, pe_core_b16_ft@4, pe_core_b16_ft@2, pe_core_b16_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +1.5 | - | 8 / 1 | 0.0391 (0.352) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +1.8 | - | 9 / 1 | 0.0215 (0.215) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +1.3 | - | 7 / 1 | 0.0703 (0.492) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +1.5 | - | 8 / 1 | 0.0391 (0.352) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +0.9 | - | 4 / 0 | 0.125 (0.75) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +1.1 | - | 7 / 2 | 0.18 (0.898) | - (-) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |

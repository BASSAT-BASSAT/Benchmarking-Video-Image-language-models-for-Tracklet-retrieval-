# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_s16@16 (R1 1.32, 8.224 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 1.54 | 4.888 | +0.2 [+0.0, +0.7] | +0.4 [-0.1, +1.0] | 1 / 0 | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| pe_core_s16@4 * | 1.32 | 13.642 | +0.0 [-1.3, +1.1] | +0.1 [-1.1, +1.2] | 4 / 4 | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -1.1 | equivalent |
| pe_core_s16@2 * | 0.88 | 23.205 | -0.4 [-1.8, +0.7] | -0.6 [-1.8, +0.5] | 3 / 5 | 0.727 (1) | -0.04 | 0.60 [0.09, 3.08] | -1.5 | equivalent |
| pe_core_s16@1 * | 0.88 | 10.706 | -0.4 [-1.8, +0.7] | -1.0 [-2.2, +0.1] | 3 / 5 | 0.727 (1) | -0.04 | 0.60 [0.09, 3.08] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4, pe_core_s16@2, pe_core_s16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@8 | pe_core_s16@4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| pe_core_s16@8 | pe_core_s16@16 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| pe_core_s16@8 | pe_core_s16@2 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| pe_core_s16@8 | pe_core_s16@1 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| pe_core_s16@4 | pe_core_s16@16 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |
| pe_core_s16@4 | pe_core_s16@2 | +0.4 | - | 2 / 0 | 0.5 (1) | - (-) |
| pe_core_s16@4 | pe_core_s16@1 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| pe_core_s16@16 | pe_core_s16@2 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_s16@16 | pe_core_s16@1 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_s16@2 | pe_core_s16@1 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |

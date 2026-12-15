# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 1.98, 3.065 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 1.76 | 3.932 | -0.2 [-0.7, +0.0] | -0.1 [-0.5, +0.3] | 0 / 1 | 1 (1) | -0.02 | 0.33 [0.00, 39.00] | -0.7 | equivalent |
| mobileclip2_b_ft@4 * | 1.32 | 4.992 | -0.7 [-2.2, +0.7] | -1.1 [-2.4, +0.1] | 4 / 7 | 0.549 (1) | -0.05 | 0.57 [0.12, 2.25] | -2.0 | equivalent |
| mobileclip2_b_ft@2 * | 1.10 | 6.435 | -0.9 [-2.2, +0.4] | -1.7 [-3.1, -0.5] | 3 / 7 | 0.344 (1) | -0.07 | 0.43 [0.07, 1.88] | -2.0 | equivalent |
| mobileclip2_b_ft@1 * | 1.10 | 8.992 | -0.9 [-2.4, +0.7] | -1.7 [-3.3, -0.3] | 4 / 8 | 0.388 (1) | -0.07 | 0.50 [0.11, 1.87] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8, mobileclip2_b_ft@4, mobileclip2_b_ft@2, mobileclip2_b_ft@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@16 | mobileclip2_b_ft@8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +0.9 | - | 8 / 4 | 0.388 (1) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +0.4 | - | 6 / 4 | 0.754 (1) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |

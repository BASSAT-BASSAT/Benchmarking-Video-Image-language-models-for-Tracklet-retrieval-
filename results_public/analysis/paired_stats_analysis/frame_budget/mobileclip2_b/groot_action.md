# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:24+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 1.54, 4.374 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 1.98 | 2.758 | +0.4 [-0.7, +1.5] | +0.1 [-0.6, +0.8] | 4 / 2 | 0.688 (1) | +0.03 | 2.00 [0.29, 22.11] | -0.4 | equivalent |
| mobileclip2_b@4 * | 0.66 | 7.366 | -0.9 [-2.2, +0.2] | -1.2 [-2.3, -0.2] | 2 / 6 | 0.289 (1) | -0.09 | 0.33 [0.03, 1.86] | -2.0 | equivalent |
| mobileclip2_b@1 * | 0.66 | 8.683 | -0.9 [-2.2, +0.2] | -1.3 [-2.7, +0.0] | 2 / 6 | 0.289 (1) | -0.09 | 0.33 [0.03, 1.86] | -2.0 | equivalent |
| mobileclip2_b@2 * | 0.66 | 12.472 | -0.9 [-2.2, +0.2] | -1.5 [-2.8, -0.3] | 2 / 6 | 0.289 (1) | -0.09 | 0.33 [0.03, 1.86] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8, mobileclip2_b@4, mobileclip2_b@1, mobileclip2_b@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@8 | mobileclip2_b@16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@4 | +1.3 | - | 7 / 1 | 0.0703 (0.703) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@1 | +1.3 | - | 8 / 2 | 0.109 (0.984) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@2 | +1.3 | - | 8 / 2 | 0.109 (0.984) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@4 | +0.9 | - | 6 / 2 | 0.289 (1) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@1 | +0.9 | - | 6 / 2 | 0.289 (1) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@2 | +0.9 | - | 6 / 2 | 0.289 (1) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@1 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@2 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| mobileclip2_b@1 | mobileclip2_b@2 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |

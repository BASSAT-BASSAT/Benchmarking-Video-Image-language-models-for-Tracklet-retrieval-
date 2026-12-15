# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:07+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 21.80, 4.374 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 * | 20.06 | 2.758 | -1.7 [-4.7, +1.2] | -1.9 [-3.9, +0.0] | 11 / 17 | 0.345 (0.345) | -0.04 | 0.65 [0.27, 1.46] | -4.4 | equivalent |
| mobileclip2_b@4 | 12.21 | 7.366 | -9.6 [-13.4, -5.8] | -10.5 [-13.5, -7.5] | 7 / 40 | <1e-4 (<1e-4) | -0.26 | 0.17 [0.07, 0.39] | -12.8 | not shown |
| mobileclip2_b@2 | 9.88 | 12.472 | -11.9 [-16.3, -7.8] | -14.3 [-17.9, -10.8] | 9 / 50 | <1e-4 (<1e-4) | -0.33 | 0.18 [0.08, 0.37] | -15.4 | not shown |
| mobileclip2_b@1 | 8.72 | 8.683 | -13.1 [-18.0, -8.4] | -14.7 [-18.8, -10.6] | 16 / 61 | <1e-4 (<1e-4) | -0.37 | 0.26 [0.14, 0.46] | -17.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16, mobileclip2_b@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@16 | mobileclip2_b@8 | +1.7 | - | 17 / 11 | 0.345 (0.69) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@4 | +9.6 | - | 40 / 7 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@2 | +11.9 | - | 50 / 9 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@1 | +13.1 | - | 61 / 16 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@4 | +7.8 | - | 29 / 2 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@2 | +10.2 | - | 40 / 5 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@1 | +11.3 | - | 52 / 13 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@2 | +2.3 | - | 12 / 4 | 0.0768 (0.307) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@1 | +3.5 | - | 30 / 18 | 0.111 (0.334) | - (-) |
| mobileclip2_b@2 | mobileclip2_b@1 | +1.2 | - | 22 / 18 | 0.636 (0.69) | - (-) |

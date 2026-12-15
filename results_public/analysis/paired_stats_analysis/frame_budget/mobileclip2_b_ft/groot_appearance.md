# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 28.78, 3.065 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 26.16 | 3.932 | -2.6 [-5.5, +0.3] | -2.4 [-4.2, -0.7] | 8 / 17 | 0.108 (0.108) | -0.06 | 0.47 [0.18, 1.15] | -4.9 | equivalent |
| mobileclip2_b_ft@4 | 19.77 | 4.992 | -9.0 [-12.8, -5.2] | -10.8 [-13.9, -7.8] | 7 / 38 | <1e-4 (<1e-4) | -0.21 | 0.18 [0.07, 0.42] | -12.2 | not shown |
| mobileclip2_b_ft@1 | 16.57 | 8.992 | -12.2 [-16.9, -7.6] | -16.5 [-20.5, -12.5] | 16 / 58 | <1e-4 (<1e-4) | -0.29 | 0.28 [0.15, 0.49] | -16.3 | not shown |
| mobileclip2_b_ft@2 | 13.37 | 6.435 | -15.4 [-19.8, -11.0] | -17.4 [-21.2, -13.7] | 6 / 59 | <1e-4 (<1e-4) | -0.38 | 0.10 [0.04, 0.23] | -18.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@16 | mobileclip2_b_ft@8 | +2.6 | - | 17 / 8 | 0.108 (0.323) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +9.0 | - | 38 / 7 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +12.2 | - | 58 / 16 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +15.4 | - | 59 / 6 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +6.4 | - | 34 / 12 | 0.00164 (0.00657) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +9.6 | - | 47 / 14 | <1e-4 (0.000163) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +12.8 | - | 54 / 10 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +3.2 | - | 35 / 24 | 0.193 (0.37) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +6.4 | - | 26 / 4 | <1e-4 (0.000297) | - (-) |
| mobileclip2_b_ft@1 | mobileclip2_b_ft@2 | +3.2 | - | 34 / 23 | 0.185 (0.37) | - (-) |

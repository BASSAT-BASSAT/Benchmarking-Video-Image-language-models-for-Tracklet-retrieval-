# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:19+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 30.52, 3.065 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 30.81 | 3.932 | +0.3 [-2.0, +2.9] | +0.1 [-1.7, +1.9] | 10 / 9 | 1 (1) | +0.01 | 1.11 [0.41, 3.09] | -1.7 | equivalent |
| mobileclip2_b_ft@4 | 19.77 | 4.992 | -10.8 [-14.8, -7.0] | -11.4 [-14.7, -8.2] | 7 / 44 | <1e-4 (<1e-4) | -0.25 | 0.16 [0.06, 0.36] | -14.0 | not shown |
| mobileclip2_b_ft@2 | 15.70 | 6.435 | -14.8 [-19.2, -10.5] | -16.6 [-20.4, -12.9] | 8 / 59 | <1e-4 (<1e-4) | -0.36 | 0.14 [0.06, 0.28] | -18.6 | not shown |
| mobileclip2_b_ft@1 | 15.12 | 8.992 | -15.4 [-20.1, -10.8] | -17.9 [-22.0, -13.9] | 12 / 65 | <1e-4 (<1e-4) | -0.37 | 0.18 [0.09, 0.34] | -19.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 | mobileclip2_b_ft@16 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +11.0 | - | 43 / 5 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +15.1 | - | 59 / 7 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +15.7 | - | 69 / 15 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +10.8 | - | 44 / 7 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +14.8 | - | 59 / 8 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +15.4 | - | 65 / 12 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +4.1 | - | 18 / 4 | 0.00434 (0.0174) | - (-) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +4.7 | - | 43 / 27 | 0.0722 (0.217) | - (-) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +0.6 | - | 32 / 30 | 0.899 (1) | - (-) |

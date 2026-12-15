# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:44+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2_b16@16 (R1 22.67, 4.909 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 | 19.19 | 2.917 | -3.5 [-6.1, -0.9] | -3.6 [-5.4, -1.9] | 5 / 17 | 0.0169 (0.0169) | -0.09 | 0.29 [0.08, 0.83] | -5.8 | not shown |
| siglip2_b16@4 | 14.53 | 9.757 | -8.1 [-11.9, -4.7] | -10.5 [-13.6, -7.5] | 9 / 37 | <1e-4 (<1e-4) | -0.21 | 0.24 [0.10, 0.51] | -11.3 | not shown |
| siglip2_b16@1 | 10.47 | 6.579 | -12.2 [-17.2, -7.3] | -15.9 [-20.2, -11.7] | 18 / 60 | <1e-4 (<1e-4) | -0.33 | 0.30 [0.17, 0.52] | -16.3 | not shown |
| siglip2_b16@2 | 9.30 | 16.717 | -13.4 [-17.7, -9.3] | -16.4 [-20.1, -12.9] | 8 / 54 | <1e-4 (<1e-4) | -0.37 | 0.15 [0.06, 0.31] | -16.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@16 | siglip2_b16@8 | +3.5 | - | 17 / 5 | 0.0169 (0.0507) | - (-) |
| siglip2_b16@16 | siglip2_b16@4 | +8.1 | - | 37 / 9 | <1e-4 (0.000284) | - (-) |
| siglip2_b16@16 | siglip2_b16@1 | +12.2 | - | 60 / 18 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@16 | siglip2_b16@2 | +13.4 | - | 54 / 8 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@8 | siglip2_b16@4 | +4.7 | - | 26 / 10 | 0.0113 (0.0453) | - (-) |
| siglip2_b16@8 | siglip2_b16@1 | +8.7 | - | 46 / 16 | 0.000176 (0.00106) | - (-) |
| siglip2_b16@8 | siglip2_b16@2 | +9.9 | - | 42 / 8 | <1e-4 (<1e-4) | - (-) |
| siglip2_b16@4 | siglip2_b16@1 | +4.1 | - | 32 / 18 | 0.0649 (0.13) | - (-) |
| siglip2_b16@4 | siglip2_b16@2 | +5.2 | - | 21 / 3 | 0.000277 (0.00139) | - (-) |
| siglip2_b16@1 | siglip2_b16@2 | +1.2 | - | 26 / 22 | 0.665 (0.665) | - (-) |

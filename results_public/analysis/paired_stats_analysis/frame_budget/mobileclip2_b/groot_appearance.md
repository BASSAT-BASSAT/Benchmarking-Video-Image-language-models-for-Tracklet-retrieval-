# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:25+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b@16 (R1 22.09, 4.374 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@8 | 18.02 | 2.758 | -4.1 [-6.4, -1.7] | -2.6 [-4.2, -1.0] | 2 / 16 | 0.00131 (0.00131) | -0.10 | 0.12 [0.01, 0.53] | -6.1 | not shown |
| mobileclip2_b@4 | 12.50 | 7.366 | -9.6 [-13.7, -5.5] | -10.4 [-13.6, -7.2] | 9 / 42 | <1e-4 (<1e-4) | -0.26 | 0.21 [0.09, 0.45] | -12.8 | not shown |
| mobileclip2_b@2 | 10.47 | 12.472 | -11.6 [-16.0, -7.3] | -14.5 [-18.2, -10.8] | 10 / 50 | <1e-4 (<1e-4) | -0.32 | 0.20 [0.09, 0.40] | -15.1 | not shown |
| mobileclip2_b@1 | 9.59 | 8.683 | -12.5 [-17.2, -7.8] | -14.7 [-18.7, -10.7] | 14 / 57 | <1e-4 (<1e-4) | -0.35 | 0.25 [0.13, 0.45] | -16.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@16 | mobileclip2_b@8 | +4.1 | - | 16 / 2 | 0.00131 (0.00656) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@4 | +9.6 | - | 42 / 9 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@2 | +11.6 | - | 50 / 10 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@16 | mobileclip2_b@1 | +12.5 | - | 57 / 14 | <1e-4 (<1e-4) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@4 | +5.5 | - | 28 / 9 | 0.00256 (0.0103) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@2 | +7.6 | - | 35 / 9 | 0.000106 (0.000742) | - (-) |
| mobileclip2_b@8 | mobileclip2_b@1 | +8.4 | - | 45 / 16 | 0.000264 (0.00159) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@2 | +2.0 | - | 10 / 3 | 0.0923 (0.277) | - (-) |
| mobileclip2_b@4 | mobileclip2_b@1 | +2.9 | - | 33 / 23 | 0.229 (0.458) | - (-) |
| mobileclip2_b@2 | mobileclip2_b@1 | +0.9 | - | 27 / 24 | 0.78 (0.78) | - (-) |

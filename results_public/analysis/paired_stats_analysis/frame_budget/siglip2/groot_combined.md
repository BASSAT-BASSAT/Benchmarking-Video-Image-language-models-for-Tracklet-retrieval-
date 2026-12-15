# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:19+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference siglip2@16 (R1 28.20, 56.499 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 26.45 | 53.525 | -1.7 [-4.9, +1.2] | -1.9 [-4.0, +0.0] | 12 / 18 | 0.362 (0.362) | -0.04 | 0.67 [0.29, 1.46] | -4.4 | equivalent |
| siglip2@4 | 20.93 | 53.849 | -7.3 [-11.9, -2.6] | -9.5 [-13.1, -5.9] | 21 / 46 | 0.00307 (0.00613) | -0.17 | 0.46 [0.26, 0.78] | -11.0 | not shown |
| siglip2@1 | 17.73 | 54.389 | -10.5 [-15.7, -5.2] | -13.9 [-18.2, -9.6] | 27 / 63 | 0.000188 (0.000563) | -0.25 | 0.43 [0.26, 0.68] | -14.8 | not shown |
| siglip2@2 | 16.57 | 53.575 | -11.6 [-16.3, -7.0] | -14.4 [-18.3, -10.5] | 17 / 57 | <1e-4 (<1e-4) | -0.28 | 0.30 [0.16, 0.52] | -15.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@16 | siglip2@8 | +1.7 | - | 18 / 12 | 0.362 (0.725) | - (-) |
| siglip2@16 | siglip2@4 | +7.3 | - | 46 / 21 | 0.00307 (0.0153) | - (-) |
| siglip2@16 | siglip2@1 | +10.5 | - | 63 / 27 | 0.000188 (0.0015) | - (-) |
| siglip2@16 | siglip2@2 | +11.6 | - | 57 / 17 | <1e-4 (<1e-4) | - (-) |
| siglip2@8 | siglip2@4 | +5.5 | - | 38 / 19 | 0.0163 (0.0654) | - (-) |
| siglip2@8 | siglip2@1 | +8.7 | - | 55 / 25 | 0.00105 (0.00737) | - (-) |
| siglip2@8 | siglip2@2 | +9.9 | - | 51 / 17 | <1e-4 (0.000401) | - (-) |
| siglip2@4 | siglip2@1 | +3.2 | - | 42 / 31 | 0.242 (0.725) | - (-) |
| siglip2@4 | siglip2@2 | +4.4 | - | 18 / 3 | 0.00149 (0.00894) | - (-) |
| siglip2@1 | siglip2@2 | +1.2 | - | 37 / 33 | 0.72 (0.725) | - (-) |

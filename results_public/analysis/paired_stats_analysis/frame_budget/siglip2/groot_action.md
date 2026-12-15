# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2@16 (R1 2.20, 56.499 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@4 * | 2.42 | 53.849 | +0.2 [-1.3, +1.8] | -1.0 [-2.5, +0.3] | 7 / 6 | 1 (1) | +0.01 | 1.17 [0.34, 4.20] | -1.1 | equivalent |
| siglip2@8 * | 2.20 | 53.525 | +0.0 [-1.3, +1.3] | +0.1 [-1.0, +1.1] | 5 / 5 | 1 (1) | +0.00 | 1.00 [0.23, 4.35] | -1.1 | equivalent |
| siglip2@2 * | 1.54 | 53.575 | -0.7 [-2.2, +0.7] | -2.1 [-3.6, -0.7] | 4 / 7 | 0.549 (1) | -0.05 | 0.57 [0.12, 2.25] | -2.0 | equivalent |
| siglip2@1 * | 1.32 | 54.389 | -0.9 [-2.6, +0.9] | -1.7 [-3.6, +0.0] | 6 / 10 | 0.454 (1) | -0.07 | 0.60 [0.18, 1.82] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@4, siglip2@8, siglip2@2, siglip2@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@4 | siglip2@8 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |
| siglip2@4 | siglip2@16 | +0.2 | - | 7 / 6 | 1 (1) | - (-) |
| siglip2@4 | siglip2@2 | +0.9 | - | 4 / 0 | 0.125 (1) | - (-) |
| siglip2@4 | siglip2@1 | +1.1 | - | 11 / 6 | 0.332 (1) | - (-) |
| siglip2@8 | siglip2@16 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |
| siglip2@8 | siglip2@2 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| siglip2@8 | siglip2@1 | +0.9 | - | 10 / 6 | 0.454 (1) | - (-) |
| siglip2@16 | siglip2@2 | +0.7 | - | 7 / 4 | 0.549 (1) | - (-) |
| siglip2@16 | siglip2@1 | +0.9 | - | 10 / 6 | 0.454 (1) | - (-) |
| siglip2@2 | siglip2@1 | +0.2 | - | 7 / 6 | 1 (1) | - (-) |

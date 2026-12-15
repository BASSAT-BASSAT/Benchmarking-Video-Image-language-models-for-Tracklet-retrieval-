# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference irra@16 (R1 1.32, 3.606 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 1.32 | 3.575 | +0.0 [-0.9, +0.9] | +0.1 [-0.5, +0.7] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| irra@1 * | 0.88 | 3.937 | -0.4 [-1.5, +0.7] | -1.1 [-2.2, -0.1] | 2 / 4 | 0.688 (1) | -0.04 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| irra@4 * | 0.22 | 4.054 | -1.1 [-2.2, +0.0] | -1.4 [-2.7, -0.4] | 1 / 6 | 0.125 (0.5) | -0.14 | 0.17 [0.00, 1.37] | -2.0 | equivalent |
| irra@2 * | 0.22 | 3.663 | -1.1 [-2.2, +0.0] | -1.6 [-3.0, -0.4] | 1 / 6 | 0.125 (0.5) | -0.14 | 0.17 [0.00, 1.37] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8, irra@1, irra@4, irra@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@8 | irra@16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@8 | irra@1 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| irra@8 | irra@4 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| irra@8 | irra@2 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| irra@16 | irra@1 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| irra@16 | irra@4 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| irra@16 | irra@2 | +1.1 | - | 6 / 1 | 0.125 (1) | - (-) |
| irra@1 | irra@4 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| irra@1 | irra@2 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| irra@4 | irra@2 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |

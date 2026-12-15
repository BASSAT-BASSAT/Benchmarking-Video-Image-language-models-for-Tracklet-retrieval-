# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference irra@uniform_8 (R1 1.32, 3.575 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@quality_16 * | 1.54 | 3.921 | +0.2 [-0.7, +1.3] | -0.1 [-0.9, +0.6] | 3 / 2 | 1 (1) | +0.02 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| irra@diverse_8 * | 1.32 | 3.571 | +0.0 [-1.1, +1.1] | +0.1 [-0.8, +0.9] | 3 / 3 | 1 (1) | +0.00 | 1.00 [0.13, 7.47] | -0.9 | equivalent |
| irra@uniform_16 * | 1.32 | 3.606 | +0.0 [-0.9, +0.9] | -0.1 [-0.7, +0.5] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| irra@quality_8 * | 1.32 | 3.605 | +0.0 [-0.9, +0.9] | -0.2 [-0.9, +0.5] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| irra@diverse_16 * | 1.32 | 3.634 | +0.0 [-0.9, +0.9] | -0.3 [-0.9, +0.3] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| irra@quality_4 * | 0.88 | 3.777 | -0.4 [-1.3, +0.4] | -0.5 [-1.4, +0.2] | 1 / 3 | 0.625 (1) | -0.04 | 0.33 [0.01, 4.15] | -1.1 | equivalent |
| irra@diverse_4 * | 0.22 | 3.648 | -1.1 [-2.2, +0.0] | -1.2 [-2.4, -0.1] | 1 / 6 | 0.125 (1) | -0.14 | 0.17 [0.00, 1.37] | -2.0 | equivalent |
| irra@uniform_4 * | 0.22 | 4.054 | -1.1 [-2.2, +0.0] | -1.6 [-2.8, -0.5] | 1 / 6 | 0.125 (1) | -0.14 | 0.17 [0.00, 1.37] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@quality_16, irra@diverse_8, irra@uniform_16, irra@quality_8, irra@diverse_16, irra@quality_4, irra@diverse_4, irra@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@quality_16 | irra@diverse_8 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| irra@quality_16 | irra@uniform_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| irra@quality_16 | irra@uniform_16 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| irra@quality_16 | irra@quality_8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| irra@diverse_8 | irra@uniform_8 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| irra@diverse_8 | irra@uniform_16 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| irra@diverse_8 | irra@quality_8 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| irra@uniform_8 | irra@uniform_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@uniform_8 | irra@quality_8 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@uniform_16 | irra@quality_8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |

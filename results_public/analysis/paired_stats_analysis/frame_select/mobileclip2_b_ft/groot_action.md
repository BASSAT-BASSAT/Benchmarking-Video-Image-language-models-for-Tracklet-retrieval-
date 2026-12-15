# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:34+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 1.76, 3.932 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_8 * | 2.20 | 4.647 | +0.4 [+0.0, +1.1] | +0.3 [-0.2, +0.9] | 2 / 0 | 0.5 (1) | +0.03 | 5.00 [0.19, inf] | +0.0 | equivalent |
| mobileclip2_b_ft@quality_16 * | 2.20 | 4.001 | +0.4 [-0.4, +1.3] | +0.2 [-0.4, +0.9] | 3 / 1 | 0.625 (1) | +0.03 | 3.00 [0.24, 157.49] | -0.2 | equivalent |
| mobileclip2_b_ft@diverse_16 * | 2.20 | 3.985 | +0.4 [-0.7, +1.5] | +0.1 [-0.6, +0.8] | 4 / 2 | 0.688 (1) | +0.03 | 2.00 [0.29, 22.11] | -0.4 | equivalent |
| mobileclip2_b_ft@uniform_16 * | 1.98 | 3.065 | +0.2 [+0.0, +0.7] | +0.1 [-0.3, +0.5] | 1 / 0 | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| mobileclip2_b_ft@quality_4 * | 1.76 | 5.422 | +0.0 [-1.3, +1.3] | +0.0 [-0.9, +1.0] | 4 / 4 | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -1.1 | equivalent |
| mobileclip2_b_ft@diverse_4 * | 1.54 | 3.605 | -0.2 [-1.3, +0.9] | -0.6 [-1.6, +0.3] | 3 / 4 | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -1.1 | equivalent |
| mobileclip2_b_ft@diverse_8 * | 1.32 | 2.9 | -0.4 [-1.1, +0.0] | -0.4 [-0.9, +0.1] | 0 / 2 | 0.5 (1) | -0.04 | 0.20 [0.00, 5.32] | -1.1 | equivalent |
| mobileclip2_b_ft@uniform_4 * | 1.32 | 4.992 | -0.4 [-1.8, +0.9] | -1.0 [-2.2, +0.1] | 4 / 6 | 0.754 (1) | -0.04 | 0.67 [0.14, 2.81] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@quality_4, mobileclip2_b_ft@diverse_4, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@quality_16 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@diverse_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@uniform_16 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@quality_4 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_16 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@quality_4 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_16 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_4 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_4 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |

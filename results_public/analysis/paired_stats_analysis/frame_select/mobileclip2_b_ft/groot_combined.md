# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:36+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 30.81, 3.932 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_16 * | 31.98 | 4.001 | +1.2 [-1.7, +4.1] | +0.9 [-1.3, +3.2] | 14 / 10 | 0.541 (1) | +0.03 | 1.40 [0.58, 3.52] | -1.2 | equivalent |
| mobileclip2_b_ft@diverse_16 * | 31.10 | 3.985 | +0.3 [-2.3, +2.9] | +0.0 [-1.9, +2.0] | 12 / 11 | 1 (1) | +0.01 | 1.09 [0.44, 2.73] | -2.0 | equivalent |
| mobileclip2_b_ft@uniform_16 * | 30.52 | 3.065 | -0.3 [-2.9, +2.0] | -0.1 [-1.9, +1.7] | 9 / 10 | 1 (1) | -0.01 | 0.90 [0.32, 2.46] | -2.3 | equivalent |
| mobileclip2_b_ft@quality_8 * | 29.94 | 4.647 | -0.9 [-3.8, +2.0] | -1.2 [-3.3, +0.9] | 11 / 14 | 0.69 (1) | -0.02 | 0.79 [0.32, 1.86] | -3.2 | equivalent |
| mobileclip2_b_ft@diverse_8 * | 29.07 | 2.9 | -1.7 [-4.4, +0.9] | -1.5 [-3.3, +0.2] | 7 / 13 | 0.263 (1) | -0.04 | 0.54 [0.18, 1.45] | -3.8 | equivalent |
| mobileclip2_b_ft@quality_4 | 24.71 | 5.422 | -6.1 [-9.3, -2.9] | -5.1 [-7.5, -2.7] | 6 / 27 | 0.000324 (0.00194) | -0.14 | 0.22 [0.08, 0.55] | -8.7 | not shown |
| mobileclip2_b_ft@diverse_4 | 22.67 | 3.605 | -8.1 [-11.6, -4.9] | -8.7 [-11.5, -6.0] | 4 / 32 | <1e-4 (<1e-4) | -0.18 | 0.12 [0.03, 0.35] | -11.0 | not shown |
| mobileclip2_b_ft@uniform_4 | 19.77 | 4.992 | -11.0 [-14.8, -7.6] | -11.5 [-14.6, -8.5] | 5 / 43 | <1e-4 (<1e-4) | -0.26 | 0.12 [0.04, 0.29] | -14.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_16 | +0.9 | - | 11 / 8 | 0.648 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_8 | +1.2 | - | 14 / 10 | 0.541 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_16 | +1.5 | - | 11 / 6 | 0.332 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@quality_8 | +2.0 | - | 12 / 5 | 0.143 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_8 | +0.3 | - | 12 / 11 | 1 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_16 | +0.6 | - | 8 / 6 | 0.791 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_8 | +1.2 | - | 13 / 9 | 0.523 (1) | - (-) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@uniform_16 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| mobileclip2_b_ft@uniform_8 | mobileclip2_b_ft@quality_8 | +0.9 | - | 14 / 11 | 0.69 (1) | - (-) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_8 | +0.6 | - | 13 / 11 | 0.839 (1) | - (-) |

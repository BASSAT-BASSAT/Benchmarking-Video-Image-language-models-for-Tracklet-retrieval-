# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:33+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 26.16, 3.932 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_8 * | 29.94 | 4.647 | +3.8 [+0.9, +6.7] | +1.7 [-0.3, +3.7] | 20 / 7 | 0.0192 (0.134) | +0.08 | 2.86 [1.16, 8.00] | +1.5 | non-inferior |
| mobileclip2_b_ft@uniform_16 * | 28.78 | 3.065 | +2.6 [-0.3, +5.5] | +2.4 [+0.7, +4.2] | 17 / 8 | 0.108 (0.494) | +0.06 | 2.12 [0.87, 5.69] | +0.3 | equivalent |
| mobileclip2_b_ft@quality_16 * | 28.49 | 4.001 | +2.3 [-0.9, +5.5] | +1.8 [-0.2, +3.9] | 20 / 12 | 0.215 (0.646) | +0.05 | 1.67 [0.78, 3.74] | -0.3 | equivalent |
| mobileclip2_b_ft@diverse_16 * | 27.62 | 3.985 | +1.5 [-1.5, +4.4] | +1.3 [-0.4, +3.1] | 15 / 10 | 0.424 (0.849) | +0.03 | 1.50 [0.63, 3.73] | -0.9 | equivalent |
| mobileclip2_b_ft@diverse_8 * | 27.03 | 2.9 | +0.9 [-1.5, +3.2] | -0.1 [-1.6, +1.5] | 10 / 7 | 0.629 (0.849) | +0.02 | 1.43 [0.49, 4.42] | -1.2 | equivalent |
| mobileclip2_b_ft@quality_4 * | 23.26 | 5.422 | -2.9 [-6.1, +0.0] | -3.6 [-6.0, -1.3] | 10 / 20 | 0.0987 (0.494) | -0.07 | 0.50 [0.21, 1.12] | -5.5 | not shown |
| mobileclip2_b_ft@diverse_4 * | 21.51 | 3.605 | -4.7 [-8.4, -0.9] | -6.8 [-9.7, -4.1] | 13 / 29 | 0.0195 (0.134) | -0.11 | 0.45 [0.21, 0.89] | -7.8 | not shown |
| mobileclip2_b_ft@uniform_4 | 19.77 | 4.992 | -6.4 [-10.2, -2.6] | -8.4 [-11.4, -5.4] | 12 / 34 | 0.00164 (0.0131) | -0.15 | 0.35 [0.17, 0.70] | -9.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@quality_4, mobileclip2_b_ft@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@uniform_16 | +1.2 | - | 13 / 9 | 0.523 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@quality_16 | +1.5 | - | 14 / 9 | 0.405 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@diverse_16 | +2.3 | - | 18 / 10 | 0.185 (1) | - (-) |
| mobileclip2_b_ft@quality_8 | mobileclip2_b_ft@diverse_8 | +2.9 | - | 17 / 7 | 0.0639 (0.639) | - (-) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_16 | +0.3 | - | 12 / 11 | 1 (1) | - (-) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_16 | +1.2 | - | 9 / 5 | 0.424 (1) | - (-) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_8 | +1.7 | - | 14 / 8 | 0.286 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_16 | +0.9 | - | 12 / 9 | 0.664 (1) | - (-) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_8 | +1.5 | - | 18 / 13 | 0.473 (1) | - (-) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@diverse_8 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |

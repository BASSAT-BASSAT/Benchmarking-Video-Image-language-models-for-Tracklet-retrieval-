# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 20.06, 2.758 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_16 * | 21.80 | 4.374 | +1.7 [-1.2, +4.7] | +1.9 [-0.0, +3.9] | 17 / 11 | 0.345 (1) | +0.04 | 1.55 [0.68, 3.65] | -0.9 | equivalent |
| mobileclip2_b@quality_4 * | 20.64 | 3.776 | +0.6 [-2.9, +4.1] | -0.4 [-3.0, +2.2] | 20 / 18 | 0.871 (1) | +0.01 | 1.11 [0.56, 2.23] | -2.3 | equivalent |
| mobileclip2_b@quality_16 * | 20.35 | 3.892 | +0.3 [-3.2, +3.8] | +0.9 [-1.6, +3.5] | 19 / 18 | 1 (1) | +0.01 | 1.06 [0.52, 2.13] | -2.6 | equivalent |
| mobileclip2_b@diverse_16 * | 20.06 | 2.857 | +0.0 [-3.2, +3.2] | +0.4 [-1.8, +2.6] | 17 / 17 | 1 (1) | +0.00 | 1.00 [0.48, 2.08] | -2.9 | equivalent |
| mobileclip2_b@quality_8 * | 19.77 | 5.751 | -0.3 [-3.8, +3.2] | +0.0 [-2.2, +2.3] | 17 / 18 | 1 (1) | -0.01 | 0.94 [0.46, 1.94] | -3.2 | equivalent |
| mobileclip2_b@diverse_8 * | 18.90 | 2.865 | -1.2 [-4.1, +1.7] | -1.9 [-3.9, -0.0] | 11 / 15 | 0.557 (1) | -0.03 | 0.73 [0.30, 1.71] | -3.5 | equivalent |
| mobileclip2_b@diverse_4 * | 16.57 | 2.888 | -3.5 [-7.0, +0.0] | -5.3 [-8.1, -2.5] | 14 / 26 | 0.0807 (0.565) | -0.09 | 0.54 [0.26, 1.07] | -6.4 | not shown |
| mobileclip2_b@uniform_4 | 12.21 | 7.366 | -7.8 [-11.0, -4.9] | -8.6 [-11.1, -6.1] | 2 / 29 | <1e-4 (<1e-4) | -0.21 | 0.07 [0.01, 0.27] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@uniform_16, mobileclip2_b@quality_4, mobileclip2_b@quality_16, mobileclip2_b@diverse_16, mobileclip2_b@quality_8, mobileclip2_b@diverse_8, mobileclip2_b@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_4 | +1.2 | - | 20 / 16 | 0.618 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@quality_16 | +1.5 | - | 13 / 8 | 0.383 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_16 | +1.7 | - | 15 / 9 | 0.307 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@uniform_8 | +1.7 | - | 17 / 11 | 0.345 (1) | - (-) |
| mobileclip2_b@quality_4 | mobileclip2_b@quality_16 | +0.3 | - | 17 / 16 | 1 (1) | - (-) |
| mobileclip2_b@quality_4 | mobileclip2_b@diverse_16 | +0.6 | - | 18 / 16 | 0.864 (1) | - (-) |
| mobileclip2_b@quality_4 | mobileclip2_b@uniform_8 | +0.6 | - | 20 / 18 | 0.871 (1) | - (-) |
| mobileclip2_b@quality_16 | mobileclip2_b@diverse_16 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| mobileclip2_b@quality_16 | mobileclip2_b@uniform_8 | +0.3 | - | 19 / 18 | 1 (1) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_8 | +0.0 | - | 17 / 17 | 1 (1) | - (-) |

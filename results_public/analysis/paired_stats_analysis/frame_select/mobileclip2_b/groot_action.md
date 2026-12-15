# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:15+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 1.98, 2.758 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@diverse_16 * | 1.98 | 2.857 | +0.0 [-0.7, +0.7] | +0.1 [-0.4, +0.8] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| mobileclip2_b@quality_4 * | 1.76 | 3.776 | -0.2 [-1.8, +1.1] | +0.0 [-1.1, +1.2] | 5 / 6 | 1 (1) | -0.02 | 0.83 [0.20, 3.28] | -1.3 | equivalent |
| mobileclip2_b@uniform_16 * | 1.54 | 4.374 | -0.4 [-1.5, +0.7] | -0.1 [-0.8, +0.6] | 2 / 4 | 0.688 (1) | -0.03 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| mobileclip2_b@diverse_8 * | 1.54 | 2.865 | -0.4 [-1.1, +0.0] | -0.3 [-0.8, +0.1] | 0 / 2 | 0.5 (1) | -0.03 | 0.20 [0.00, 5.32] | -1.1 | equivalent |
| mobileclip2_b@quality_16 * | 1.32 | 3.892 | -0.7 [-1.8, +0.4] | -0.3 [-1.2, +0.6] | 2 / 5 | 0.453 (1) | -0.05 | 0.40 [0.04, 2.44] | -1.5 | equivalent |
| mobileclip2_b@quality_8 * | 1.32 | 5.751 | -0.7 [-2.0, +0.7] | -0.3 [-1.2, +0.7] | 3 / 6 | 0.508 (1) | -0.05 | 0.50 [0.08, 2.34] | -1.8 | equivalent |
| mobileclip2_b@diverse_4 * | 1.10 | 2.888 | -0.9 [-2.2, +0.2] | -0.6 [-1.5, +0.3] | 2 / 6 | 0.289 (1) | -0.07 | 0.33 [0.03, 1.86] | -2.0 | equivalent |
| mobileclip2_b@uniform_4 * | 0.66 | 7.366 | -1.3 [-2.6, -0.2] | -1.3 [-2.3, -0.4] | 1 / 7 | 0.0703 (0.562) | -0.12 | 0.14 [0.00, 1.11] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@diverse_16, mobileclip2_b@quality_4, mobileclip2_b@uniform_16, mobileclip2_b@diverse_8, mobileclip2_b@quality_16, mobileclip2_b@quality_8, mobileclip2_b@diverse_4, mobileclip2_b@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@quality_4 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@diverse_16 | mobileclip2_b@diverse_8 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| mobileclip2_b@uniform_8 | mobileclip2_b@quality_4 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |
| mobileclip2_b@uniform_8 | mobileclip2_b@uniform_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| mobileclip2_b@uniform_8 | mobileclip2_b@diverse_8 | +0.4 | - | 2 / 0 | 0.5 (1) | - (-) |
| mobileclip2_b@quality_4 | mobileclip2_b@uniform_16 | +0.2 | - | 5 / 4 | 1 (1) | - (-) |
| mobileclip2_b@quality_4 | mobileclip2_b@diverse_8 | +0.2 | - | 6 / 5 | 1 (1) | - (-) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_8 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |

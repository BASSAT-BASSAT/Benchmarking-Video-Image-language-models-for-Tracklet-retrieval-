# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2@uniform_8 (R1 2.20, 53.525 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@quality_4 * | 2.86 | 54.264 | +0.7 [-1.1, +2.4] | +0.4 [-0.9, +1.7] | 10 / 7 | 0.629 (1) | +0.04 | 1.43 [0.49, 4.42] | -0.9 | equivalent |
| siglip2@quality_8 * | 2.42 | 53.964 | +0.2 [-1.1, +1.8] | +0.4 [-0.7, +1.4] | 6 / 5 | 1 (1) | +0.01 | 1.20 [0.31, 4.97] | -0.9 | equivalent |
| siglip2@diverse_16 * | 2.42 | 53.666 | +0.2 [-1.3, +2.0] | +0.2 [-1.0, +1.4] | 8 / 7 | 1 (1) | +0.01 | 1.14 [0.36, 3.70] | -1.1 | equivalent |
| siglip2@diverse_8 * | 2.42 | 53.858 | +0.2 [-1.1, +1.5] | +0.0 [-0.8, +0.9] | 5 / 4 | 1 (1) | +0.01 | 1.25 [0.27, 6.30] | -0.9 | equivalent |
| siglip2@uniform_4 * | 2.42 | 53.849 | +0.2 [-1.1, +1.8] | -1.1 [-2.4, +0.2] | 6 / 5 | 1 (1) | +0.01 | 1.20 [0.31, 4.97] | -0.9 | equivalent |
| siglip2@uniform_16 * | 2.20 | 56.499 | +0.0 [-1.3, +1.3] | -0.1 [-1.1, +1.0] | 5 / 5 | 1 (1) | +0.00 | 1.00 [0.23, 4.35] | -1.1 | equivalent |
| siglip2@quality_16 * | 1.98 | 53.883 | -0.2 [-2.0, +1.3] | +0.0 [-1.2, +1.2] | 7 / 8 | 1 (1) | -0.02 | 0.88 [0.27, 2.76] | -1.5 | equivalent |
| siglip2@diverse_4 * | 1.76 | 54.312 | -0.4 [-1.8, +0.9] | -1.2 [-2.4, -0.1] | 4 / 6 | 0.754 (1) | -0.03 | 0.67 [0.14, 2.81] | -1.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@uniform_8, siglip2@quality_4, siglip2@quality_8, siglip2@diverse_16, siglip2@diverse_8, siglip2@uniform_4, siglip2@uniform_16, siglip2@quality_16, siglip2@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@quality_4 | siglip2@quality_8 | +0.4 | - | 7 / 5 | 0.774 (1) | - (-) |
| siglip2@quality_4 | siglip2@diverse_16 | +0.4 | - | 6 / 4 | 0.754 (1) | - (-) |
| siglip2@quality_4 | siglip2@diverse_8 | +0.4 | - | 6 / 4 | 0.754 (1) | - (-) |
| siglip2@quality_4 | siglip2@uniform_4 | +0.4 | - | 7 / 5 | 0.774 (1) | - (-) |
| siglip2@quality_8 | siglip2@diverse_16 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |
| siglip2@quality_8 | siglip2@diverse_8 | +0.0 | - | 6 / 6 | 1 (1) | - (-) |
| siglip2@quality_8 | siglip2@uniform_4 | +0.0 | - | 7 / 7 | 1 (1) | - (-) |
| siglip2@diverse_16 | siglip2@diverse_8 | +0.0 | - | 6 / 6 | 1 (1) | - (-) |
| siglip2@diverse_16 | siglip2@uniform_4 | +0.0 | - | 7 / 7 | 1 (1) | - (-) |
| siglip2@diverse_8 | siglip2@uniform_4 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |

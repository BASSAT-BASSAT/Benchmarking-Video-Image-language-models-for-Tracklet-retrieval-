# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:39+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference siglip2_b16@uniform_8 (R1 2.20, 2.917 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 * | 2.20 | 4.909 | +0.0 [-0.7, +0.7] | +0.1 [-0.5, +0.6] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| siglip2_b16@quality_16 * | 1.76 | 3.372 | -0.4 [-1.8, +0.7] | -0.1 [-1.1, +0.8] | 3 / 5 | 0.727 (1) | -0.03 | 0.60 [0.09, 3.08] | -1.5 | equivalent |
| siglip2_b16@diverse_16 * | 1.76 | 3.026 | -0.4 [-1.3, +0.4] | -0.2 [-0.8, +0.6] | 1 / 3 | 0.625 (1) | -0.03 | 0.33 [0.01, 4.15] | -1.1 | equivalent |
| siglip2_b16@diverse_4 * | 1.76 | 3.138 | -0.4 [-1.8, +0.9] | -0.5 [-1.6, +0.6] | 4 / 6 | 0.754 (1) | -0.03 | 0.67 [0.14, 2.81] | -1.5 | equivalent |
| siglip2_b16@quality_4 * | 1.54 | 3.956 | -0.7 [-2.0, +0.7] | -0.3 [-1.4, +0.8] | 4 / 7 | 0.549 (1) | -0.05 | 0.57 [0.12, 2.25] | -1.8 | equivalent |
| siglip2_b16@quality_8 * | 1.32 | 7.416 | -0.9 [-2.4, +0.7] | -0.4 [-1.4, +0.7] | 4 / 8 | 0.388 (1) | -0.07 | 0.50 [0.11, 1.87] | -2.2 | equivalent |
| siglip2_b16@diverse_8 * | 1.32 | 2.998 | -0.9 [-1.8, -0.2] | -0.6 [-1.4, +0.1] | 0 / 4 | 0.125 (1) | -0.07 | 0.11 [0.00, 1.51] | -1.5 | equivalent |
| siglip2_b16@uniform_4 * | 1.10 | 9.757 | -1.1 [-2.4, +0.2] | -1.1 [-2.2, -0.1] | 2 / 7 | 0.18 (1) | -0.09 | 0.29 [0.03, 1.50] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@uniform_8, siglip2_b16@uniform_16, siglip2_b16@quality_16, siglip2_b16@diverse_16, siglip2_b16@diverse_4, siglip2_b16@quality_4, siglip2_b16@quality_8, siglip2_b16@diverse_8, siglip2_b16@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@uniform_16 | siglip2_b16@uniform_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@quality_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_16 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| siglip2_b16@uniform_16 | siglip2_b16@diverse_4 | +0.4 | - | 6 / 4 | 0.754 (1) | - (-) |
| siglip2_b16@uniform_8 | siglip2_b16@quality_16 | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_16 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| siglip2_b16@uniform_8 | siglip2_b16@diverse_4 | +0.4 | - | 6 / 4 | 0.754 (1) | - (-) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| siglip2_b16@quality_16 | siglip2_b16@diverse_4 | +0.0 | - | 6 / 6 | 1 (1) | - (-) |
| siglip2_b16@diverse_16 | siglip2_b16@diverse_4 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |

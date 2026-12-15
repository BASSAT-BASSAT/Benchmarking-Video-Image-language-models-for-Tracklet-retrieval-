# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 57.75, 2.898 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@diverse_16 * | 63.03 | 4.408 | +5.3 [+2.1, +8.5] | +5.3 [+1.8, +9.2] | +3.4 [+1.2, +5.7] | 19 / 4 | 0.0026 (0.0208) | 0.0088 (0.0704) | +0.11 | 4.75 [1.58, 19.20] | +2.1 | non-inferior |
| mobileclip2_b_ft@quality_16 * | 61.62 | 4.065 | +3.9 [+0.0, +7.7] | +3.9 [-0.7, +8.8] | +2.8 [-0.2, +5.9] | 22 / 11 | 0.0801 (0.548) | 0.148 (0.891) | +0.08 | 2.00 [0.93, 4.57] | +0.0 | non-inferior |
| mobileclip2_b_ft@uniform_16 * | 60.92 | 3.93 | +3.2 [+0.0, +6.3] | +3.2 [+0.0, +6.7] | +2.2 [+0.0, +4.4] | 15 / 6 | 0.0784 (0.548) | 0.108 (0.757) | +0.06 | 2.50 [0.92, 7.86] | +0.4 | non-inferior |
| mobileclip2_b_ft@diverse_4 * | 59.15 | 4.584 | +1.4 [-2.5, +5.3] | +1.4 [-2.8, +5.6] | -0.6 [-3.6, +2.2] | 17 / 13 | 0.585 (1) | 0.632 (1) | +0.03 | 1.31 [0.60, 2.93] | -2.1 | equivalent |
| mobileclip2_b_ft@uniform_4 * | 58.45 | 3.372 | +0.7 [-3.5, +4.9] | +0.7 [-4.2, +5.6] | -0.5 [-3.6, +2.6] | 19 / 17 | 0.868 (1) | 0.886 (1) | +0.01 | 1.12 [0.55, 2.29] | -3.2 | equivalent |
| mobileclip2_b_ft@diverse_8 * | 58.10 | 3.577 | +0.4 [-2.8, +3.5] | +0.4 [-3.2, +4.2] | +0.3 [-1.9, +2.7] | 12 / 11 | 1 (1) | 1 (1) | +0.01 | 1.09 [0.44, 2.73] | -2.8 | equivalent |
| mobileclip2_b_ft@quality_8 * | 57.04 | 4.134 | -0.7 [-4.6, +2.8] | -0.7 [-4.9, +3.5] | -0.2 [-3.0, +2.6] | 13 / 15 | 0.851 (1) | 0.875 (1) | -0.01 | 0.87 [0.38, 1.95] | -4.2 | equivalent |
| mobileclip2_b_ft@quality_4 * | 55.99 | 3.745 | -1.8 [-5.6, +2.1] | -1.8 [-6.0, +2.5] | -1.2 [-4.1, +1.8] | 13 / 18 | 0.473 (1) | 0.53 (1) | -0.04 | 0.72 [0.33, 1.56] | -5.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@diverse_4, mobileclip2_b_ft@uniform_4, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@quality_8, mobileclip2_b_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_16 | +1.4 | [-3.2, +6.3] | 17 / 13 | 0.585 (1) | 0.664 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_16 | +2.1 | [-1.1, +5.6] | 12 / 6 | 0.238 (1) | 0.308 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@diverse_4 | +3.9 | [-1.8, +9.5] | 27 / 16 | 0.126 (1) | 0.216 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_4 | +4.6 | [-0.7, +9.9] | 27 / 14 | 0.0596 (0.596) | 0.12 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_16 | +0.7 | [-3.5, +4.9] | 15 / 13 | 0.851 (1) | 0.875 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@diverse_4 | +2.5 | [-3.5, +8.1] | 25 / 18 | 0.36 (1) | 0.488 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_4 | +3.2 | [-3.2, +9.2] | 29 / 20 | 0.253 (1) | 0.375 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@diverse_4 | +1.8 | [-3.2, +6.7] | 20 / 15 | 0.5 (1) | 0.58 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@uniform_4 | +2.5 | [-3.2, +8.1] | 25 / 18 | 0.36 (1) | 0.453 (1) |
| mobileclip2_b_ft@diverse_4 | mobileclip2_b_ft@uniform_4 | +0.7 | [-3.2, +4.9] | 12 / 10 | 0.832 (1) | 0.866 (1) |

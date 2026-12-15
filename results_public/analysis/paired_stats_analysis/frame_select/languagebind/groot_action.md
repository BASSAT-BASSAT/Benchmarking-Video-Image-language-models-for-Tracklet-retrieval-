# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:56+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 1.98, 25.108 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@diverse_16 * | 2.20 | 36.566 | +0.2 [-0.7, +1.1] | +0.2 [-0.5, +0.9] | 3 / 2 | 1 (1) | +0.02 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| languagebind@uniform_16 * | 1.98 | 37.526 | +0.0 [-0.9, +0.9] | -0.1 [-0.7, +0.5] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| languagebind@quality_16 * | 1.76 | 36.384 | -0.2 [-1.3, +0.9] | -0.1 [-0.8, +0.7] | 3 / 4 | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -1.1 | equivalent |
| languagebind@diverse_8 * | 1.76 | 25.093 | -0.2 [-1.1, +0.7] | -0.2 [-1.0, +0.5] | 2 / 3 | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -1.1 | equivalent |
| languagebind@diverse_4 * | 1.76 | 48.607 | -0.2 [-1.8, +1.1] | -0.7 [-2.0, +0.6] | 5 / 6 | 1 (1) | -0.02 | 0.83 [0.20, 3.28] | -1.3 | equivalent |
| languagebind@quality_8 * | 1.32 | 25.324 | -0.7 [-2.0, +0.7] | -0.5 [-1.5, +0.6] | 3 / 6 | 0.508 (1) | -0.05 | 0.50 [0.08, 2.34] | -1.8 | equivalent |
| languagebind@quality_4 * | 1.32 | 48.713 | -0.7 [-2.2, +0.7] | -1.0 [-2.2, +0.2] | 4 / 7 | 0.549 (1) | -0.05 | 0.57 [0.12, 2.25] | -1.8 | equivalent |
| languagebind@uniform_4 * | 0.88 | 48.586 | -1.1 [-2.6, +0.4] | -1.3 [-2.6, -0.0] | 4 / 9 | 0.267 (1) | -0.09 | 0.44 [0.10, 1.59] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@diverse_16, languagebind@uniform_16, languagebind@quality_16, languagebind@diverse_8, languagebind@diverse_4, languagebind@quality_8, languagebind@quality_4, languagebind@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@diverse_16 | languagebind@uniform_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| languagebind@diverse_16 | languagebind@uniform_16 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| languagebind@diverse_16 | languagebind@quality_16 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| languagebind@diverse_16 | languagebind@diverse_8 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| languagebind@uniform_8 | languagebind@uniform_16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| languagebind@uniform_8 | languagebind@quality_16 | +0.2 | - | 4 / 3 | 1 (1) | - (-) |
| languagebind@uniform_8 | languagebind@diverse_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| languagebind@uniform_16 | languagebind@quality_16 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| languagebind@uniform_16 | languagebind@diverse_8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| languagebind@quality_16 | languagebind@diverse_8 | +0.0 | - | 5 / 5 | 1 (1) | - (-) |

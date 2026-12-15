# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:54+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference languagebind@16 (R1 1.98, 37.526 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 1.98 | 25.108 | +0.0 [-0.9, +0.9] | +0.1 [-0.5, +0.7] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| languagebind@2 * | 1.54 | 96.385 | -0.4 [-2.0, +1.1] | -1.3 [-2.8, +0.2] | 6 / 8 | 0.791 (1) | -0.03 | 0.75 [0.21, 2.46] | -1.8 | equivalent |
| languagebind@4 * | 0.88 | 48.586 | -1.1 [-2.6, +0.4] | -1.2 [-2.5, +0.2] | 4 / 9 | 0.267 (0.801) | -0.09 | 0.44 [0.10, 1.59] | -2.4 | equivalent |
| languagebind@1 * | 0.88 | 190.528 | -1.1 [-2.4, +0.0] | -1.9 [-3.3, -0.5] | 2 / 7 | 0.18 (0.719) | -0.09 | 0.29 [0.03, 1.50] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8, languagebind@2, languagebind@4, languagebind@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@8 | languagebind@16 | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| languagebind@8 | languagebind@2 | +0.4 | - | 8 / 6 | 0.791 (1) | - (-) |
| languagebind@8 | languagebind@4 | +1.1 | - | 9 / 4 | 0.267 (1) | - (-) |
| languagebind@8 | languagebind@1 | +1.1 | - | 7 / 2 | 0.18 (1) | - (-) |
| languagebind@16 | languagebind@2 | +0.4 | - | 8 / 6 | 0.791 (1) | - (-) |
| languagebind@16 | languagebind@4 | +1.1 | - | 9 / 4 | 0.267 (1) | - (-) |
| languagebind@16 | languagebind@1 | +1.1 | - | 7 / 2 | 0.18 (1) | - (-) |
| languagebind@2 | languagebind@4 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |
| languagebind@2 | languagebind@1 | +0.7 | - | 6 / 3 | 0.508 (1) | - (-) |
| languagebind@4 | languagebind@1 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |

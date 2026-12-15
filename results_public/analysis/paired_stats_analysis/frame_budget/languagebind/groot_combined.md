# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:55+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference languagebind@16 (R1 21.51, 37.526 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 20.64 | 25.108 | -0.9 [-3.5, +1.7] | -1.2 [-2.9, +0.6] | 9 / 12 | 0.664 (0.664) | -0.02 | 0.75 [0.28, 1.94] | -3.2 | equivalent |
| languagebind@4 | 16.57 | 48.586 | -4.9 [-8.7, -1.2] | -6.6 [-9.4, -3.7] | 14 / 31 | 0.0161 (0.0322) | -0.13 | 0.45 [0.22, 0.87] | -8.1 | not shown |
| languagebind@2 | 11.63 | 96.385 | -9.9 [-14.0, -5.8] | -12.5 [-15.9, -9.1] | 10 / 44 | <1e-4 (<1e-4) | -0.27 | 0.23 [0.10, 0.46] | -13.4 | not shown |
| languagebind@1 | 8.14 | 190.528 | -13.4 [-17.7, -8.7] | -16.9 [-20.9, -13.0] | 11 / 57 | <1e-4 (<1e-4) | -0.39 | 0.19 [0.09, 0.37] | -17.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@16 | languagebind@8 | +0.9 | - | 12 / 9 | 0.664 (0.664) | - (-) |
| languagebind@16 | languagebind@4 | +4.9 | - | 31 / 14 | 0.0161 (0.0644) | - (-) |
| languagebind@16 | languagebind@2 | +9.9 | - | 44 / 10 | <1e-4 (<1e-4) | - (-) |
| languagebind@16 | languagebind@1 | +13.4 | - | 57 / 11 | <1e-4 (<1e-4) | - (-) |
| languagebind@8 | languagebind@4 | +4.1 | - | 28 / 14 | 0.0436 (0.131) | - (-) |
| languagebind@8 | languagebind@2 | +9.0 | - | 40 / 9 | <1e-4 (<1e-4) | - (-) |
| languagebind@8 | languagebind@1 | +12.5 | - | 51 / 8 | <1e-4 (<1e-4) | - (-) |
| languagebind@4 | languagebind@2 | +4.9 | - | 21 / 4 | 0.000911 (0.00455) | - (-) |
| languagebind@4 | languagebind@1 | +8.4 | - | 42 / 13 | 0.000114 (0.000682) | - (-) |
| languagebind@2 | languagebind@1 | +3.5 | - | 29 / 17 | 0.104 (0.208) | - (-) |

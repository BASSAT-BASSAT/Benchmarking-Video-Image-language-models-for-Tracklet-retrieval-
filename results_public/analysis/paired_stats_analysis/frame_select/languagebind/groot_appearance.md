# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 15.41, 25.108 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@diverse_16 * | 18.60 | 36.566 | +3.2 [+0.6, +5.8] | +1.9 [-0.0, +3.9] | 16 / 5 | 0.0266 (0.186) | +0.09 | 3.20 [1.12, 11.17] | +1.2 | non-inferior |
| languagebind@uniform_16 * | 17.73 | 37.526 | +2.3 [-0.3, +4.9] | +1.6 [-0.4, +3.6] | 16 / 8 | 0.152 (0.803) | +0.06 | 2.00 [0.81, 5.40] | +0.0 | equivalent |
| languagebind@quality_16 * | 17.44 | 36.384 | +2.0 [-0.9, +4.9] | +0.8 [-1.4, +2.9] | 16 / 9 | 0.23 (0.918) | +0.05 | 1.78 [0.74, 4.56] | -0.3 | equivalent |
| languagebind@quality_8 * | 15.99 | 25.324 | +0.6 [-2.3, +3.5] | -0.9 [-2.9, +1.1] | 13 / 11 | 0.839 (1) | +0.02 | 1.18 [0.49, 2.91] | -1.7 | equivalent |
| languagebind@diverse_8 * | 15.70 | 25.093 | +0.3 [-2.3, +2.9] | -0.8 [-2.7, +1.1] | 11 / 10 | 1 (1) | +0.01 | 1.10 [0.42, 2.89] | -1.7 | equivalent |
| languagebind@diverse_4 * | 14.53 | 48.607 | -0.9 [-4.1, +2.3] | -3.5 [-6.0, -1.0] | 14 / 17 | 0.72 (1) | -0.02 | 0.82 [0.38, 1.78] | -3.5 | equivalent |
| languagebind@quality_4 * | 13.08 | 48.713 | -2.3 [-4.9, +0.3] | -3.2 [-5.3, -1.0] | 7 / 15 | 0.134 (0.803) | -0.07 | 0.47 [0.16, 1.22] | -4.7 | equivalent |
| languagebind@uniform_4 * | 11.05 | 48.586 | -4.4 [-7.8, -0.9] | -5.8 [-8.3, -3.2] | 11 / 26 | 0.0201 (0.161) | -0.13 | 0.42 [0.19, 0.89] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@diverse_16, languagebind@uniform_16, languagebind@quality_16, languagebind@quality_8, languagebind@diverse_8, languagebind@diverse_4, languagebind@quality_4, languagebind@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@diverse_16 | languagebind@uniform_16 | +0.9 | - | 12 / 9 | 0.664 (1) | - (-) |
| languagebind@diverse_16 | languagebind@quality_16 | +1.2 | - | 10 / 6 | 0.454 (1) | - (-) |
| languagebind@diverse_16 | languagebind@quality_8 | +2.6 | - | 19 / 10 | 0.136 (1) | - (-) |
| languagebind@diverse_16 | languagebind@diverse_8 | +2.9 | - | 19 / 9 | 0.0872 (0.872) | - (-) |
| languagebind@uniform_16 | languagebind@quality_16 | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| languagebind@uniform_16 | languagebind@quality_8 | +1.7 | - | 17 / 11 | 0.345 (1) | - (-) |
| languagebind@uniform_16 | languagebind@diverse_8 | +2.0 | - | 19 / 12 | 0.281 (1) | - (-) |
| languagebind@quality_16 | languagebind@quality_8 | +1.5 | - | 11 / 6 | 0.332 (1) | - (-) |
| languagebind@quality_16 | languagebind@diverse_8 | +1.7 | - | 18 / 12 | 0.362 (1) | - (-) |
| languagebind@quality_8 | languagebind@diverse_8 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |

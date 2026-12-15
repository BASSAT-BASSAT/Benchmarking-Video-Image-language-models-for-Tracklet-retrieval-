# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:58+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 20.64, 25.108 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@uniform_16 * | 21.51 | 37.526 | +0.9 [-1.7, +3.5] | +1.2 [-0.6, +2.9] | 12 / 9 | 0.664 (1) | +0.02 | 1.33 [0.52, 3.58] | -1.5 | equivalent |
| languagebind@diverse_8 * | 21.51 | 25.093 | +0.9 [-2.0, +3.8] | -0.0 [-2.0, +2.0] | 14 / 11 | 0.69 (1) | +0.02 | 1.27 [0.54, 3.10] | -1.5 | equivalent |
| languagebind@quality_16 * | 21.22 | 36.384 | +0.6 [-2.3, +3.5] | +0.6 [-1.5, +2.8] | 15 / 13 | 0.851 (1) | +0.01 | 1.15 [0.51, 2.63] | -2.0 | equivalent |
| languagebind@diverse_16 * | 20.35 | 36.566 | -0.3 [-3.2, +2.6] | +0.6 [-1.3, +2.6] | 13 / 14 | 1 (1) | -0.01 | 0.93 [0.40, 2.13] | -2.6 | equivalent |
| languagebind@quality_8 * | 19.48 | 25.324 | -1.2 [-4.1, +1.7] | -1.6 [-3.7, +0.6] | 12 / 16 | 0.572 (1) | -0.03 | 0.75 [0.32, 1.69] | -3.8 | equivalent |
| languagebind@quality_4 * | 17.15 | 48.713 | -3.5 [-6.7, -0.6] | -4.3 [-6.8, -2.0] | 9 / 21 | 0.0428 (0.299) | -0.09 | 0.43 [0.17, 0.98] | -6.1 | not shown |
| languagebind@uniform_4 * | 16.57 | 48.586 | -4.1 [-7.8, -0.3] | -5.4 [-8.3, -2.6] | 14 / 28 | 0.0436 (0.299) | -0.10 | 0.50 [0.24, 0.98] | -7.3 | not shown |
| languagebind@diverse_4 * | 16.28 | 48.607 | -4.4 [-7.8, -0.9] | -5.6 [-8.3, -3.0] | 11 / 26 | 0.0201 (0.161) | -0.11 | 0.42 [0.19, 0.89] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@uniform_16, languagebind@diverse_8, languagebind@quality_16, languagebind@diverse_16, languagebind@quality_8, languagebind@quality_4, languagebind@uniform_4, languagebind@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@uniform_16 | languagebind@diverse_8 | +0.0 | - | 10 / 10 | 1 (1) | - (-) |
| languagebind@uniform_16 | languagebind@quality_16 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| languagebind@uniform_16 | languagebind@uniform_8 | +0.9 | - | 12 / 9 | 0.664 (1) | - (-) |
| languagebind@uniform_16 | languagebind@diverse_16 | +1.2 | - | 12 / 8 | 0.503 (1) | - (-) |
| languagebind@diverse_8 | languagebind@quality_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| languagebind@diverse_8 | languagebind@uniform_8 | +0.9 | - | 14 / 11 | 0.69 (1) | - (-) |
| languagebind@diverse_8 | languagebind@diverse_16 | +1.2 | - | 12 / 8 | 0.503 (1) | - (-) |
| languagebind@quality_16 | languagebind@uniform_8 | +0.6 | - | 15 / 13 | 0.851 (1) | - (-) |
| languagebind@quality_16 | languagebind@diverse_16 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |
| languagebind@uniform_8 | languagebind@diverse_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |

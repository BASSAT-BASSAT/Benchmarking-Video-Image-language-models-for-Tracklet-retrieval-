# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:32+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference irra@uniform_8 (R1 26.16, 3.575 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@uniform_16 * | 28.78 | 3.606 | +2.6 [-0.6, +5.8] | +1.9 [-0.2, +4.1] | 20 / 11 | 0.15 (0.898) | +0.06 | 1.82 [0.83, 4.20] | +0.0 | non-inferior |
| irra@diverse_16 * | 28.78 | 3.634 | +2.6 [-0.6, +5.8] | +1.1 [-1.0, +3.2] | 20 / 11 | 0.15 (0.898) | +0.06 | 1.82 [0.83, 4.20] | +0.0 | non-inferior |
| irra@quality_8 * | 27.33 | 3.605 | +1.2 [-2.3, +4.7] | +0.5 [-1.7, +2.8] | 20 / 16 | 0.618 (1) | +0.03 | 1.25 [0.62, 2.58] | -1.7 | equivalent |
| irra@quality_16 * | 26.74 | 3.921 | +0.6 [-2.3, +3.8] | +0.3 [-1.8, +2.4] | 16 / 14 | 0.856 (1) | +0.01 | 1.14 [0.52, 2.53] | -2.0 | equivalent |
| irra@diverse_8 * | 25.87 | 3.571 | -0.3 [-2.3, +1.7] | -1.6 [-3.0, -0.1] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -2.0 | equivalent |
| irra@quality_4 * | 23.55 | 3.777 | -2.6 [-6.7, +1.5] | -3.4 [-6.4, -0.4] | 22 / 31 | 0.272 (1) | -0.06 | 0.71 [0.39, 1.27] | -6.1 | not shown |
| irra@uniform_4 | 18.90 | 4.054 | -7.3 [-11.3, -3.2] | -9.8 [-12.9, -6.8] | 13 / 38 | 0.000621 (0.00435) | -0.17 | 0.34 [0.17, 0.66] | -10.8 | not shown |
| irra@diverse_4 | 18.60 | 3.648 | -7.6 [-11.3, -3.8] | -9.6 [-12.6, -6.6] | 11 / 37 | 0.000222 (0.00178) | -0.18 | 0.30 [0.14, 0.60] | -10.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@uniform_16, irra@diverse_16, irra@quality_8, irra@quality_16, irra@diverse_8, irra@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@uniform_16 | irra@diverse_16 | +0.0 | - | 10 / 10 | 1 (1) | - (-) |
| irra@uniform_16 | irra@quality_8 | +1.5 | - | 18 / 13 | 0.473 (1) | - (-) |
| irra@uniform_16 | irra@quality_16 | +2.0 | - | 15 / 8 | 0.21 (1) | - (-) |
| irra@uniform_16 | irra@uniform_8 | +2.6 | - | 20 / 11 | 0.15 (1) | - (-) |
| irra@diverse_16 | irra@quality_8 | +1.5 | - | 16 / 11 | 0.442 (1) | - (-) |
| irra@diverse_16 | irra@quality_16 | +2.0 | - | 13 / 6 | 0.167 (1) | - (-) |
| irra@diverse_16 | irra@uniform_8 | +2.6 | - | 20 / 11 | 0.15 (1) | - (-) |
| irra@quality_8 | irra@quality_16 | +0.6 | - | 12 / 10 | 0.832 (1) | - (-) |
| irra@quality_8 | irra@uniform_8 | +1.2 | - | 20 / 16 | 0.618 (1) | - (-) |
| irra@quality_16 | irra@uniform_8 | +0.6 | - | 16 / 14 | 0.856 (1) | - (-) |

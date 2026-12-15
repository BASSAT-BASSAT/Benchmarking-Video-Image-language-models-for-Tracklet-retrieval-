# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference irra@uniform_8 (R1 25.58, 3.575 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@diverse_8 * | 23.84 | 3.571 | -1.7 [-4.7, +1.2] | -1.4 [-3.4, +0.7] | 11 / 17 | 0.345 (0.53) | -0.04 | 0.65 [0.27, 1.46] | -4.4 | equivalent |
| irra@diverse_16 * | 23.55 | 3.634 | -2.0 [-5.2, +0.9] | -0.9 [-3.0, +1.2] | 11 / 18 | 0.265 (0.53) | -0.05 | 0.61 [0.26, 1.37] | -4.7 | equivalent |
| irra@uniform_16 * | 22.97 | 3.606 | -2.6 [-5.5, +0.3] | -1.5 [-3.4, +0.4] | 9 / 18 | 0.122 (0.366) | -0.06 | 0.50 [0.20, 1.17] | -5.2 | not shown |
| irra@quality_16 * | 22.09 | 3.921 | -3.5 [-7.0, +0.0] | -2.4 [-4.8, -0.1] | 12 / 24 | 0.0652 (0.261) | -0.08 | 0.50 [0.23, 1.04] | -6.4 | not shown |
| irra@quality_8 * | 22.09 | 3.605 | -3.5 [-6.7, -0.3] | -2.8 [-5.1, -0.7] | 10 / 22 | 0.0501 (0.251) | -0.08 | 0.45 [0.19, 1.00] | -6.1 | not shown |
| irra@quality_4 | 18.90 | 3.777 | -6.7 [-10.2, -3.5] | -7.8 [-10.5, -5.0] | 7 / 30 | 0.000191 (0.00134) | -0.16 | 0.23 [0.09, 0.54] | -9.6 | not shown |
| irra@uniform_4 | 18.02 | 4.054 | -7.6 [-11.6, -3.5] | -9.7 [-13.2, -6.3] | 15 / 41 | 0.000686 (0.00411) | -0.18 | 0.37 [0.19, 0.68] | -11.0 | not shown |
| irra@diverse_4 | 15.70 | 3.648 | -9.9 [-14.0, -5.8] | -11.1 [-14.4, -8.0] | 10 / 44 | <1e-4 (<1e-4) | -0.25 | 0.23 [0.10, 0.46] | -13.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@diverse_8, irra@diverse_16, irra@uniform_16, irra@quality_16, irra@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@uniform_8 | irra@diverse_8 | +1.7 | - | 17 / 11 | 0.345 (1) | - (-) |
| irra@uniform_8 | irra@diverse_16 | +2.0 | - | 18 / 11 | 0.265 (1) | - (-) |
| irra@uniform_8 | irra@uniform_16 | +2.6 | - | 18 / 9 | 0.122 (1) | - (-) |
| irra@uniform_8 | irra@quality_16 | +3.5 | - | 24 / 12 | 0.0652 (0.652) | - (-) |
| irra@diverse_8 | irra@diverse_16 | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| irra@diverse_8 | irra@uniform_16 | +0.9 | - | 17 / 14 | 0.72 (1) | - (-) |
| irra@diverse_8 | irra@quality_16 | +1.7 | - | 21 / 15 | 0.405 (1) | - (-) |
| irra@diverse_16 | irra@uniform_16 | +0.6 | - | 11 / 9 | 0.824 (1) | - (-) |
| irra@diverse_16 | irra@quality_16 | +1.5 | - | 17 / 12 | 0.458 (1) | - (-) |
| irra@uniform_16 | irra@quality_16 | +0.9 | - | 15 / 12 | 0.701 (1) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference languagebind@ordered8 (R1 15.70, 28.602 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@shuffled8 * | 18.02 | 28.432 | +2.3 [+0.3, +4.4] | +0.9 [-0.4, +2.4] | 11 / 3 | 0.0574 (0.287) | +0.06 | 3.67 [0.97, 20.47] | +0.6 | equivalent |
| languagebind@protocol * | 17.73 | 43.307 | +2.0 [-0.9, +4.9] | +1.3 [-0.8, +3.4] | 16 / 9 | 0.23 (0.918) | +0.05 | 1.78 [0.74, 4.56] | -0.3 | equivalent |
| languagebind@reversed8 * | 16.86 | 28.171 | +1.2 [-1.2, +3.5] | +0.2 [-1.4, +1.8] | 11 / 7 | 0.481 (1) | +0.03 | 1.57 [0.56, 4.78] | -0.9 | equivalent |
| languagebind@repeat8 * | 15.41 | 227.177 | -0.3 [-3.8, +2.9] | -2.7 [-5.3, -0.0] | 17 / 18 | 1 (1) | -0.01 | 0.94 [0.46, 1.94] | -3.2 | equivalent |
| languagebind@single * | 15.41 | 228.273 | -0.3 [-3.8, +2.9] | -2.7 [-5.3, -0.0] | 17 / 18 | 1 (1) | -0.01 | 0.94 [0.46, 1.94] | -3.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@shuffled8, languagebind@protocol, languagebind@reversed8, languagebind@repeat8, languagebind@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@shuffled8 | languagebind@protocol | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| languagebind@shuffled8 | languagebind@reversed8 | +1.2 | - | 9 / 5 | 0.424 (1) | - (-) |
| languagebind@shuffled8 | languagebind@ordered8 | +2.3 | - | 11 / 3 | 0.0574 (0.574) | - (-) |
| languagebind@shuffled8 | languagebind@repeat8 | +2.6 | - | 24 / 15 | 0.2 (1) | - (-) |
| languagebind@protocol | languagebind@reversed8 | +0.9 | - | 13 / 10 | 0.678 (1) | - (-) |
| languagebind@protocol | languagebind@ordered8 | +2.0 | - | 16 / 9 | 0.23 (1) | - (-) |
| languagebind@protocol | languagebind@repeat8 | +2.3 | - | 22 / 14 | 0.243 (1) | - (-) |
| languagebind@reversed8 | languagebind@ordered8 | +1.2 | - | 11 / 7 | 0.481 (1) | - (-) |
| languagebind@reversed8 | languagebind@repeat8 | +1.5 | - | 20 / 15 | 0.5 (1) | - (-) |
| languagebind@ordered8 | languagebind@repeat8 | +0.3 | - | 18 / 17 | 1 (1) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference irra@ordered8 (R1 25.00, 3.577 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@reversed8 * | 25.00 | 3.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 25.00 | 4.032 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@protocol * | 22.97 | 3.606 | -2.0 [-5.2, +0.9] | -1.3 [-3.2, +0.7] | 11 / 18 | 0.265 (0.795) | -0.05 | 0.61 [0.26, 1.37] | -4.7 | equivalent |
| irra@repeat8 | 13.66 | 3.89 | -11.3 [-15.1, -7.8] | -11.9 [-14.9, -9.0] | 3 / 42 | <1e-4 (<1e-4) | -0.29 | 0.07 [0.01, 0.22] | -14.5 | not shown |
| irra@single | 13.66 | 4.159 | -11.3 [-15.1, -7.8] | -11.9 [-14.9, -9.0] | 3 / 42 | <1e-4 (<1e-4) | -0.29 | 0.07 [0.01, 0.22] | -14.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@reversed8, irra@shuffled8, irra@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@ordered8 | irra@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@protocol | +2.0 | - | 18 / 11 | 0.265 (1) | - (-) |
| irra@ordered8 | irra@repeat8 | +11.3 | - | 42 / 3 | <1e-4 (<1e-4) | - (-) |
| irra@reversed8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@reversed8 | irra@protocol | +2.0 | - | 18 / 11 | 0.265 (1) | - (-) |
| irra@reversed8 | irra@repeat8 | +11.3 | - | 42 / 3 | <1e-4 (<1e-4) | - (-) |
| irra@shuffled8 | irra@protocol | +2.0 | - | 18 / 11 | 0.265 (1) | - (-) |
| irra@shuffled8 | irra@repeat8 | +11.3 | - | 42 / 3 | <1e-4 (<1e-4) | - (-) |
| irra@protocol | irra@repeat8 | +9.3 | - | 38 / 6 | <1e-4 (<1e-4) | - (-) |

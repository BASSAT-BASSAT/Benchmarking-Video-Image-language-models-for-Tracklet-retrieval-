# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference irra@ordered8 (R1 1.32, 3.577 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@reversed8 * | 1.32 | 3.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 1.32 | 4.032 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@protocol * | 1.32 | 3.606 | +0.0 [-0.9, +0.9] | -0.2 [-0.9, +0.4] | 2 / 2 | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -0.7 | equivalent |
| irra@repeat8 * | 0.88 | 3.89 | -0.4 [-1.5, +0.7] | -0.7 [-1.7, +0.4] | 2 / 4 | 0.688 (1) | -0.04 | 0.50 [0.05, 3.49] | -1.3 | equivalent |
| irra@single * | 0.88 | 4.159 | -0.4 [-1.5, +0.7] | -0.7 [-1.7, +0.4] | 2 / 4 | 0.688 (1) | -0.04 | 0.50 [0.05, 3.49] | -1.3 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@reversed8, irra@shuffled8, irra@protocol, irra@repeat8, irra@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@ordered8 | irra@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@protocol | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@ordered8 | irra@repeat8 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| irra@reversed8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@reversed8 | irra@protocol | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@reversed8 | irra@repeat8 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| irra@shuffled8 | irra@protocol | +0.0 | - | 2 / 2 | 1 (1) | - (-) |
| irra@shuffled8 | irra@repeat8 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |
| irra@protocol | irra@repeat8 | +0.4 | - | 4 / 2 | 0.688 (1) | - (-) |

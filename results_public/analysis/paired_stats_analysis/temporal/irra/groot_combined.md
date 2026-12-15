# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference irra@ordered8 (R1 26.45, 3.577 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@protocol * | 28.78 | 3.606 | +2.3 [-0.9, +5.5] | +1.8 [-0.3, +4.0] | 19 / 11 | 0.2 (0.601) | +0.05 | 1.73 [0.78, 4.02] | -0.3 | equivalent |
| irra@reversed8 * | 26.45 | 3.975 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 26.45 | 4.032 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@repeat8 * | 21.22 | 3.89 | -5.2 [-9.0, -1.5] | -6.7 [-9.8, -3.7] | 14 / 32 | 0.0114 (0.0568) | -0.12 | 0.44 [0.22, 0.84] | -8.4 | not shown |
| irra@single * | 21.22 | 4.159 | -5.2 [-9.0, -1.5] | -6.7 [-9.8, -3.7] | 14 / 32 | 0.0114 (0.0568) | -0.12 | 0.44 [0.22, 0.84] | -8.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@protocol, irra@reversed8, irra@shuffled8, irra@repeat8, irra@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@protocol | irra@ordered8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |
| irra@protocol | irra@reversed8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |
| irra@protocol | irra@shuffled8 | +2.3 | - | 19 / 11 | 0.2 (1) | - (-) |
| irra@protocol | irra@repeat8 | +7.6 | - | 35 / 9 | 0.000106 (0.00106) | - (-) |
| irra@ordered8 | irra@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@ordered8 | irra@repeat8 | +5.2 | - | 32 / 14 | 0.0114 (0.102) | - (-) |
| irra@reversed8 | irra@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| irra@reversed8 | irra@repeat8 | +5.2 | - | 32 / 14 | 0.0114 (0.102) | - (-) |
| irra@shuffled8 | irra@repeat8 | +5.2 | - | 32 / 14 | 0.0114 (0.102) | - (-) |

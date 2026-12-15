# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_s16@ordered8 (R1 15.99, 6.594 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@reversed8 * | 15.99 | 5.371 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 15.99 | 5.588 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@protocol * | 15.70 | 8.224 | -0.3 [-2.9, +2.0] | +1.1 [-0.6, +2.9] | 9 / 10 | 1 (1) | -0.01 | 0.90 [0.32, 2.46] | -2.3 | equivalent |
| pe_core_s16@repeat8 | 9.30 | 5.217 | -6.7 [-10.5, -2.9] | -6.0 [-8.7, -3.2] | 11 / 34 | 0.000824 (0.00412) | -0.20 | 0.32 [0.15, 0.65] | -9.9 | not shown |
| pe_core_s16@single | 9.30 | 39.697 | -6.7 [-10.5, -2.9] | -6.0 [-8.7, -3.2] | 11 / 34 | 0.000824 (0.00412) | -0.20 | 0.32 [0.15, 0.65] | -9.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@protocol | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +6.7 | - | 34 / 11 | 0.000824 (0.00824) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@protocol | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +6.7 | - | 34 / 11 | 0.000824 (0.00824) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@protocol | +0.3 | - | 10 / 9 | 1 (1) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +6.7 | - | 34 / 11 | 0.000824 (0.00824) | - (-) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +6.4 | - | 33 / 11 | 0.00126 (0.00882) | - (-) |

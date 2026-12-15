# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_s16@ordered8 (R1 1.54, 6.594 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@reversed8 * | 1.54 | 5.371 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 1.54 | 5.588 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@protocol * | 1.32 | 8.224 | -0.2 [-0.7, +0.0] | -0.5 [-1.0, +0.0] | 0 / 1 | 1 (1) | -0.02 | 0.33 [0.00, 39.00] | -0.7 | equivalent |
| pe_core_s16@repeat8 * | 0.66 | 5.217 | -0.9 [-2.0, +0.0] | -0.9 [-2.0, +0.0] | 1 / 5 | 0.219 (1) | -0.09 | 0.20 [0.00, 1.79] | -1.8 | equivalent |
| pe_core_s16@single * | 0.66 | 39.697 | -0.9 [-2.0, +0.0] | -0.9 [-2.0, +0.0] | 1 / 5 | 0.219 (1) | -0.09 | 0.20 [0.00, 1.79] | -1.8 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@protocol, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@protocol | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@protocol | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@protocol | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +0.9 | - | 5 / 1 | 0.219 (1) | - (-) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +0.7 | - | 4 / 1 | 0.375 (1) | - (-) |

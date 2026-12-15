# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_s16@ordered8 (R1 15.12, 6.594 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@reversed8 * | 15.12 | 5.371 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 15.12 | 5.588 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@protocol * | 14.83 | 8.224 | -0.3 [-2.3, +1.7] | +0.0 [-1.4, +1.6] | 6 / 7 | 1 (1) | -0.01 | 0.86 [0.24, 2.98] | -2.0 | equivalent |
| pe_core_s16@repeat8 * | 12.50 | 5.217 | -2.6 [-6.1, +0.9] | -3.5 [-6.1, -0.9] | 14 / 23 | 0.188 (0.939) | -0.08 | 0.61 [0.29, 1.23] | -5.5 | not shown |
| pe_core_s16@single * | 12.50 | 39.697 | -2.6 [-6.1, +0.9] | -3.5 [-6.1, -0.9] | 14 / 23 | 0.188 (0.939) | -0.08 | 0.61 [0.29, 1.23] | -5.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@protocol, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@protocol | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +2.6 | - | 23 / 14 | 0.188 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@protocol | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +2.6 | - | 23 / 14 | 0.188 (1) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@protocol | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +2.6 | - | 23 / 14 | 0.188 (1) | - (-) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +2.3 | - | 21 / 13 | 0.229 (1) | - (-) |

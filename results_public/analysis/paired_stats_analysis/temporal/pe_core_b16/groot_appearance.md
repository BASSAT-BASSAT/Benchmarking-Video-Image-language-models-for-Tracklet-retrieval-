# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 22.38, 3.804 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@protocol * | 24.13 | 6.156 | +1.7 [-0.9, +4.7] | +1.3 [-0.5, +3.2] | 15 / 9 | 0.307 (0.922) | +0.04 | 1.67 [0.68, 4.32] | -0.6 | equivalent |
| pe_core_b16@reversed8 * | 22.38 | 2.947 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 22.38 | 2.825 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@repeat8 * | 18.02 | 3.851 | -4.4 [-8.7, +0.0] | -5.3 [-8.4, -2.3] | 20 / 35 | 0.0581 (0.29) | -0.11 | 0.57 [0.31, 1.02] | -7.8 | not shown |
| pe_core_b16@single * | 18.02 | 40.933 | -4.4 [-8.7, +0.0] | -5.3 [-8.4, -2.3] | 20 / 35 | 0.0581 (0.29) | -0.11 | 0.57 [0.31, 1.02] | -7.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@protocol, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@repeat8, pe_core_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@protocol | pe_core_b16@ordered8 | +1.7 | - | 15 / 9 | 0.307 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@reversed8 | +1.7 | - | 15 / 9 | 0.307 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@shuffled8 | +1.7 | - | 15 / 9 | 0.307 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +6.1 | - | 35 / 14 | 0.0038 (0.038) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +4.4 | - | 35 / 20 | 0.0581 (0.523) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +4.4 | - | 35 / 20 | 0.0581 (0.523) | - (-) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +4.4 | - | 35 / 20 | 0.0581 (0.523) | - (-) |

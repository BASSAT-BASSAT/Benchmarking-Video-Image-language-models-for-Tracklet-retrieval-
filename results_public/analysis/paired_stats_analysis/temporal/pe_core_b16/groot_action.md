# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:08+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 2.42, 3.804 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@reversed8 * | 2.42 | 2.947 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 2.42 | 2.825 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@protocol * | 1.54 | 6.156 | -0.9 [-1.8, -0.2] | -0.9 [-1.8, -0.1] | 0 / 4 | 0.125 (0.375) | -0.06 | 0.11 [0.00, 1.51] | -1.8 | equivalent |
| pe_core_b16@repeat8 * | 0.88 | 3.851 | -1.5 [-3.1, -0.2] | -1.5 [-2.8, -0.2] | 2 / 9 | 0.0654 (0.327) | -0.12 | 0.22 [0.02, 1.07] | -2.9 | equivalent |
| pe_core_b16@single * | 0.88 | 40.933 | -1.5 [-3.1, -0.2] | -1.5 [-2.8, -0.2] | 2 / 9 | 0.0654 (0.327) | -0.12 | 0.22 [0.02, 1.07] | -2.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@protocol, pe_core_b16@repeat8, pe_core_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@protocol | +0.9 | - | 4 / 0 | 0.125 (0.875) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +1.5 | - | 9 / 2 | 0.0654 (0.654) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@protocol | +0.9 | - | 4 / 0 | 0.125 (0.875) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +1.5 | - | 9 / 2 | 0.0654 (0.654) | - (-) |
| pe_core_b16@shuffled8 | pe_core_b16@protocol | +0.9 | - | 4 / 0 | 0.125 (0.875) | - (-) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +1.5 | - | 9 / 2 | 0.0654 (0.654) | - (-) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +0.7 | - | 5 / 2 | 0.453 (1) | - (-) |

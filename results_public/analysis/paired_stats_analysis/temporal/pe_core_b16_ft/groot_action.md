# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 2.64, 3.305 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 2.64 | 2.714 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 2.64 | 2.726 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 2.20 | 3.133 | -0.4 [-1.8, +0.7] | -0.2 [-1.3, +0.8] | 3 / 5 | 0.727 (1) | -0.03 | 0.60 [0.09, 3.08] | -1.5 | equivalent |
| pe_core_b16_ft@repeat8 * | 1.32 | 3.21 | -1.3 [-2.6, -0.2] | -1.3 [-2.6, -0.2] | 1 / 7 | 0.0703 (0.352) | -0.10 | 0.14 [0.00, 1.11] | -2.4 | equivalent |
| pe_core_b16_ft@single * | 1.32 | 7.472 | -1.3 [-2.6, -0.2] | -1.3 [-2.6, -0.2] | 1 / 7 | 0.0703 (0.352) | -0.10 | 0.14 [0.00, 1.11] | -2.4 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol, pe_core_b16_ft@repeat8, pe_core_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +1.3 | - | 7 / 1 | 0.0703 (0.703) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +1.3 | - | 7 / 1 | 0.0703 (0.703) | - (-) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +0.4 | - | 5 / 3 | 0.727 (1) | - (-) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +1.3 | - | 7 / 1 | 0.0703 (0.703) | - (-) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +0.9 | - | 7 / 3 | 0.344 (1) | - (-) |

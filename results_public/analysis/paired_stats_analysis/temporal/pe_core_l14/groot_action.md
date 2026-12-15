# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:34+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 3.08, 21.598 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@protocol * | 3.30 | 26.248 | +0.2 [-0.7, +1.1] | +0.1 [-0.7, +0.9] | 3 / 2 | 1 (1) | +0.01 | 1.50 [0.17, 17.96] | -0.7 | equivalent |
| pe_core_l14@reversed8 * | 3.08 | 21.284 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 3.08 | 21.315 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@repeat8 * | 1.98 | 22.354 | -1.1 [-2.6, +0.2] | -1.5 [-2.7, -0.3] | 3 / 8 | 0.227 (1) | -0.07 | 0.38 [0.06, 1.56] | -2.2 | equivalent |
| pe_core_l14@single * | 1.98 | 69.285 | -1.1 [-2.6, +0.2] | -1.5 [-2.7, -0.3] | 3 / 8 | 0.227 (1) | -0.07 | 0.38 [0.06, 1.56] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@protocol, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@protocol | pe_core_l14@ordered8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@reversed8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@shuffled8 | +0.2 | - | 3 / 2 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +1.3 | - | 8 / 2 | 0.109 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +1.1 | - | 8 / 3 | 0.227 (1) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +1.1 | - | 8 / 3 | 0.227 (1) | - (-) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +1.1 | - | 8 / 3 | 0.227 (1) | - (-) |

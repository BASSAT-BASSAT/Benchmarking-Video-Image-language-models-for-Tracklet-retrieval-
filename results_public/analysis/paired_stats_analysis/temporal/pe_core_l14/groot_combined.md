# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 29.94, 21.598 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@protocol * | 29.94 | 26.248 | +0.0 [-2.6, +2.6] | +0.7 [-1.1, +2.5] | 11 / 11 | 1 (1) | +0.00 | 1.00 [0.39, 2.54] | -2.3 | equivalent |
| pe_core_l14@reversed8 * | 29.94 | 21.284 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 29.94 | 21.315 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@repeat8 * | 25.29 | 22.354 | -4.7 [-8.1, -1.2] | -5.7 [-8.3, -3.1] | 11 / 27 | 0.0139 (0.0693) | -0.10 | 0.41 [0.18, 0.85] | -7.6 | not shown |
| pe_core_l14@single * | 25.29 | 69.285 | -4.7 [-8.1, -1.2] | -5.7 [-8.3, -3.1] | 11 / 27 | 0.0139 (0.0693) | -0.10 | 0.41 [0.18, 0.85] | -7.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@protocol, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@protocol | pe_core_l14@ordered8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@reversed8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@shuffled8 | +0.0 | - | 11 / 11 | 1 (1) | - (-) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +4.7 | - | 32 / 16 | 0.0293 (0.205) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +4.7 | - | 27 / 11 | 0.0139 (0.139) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +4.7 | - | 27 / 11 | 0.0139 (0.139) | - (-) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +4.7 | - | 27 / 11 | 0.0139 (0.139) | - (-) |

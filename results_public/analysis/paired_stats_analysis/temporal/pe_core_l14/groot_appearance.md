# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 26.16, 21.598 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@reversed8 * | 26.16 | 21.284 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 26.16 | 21.315 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@protocol * | 25.87 | 26.248 | -0.3 [-3.2, +2.6] | +1.0 [-1.0, +3.1] | 13 / 14 | 1 (1) | -0.01 | 0.93 [0.40, 2.13] | -2.9 | equivalent |
| pe_core_l14@repeat8 * | 22.09 | 22.354 | -4.1 [-7.6, -0.9] | -5.3 [-8.0, -2.6] | 11 / 25 | 0.0288 (0.144) | -0.10 | 0.44 [0.20, 0.93] | -7.0 | not shown |
| pe_core_l14@single * | 22.09 | 69.285 | -4.1 [-7.6, -0.9] | -5.3 [-8.0, -2.6] | 11 / 25 | 0.0288 (0.144) | -0.10 | 0.44 [0.20, 0.93] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@protocol, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@protocol | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +4.1 | - | 25 / 11 | 0.0288 (0.288) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@protocol | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +4.1 | - | 25 / 11 | 0.0288 (0.288) | - (-) |
| pe_core_l14@shuffled8 | pe_core_l14@protocol | +0.3 | - | 14 / 13 | 1 (1) | - (-) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +4.1 | - | 25 / 11 | 0.0288 (0.288) | - (-) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +3.8 | - | 27 / 14 | 0.0596 (0.417) | - (-) |

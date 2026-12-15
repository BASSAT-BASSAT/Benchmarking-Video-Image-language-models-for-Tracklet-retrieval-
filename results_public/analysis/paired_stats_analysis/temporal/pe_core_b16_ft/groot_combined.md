# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:07+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 31.69, 3.305 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 31.69 | 2.714 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 31.69 | 2.726 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 29.94 | 3.133 | -1.7 [-4.9, +1.5] | -0.5 [-2.6, +1.6] | 13 / 19 | 0.377 (1) | -0.04 | 0.68 [0.31, 1.46] | -4.4 | equivalent |
| pe_core_b16_ft@repeat8 | 22.97 | 3.21 | -8.7 [-13.1, -4.4] | -9.3 [-12.7, -6.0] | 17 / 47 | 0.000227 (0.00113) | -0.20 | 0.36 [0.19, 0.64] | -12.5 | not shown |
| pe_core_b16_ft@single | 22.97 | 7.472 | -8.7 [-13.1, -4.4] | -9.3 [-12.7, -6.0] | 17 / 47 | 0.000227 (0.00113) | -0.20 | 0.36 [0.19, 0.64] | -12.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +1.7 | - | 19 / 13 | 0.377 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +8.7 | - | 47 / 17 | 0.000227 (0.00227) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +1.7 | - | 19 / 13 | 0.377 (1) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +8.7 | - | 47 / 17 | 0.000227 (0.00227) | - (-) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +1.7 | - | 19 / 13 | 0.377 (1) | - (-) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +8.7 | - | 47 / 17 | 0.000227 (0.00227) | - (-) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +7.0 | - | 41 / 17 | 0.00223 (0.0156) | - (-) |

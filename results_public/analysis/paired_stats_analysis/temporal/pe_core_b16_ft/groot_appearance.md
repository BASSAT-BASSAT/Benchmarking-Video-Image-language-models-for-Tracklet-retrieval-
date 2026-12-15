# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 27.03, 3.305 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@protocol * | 28.20 | 3.133 | +1.2 [-1.7, +4.1] | +0.9 [-1.1, +2.9] | 16 / 12 | 0.572 (1) | +0.03 | 1.33 [0.59, 3.09] | -1.5 | equivalent |
| pe_core_b16_ft@reversed8 * | 27.03 | 2.714 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 27.03 | 2.726 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@repeat8 * | 22.97 | 3.21 | -4.1 [-8.1, +0.3] | -5.3 [-8.3, -2.3] | 21 / 35 | 0.0814 (0.407) | -0.09 | 0.60 [0.33, 1.06] | -7.6 | not shown |
| pe_core_b16_ft@single * | 22.97 | 7.472 | -4.1 [-8.1, +0.3] | -5.3 [-8.3, -2.3] | 21 / 35 | 0.0814 (0.407) | -0.09 | 0.60 [0.33, 1.06] | -7.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@protocol, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@repeat8, pe_core_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@protocol | pe_core_b16_ft@ordered8 | +1.2 | - | 16 / 12 | 0.572 (1) | - (-) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@reversed8 | +1.2 | - | 16 / 12 | 0.572 (1) | - (-) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@shuffled8 | +1.2 | - | 16 / 12 | 0.572 (1) | - (-) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +5.2 | - | 33 / 15 | 0.0133 (0.133) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +4.1 | - | 35 / 21 | 0.0814 (0.733) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +4.1 | - | 35 / 21 | 0.0814 (0.733) | - (-) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +4.1 | - | 35 / 21 | 0.0814 (0.733) | - (-) |

# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 25.58, 3.804 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@protocol * | 27.03 | 6.156 | +1.5 [-0.9, +4.1] | +1.8 [+0.2, +3.4] | 12 / 7 | 0.359 (1) | +0.03 | 1.71 [0.62, 5.14] | -0.6 | equivalent |
| pe_core_b16@reversed8 * | 25.58 | 2.947 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 25.58 | 2.825 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@repeat8 | 20.06 | 3.851 | -5.5 [-9.0, -2.0] | -6.4 [-9.4, -3.5] | 11 / 30 | 0.00432 (0.0216) | -0.13 | 0.37 [0.17, 0.75] | -8.4 | not shown |
| pe_core_b16@single | 20.06 | 40.933 | -5.5 [-9.0, -2.0] | -6.4 [-9.4, -3.5] | 11 / 30 | 0.00432 (0.0216) | -0.13 | 0.37 [0.17, 0.75] | -8.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@protocol, pe_core_b16@reversed8, pe_core_b16@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@protocol | pe_core_b16@ordered8 | +1.5 | - | 12 / 7 | 0.359 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@reversed8 | +1.5 | - | 12 / 7 | 0.359 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@shuffled8 | +1.5 | - | 12 / 7 | 0.359 (1) | - (-) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +7.0 | - | 33 / 9 | 0.000272 (0.00272) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +5.5 | - | 30 / 11 | 0.00432 (0.0389) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +5.5 | - | 30 / 11 | 0.00432 (0.0389) | - (-) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +5.5 | - | 30 / 11 | 0.00432 (0.0389) | - (-) |

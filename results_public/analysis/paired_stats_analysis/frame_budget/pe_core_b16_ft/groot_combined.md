# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_b16_ft@16 (R1 29.94, 3.133 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 * | 31.10 | 3.34 | +1.2 [-1.7, +4.1] | +0.4 [-1.6, +2.4] | 16 / 12 | 0.572 (0.572) | +0.03 | 1.33 [0.59, 3.09] | -1.2 | equivalent |
| pe_core_b16_ft@4 | 22.97 | 4.789 | -7.0 [-11.0, -2.9] | -9.4 [-12.7, -6.2] | 14 / 38 | 0.0012 (0.00239) | -0.16 | 0.37 [0.18, 0.70] | -10.5 | not shown |
| pe_core_b16_ft@2 | 18.90 | 5.197 | -11.0 [-15.7, -6.7] | -14.7 [-18.6, -11.0] | 13 / 51 | <1e-4 (<1e-4) | -0.26 | 0.25 [0.13, 0.48] | -14.8 | not shown |
| pe_core_b16_ft@1 | 14.83 | 9.96 | -15.1 [-19.8, -10.5] | -17.5 [-21.4, -13.7] | 12 / 64 | <1e-4 (<1e-4) | -0.37 | 0.19 [0.09, 0.35] | -19.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@16, pe_core_b16_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@8 | pe_core_b16_ft@16 | +1.2 | - | 16 / 12 | 0.572 (0.572) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@4 | +8.1 | - | 38 / 10 | <1e-4 (0.00037) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@2 | +12.2 | - | 51 / 9 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@8 | pe_core_b16_ft@1 | +16.3 | - | 67 / 11 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@4 | +7.0 | - | 38 / 14 | 0.0012 (0.00478) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@2 | +11.0 | - | 51 / 13 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@16 | pe_core_b16_ft@1 | +15.1 | - | 64 / 12 | <1e-4 (<1e-4) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@2 | +4.1 | - | 17 / 3 | 0.00258 (0.00773) | - (-) |
| pe_core_b16_ft@4 | pe_core_b16_ft@1 | +8.1 | - | 44 / 16 | 0.000394 (0.00197) | - (-) |
| pe_core_b16_ft@2 | pe_core_b16_ft@1 | +4.1 | - | 36 / 22 | 0.0869 (0.174) | - (-) |

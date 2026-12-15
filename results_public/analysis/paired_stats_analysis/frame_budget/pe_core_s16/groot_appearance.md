# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference pe_core_s16@16 (R1 14.83, 8.224 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 15.12 | 4.888 | +0.3 [-1.7, +2.3] | -0.0 [-1.5, +1.4] | 7 / 6 | 1 (1) | +0.01 | 1.17 [0.34, 4.20] | -1.5 | equivalent |
| pe_core_s16@4 | 9.01 | 13.642 | -5.8 [-9.3, -2.3] | -7.1 [-10.1, -4.1] | 10 / 30 | 0.00222 (0.00444) | -0.18 | 0.33 [0.15, 0.70] | -8.7 | not shown |
| pe_core_s16@2 | 7.56 | 23.205 | -7.3 [-11.0, -3.8] | -9.9 [-13.3, -6.6] | 10 / 35 | 0.000247 (0.000741) | -0.23 | 0.29 [0.13, 0.59] | -10.5 | not shown |
| pe_core_s16@1 | 6.40 | 10.706 | -8.4 [-12.2, -4.7] | -11.5 [-15.1, -8.0] | 10 / 39 | <1e-4 (0.000154) | -0.28 | 0.26 [0.11, 0.52] | -11.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@8 | pe_core_s16@16 | +0.3 | - | 7 / 6 | 1 (1) | - (-) |
| pe_core_s16@8 | pe_core_s16@4 | +6.1 | - | 29 / 8 | 0.000753 (0.00452) | - (-) |
| pe_core_s16@8 | pe_core_s16@2 | +7.6 | - | 35 / 9 | 0.000106 (0.000848) | - (-) |
| pe_core_s16@8 | pe_core_s16@1 | +8.7 | - | 40 / 10 | <1e-4 (0.000239) | - (-) |
| pe_core_s16@16 | pe_core_s16@4 | +5.8 | - | 30 / 10 | 0.00222 (0.0111) | - (-) |
| pe_core_s16@16 | pe_core_s16@2 | +7.3 | - | 35 / 10 | 0.000247 (0.00173) | - (-) |
| pe_core_s16@16 | pe_core_s16@1 | +8.4 | - | 39 / 10 | <1e-4 (0.000346) | - (-) |
| pe_core_s16@4 | pe_core_s16@2 | +1.5 | - | 9 / 4 | 0.267 (0.844) | - (-) |
| pe_core_s16@4 | pe_core_s16@1 | +2.6 | - | 25 / 16 | 0.211 (0.844) | - (-) |
| pe_core_s16@2 | pe_core_s16@1 | +1.2 | - | 20 / 16 | 0.618 (1) | - (-) |

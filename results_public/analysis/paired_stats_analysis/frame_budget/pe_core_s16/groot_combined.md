# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference pe_core_s16@16 (R1 15.70, 8.224 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@8 * | 15.70 | 4.888 | +0.0 [-2.3, +2.3] | -1.2 [-2.9, +0.3] | 8 / 8 | 1 (1) | +0.00 | 1.00 [0.33, 3.06] | -1.7 | equivalent |
| pe_core_s16@4 * | 11.63 | 13.642 | -4.1 [-7.8, -0.3] | -6.4 [-9.5, -3.4] | 15 / 29 | 0.0488 (0.0975) | -0.12 | 0.52 [0.26, 1.00] | -7.3 | not shown |
| pe_core_s16@2 | 9.30 | 23.205 | -6.4 [-10.5, -2.3] | -10.1 [-13.6, -6.7] | 15 / 37 | 0.00319 (0.00956) | -0.19 | 0.41 [0.21, 0.76] | -9.9 | not shown |
| pe_core_s16@1 | 6.10 | 10.706 | -9.6 [-13.7, -5.5] | -12.9 [-16.5, -9.3] | 10 / 43 | <1e-4 (<1e-4) | -0.32 | 0.23 [0.10, 0.47] | -13.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@16, pe_core_s16@8, pe_core_s16@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@16 | pe_core_s16@8 | +0.0 | - | 8 / 8 | 1 (1) | - (-) |
| pe_core_s16@16 | pe_core_s16@4 | +4.1 | - | 29 / 15 | 0.0488 (0.195) | - (-) |
| pe_core_s16@16 | pe_core_s16@2 | +6.4 | - | 37 / 15 | 0.00319 (0.0223) | - (-) |
| pe_core_s16@16 | pe_core_s16@1 | +9.6 | - | 43 / 10 | <1e-4 (<1e-4) | - (-) |
| pe_core_s16@8 | pe_core_s16@4 | +4.1 | - | 27 / 13 | 0.0385 (0.192) | - (-) |
| pe_core_s16@8 | pe_core_s16@2 | +6.4 | - | 34 / 12 | 0.00164 (0.0131) | - (-) |
| pe_core_s16@8 | pe_core_s16@1 | +9.6 | - | 41 / 8 | <1e-4 (<1e-4) | - (-) |
| pe_core_s16@4 | pe_core_s16@2 | +2.3 | - | 11 / 3 | 0.0574 (0.195) | - (-) |
| pe_core_s16@4 | pe_core_s16@1 | +5.5 | - | 31 / 12 | 0.0054 (0.0324) | - (-) |
| pe_core_s16@2 | pe_core_s16@1 | +3.2 | - | 27 / 16 | 0.126 (0.253) | - (-) |

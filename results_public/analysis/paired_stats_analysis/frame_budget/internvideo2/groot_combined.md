# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference internvideo2@16 (R1 25.00, 69.439 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 25.29 | 49.412 | +0.3 [-2.9, +3.5] | -0.6 [-2.6, +1.4] | 16 / 15 | 1 (1) | +0.01 | 1.07 [0.49, 2.32] | -2.6 | equivalent |
| internvideo2@4 * | 20.93 | 94.298 | -4.1 [-7.8, -0.6] | -5.2 [-7.9, -2.5] | 12 / 26 | 0.0336 (0.0671) | -0.10 | 0.46 [0.21, 0.95] | -7.0 | not shown |
| internvideo2@2 | 13.37 | 187.54 | -11.6 [-16.0, -7.6] | -13.6 [-17.3, -10.1] | 10 / 50 | <1e-4 (<1e-4) | -0.30 | 0.20 [0.09, 0.40] | -15.1 | not shown |
| internvideo2@1 | 10.47 | 370.523 | -14.5 [-19.5, -9.9] | -16.5 [-20.7, -12.4] | 15 / 65 | <1e-4 (<1e-4) | -0.39 | 0.23 [0.12, 0.41] | -18.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@8 | internvideo2@16 | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| internvideo2@8 | internvideo2@4 | +4.4 | - | 26 / 11 | 0.0201 (0.0803) | - (-) |
| internvideo2@8 | internvideo2@2 | +11.9 | - | 47 / 6 | <1e-4 (<1e-4) | - (-) |
| internvideo2@8 | internvideo2@1 | +14.8 | - | 63 / 12 | <1e-4 (<1e-4) | - (-) |
| internvideo2@16 | internvideo2@4 | +4.1 | - | 26 / 12 | 0.0336 (0.101) | - (-) |
| internvideo2@16 | internvideo2@2 | +11.6 | - | 50 / 10 | <1e-4 (<1e-4) | - (-) |
| internvideo2@16 | internvideo2@1 | +14.5 | - | 65 / 15 | <1e-4 (<1e-4) | - (-) |
| internvideo2@4 | internvideo2@2 | +7.6 | - | 35 / 9 | 0.000106 (0.00053) | - (-) |
| internvideo2@4 | internvideo2@1 | +10.5 | - | 53 / 17 | <1e-4 (0.000115) | - (-) |
| internvideo2@2 | internvideo2@1 | +2.9 | - | 28 / 18 | 0.184 (0.368) | - (-) |

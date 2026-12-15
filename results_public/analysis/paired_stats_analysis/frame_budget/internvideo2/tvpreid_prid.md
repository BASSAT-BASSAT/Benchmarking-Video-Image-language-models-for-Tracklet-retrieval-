# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:59+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference internvideo2@16 (R1 31.69, 68.877 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 30.99 | 47.249 | -0.7 [-3.5, +2.1] | -0.7 [-4.2, +2.8] | -0.2 [-2.2, +1.8] | 7 / 9 | 0.804 (0.804) | 0.845 (0.845) | -0.02 | 0.78 [0.25, 2.35] | -3.5 | equivalent |
| internvideo2@4 * | 28.17 | 94.341 | -3.5 [-6.0, -1.1] | -3.5 [-6.7, -0.7] | -1.6 [-3.7, +0.3] | 2 / 12 | 0.0129 (0.0388) | 0.0366 (0.146) | -0.08 | 0.17 [0.02, 0.75] | -6.3 | not shown |
| internvideo2@2 * | 27.82 | 189.218 | -3.9 [-7.7, -0.4] | -3.9 [-8.8, +1.1] | -2.2 [-5.6, +1.4] | 9 / 20 | 0.0614 (0.123) | 0.157 (0.313) | -0.08 | 0.45 [0.18, 1.03] | -8.1 | not shown |
| internvideo2@1 * | 24.30 | 376.871 | -7.4 [-12.7, -2.5] | -7.4 [-14.1, -0.7] | -4.8 [-10.2, +0.6] | 17 / 38 | 0.00646 (0.0258) | 0.0456 (0.146) | -0.17 | 0.45 [0.24, 0.81] | -13.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4, internvideo2@2, internvideo2@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +0.7 | [-2.8, +4.2] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| internvideo2@16 | internvideo2@4 | +3.5 | [+0.7, +6.7] | 12 / 2 | 0.0129 (0.114) | 0.0366 (0.366) |
| internvideo2@16 | internvideo2@2 | +3.9 | [-1.1, +8.8] | 20 / 9 | 0.0614 (0.402) | 0.157 (0.94) |
| internvideo2@16 | internvideo2@1 | +7.4 | [+0.7, +14.1] | 38 / 17 | 0.00646 (0.0646) | 0.0456 (0.41) |
| internvideo2@8 | internvideo2@4 | +2.8 | [+0.0, +6.0] | 11 / 3 | 0.0574 (0.402) | 0.122 (0.853) |
| internvideo2@8 | internvideo2@2 | +3.2 | [-1.4, +7.7] | 19 / 10 | 0.136 (0.68) | 0.252 (1) |
| internvideo2@8 | internvideo2@1 | +6.7 | [+0.4, +13.0] | 36 / 17 | 0.0127 (0.114) | 0.0567 (0.454) |
| internvideo2@4 | internvideo2@2 | +0.4 | [-3.5, +4.2] | 10 / 9 | 1 (1) | 1 (1) |
| internvideo2@4 | internvideo2@1 | +3.9 | [-2.5, +10.2] | 32 / 21 | 0.169 (0.68) | 0.291 (1) |
| internvideo2@2 | internvideo2@1 | +3.5 | [-3.2, +10.2] | 34 / 24 | 0.237 (0.711) | 0.359 (1) |

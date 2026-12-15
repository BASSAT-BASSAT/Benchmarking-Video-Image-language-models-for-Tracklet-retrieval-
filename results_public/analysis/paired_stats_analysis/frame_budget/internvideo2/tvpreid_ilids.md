# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference internvideo2@16 (R1 10.67, 70.525 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@1 * | 16.00 | 377.763 | +5.3 [-0.7, +11.3] | +5.3 [-2.0, +12.7] | +1.9 [-3.9, +7.7] | 14 / 6 | 0.115 (0.461) | 0.213 (0.854) | +0.16 | 2.33 [0.84, 7.41] | -0.7 | non-inferior |
| internvideo2@8 * | 14.00 | 47.476 | +3.3 [-0.7, +7.3] | +3.3 [-1.3, +8.0] | +2.2 [-1.2, +5.6] | 7 / 2 | 0.18 (0.539) | 0.288 (0.863) | +0.10 | 3.50 [0.67, 34.53] | -0.7 | non-inferior |
| internvideo2@4 * | 11.33 | 94.513 | +0.7 [-3.3, +5.3] | +0.7 [-4.7, +6.0] | +0.7 [-3.7, +5.0] | 6 / 5 | 1 (1) | 1 (1) | +0.02 | 1.20 [0.31, 4.97] | -4.0 | non-inferior |
| internvideo2@2 * | 10.67 | 189.484 | +0.0 [-4.7, +4.7] | +0.0 [-5.3, +5.3] | -1.5 [-6.2, +3.2] | 6 / 6 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.27, 3.74] | -4.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@1, internvideo2@8, internvideo2@4, internvideo2@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@1 | internvideo2@8 | +2.0 | [-6.0, +10.0] | 12 / 9 | 0.664 (1) | 0.744 (1) |
| internvideo2@1 | internvideo2@4 | +4.7 | [-2.7, +12.7] | 14 / 7 | 0.189 (1) | 0.312 (1) |
| internvideo2@1 | internvideo2@16 | +5.3 | [-2.0, +12.7] | 14 / 6 | 0.115 (1) | 0.213 (1) |
| internvideo2@1 | internvideo2@2 | +5.3 | [-2.0, +13.3] | 14 / 6 | 0.115 (1) | 0.233 (1) |
| internvideo2@8 | internvideo2@4 | +2.7 | [-2.0, +8.0] | 6 / 2 | 0.289 (1) | 0.435 (1) |
| internvideo2@8 | internvideo2@16 | +3.3 | [-1.3, +8.0] | 7 / 2 | 0.18 (1) | 0.288 (1) |
| internvideo2@8 | internvideo2@2 | +3.3 | [-2.0, +9.3] | 8 / 3 | 0.227 (1) | 0.375 (1) |
| internvideo2@4 | internvideo2@16 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| internvideo2@4 | internvideo2@2 | +0.7 | [-1.3, +3.3] | 2 / 1 | 1 (1) | 1 (1) |
| internvideo2@16 | internvideo2@2 | +0.0 | [-5.3, +5.3] | 6 / 6 | 1 (1) | 1 (1) |

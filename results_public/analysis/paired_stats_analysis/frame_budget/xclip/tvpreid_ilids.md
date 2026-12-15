# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:12+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference xclip@16 (R1 3.33, 8.487 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@8 * | 4.00 | 5.781 | +0.7 [-2.0, +3.3] | +0.7 [-2.0, +3.3] | +0.7 [-2.1, +3.6] | 3 / 2 | 1 (1) | 1 (1) | +0.04 | 1.50 [0.17, 17.96] | -2.0 | equivalent |
| xclip@4 * | 4.00 | 11.667 | +0.7 [-2.0, +3.3] | +0.7 [-2.7, +4.0] | -1.4 [-4.4, +1.5] | 3 / 2 | 1 (1) | 1 (1) | +0.04 | 1.50 [0.17, 17.96] | -2.0 | equivalent |
| xclip@2 * | 3.33 | 23.461 | +0.0 [-3.3, +3.3] | +0.0 [-3.3, +4.0] | -2.3 [-5.6, +0.8] | 3 / 3 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.13, 7.47] | -2.7 | equivalent |
| xclip@1 * | 2.00 | 43.356 | -1.3 [-5.3, +2.0] | -1.3 [-6.0, +3.3] | -2.2 [-7.2, +2.2] | 3 / 5 | 0.727 (1) | 0.78 (1) | -0.08 | 0.60 [0.09, 3.08] | -5.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@8, xclip@4, xclip@2, xclip@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@8 | xclip@4 | +0.0 | [-4.0, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| xclip@8 | xclip@16 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@8 | xclip@2 | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| xclip@8 | xclip@1 | +2.0 | [-1.3, +5.3] | 5 / 2 | 0.453 (1) | 0.452 (1) |
| xclip@4 | xclip@16 | +0.7 | [-2.7, +4.0] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@4 | xclip@2 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@4 | xclip@1 | +2.0 | [-2.7, +7.3] | 6 / 3 | 0.508 (1) | 0.625 (1) |
| xclip@16 | xclip@2 | +0.0 | [-4.0, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| xclip@16 | xclip@1 | +1.3 | [-3.3, +6.0] | 5 / 3 | 0.727 (1) | 0.78 (1) |
| xclip@2 | xclip@1 | +1.3 | [-3.3, +6.7] | 5 / 3 | 0.727 (1) | 0.814 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:50+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference irra@16 (R1 24.00, 3.882 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 24.00 | 3.821 | +0.0 [-4.7, +4.7] | +0.0 [-6.0, +6.0] | +0.9 [-2.7, +4.3] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.7 | equivalent |
| irra@4 * | 19.33 | 4.791 | -4.7 [-10.0, +0.7] | -4.7 [-10.7, +1.3] | -2.7 [-7.1, +1.8] | 5 / 12 | 0.143 (0.43) | 0.195 (0.586) | -0.11 | 0.42 [0.11, 1.27] | -9.3 | not shown |
| irra@1 * | 19.33 | 6.292 | -4.7 [-11.3, +2.0] | -4.7 [-13.3, +3.3] | -4.9 [-11.5, +1.4] | 10 / 17 | 0.248 (0.496) | 0.339 (0.679) | -0.11 | 0.59 [0.24, 1.36] | -12.0 | not shown |
| irra@2 * | 17.33 | 4.856 | -6.7 [-12.7, -0.7] | -6.7 [-14.0, +0.7] | -6.0 [-12.2, -0.0] | 7 / 17 | 0.0639 (0.256) | 0.118 (0.471) | -0.17 | 0.41 [0.14, 1.04] | -12.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8, irra@4, irra@1, irra@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@8 | irra@16 | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@8 | irra@4 | +4.7 | [-0.7, +10.7] | 12 / 5 | 0.143 (1) | 0.174 (1) |
| irra@8 | irra@1 | +4.7 | [-3.3, +12.7] | 16 / 9 | 0.23 (1) | 0.329 (1) |
| irra@8 | irra@2 | +6.7 | [+0.0, +13.3] | 16 / 6 | 0.0525 (0.525) | 0.0856 (0.856) |
| irra@16 | irra@4 | +4.7 | [-1.3, +10.7] | 12 / 5 | 0.143 (1) | 0.195 (1) |
| irra@16 | irra@1 | +4.7 | [-3.3, +13.3] | 17 / 10 | 0.248 (1) | 0.339 (1) |
| irra@16 | irra@2 | +6.7 | [-0.7, +14.0] | 17 / 7 | 0.0639 (0.575) | 0.118 (1) |
| irra@4 | irra@1 | +0.0 | [-7.3, +8.0] | 11 / 11 | 1 (1) | 1 (1) |
| irra@4 | irra@2 | +2.0 | [-2.0, +6.0] | 6 / 3 | 0.508 (1) | 0.509 (1) |
| irra@1 | irra@2 | +2.0 | [-6.0, +10.0] | 14 / 11 | 0.69 (1) | 0.748 (1) |

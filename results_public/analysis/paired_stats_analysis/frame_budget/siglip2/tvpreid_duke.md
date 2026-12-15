# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2@16 (R1 22.55, 53.331 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 21.14 | 53.256 | -1.4 [-3.2, +0.3] | -1.4 [-3.4, +0.6] | -2.3 [-3.7, -0.9] | 49 / 66 | 0.135 (0.135) | 0.2 (0.2) | -0.03 | 0.74 [0.50, 1.09] | -3.1 | equivalent |
| siglip2@4 | 15.67 | 53.41 | -6.9 [-9.0, -4.8] | -6.9 [-9.5, -4.3] | -8.3 [-10.4, -6.2] | 43 / 126 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.18 | 0.34 [0.24, 0.49] | -9.0 | not shown |
| siglip2@1 | 15.34 | 54.599 | -7.2 [-9.5, -5.0] | -7.2 [-10.0, -4.5] | -10.3 [-12.7, -7.8] | 57 / 144 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.18 | 0.40 [0.29, 0.54] | -9.5 | not shown |
| siglip2@2 | 13.27 | 53.595 | -9.3 [-11.5, -7.0] | -9.3 [-12.1, -6.5] | -11.9 [-14.3, -9.4] | 47 / 159 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.24 | 0.30 [0.21, 0.41] | -11.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@16 | siglip2@8 | +1.4 | [-0.6, +3.4] | 66 / 49 | 0.135 (0.285) | 0.2 (0.536) |
| siglip2@16 | siglip2@4 | +6.9 | [+4.3, +9.5] | 126 / 43 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@16 | siglip2@1 | +7.2 | [+4.5, +10.0] | 144 / 57 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@16 | siglip2@2 | +9.3 | [+6.5, +12.1] | 159 / 47 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@8 | siglip2@4 | +5.5 | [+3.0, +8.0] | 108 / 42 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@8 | siglip2@1 | +5.8 | [+3.1, +8.6] | 133 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@8 | siglip2@2 | +7.9 | [+5.1, +10.5] | 139 / 44 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2@4 | siglip2@1 | +0.3 | [-2.6, +3.2] | 105 / 101 | 0.834 (0.834) | 0.872 (0.872) |
| siglip2@4 | siglip2@2 | +2.4 | [+1.2, +3.6] | 42 / 13 | 0.000114 (0.000454) | 0.0003 (0.0012) |
| siglip2@1 | siglip2@2 | +2.1 | [-0.8, +5.0] | 116 / 91 | 0.0951 (0.285) | 0.179 (0.536) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:11+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 16.00, 3.211 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@reversed8 * | 16.00 | 3.114 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 16.00 | 3.194 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@protocol * | 15.33 | 11.899 | -0.7 [-2.7, +1.3] | -0.7 [-4.0, +2.0] | -0.8 [-3.2, +1.4] | 1 / 2 | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -3.3 | equivalent |
| siglip2_b16@repeat8 * | 12.00 | 4.977 | -4.0 [-8.7, +0.7] | -4.0 [-10.7, +2.7] | -5.4 [-10.3, -0.6] | 4 / 10 | 0.18 (0.898) | 0.329 (1) | -0.12 | 0.40 [0.09, 1.39] | -9.3 | not shown |
| siglip2_b16@single * | 12.00 | 173.169 | -4.0 [-8.7, +0.7] | -4.0 [-10.7, +2.7] | -5.4 [-10.3, -0.6] | 4 / 10 | 0.18 (0.898) | 0.329 (1) | -0.12 | 0.40 [0.09, 1.39] | -9.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@reversed8, siglip2_b16@shuffled8, siglip2_b16@protocol, siglip2_b16@repeat8, siglip2_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@protocol | +0.7 | [-2.0, +4.0] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +4.0 | [-2.7, +10.7] | 10 / 4 | 0.18 (1) | 0.329 (1) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@protocol | +0.7 | [-2.0, +4.0] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +4.0 | [-2.7, +10.7] | 10 / 4 | 0.18 (1) | 0.329 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@protocol | +0.7 | [-2.0, +4.0] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +4.0 | [-2.7, +10.7] | 10 / 4 | 0.18 (1) | 0.329 (1) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +3.3 | [-2.7, +9.3] | 9 / 4 | 0.267 (1) | 0.401 (1) |

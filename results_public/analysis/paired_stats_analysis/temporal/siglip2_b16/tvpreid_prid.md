# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:22+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 23.24, 3.043 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@protocol * | 27.11 | 7.749 | +3.9 [+1.1, +7.0] | +3.9 [+0.4, +7.4] | +2.8 [+0.5, +5.2] | 15 / 4 | 0.0192 (0.0961) | 0.0509 (0.254) | +0.09 | 3.75 [1.19, 15.52] | +1.1 | non-inferior |
| siglip2_b16@repeat8 * | 23.59 | 3.814 | +0.4 [-3.9, +4.6] | +0.4 [-4.2, +4.9] | -1.7 [-5.3, +1.8] | 18 / 17 | 1 (1) | 1 (1) | +0.01 | 1.06 [0.51, 2.19] | -3.5 | equivalent |
| siglip2_b16@single * | 23.59 | 85.772 | +0.4 [-3.9, +4.6] | +0.4 [-4.2, +4.9] | -1.7 [-5.3, +1.8] | 18 / 17 | 1 (1) | 1 (1) | +0.01 | 1.06 [0.51, 2.19] | -3.5 | equivalent |
| siglip2_b16@reversed8 * | 23.24 | 2.991 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 23.24 | 2.945 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@protocol, siglip2_b16@repeat8, siglip2_b16@single, siglip2_b16@reversed8, siglip2_b16@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@protocol | siglip2_b16@repeat8 | +3.5 | [-1.4, +8.5] | 23 / 13 | 0.132 (1) | 0.219 (1) |
| siglip2_b16@protocol | siglip2_b16@single | +3.5 | [-1.4, +8.5] | 23 / 13 | 0.132 (1) | 0.219 (1) |
| siglip2_b16@protocol | siglip2_b16@ordered8 | +3.9 | [+0.4, +7.4] | 15 / 4 | 0.0192 (0.192) | 0.0509 (0.509) |
| siglip2_b16@protocol | siglip2_b16@reversed8 | +3.9 | [+0.4, +7.4] | 15 / 4 | 0.0192 (0.192) | 0.0509 (0.509) |
| siglip2_b16@repeat8 | siglip2_b16@single | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@repeat8 | siglip2_b16@ordered8 | +0.4 | [-4.2, +4.9] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2_b16@repeat8 | siglip2_b16@reversed8 | +0.4 | [-4.2, +4.9] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2_b16@single | siglip2_b16@ordered8 | +0.4 | [-4.2, +4.9] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2_b16@single | siglip2_b16@reversed8 | +0.4 | [-4.2, +4.9] | 18 / 17 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |

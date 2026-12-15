# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2@ordered8 (R1 35.21, 57.005 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 37.32 | 54.127 | +2.1 [-1.1, +5.6] | +2.1 [-1.4, +6.0] | +1.4 [-0.9, +3.9] | 15 / 9 | 0.307 (1) | 0.363 (1) | +0.04 | 1.67 [0.68, 4.32] | -1.1 | non-inferior |
| siglip2@reversed8 * | 35.21 | 56.828 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 35.21 | 56.447 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 * | 32.04 | 58.973 | -3.2 [-7.7, +1.4] | -3.2 [-8.5, +2.1] | -4.4 [-7.9, -0.9] | 17 / 26 | 0.222 (1) | 0.308 (1) | -0.07 | 0.65 [0.33, 1.25] | -7.7 | not shown |
| siglip2@single * | 32.04 | 58.338 | -3.2 [-7.7, +1.4] | -3.2 [-8.5, +2.1] | -4.4 [-7.9, -0.9] | 17 / 26 | 0.222 (1) | 0.308 (1) | -0.07 | 0.65 [0.33, 1.25] | -7.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +2.1 | [-1.4, +6.0] | 15 / 9 | 0.307 (1) | 0.363 (1) |
| siglip2@protocol | siglip2@reversed8 | +2.1 | [-1.4, +6.0] | 15 / 9 | 0.307 (1) | 0.363 (1) |
| siglip2@protocol | siglip2@shuffled8 | +2.1 | [-1.4, +6.0] | 15 / 9 | 0.307 (1) | 0.363 (1) |
| siglip2@protocol | siglip2@repeat8 | +5.3 | [-0.4, +10.9] | 33 / 18 | 0.0489 (0.489) | 0.0955 (0.955) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@repeat8 | +3.2 | [-2.1, +8.5] | 26 / 17 | 0.222 (1) | 0.308 (1) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@repeat8 | +3.2 | [-2.1, +8.5] | 26 / 17 | 0.222 (1) | 0.308 (1) |
| siglip2@shuffled8 | siglip2@repeat8 | +3.2 | [-2.1, +8.5] | 26 / 17 | 0.222 (1) | 0.308 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:57+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2@ordered8 (R1 18.67, 56.942 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@reversed8 * | 18.67 | 56.707 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 18.67 | 57.157 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@protocol * | 18.00 | 54.298 | -0.7 [-4.0, +2.7] | -0.7 [-4.7, +3.3] | +0.9 [-1.8, +3.7] | 3 / 4 | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.0 | equivalent |
| siglip2@repeat8 * | 17.33 | 62.218 | -1.3 [-4.7, +2.0] | -1.3 [-4.7, +2.0] | -0.8 [-3.4, +1.8] | 2 / 4 | 0.688 (1) | 0.686 (1) | -0.03 | 0.50 [0.05, 3.49] | -4.0 | equivalent |
| siglip2@single * | 17.33 | 61.617 | -1.3 [-4.7, +2.0] | -1.3 [-4.7, +2.0] | -0.8 [-3.4, +1.8] | 2 / 4 | 0.688 (1) | 0.686 (1) | -0.03 | 0.50 [0.05, 3.49] | -4.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@reversed8, siglip2@shuffled8, siglip2@protocol, siglip2@repeat8, siglip2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@protocol | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@repeat8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.686 (1) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@protocol | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@repeat8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.686 (1) |
| siglip2@shuffled8 | siglip2@protocol | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@shuffled8 | siglip2@repeat8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.686 (1) |
| siglip2@protocol | siglip2@repeat8 | +0.7 | [-3.3, +5.3] | 5 / 4 | 1 (1) | 1 (1) |

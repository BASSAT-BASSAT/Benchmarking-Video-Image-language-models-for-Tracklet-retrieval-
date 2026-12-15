# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:12+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 30.99, 46.224 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@protocol * | 31.69 | 68.877 | +0.7 [-2.1, +3.5] | +0.7 [-2.8, +4.2] | +0.2 [-1.8, +2.2] | 9 / 7 | 0.804 (1) | 0.845 (1) | +0.02 | 1.29 [0.43, 4.06] | -2.1 | equivalent |
| internvideo2@reversed8 * | 31.34 | 46.2 | +0.4 [-0.7, +1.8] | +0.4 [-0.7, +1.8] | +0.3 [-0.4, +1.1] | 2 / 1 | 1 (1) | 1 (1) | +0.01 | 2.00 [0.10, 117.99] | -0.7 | equivalent |
| internvideo2@shuffled8 * | 30.28 | 46.324 | -0.7 [-2.1, +0.7] | -0.7 [-2.1, +0.7] | -0.3 [-1.4, +0.6] | 1 / 3 | 0.625 (1) | 0.626 (1) | -0.02 | 0.33 [0.01, 4.15] | -1.8 | equivalent |
| internvideo2@repeat8 * | 26.41 | 369.73 | -4.6 [-9.2, -0.4] | -4.6 [-10.2, +1.1] | -4.7 [-9.0, -0.5] | 14 / 27 | 0.0596 (0.298) | 0.156 (0.779) | -0.10 | 0.52 [0.25, 1.02] | -9.5 | not shown |
| internvideo2@single * | 26.41 | 364.504 | -4.6 [-9.2, -0.4] | -4.6 [-10.2, +1.1] | -4.7 [-9.0, -0.5] | 14 / 27 | 0.0596 (0.298) | 0.156 (0.779) | -0.10 | 0.52 [0.25, 1.02] | -9.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@protocol, internvideo2@reversed8, internvideo2@shuffled8, internvideo2@repeat8, internvideo2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@reversed8 | +0.4 | [-3.2, +3.9] | 9 / 8 | 1 (1) | 1 (1) |
| internvideo2@protocol | internvideo2@ordered8 | +0.7 | [-2.8, +4.2] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| internvideo2@protocol | internvideo2@shuffled8 | +1.4 | [-1.8, +4.9] | 10 / 6 | 0.454 (1) | 0.545 (1) |
| internvideo2@protocol | internvideo2@repeat8 | +5.3 | [-0.4, +10.9] | 27 / 12 | 0.0237 (0.237) | 0.0955 (0.955) |
| internvideo2@reversed8 | internvideo2@ordered8 | +0.4 | [-0.7, +1.8] | 2 / 1 | 1 (1) | 1 (1) |
| internvideo2@reversed8 | internvideo2@shuffled8 | +1.1 | [-0.4, +2.8] | 4 / 1 | 0.375 (1) | 0.371 (1) |
| internvideo2@reversed8 | internvideo2@repeat8 | +4.9 | [-0.7, +10.6] | 27 / 13 | 0.0385 (0.346) | 0.121 (1) |
| internvideo2@ordered8 | internvideo2@shuffled8 | +0.7 | [-0.7, +2.1] | 3 / 1 | 0.625 (1) | 0.626 (1) |
| internvideo2@ordered8 | internvideo2@repeat8 | +4.6 | [-1.1, +10.2] | 27 / 14 | 0.0596 (0.477) | 0.156 (1) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +3.9 | [-1.8, +9.5] | 25 / 14 | 0.108 (0.757) | 0.224 (1) |

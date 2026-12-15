# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:11+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 14.00, 46.347 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@repeat8 * | 14.67 | 372.034 | +0.7 [-4.0, +6.0] | +0.7 [-6.0, +7.3] | -1.7 [-6.9, +3.5] | 8 / 7 | 1 (1) | 1 (1) | +0.02 | 1.14 [0.36, 3.70] | -4.7 | non-inferior |
| internvideo2@single * | 14.67 | 371.952 | +0.7 [-4.0, +6.0] | +0.7 [-6.0, +7.3] | -1.7 [-6.9, +3.5] | 8 / 7 | 1 (1) | 1 (1) | +0.02 | 1.14 [0.36, 3.70] | -4.7 | non-inferior |
| internvideo2@reversed8 * | 13.33 | 46.577 | -0.7 [-2.0, +0.0] | -0.7 [-2.0, +0.0] | -0.5 [-1.9, +0.7] | 0 / 1 | 1 (1) | 1 (1) | -0.02 | 0.33 [0.00, 39.00] | -2.0 | equivalent |
| internvideo2@shuffled8 * | 12.67 | 46.183 | -1.3 [-3.3, +0.0] | -1.3 [-3.3, +0.0] | -1.0 [-2.8, +0.5] | 0 / 2 | 0.5 (1) | 0.504 (1) | -0.04 | 0.20 [0.00, 5.32] | -2.7 | equivalent |
| internvideo2@protocol * | 10.67 | 70.525 | -3.3 [-7.3, +0.7] | -3.3 [-8.0, +1.3] | -2.2 [-5.6, +1.2] | 2 / 7 | 0.18 (0.898) | 0.288 (1) | -0.10 | 0.29 [0.03, 1.50] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@repeat8, internvideo2@single, internvideo2@reversed8, internvideo2@shuffled8, internvideo2@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@repeat8 | internvideo2@single | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| internvideo2@repeat8 | internvideo2@ordered8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| internvideo2@repeat8 | internvideo2@reversed8 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.853 (1) |
| internvideo2@repeat8 | internvideo2@shuffled8 | +2.0 | [-4.7, +8.7] | 10 / 7 | 0.629 (1) | 0.717 (1) |
| internvideo2@single | internvideo2@ordered8 | +0.7 | [-6.0, +7.3] | 8 / 7 | 1 (1) | 1 (1) |
| internvideo2@single | internvideo2@reversed8 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.853 (1) |
| internvideo2@single | internvideo2@shuffled8 | +2.0 | [-4.7, +8.7] | 10 / 7 | 0.629 (1) | 0.717 (1) |
| internvideo2@ordered8 | internvideo2@reversed8 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |
| internvideo2@ordered8 | internvideo2@shuffled8 | +1.3 | [+0.0, +3.3] | 2 / 0 | 0.5 (1) | 0.504 (1) |
| internvideo2@reversed8 | internvideo2@shuffled8 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |

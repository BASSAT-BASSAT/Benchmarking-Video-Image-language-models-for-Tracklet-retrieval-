# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16@ordered8 (R1 12.44, 3.055 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@protocol * | 13.68 | 2.913 | +1.2 [-0.2, +2.7] | +1.2 [-0.4, +2.9] | +2.2 [+0.8, +3.6] | 48 / 33 | 0.119 (0.358) | 0.181 (0.543) | +0.04 | 1.45 [0.91, 2.34] | -0.2 | equivalent |
| siglip2_b16@reversed8 * | 12.44 | 3.086 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@shuffled8 * | 12.44 | 3.038 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16@repeat8 | 8.62 | 3.347 | -3.8 [-5.7, -1.9] | -3.8 [-6.1, -1.6] | -5.1 [-7.1, -3.1] | 44 / 90 | <1e-4 (0.000437) | 0.0016 (0.008) | -0.12 | 0.49 [0.33, 0.71] | -5.7 | not shown |
| siglip2_b16@single | 8.62 | 3.234 | -3.8 [-5.7, -1.9] | -3.8 [-6.1, -1.6] | -5.1 [-7.1, -3.1] | 44 / 90 | <1e-4 (0.000437) | 0.0016 (0.008) | -0.12 | 0.49 [0.33, 0.71] | -5.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@ordered8, siglip2_b16@protocol, siglip2_b16@reversed8, siglip2_b16@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@protocol | siglip2_b16@ordered8 | +1.2 | [-0.4, +2.9] | 48 / 33 | 0.119 (0.716) | 0.181 (1) |
| siglip2_b16@protocol | siglip2_b16@reversed8 | +1.2 | [-0.4, +2.9] | 48 / 33 | 0.119 (0.716) | 0.181 (1) |
| siglip2_b16@protocol | siglip2_b16@shuffled8 | +1.2 | [-0.4, +2.9] | 48 / 33 | 0.119 (0.716) | 0.181 (1) |
| siglip2_b16@protocol | siglip2_b16@repeat8 | +5.1 | [+2.7, +7.4] | 105 / 44 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16@ordered8 | siglip2_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@ordered8 | siglip2_b16@repeat8 | +3.8 | [+1.6, +6.1] | 90 / 44 | <1e-4 (0.000787) | 0.0016 (0.0144) |
| siglip2_b16@reversed8 | siglip2_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16@reversed8 | siglip2_b16@repeat8 | +3.8 | [+1.6, +6.1] | 90 / 44 | <1e-4 (0.000787) | 0.0016 (0.0144) |
| siglip2_b16@shuffled8 | siglip2_b16@repeat8 | +3.8 | [+1.6, +6.1] | 90 / 44 | <1e-4 (0.000787) | 0.0016 (0.0144) |

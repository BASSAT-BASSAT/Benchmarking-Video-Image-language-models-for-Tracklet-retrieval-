# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:25+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2_b16_ft@ordered8 (R1 43.62, 3.074 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@reversed8 * | 43.62 | 3.082 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@shuffled8 * | 43.62 | 3.084 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2_b16_ft@protocol * | 43.37 | 2.724 | -0.2 [-2.1, +1.6] | -0.2 [-2.4, +1.9] | +0.9 [-0.5, +2.4] | 63 / 66 | 0.86 (1) | 0.884 (1) | -0.01 | 0.95 [0.67, 1.37] | -2.1 | equivalent |
| siglip2_b16_ft@repeat8 | 34.83 | 3.47 | -8.8 [-11.3, -6.4] | -8.8 [-11.7, -5.7] | -8.0 [-10.2, -5.7] | 63 / 169 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.18 | 0.37 [0.27, 0.50] | -11.3 | not shown |
| siglip2_b16_ft@single | 34.83 | 3.334 | -8.8 [-11.3, -6.4] | -8.8 [-11.7, -5.7] | -8.0 [-10.2, -5.7] | 63 / 169 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.18 | 0.37 [0.27, 0.50] | -11.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@ordered8, siglip2_b16_ft@reversed8, siglip2_b16_ft@shuffled8, siglip2_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@protocol | +0.2 | [-1.9, +2.4] | 66 / 63 | 0.86 (1) | 0.884 (1) |
| siglip2_b16_ft@ordered8 | siglip2_b16_ft@repeat8 | +8.8 | [+5.7, +11.7] | 169 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@protocol | +0.2 | [-1.9, +2.4] | 66 / 63 | 0.86 (1) | 0.884 (1) |
| siglip2_b16_ft@reversed8 | siglip2_b16_ft@repeat8 | +8.8 | [+5.7, +11.7] | 169 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@protocol | +0.2 | [-1.9, +2.4] | 66 / 63 | 0.86 (1) | 0.884 (1) |
| siglip2_b16_ft@shuffled8 | siglip2_b16_ft@repeat8 | +8.8 | [+5.7, +11.7] | 169 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@protocol | siglip2_b16_ft@repeat8 | +8.5 | [+5.6, +11.5] | 165 / 62 | <1e-4 (<1e-4) | <1e-4 (0.001) |

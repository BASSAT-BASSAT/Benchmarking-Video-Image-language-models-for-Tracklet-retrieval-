# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:57+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference siglip2@ordered8 (R1 21.14, 56.084 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@protocol * | 22.55 | 53.331 | +1.4 [-0.3, +3.2] | +1.4 [-0.6, +3.4] | +2.3 [+0.9, +3.7] | 66 / 49 | 0.135 (0.406) | 0.2 (0.6) | +0.03 | 1.35 [0.92, 1.99] | -0.2 | equivalent |
| siglip2@reversed8 * | 21.14 | 56.273 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@shuffled8 * | 21.14 | 56.171 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| siglip2@repeat8 | 17.50 | 58.163 | -3.6 [-5.7, -1.5] | -3.6 [-6.2, -1.0] | -4.9 [-7.1, -2.6] | 67 / 111 | 0.00121 (0.00603) | 0.0085 (0.0425) | -0.09 | 0.60 [0.44, 0.82] | -5.8 | not shown |
| siglip2@single | 17.50 | 56.767 | -3.6 [-5.7, -1.5] | -3.6 [-6.2, -1.0] | -4.9 [-7.1, -2.6] | 67 / 111 | 0.00121 (0.00603) | 0.0085 (0.0425) | -0.09 | 0.60 [0.44, 0.82] | -5.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@ordered8, siglip2@protocol, siglip2@reversed8, siglip2@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@protocol | siglip2@ordered8 | +1.4 | [-0.6, +3.4] | 66 / 49 | 0.135 (0.812) | 0.2 (1) |
| siglip2@protocol | siglip2@reversed8 | +1.4 | [-0.6, +3.4] | 66 / 49 | 0.135 (0.812) | 0.2 (1) |
| siglip2@protocol | siglip2@shuffled8 | +1.4 | [-0.6, +3.4] | 66 / 49 | 0.135 (0.812) | 0.2 (1) |
| siglip2@protocol | siglip2@repeat8 | +5.1 | [+2.4, +7.7] | 124 / 63 | <1e-4 (<1e-4) | 0.0003 (0.003) |
| siglip2@ordered8 | siglip2@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@ordered8 | siglip2@repeat8 | +3.6 | [+1.0, +6.2] | 111 / 67 | 0.00121 (0.0109) | 0.0085 (0.0765) |
| siglip2@reversed8 | siglip2@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| siglip2@reversed8 | siglip2@repeat8 | +3.6 | [+1.0, +6.2] | 111 / 67 | 0.00121 (0.0109) | 0.0085 (0.0765) |
| siglip2@shuffled8 | siglip2@repeat8 | +3.6 | [+1.0, +6.2] | 111 / 67 | 0.00121 (0.0109) | 0.0085 (0.0765) |

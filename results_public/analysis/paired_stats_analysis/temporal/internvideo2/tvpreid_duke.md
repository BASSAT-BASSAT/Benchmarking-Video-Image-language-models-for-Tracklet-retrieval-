# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:10+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 16.83, 47.228 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@protocol * | 17.58 | 70.949 | +0.7 [-0.8, +2.3] | +0.7 [-1.2, +2.7] | +1.5 [+0.1, +2.9] | 53 / 44 | 0.417 (0.834) | 0.501 (1) | +0.02 | 1.20 [0.79, 1.84] | -0.9 | equivalent |
| internvideo2@shuffled8 * | 16.75 | 45.258 | -0.1 [-1.0, +0.8] | -0.1 [-1.1, +0.9] | -0.2 [-0.9, +0.5] | 15 / 16 | 1 (1) | 1 (1) | -0.00 | 0.94 [0.43, 2.02] | -0.9 | equivalent |
| internvideo2@reversed8 * | 16.09 | 45.239 | -0.7 [-1.6, +0.0] | -0.7 [-1.7, +0.1] | -0.3 [-0.8, +0.3] | 7 / 16 | 0.0931 (0.279) | 0.121 (0.363) | -0.02 | 0.44 [0.15, 1.12] | -1.5 | equivalent |
| internvideo2@repeat8 | 12.44 | 377.993 | -4.4 [-6.4, -2.5] | -4.4 [-6.9, -2.0] | -5.3 [-7.5, -3.1] | 46 / 99 | <1e-4 (<1e-4) | 0.0006 (0.003) | -0.12 | 0.46 [0.32, 0.67] | -6.5 | not shown |
| internvideo2@single | 12.44 | 375.618 | -4.4 [-6.4, -2.5] | -4.4 [-6.9, -2.0] | -5.3 [-7.5, -3.1] | 46 / 99 | <1e-4 (<1e-4) | 0.0006 (0.003) | -0.12 | 0.46 [0.32, 0.67] | -6.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@protocol, internvideo2@shuffled8, internvideo2@reversed8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@ordered8 | +0.7 | [-1.2, +2.7] | 53 / 44 | 0.417 (1) | 0.501 (1) |
| internvideo2@protocol | internvideo2@shuffled8 | +0.8 | [-1.2, +2.8] | 54 / 44 | 0.363 (1) | 0.469 (1) |
| internvideo2@protocol | internvideo2@reversed8 | +1.5 | [-0.5, +3.6] | 59 / 41 | 0.0886 (0.532) | 0.178 (0.889) |
| internvideo2@protocol | internvideo2@repeat8 | +5.1 | [+2.5, +7.8] | 116 / 54 | <1e-4 (<1e-4) | 0.0004 (0.004) |
| internvideo2@ordered8 | internvideo2@shuffled8 | +0.1 | [-0.9, +1.1] | 16 / 15 | 1 (1) | 1 (1) |
| internvideo2@ordered8 | internvideo2@reversed8 | +0.7 | [-0.1, +1.7] | 16 / 7 | 0.0931 (0.532) | 0.121 (0.727) |
| internvideo2@ordered8 | internvideo2@repeat8 | +4.4 | [+2.0, +6.9] | 99 / 46 | <1e-4 (0.000115) | 0.0006 (0.0054) |
| internvideo2@shuffled8 | internvideo2@reversed8 | +0.7 | [-0.3, +1.7] | 19 / 11 | 0.2 (0.802) | 0.247 (0.988) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +4.3 | [+1.8, +6.9] | 102 / 50 | <1e-4 (0.000239) | 0.0008 (0.0064) |
| internvideo2@reversed8 | internvideo2@repeat8 | +3.6 | [+1.2, +6.1] | 94 / 50 | 0.000308 (0.00215) | 0.0047 (0.0329) |

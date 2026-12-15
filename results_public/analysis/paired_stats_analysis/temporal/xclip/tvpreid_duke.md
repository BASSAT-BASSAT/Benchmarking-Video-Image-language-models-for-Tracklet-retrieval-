# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:46+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference xclip@ordered8 (R1 1.33, 5.321 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@protocol * | 1.74 | 7.744 | +0.4 [-0.2, +1.1] | +0.4 [-0.3, +1.2] | +0.1 [-0.7, +0.9] | 11 / 6 | 0.332 (1) | 0.417 (1) | +0.03 | 1.83 [0.62, 6.04] | -0.2 | equivalent |
| xclip@shuffled8 * | 1.41 | 5.201 | +0.1 [+0.0, +0.2] | +0.1 [+0.0, +0.2] | -0.0 [-0.1, +0.1] | 1 / 0 | 1 (1) | 1 (1) | +0.01 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@reversed8 * | 1.33 | 5.017 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -0.0 [-0.1, +0.1] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@repeat8 * | 1.08 | 39.474 | -0.2 [-1.1, +0.6] | -0.2 [-1.3, +0.8] | -0.7 [-1.8, +0.4] | 12 / 15 | 0.701 (1) | 0.761 (1) | -0.02 | 0.80 [0.34, 1.83] | -1.2 | equivalent |
| xclip@single * | 1.08 | 40.314 | -0.2 [-1.1, +0.6] | -0.2 [-1.3, +0.8] | -0.7 [-1.8, +0.4] | 12 / 15 | 0.701 (1) | 0.761 (1) | -0.02 | 0.80 [0.34, 1.83] | -1.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@protocol, xclip@shuffled8, xclip@reversed8, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@protocol | xclip@shuffled8 | +0.3 | [-0.4, +1.2] | 11 / 7 | 0.481 (1) | 0.552 (1) |
| xclip@protocol | xclip@ordered8 | +0.4 | [-0.3, +1.2] | 11 / 6 | 0.332 (1) | 0.417 (1) |
| xclip@protocol | xclip@reversed8 | +0.4 | [-0.3, +1.2] | 11 / 6 | 0.332 (1) | 0.417 (1) |
| xclip@protocol | xclip@repeat8 | +0.7 | [-0.4, +1.8] | 20 / 12 | 0.215 (1) | 0.332 (1) |
| xclip@shuffled8 | xclip@ordered8 | +0.1 | [+0.0, +0.2] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@shuffled8 | xclip@reversed8 | +0.1 | [+0.0, +0.2] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@shuffled8 | xclip@repeat8 | +0.3 | [-0.7, +1.4] | 16 / 12 | 0.572 (1) | 0.658 (1) |
| xclip@ordered8 | xclip@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| xclip@ordered8 | xclip@repeat8 | +0.2 | [-0.8, +1.3] | 15 / 12 | 0.701 (1) | 0.761 (1) |
| xclip@reversed8 | xclip@repeat8 | +0.2 | [-0.8, +1.3] | 15 / 12 | 0.701 (1) | 0.761 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference xclip@ordered8 (R1 4.00, 5.044 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@reversed8 * | 4.67 | 5.063 | +0.7 [+0.0, +2.0] | +0.7 [+0.0, +2.0] | +0.2 [-0.3, +1.1] | 1 / 0 | 1 (1) | 1 (1) | +0.03 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@shuffled8 * | 4.00 | 4.954 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | -0.0 [-0.2, +0.1] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@protocol * | 3.33 | 7.566 | -0.7 [-3.3, +2.0] | -0.7 [-3.3, +2.0] | -0.7 [-3.6, +2.1] | 2 / 3 | 1 (1) | 1 (1) | -0.04 | 0.67 [0.06, 5.82] | -3.3 | equivalent |
| xclip@repeat8 * | 2.67 | 43.368 | -1.3 [-4.7, +2.0] | -1.3 [-4.7, +2.0] | -2.5 [-6.3, +0.7] | 2 / 4 | 0.688 (1) | 0.69 (1) | -0.07 | 0.50 [0.05, 3.49] | -4.0 | equivalent |
| xclip@single * | 2.67 | 41.572 | -1.3 [-4.7, +2.0] | -1.3 [-4.7, +2.0] | -2.5 [-6.3, +0.7] | 2 / 4 | 0.688 (1) | 0.69 (1) | -0.07 | 0.50 [0.05, 3.49] | -4.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@reversed8, xclip@shuffled8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@reversed8 | xclip@ordered8 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@shuffled8 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@protocol | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.685 (1) |
| xclip@reversed8 | xclip@repeat8 | +2.0 | [-1.3, +5.3] | 5 / 2 | 0.453 (1) | 0.456 (1) |
| xclip@ordered8 | xclip@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| xclip@ordered8 | xclip@protocol | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@ordered8 | xclip@repeat8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.69 (1) |
| xclip@shuffled8 | xclip@protocol | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@shuffled8 | xclip@repeat8 | +1.3 | [-2.0, +4.7] | 4 / 2 | 0.688 (1) | 0.69 (1) |
| xclip@protocol | xclip@repeat8 | +0.7 | [-1.3, +3.3] | 2 / 1 | 1 (1) | 1 (1) |

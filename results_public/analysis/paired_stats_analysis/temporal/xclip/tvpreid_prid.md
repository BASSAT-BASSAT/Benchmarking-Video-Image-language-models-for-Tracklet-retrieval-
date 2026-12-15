# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:48+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference xclip@ordered8 (R1 4.58, 5.318 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@reversed8 * | 4.93 | 5.315 | +0.4 [+0.0, +1.1] | +0.4 [+0.0, +1.1] | +0.3 [-0.1, +1.0] | 1 / 0 | 1 (1) | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@shuffled8 * | 4.58 | 5.353 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.1 [-0.0, +0.3] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@protocol * | 3.87 | 7.953 | -0.7 [-2.8, +1.1] | -0.7 [-2.8, +1.1] | +0.2 [-1.8, +2.1] | 3 / 5 | 0.727 (1) | 0.729 (1) | -0.04 | 0.60 [0.09, 3.08] | -2.5 | equivalent |
| xclip@repeat8 * | 3.17 | 38.537 | -1.4 [-3.9, +1.1] | -1.4 [-4.6, +1.4] | -2.4 [-5.4, +0.6] | 5 / 9 | 0.424 (1) | 0.493 (1) | -0.07 | 0.56 [0.15, 1.85] | -3.9 | equivalent |
| xclip@single * | 3.17 | 38.196 | -1.4 [-3.9, +1.1] | -1.4 [-4.6, +1.4] | -2.4 [-5.4, +0.6] | 5 / 9 | 0.424 (1) | 0.493 (1) | -0.07 | 0.56 [0.15, 1.85] | -3.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@reversed8, xclip@shuffled8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@reversed8 | xclip@shuffled8 | +0.4 | [+0.0, +1.1] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@ordered8 | +0.4 | [+0.0, +1.1] | 1 / 0 | 1 (1) | 1 (1) |
| xclip@reversed8 | xclip@protocol | +1.1 | [-1.1, +3.2] | 6 / 3 | 0.508 (1) | 0.509 (1) |
| xclip@reversed8 | xclip@repeat8 | +1.8 | [-1.1, +4.9] | 10 / 5 | 0.302 (1) | 0.365 (1) |
| xclip@shuffled8 | xclip@ordered8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| xclip@shuffled8 | xclip@protocol | +0.7 | [-1.1, +2.8] | 5 / 3 | 0.727 (1) | 0.729 (1) |
| xclip@shuffled8 | xclip@repeat8 | +1.4 | [-1.4, +4.6] | 9 / 5 | 0.424 (1) | 0.493 (1) |
| xclip@ordered8 | xclip@protocol | +0.7 | [-1.1, +2.8] | 5 / 3 | 0.727 (1) | 0.729 (1) |
| xclip@ordered8 | xclip@repeat8 | +1.4 | [-1.4, +4.6] | 9 / 5 | 0.424 (1) | 0.493 (1) |
| xclip@protocol | xclip@repeat8 | +0.7 | [-2.1, +3.5] | 7 / 5 | 0.774 (1) | 0.806 (1) |

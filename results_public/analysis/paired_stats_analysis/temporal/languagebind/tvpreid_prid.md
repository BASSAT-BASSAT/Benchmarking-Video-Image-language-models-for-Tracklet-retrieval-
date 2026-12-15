# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference languagebind@ordered8 (R1 21.13, 28.05 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@shuffled8 * | 20.07 | 28.059 | -1.1 [-3.2, +1.1] | -1.1 [-3.5, +1.1] | -0.6 [-2.2, +0.9] | 3 / 6 | 0.508 (1) | 0.564 (1) | -0.03 | 0.50 [0.08, 2.34] | -3.2 | equivalent |
| languagebind@protocol * | 19.72 | 41.965 | -1.4 [-4.6, +1.8] | -1.4 [-5.3, +2.1] | -0.9 [-3.2, +1.4] | 8 / 12 | 0.503 (1) | 0.588 (1) | -0.03 | 0.67 [0.24, 1.77] | -4.6 | equivalent |
| languagebind@reversed8 * | 19.72 | 28.13 | -1.4 [-3.5, +0.7] | -1.4 [-3.9, +0.7] | -1.2 [-2.9, +0.3] | 3 / 7 | 0.344 (1) | 0.391 (1) | -0.03 | 0.43 [0.07, 1.88] | -3.5 | equivalent |
| languagebind@repeat8 * | 18.31 | 224.238 | -2.8 [-6.3, +0.7] | -2.8 [-7.0, +1.4] | -2.7 [-6.2, +0.5] | 10 / 18 | 0.185 (0.925) | 0.275 (1) | -0.07 | 0.56 [0.23, 1.27] | -6.3 | not shown |
| languagebind@single * | 18.31 | 223.356 | -2.8 [-6.3, +0.7] | -2.8 [-7.0, +1.4] | -2.7 [-6.2, +0.5] | 10 / 18 | 0.185 (0.925) | 0.275 (1) | -0.07 | 0.56 [0.23, 1.27] | -6.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@shuffled8, languagebind@protocol, languagebind@reversed8, languagebind@repeat8, languagebind@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@ordered8 | languagebind@shuffled8 | +1.1 | [-1.1, +3.5] | 6 / 3 | 0.508 (1) | 0.564 (1) |
| languagebind@ordered8 | languagebind@protocol | +1.4 | [-2.1, +5.3] | 12 / 8 | 0.503 (1) | 0.588 (1) |
| languagebind@ordered8 | languagebind@reversed8 | +1.4 | [-0.7, +3.9] | 7 / 3 | 0.344 (1) | 0.391 (1) |
| languagebind@ordered8 | languagebind@repeat8 | +2.8 | [-1.4, +7.0] | 18 / 10 | 0.185 (1) | 0.275 (1) |
| languagebind@shuffled8 | languagebind@protocol | +0.4 | [-3.5, +4.2] | 10 / 9 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@reversed8 | +0.4 | [-1.4, +2.1] | 4 / 3 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@repeat8 | +1.8 | [-2.8, +6.3] | 18 / 13 | 0.473 (1) | 0.566 (1) |
| languagebind@protocol | languagebind@reversed8 | +0.0 | [-3.9, +4.2] | 10 / 10 | 1 (1) | 1 (1) |
| languagebind@protocol | languagebind@repeat8 | +1.4 | [-3.2, +6.0] | 16 / 12 | 0.572 (1) | 0.652 (1) |
| languagebind@reversed8 | languagebind@repeat8 | +1.4 | [-2.8, +6.0] | 16 / 12 | 0.572 (1) | 0.653 (1) |

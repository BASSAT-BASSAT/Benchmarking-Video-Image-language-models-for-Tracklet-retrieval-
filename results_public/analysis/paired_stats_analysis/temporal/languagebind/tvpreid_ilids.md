# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference languagebind@ordered8 (R1 12.67, 28.292 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@reversed8 * | 12.67 | 28.2 | +0.0 [-2.7, +2.7] | +0.0 [-3.3, +2.7] | +0.6 [-1.5, +2.5] | 2 / 2 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.7 | equivalent |
| languagebind@shuffled8 * | 12.00 | 28.182 | -0.7 [-3.3, +1.3] | -0.7 [-3.3, +1.3] | -0.2 [-1.8, +1.3] | 1 / 2 | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -2.7 | equivalent |
| languagebind@repeat8 * | 12.00 | 225.744 | -0.7 [-6.0, +4.7] | -0.7 [-6.7, +6.0] | -0.7 [-5.5, +4.1] | 7 / 8 | 1 (1) | 1 (1) | -0.02 | 0.88 [0.27, 2.76] | -6.0 | not shown |
| languagebind@single * | 12.00 | 224.333 | -0.7 [-6.0, +4.7] | -0.7 [-6.7, +6.0] | -0.7 [-5.5, +4.1] | 7 / 8 | 1 (1) | 1 (1) | -0.02 | 0.88 [0.27, 2.76] | -6.0 | not shown |
| languagebind@protocol * | 10.67 | 42.32 | -2.0 [-6.7, +2.0] | -2.0 [-8.0, +3.3] | -0.4 [-4.0, +3.0] | 4 / 7 | 0.549 (1) | 0.643 (1) | -0.06 | 0.57 [0.12, 2.25] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@reversed8, languagebind@shuffled8, languagebind@repeat8, languagebind@single, languagebind@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@reversed8 | languagebind@ordered8 | +0.0 | [-3.3, +2.7] | 2 / 2 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@shuffled8 | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@repeat8 | +0.7 | [-5.3, +6.7] | 7 / 6 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@single | +0.7 | [-5.3, +6.7] | 7 / 6 | 1 (1) | 1 (1) |
| languagebind@ordered8 | languagebind@shuffled8 | +0.7 | [-1.3, +3.3] | 2 / 1 | 1 (1) | 1 (1) |
| languagebind@ordered8 | languagebind@repeat8 | +0.7 | [-6.0, +6.7] | 8 / 7 | 1 (1) | 1 (1) |
| languagebind@ordered8 | languagebind@single | +0.7 | [-6.0, +6.7] | 8 / 7 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@repeat8 | +0.0 | [-7.3, +6.7] | 8 / 8 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@single | +0.0 | [-7.3, +6.7] | 8 / 8 | 1 (1) | 1 (1) |
| languagebind@repeat8 | languagebind@single | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |

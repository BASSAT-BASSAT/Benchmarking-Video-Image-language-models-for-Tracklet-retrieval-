# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:24+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference irra@ordered8 (R1 24.00, 3.898 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@reversed8 * | 24.00 | 3.922 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 24.00 | 3.81 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@protocol * | 24.00 | 3.882 | +0.0 [-4.7, +4.7] | +0.0 [-6.0, +6.0] | -0.9 [-4.3, +2.7] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.7 | equivalent |
| irra@repeat8 * | 16.00 | 5.915 | -8.0 [-14.0, -2.0] | -8.0 [-15.3, -0.7] | -8.3 [-14.0, -2.9] | 5 / 17 | 0.0169 (0.0845) | 0.0595 (0.297) | -0.20 | 0.29 [0.08, 0.83] | -14.0 | not shown |
| irra@single * | 16.00 | 6.4 | -8.0 [-14.0, -2.0] | -8.0 [-15.3, -0.7] | -8.3 [-14.0, -2.9] | 5 / 17 | 0.0169 (0.0845) | 0.0595 (0.297) | -0.20 | 0.29 [0.08, 0.83] | -14.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@reversed8, irra@shuffled8, irra@protocol, irra@repeat8, irra@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@ordered8 | irra@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@protocol | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@repeat8 | +8.0 | [+0.7, +15.3] | 17 / 5 | 0.0169 (0.169) | 0.0595 (0.595) |
| irra@reversed8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@protocol | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@repeat8 | +8.0 | [+0.7, +15.3] | 17 / 5 | 0.0169 (0.169) | 0.0595 (0.595) |
| irra@shuffled8 | irra@protocol | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@shuffled8 | irra@repeat8 | +8.0 | [+0.7, +15.3] | 17 / 5 | 0.0169 (0.169) | 0.0595 (0.595) |
| irra@protocol | irra@repeat8 | +8.0 | [+0.7, +16.0] | 17 / 5 | 0.0169 (0.169) | 0.0608 (0.595) |

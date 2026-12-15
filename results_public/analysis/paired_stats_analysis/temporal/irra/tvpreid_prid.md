# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference irra@ordered8 (R1 47.54, 3.818 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@protocol * | 50.35 | 3.599 | +2.8 [-0.7, +6.3] | +2.8 [-1.1, +7.0] | +1.9 [-0.4, +4.4] | 16 / 8 | 0.152 (0.455) | 0.237 (0.712) | +0.06 | 2.00 [0.81, 5.40] | -0.4 | non-inferior |
| irra@reversed8 * | 47.54 | 4.062 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 47.54 | 3.674 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@repeat8 | 38.03 | 5.065 | -9.5 [-14.8, -4.2] | -9.5 [-16.5, -2.8] | -9.8 [-14.8, -5.1] | 17 / 44 | 0.00073 (0.00365) | 0.0078 (0.039) | -0.19 | 0.39 [0.21, 0.69] | -15.5 | not shown |
| irra@single | 38.03 | 4.791 | -9.5 [-14.8, -4.2] | -9.5 [-16.5, -2.8] | -9.8 [-14.8, -5.1] | 17 / 44 | 0.00073 (0.00365) | 0.0078 (0.039) | -0.19 | 0.39 [0.21, 0.69] | -15.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@protocol, irra@reversed8, irra@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@protocol | irra@ordered8 | +2.8 | [-1.1, +7.0] | 16 / 8 | 0.152 (0.91) | 0.237 (1) |
| irra@protocol | irra@reversed8 | +2.8 | [-1.1, +7.0] | 16 / 8 | 0.152 (0.91) | 0.237 (1) |
| irra@protocol | irra@shuffled8 | +2.8 | [-1.1, +7.0] | 16 / 8 | 0.152 (0.91) | 0.237 (1) |
| irra@protocol | irra@repeat8 | +12.3 | [+6.3, +19.0] | 45 / 10 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@ordered8 | irra@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@repeat8 | +9.5 | [+2.8, +16.5] | 44 / 17 | 0.00073 (0.00657) | 0.0078 (0.0702) |
| irra@reversed8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@repeat8 | +9.5 | [+2.8, +16.5] | 44 / 17 | 0.00073 (0.00657) | 0.0078 (0.0702) |
| irra@shuffled8 | irra@repeat8 | +9.5 | [+2.8, +16.5] | 44 / 17 | 0.00073 (0.00657) | 0.0078 (0.0702) |

# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:23+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference irra@ordered8 (R1 32.75, 3.817 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@protocol * | 34.33 | 3.742 | +1.6 [-0.2, +3.4] | +1.6 [-0.7, +3.9] | +1.4 [+0.0, +2.9] | 73 / 54 | 0.11 (0.33) | 0.2 (0.601) | +0.03 | 1.35 [0.94, 1.96] | -0.3 | equivalent |
| irra@reversed8 * | 32.75 | 3.8 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 32.75 | 3.81 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@repeat8 | 27.20 | 4.038 | -5.6 [-7.9, -3.2] | -5.6 [-8.5, -2.5] | -5.9 [-8.1, -3.6] | 76 / 143 | <1e-4 (<1e-4) | 0.0003 (0.0015) | -0.12 | 0.53 [0.40, 0.71] | -8.1 | not shown |
| irra@single | 27.20 | 3.894 | -5.6 [-7.9, -3.2] | -5.6 [-8.5, -2.5] | -5.9 [-8.1, -3.6] | 76 / 143 | <1e-4 (<1e-4) | 0.0003 (0.0015) | -0.12 | 0.53 [0.40, 0.71] | -8.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@protocol, irra@reversed8, irra@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@protocol | irra@ordered8 | +1.6 | [-0.7, +3.9] | 73 / 54 | 0.11 (0.659) | 0.2 (1) |
| irra@protocol | irra@reversed8 | +1.6 | [-0.7, +3.9] | 73 / 54 | 0.11 (0.659) | 0.2 (1) |
| irra@protocol | irra@shuffled8 | +1.6 | [-0.7, +3.9] | 73 / 54 | 0.11 (0.659) | 0.2 (1) |
| irra@protocol | irra@repeat8 | +7.1 | [+4.2, +10.0] | 149 / 63 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@ordered8 | irra@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@repeat8 | +5.6 | [+2.5, +8.5] | 143 / 76 | <1e-4 (<1e-4) | 0.0003 (0.0027) |
| irra@reversed8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@repeat8 | +5.6 | [+2.5, +8.5] | 143 / 76 | <1e-4 (<1e-4) | 0.0003 (0.0027) |
| irra@shuffled8 | irra@repeat8 | +5.6 | [+2.5, +8.5] | 143 / 76 | <1e-4 (<1e-4) | 0.0003 (0.0027) |

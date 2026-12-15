# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:10+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference irra@16 (R1 50.35, 3.599 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@4 * | 50.35 | 3.748 | +0.0 [-4.2, +4.2] | +0.0 [-5.3, +5.6] | -0.0 [-3.7, +3.7] | 19 / 19 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.50, 2.00] | -4.6 | equivalent |
| irra@8 * | 47.54 | 3.669 | -2.8 [-6.3, +0.7] | -2.8 [-7.0, +1.1] | -1.9 [-4.4, +0.4] | 8 / 16 | 0.152 (0.455) | 0.237 (0.712) | -0.06 | 0.50 [0.19, 1.24] | -6.3 | not shown |
| irra@2 * | 47.18 | 4.665 | -3.2 [-8.1, +1.8] | -3.2 [-9.2, +2.8] | -2.8 [-7.0, +1.4] | 20 / 29 | 0.253 (0.506) | 0.37 (0.74) | -0.06 | 0.69 [0.37, 1.26] | -8.1 | not shown |
| irra@1 | 39.44 | 4.599 | -10.9 [-16.5, -5.3] | -10.9 [-18.3, -3.5] | -10.6 [-16.3, -5.0] | 19 / 50 | 0.000244 (0.000978) | 0.0051 (0.0204) | -0.22 | 0.38 [0.21, 0.66] | -17.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@4, irra@8, irra@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@16 | irra@4 | +0.0 | [-5.6, +5.3] | 19 / 19 | 1 (1) | 1 (1) |
| irra@16 | irra@8 | +2.8 | [-1.1, +7.0] | 16 / 8 | 0.152 (0.758) | 0.237 (1) |
| irra@16 | irra@2 | +3.2 | [-2.8, +9.2] | 29 / 20 | 0.253 (1) | 0.37 (1) |
| irra@16 | irra@1 | +10.9 | [+3.5, +18.3] | 50 / 19 | 0.000244 (0.00244) | 0.0051 (0.051) |
| irra@4 | irra@8 | +2.8 | [-2.8, +8.5] | 24 / 16 | 0.268 (1) | 0.397 (1) |
| irra@4 | irra@2 | +3.2 | [+0.0, +6.7] | 13 / 4 | 0.049 (0.294) | 0.0939 (0.563) |
| irra@4 | irra@1 | +10.9 | [+3.5, +18.3] | 50 / 19 | 0.000244 (0.00244) | 0.0068 (0.0612) |
| irra@8 | irra@2 | +0.4 | [-6.0, +6.7] | 27 / 26 | 1 (1) | 1 (1) |
| irra@8 | irra@1 | +8.1 | [+1.1, +15.1] | 43 / 20 | 0.00515 (0.0412) | 0.0326 (0.261) |
| irra@2 | irra@1 | +7.7 | [+0.4, +15.1] | 46 / 24 | 0.0115 (0.0807) | 0.0541 (0.379) |

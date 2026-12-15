# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:49+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference irra@16 (R1 34.33, 3.742 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 32.75 | 3.922 | -1.6 [-3.4, +0.2] | -1.6 [-3.9, +0.7] | -1.4 [-2.9, -0.0] | 54 / 73 | 0.11 (0.11) | 0.2 (0.2) | -0.03 | 0.74 [0.51, 1.07] | -3.5 | equivalent |
| irra@4 | 28.69 | 3.866 | -5.6 [-8.0, -3.4] | -5.6 [-8.5, -2.7] | -6.0 [-8.2, -3.9] | 67 / 135 | <1e-4 (<1e-4) | 0.0006 (0.0012) | -0.12 | 0.50 [0.36, 0.67] | -8.1 | not shown |
| irra@2 | 25.46 | 3.859 | -8.9 [-11.5, -6.3] | -8.9 [-12.3, -5.6] | -10.2 [-12.9, -7.6] | 81 / 188 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.19 | 0.43 [0.33, 0.56] | -11.8 | not shown |
| irra@1 | 23.30 | 3.925 | -11.0 [-13.6, -8.5] | -11.0 [-14.3, -7.7] | -12.0 [-14.7, -9.3] | 68 / 201 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.24 | 0.34 [0.25, 0.45] | -13.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@16 | irra@8 | +1.6 | [-0.7, +3.9] | 73 / 54 | 0.11 (0.22) | 0.2 (0.401) |
| irra@16 | irra@4 | +5.6 | [+2.7, +8.5] | 135 / 67 | <1e-4 (<1e-4) | 0.0006 (0.0036) |
| irra@16 | irra@2 | +8.9 | [+5.6, +12.3] | 188 / 81 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@16 | irra@1 | +11.0 | [+7.7, +14.3] | 201 / 68 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@8 | irra@4 | +4.1 | [+1.4, +6.8] | 106 / 57 | 0.000153 (0.000534) | 0.003 (0.0096) |
| irra@8 | irra@2 | +7.3 | [+4.2, +10.4] | 158 / 70 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@8 | irra@1 | +9.5 | [+6.1, +12.8] | 189 / 75 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| irra@4 | irra@2 | +3.2 | [+1.4, +5.1] | 64 / 25 | <1e-4 (0.000216) | 0.0008 (0.004) |
| irra@4 | irra@1 | +5.4 | [+1.9, +8.9] | 174 / 109 | 0.000134 (0.000534) | 0.0024 (0.0096) |
| irra@2 | irra@1 | +2.2 | [-1.4, +5.6] | 165 / 139 | 0.151 (0.22) | 0.268 (0.401) |

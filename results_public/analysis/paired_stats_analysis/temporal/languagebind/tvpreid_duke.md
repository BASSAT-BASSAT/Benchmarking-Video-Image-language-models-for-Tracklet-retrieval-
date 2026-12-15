# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:36+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference languagebind@ordered8 (R1 12.94, 28.201 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@protocol * | 13.27 | 42.277 | +0.3 [-1.3, +2.0] | +0.3 [-1.7, +2.4] | +0.7 [-0.8, +2.2] | 55 / 51 | 0.771 (0.771) | 0.81 (0.81) | +0.01 | 1.08 [0.72, 1.61] | -1.4 | equivalent |
| languagebind@shuffled8 * | 12.11 | 28.193 | -0.8 [-1.9, +0.2] | -0.8 [-2.1, +0.4] | -0.7 [-1.7, +0.2] | 19 / 29 | 0.193 (0.387) | 0.255 (0.51) | -0.03 | 0.66 [0.35, 1.21] | -1.9 | equivalent |
| languagebind@reversed8 * | 11.53 | 28.18 | -1.4 [-2.7, -0.2] | -1.4 [-2.9, +0.1] | -1.1 [-2.2, -0.1] | 20 / 37 | 0.0331 (0.0994) | 0.081 (0.243) | -0.04 | 0.54 [0.30, 0.96] | -2.7 | equivalent |
| languagebind@repeat8 | 6.38 | 225.142 | -6.6 [-8.5, -4.6] | -6.6 [-9.0, -4.1] | -8.2 [-10.5, -6.0] | 32 / 111 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.22 | 0.29 [0.19, 0.43] | -8.6 | not shown |
| languagebind@single | 6.38 | 224.98 | -6.6 [-8.5, -4.6] | -6.6 [-9.0, -4.1] | -8.2 [-10.5, -6.0] | 32 / 111 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.22 | 0.29 [0.19, 0.43] | -8.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@protocol, languagebind@shuffled8, languagebind@reversed8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@ordered8 | +0.3 | [-1.7, +2.4] | 55 / 51 | 0.771 (0.774) | 0.81 (1) |
| languagebind@protocol | languagebind@shuffled8 | +1.2 | [-0.7, +3.2] | 58 / 44 | 0.198 (0.774) | 0.287 (1) |
| languagebind@protocol | languagebind@reversed8 | +1.7 | [+0.0, +3.6] | 54 / 33 | 0.0314 (0.189) | 0.0698 (0.419) |
| languagebind@protocol | languagebind@repeat8 | +6.9 | [+4.5, +9.4] | 113 / 30 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@ordered8 | languagebind@shuffled8 | +0.8 | [-0.4, +2.1] | 29 / 19 | 0.193 (0.774) | 0.255 (1) |
| languagebind@ordered8 | languagebind@reversed8 | +1.4 | [-0.1, +2.9] | 37 / 20 | 0.0331 (0.189) | 0.081 (0.419) |
| languagebind@ordered8 | languagebind@repeat8 | +6.6 | [+4.1, +9.0] | 111 / 32 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@shuffled8 | languagebind@reversed8 | +0.6 | [-0.7, +1.8] | 26 / 19 | 0.371 (0.774) | 0.432 (1) |
| languagebind@shuffled8 | languagebind@repeat8 | +5.7 | [+3.4, +8.1] | 104 / 35 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@reversed8 | languagebind@repeat8 | +5.1 | [+2.9, +7.5] | 94 / 32 | <1e-4 (<1e-4) | <1e-4 (0.001) |

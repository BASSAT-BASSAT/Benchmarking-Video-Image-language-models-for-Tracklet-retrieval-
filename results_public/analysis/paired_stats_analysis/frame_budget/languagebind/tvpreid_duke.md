# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference languagebind@16 (R1 13.27, 36.448 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 12.94 | 24.337 | -0.3 [-2.0, +1.3] | -0.3 [-2.4, +1.7] | -0.7 [-2.2, +0.8] | 51 / 55 | 0.771 (0.771) | 0.81 (0.81) | -0.01 | 0.93 [0.62, 1.38] | -2.0 | equivalent |
| languagebind@2 | 8.13 | 97.555 | -5.1 [-7.0, -3.2] | -5.1 [-7.6, -2.7] | -8.5 [-10.8, -6.3] | 41 / 103 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.17 | 0.40 [0.27, 0.58] | -7.2 | not shown |
| languagebind@4 | 7.21 | 48.753 | -6.1 [-8.0, -4.1] | -6.1 [-8.5, -3.7] | -7.8 [-9.8, -5.8] | 31 / 104 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.20 | 0.30 [0.19, 0.45] | -8.0 | not shown |
| languagebind@1 | 6.47 | 194.119 | -6.8 [-8.9, -4.7] | -6.8 [-9.5, -4.2] | -9.8 [-12.3, -7.4] | 41 / 123 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.23 | 0.33 [0.23, 0.48] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@16 | languagebind@8 | +0.3 | [-1.7, +2.4] | 55 / 51 | 0.771 (0.879) | 0.81 (1) |
| languagebind@16 | languagebind@2 | +5.1 | [+2.7, +7.6] | 103 / 41 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@16 | languagebind@4 | +6.1 | [+3.7, +8.5] | 104 / 31 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@16 | languagebind@1 | +6.8 | [+4.2, +9.5] | 123 / 41 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@8 | languagebind@2 | +4.8 | [+2.6, +7.1] | 91 / 33 | <1e-4 (<1e-4) | 0.0002 (0.001) |
| languagebind@8 | languagebind@4 | +5.7 | [+3.6, +7.9] | 92 / 23 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@8 | languagebind@1 | +6.5 | [+3.8, +9.0] | 116 / 38 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| languagebind@2 | languagebind@4 | +0.9 | [-0.5, +2.3] | 31 / 20 | 0.161 (0.482) | 0.249 (0.746) |
| languagebind@2 | languagebind@1 | +1.7 | [-0.4, +3.7] | 62 / 42 | 0.0619 (0.248) | 0.142 (0.568) |
| languagebind@4 | languagebind@1 | +0.7 | [-1.4, +3.0] | 58 / 49 | 0.439 (0.879) | 0.55 (1) |

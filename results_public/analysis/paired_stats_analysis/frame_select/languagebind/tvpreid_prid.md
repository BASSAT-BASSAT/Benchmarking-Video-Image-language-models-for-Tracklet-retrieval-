# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:10+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 21.13, 24.024 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@diverse_4 * | 20.07 | 48.648 | -1.1 [-4.2, +2.1] | -1.1 [-4.6, +2.5] | -1.2 [-3.6, +1.2] | 8 / 11 | 0.648 (1) | 0.705 (1) | -0.03 | 0.73 [0.25, 1.99] | -4.2 | equivalent |
| languagebind@diverse_8 * | 19.72 | 24.395 | -1.4 [-4.2, +1.4] | -1.4 [-4.6, +1.4] | -0.0 [-2.0, +1.8] | 6 / 10 | 0.454 (1) | 0.506 (1) | -0.03 | 0.60 [0.18, 1.82] | -3.9 | equivalent |
| languagebind@uniform_16 * | 19.72 | 35.417 | -1.4 [-4.6, +1.8] | -1.4 [-5.3, +2.1] | -0.9 [-3.2, +1.4] | 8 / 12 | 0.503 (1) | 0.588 (1) | -0.03 | 0.67 [0.24, 1.77] | -4.6 | equivalent |
| languagebind@quality_8 * | 19.37 | 24.457 | -1.8 [-4.6, +1.1] | -1.8 [-4.9, +1.4] | -0.4 [-2.7, +1.9] | 6 / 11 | 0.332 (1) | 0.408 (1) | -0.04 | 0.55 [0.17, 1.61] | -4.6 | equivalent |
| languagebind@quality_4 * | 19.01 | 49.345 | -2.1 [-5.3, +1.1] | -2.1 [-6.0, +1.8] | -2.4 [-5.0, +0.2] | 8 / 14 | 0.286 (1) | 0.39 (1) | -0.05 | 0.57 [0.21, 1.46] | -5.3 | not shown |
| languagebind@uniform_4 * | 18.66 | 48.632 | -2.5 [-5.6, +0.7] | -2.5 [-6.7, +1.4] | -2.0 [-4.4, +0.4] | 7 / 14 | 0.189 (1) | 0.303 (1) | -0.06 | 0.50 [0.17, 1.32] | -5.6 | not shown |
| languagebind@quality_16 * | 18.31 | 36.139 | -2.8 [-6.0, +0.4] | -2.8 [-6.7, +0.7] | -1.2 [-3.8, +1.4] | 6 / 14 | 0.115 (0.807) | 0.197 (1) | -0.07 | 0.43 [0.13, 1.19] | -6.0 | not shown |
| languagebind@diverse_16 * | 17.61 | 36.609 | -3.5 [-6.7, -0.7] | -3.5 [-7.4, +0.0] | -1.9 [-4.5, +0.6] | 5 / 15 | 0.0414 (0.331) | 0.102 (0.819) | -0.09 | 0.33 [0.09, 0.96] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@diverse_4, languagebind@diverse_8, languagebind@uniform_16, languagebind@quality_8, languagebind@quality_4, languagebind@uniform_4, languagebind@quality_16, languagebind@diverse_16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@uniform_8 | languagebind@diverse_4 | +1.1 | [-2.5, +4.6] | 11 / 8 | 0.648 (1) | 0.705 (1) |
| languagebind@uniform_8 | languagebind@diverse_8 | +1.4 | [-1.4, +4.6] | 10 / 6 | 0.454 (1) | 0.506 (1) |
| languagebind@uniform_8 | languagebind@uniform_16 | +1.4 | [-2.1, +5.3] | 12 / 8 | 0.503 (1) | 0.588 (1) |
| languagebind@uniform_8 | languagebind@quality_8 | +1.8 | [-1.4, +4.9] | 11 / 6 | 0.332 (1) | 0.408 (1) |
| languagebind@diverse_4 | languagebind@diverse_8 | +0.4 | [-3.2, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| languagebind@diverse_4 | languagebind@uniform_16 | +0.4 | [-3.9, +4.6] | 13 / 12 | 1 (1) | 1 (1) |
| languagebind@diverse_4 | languagebind@quality_8 | +0.7 | [-3.2, +4.9] | 12 / 10 | 0.832 (1) | 0.865 (1) |
| languagebind@diverse_8 | languagebind@uniform_16 | +0.0 | [-4.2, +4.2] | 13 / 13 | 1 (1) | 1 (1) |
| languagebind@diverse_8 | languagebind@quality_8 | +0.4 | [-3.2, +3.9] | 9 / 8 | 1 (1) | 1 (1) |
| languagebind@uniform_16 | languagebind@quality_8 | +0.4 | [-3.5, +4.2] | 10 / 9 | 1 (1) | 1 (1) |

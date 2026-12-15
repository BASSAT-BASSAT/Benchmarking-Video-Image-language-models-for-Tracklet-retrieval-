# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference languagebind@16 (R1 19.72, 35.417 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 21.13 | 24.024 | +1.4 [-1.8, +4.6] | +1.4 [-2.1, +5.3] | +0.9 [-1.4, +3.2] | 12 / 8 | 0.503 (1) | 0.588 (1) | +0.03 | 1.50 [0.56, 4.23] | -1.8 | equivalent |
| languagebind@4 * | 18.66 | 48.632 | -1.1 [-4.2, +2.1] | -1.1 [-4.9, +3.2] | -1.1 [-4.0, +1.8] | 10 / 13 | 0.678 (1) | 0.744 (1) | -0.03 | 0.77 [0.30, 1.90] | -4.6 | equivalent |
| languagebind@2 * | 14.44 | 96.967 | -5.3 [-8.8, -1.8] | -5.3 [-9.2, -1.4] | -4.6 [-7.7, -1.8] | 5 / 20 | 0.00408 (0.0122) | 0.0139 (0.054) | -0.14 | 0.25 [0.07, 0.69] | -8.8 | not shown |
| languagebind@1 * | 12.68 | 191.907 | -7.0 [-11.3, -2.8] | -7.0 [-12.7, -1.8] | -6.7 [-11.5, -2.2] | 9 / 29 | 0.00166 (0.00663) | 0.0135 (0.054) | -0.19 | 0.31 [0.13, 0.67] | -11.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8, languagebind@4, languagebind@2, languagebind@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@8 | languagebind@16 | +1.4 | [-2.1, +5.3] | 12 / 8 | 0.503 (1) | 0.588 (1) |
| languagebind@8 | languagebind@4 | +2.5 | [-1.4, +6.7] | 14 / 7 | 0.189 (0.757) | 0.303 (1) |
| languagebind@8 | languagebind@2 | +6.7 | [+2.5, +11.3] | 25 / 6 | 0.000878 (0.0079) | 0.0049 (0.049) |
| languagebind@8 | languagebind@1 | +8.5 | [+2.8, +14.4] | 34 / 10 | 0.000388 (0.00388) | 0.0072 (0.0648) |
| languagebind@16 | languagebind@4 | +1.1 | [-3.2, +4.9] | 13 / 10 | 0.678 (1) | 0.744 (1) |
| languagebind@16 | languagebind@2 | +5.3 | [+1.4, +9.2] | 20 / 5 | 0.00408 (0.0285) | 0.0139 (0.108) |
| languagebind@16 | languagebind@1 | +7.0 | [+1.8, +12.7] | 29 / 9 | 0.00166 (0.0133) | 0.0135 (0.108) |
| languagebind@4 | languagebind@2 | +4.2 | [+1.1, +7.7] | 15 / 3 | 0.00754 (0.0452) | 0.021 (0.126) |
| languagebind@4 | languagebind@1 | +6.0 | [-0.4, +12.3] | 32 / 15 | 0.0186 (0.0931) | 0.0727 (0.363) |
| languagebind@2 | languagebind@1 | +1.8 | [-3.5, +7.0] | 19 / 14 | 0.487 (1) | 0.601 (1) |

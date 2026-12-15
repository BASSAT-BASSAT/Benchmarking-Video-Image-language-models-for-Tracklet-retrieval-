# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference languagebind@16 (R1 17.73, 37.526 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@8 * | 15.41 | 25.108 | -2.3 [-4.9, +0.3] | -1.6 [-3.6, +0.4] | 8 / 16 | 0.152 (0.152) | -0.06 | 0.50 [0.19, 1.24] | -4.7 | equivalent |
| languagebind@4 | 11.05 | 48.586 | -6.7 [-10.5, -3.2] | -7.3 [-10.3, -4.5] | 10 / 33 | 0.000606 (0.00121) | -0.19 | 0.30 [0.13, 0.63] | -9.6 | not shown |
| languagebind@1 | 9.59 | 190.528 | -8.1 [-12.2, -4.1] | -11.6 [-15.2, -8.0] | 13 / 41 | 0.000175 (0.000525) | -0.24 | 0.32 [0.16, 0.60] | -11.6 | not shown |
| languagebind@2 | 8.14 | 96.385 | -9.6 [-13.1, -6.1] | -10.9 [-14.1, -7.8] | 4 / 37 | <1e-4 (<1e-4) | -0.29 | 0.11 [0.03, 0.30] | -12.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@16, languagebind@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@16 | languagebind@8 | +2.3 | - | 16 / 8 | 0.152 (0.455) | - (-) |
| languagebind@16 | languagebind@4 | +6.7 | - | 33 / 10 | 0.000606 (0.00424) | - (-) |
| languagebind@16 | languagebind@1 | +8.1 | - | 41 / 13 | 0.000175 (0.0014) | - (-) |
| languagebind@16 | languagebind@2 | +9.6 | - | 37 / 4 | <1e-4 (<1e-4) | - (-) |
| languagebind@8 | languagebind@4 | +4.4 | - | 26 / 11 | 0.0201 (0.1) | - (-) |
| languagebind@8 | languagebind@1 | +5.8 | - | 32 / 12 | 0.00366 (0.0219) | - (-) |
| languagebind@8 | languagebind@2 | +7.3 | - | 30 / 5 | <1e-4 (0.000201) | - (-) |
| languagebind@4 | languagebind@1 | +1.5 | - | 22 / 17 | 0.522 (0.974) | - (-) |
| languagebind@4 | languagebind@2 | +2.9 | - | 14 / 4 | 0.0309 (0.124) | - (-) |
| languagebind@1 | languagebind@2 | +1.5 | - | 19 / 14 | 0.487 (0.974) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:03+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference irra@16 (R1 22.97, 3.606 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 25.58 | 3.575 | +2.6 [-0.3, +5.5] | +1.5 [-0.4, +3.4] | 18 / 9 | 0.122 (0.122) | +0.06 | 2.00 [0.85, 5.05] | +0.3 | non-inferior |
| irra@4 * | 18.02 | 4.054 | -4.9 [-9.3, -0.6] | -8.3 [-11.8, -4.7] | 21 / 38 | 0.0363 (0.0727) | -0.12 | 0.55 [0.31, 0.97] | -8.4 | not shown |
| irra@2 | 12.79 | 3.663 | -10.2 [-14.8, -5.5] | -14.4 [-18.2, -10.4] | 16 / 51 | <1e-4 (<1e-4) | -0.27 | 0.31 [0.17, 0.56] | -14.0 | not shown |
| irra@1 | 8.43 | 3.937 | -14.5 [-19.2, -9.9] | -17.4 [-21.3, -13.5] | 12 / 62 | <1e-4 (<1e-4) | -0.41 | 0.19 [0.09, 0.36] | -18.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8, irra@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@8 | irra@16 | +2.6 | - | 18 / 9 | 0.122 (0.122) | - (-) |
| irra@8 | irra@4 | +7.6 | - | 41 / 15 | 0.000686 (0.00274) | - (-) |
| irra@8 | irra@2 | +12.8 | - | 55 / 11 | <1e-4 (<1e-4) | - (-) |
| irra@8 | irra@1 | +17.2 | - | 68 / 9 | <1e-4 (<1e-4) | - (-) |
| irra@16 | irra@4 | +4.9 | - | 38 / 21 | 0.0363 (0.109) | - (-) |
| irra@16 | irra@2 | +10.2 | - | 51 / 16 | <1e-4 (0.00013) | - (-) |
| irra@16 | irra@1 | +14.5 | - | 62 / 12 | <1e-4 (<1e-4) | - (-) |
| irra@4 | irra@2 | +5.2 | - | 19 / 1 | <1e-4 (0.0002) | - (-) |
| irra@4 | irra@1 | +9.6 | - | 44 / 11 | <1e-4 (<1e-4) | - (-) |
| irra@2 | irra@1 | +4.4 | - | 31 / 16 | 0.04 (0.109) | - (-) |

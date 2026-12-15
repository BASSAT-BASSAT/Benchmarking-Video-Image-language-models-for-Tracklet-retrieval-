# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:03+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference irra@16 (R1 28.78, 3.606 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 26.16 | 3.575 | -2.6 [-5.8, +0.6] | -1.9 [-4.1, +0.2] | 11 / 20 | 0.15 (0.15) | -0.06 | 0.55 [0.24, 1.20] | -5.2 | not shown |
| irra@4 | 18.90 | 4.054 | -9.9 [-14.0, -5.8] | -11.8 [-15.2, -8.4] | 11 / 45 | <1e-4 (<1e-4) | -0.23 | 0.24 [0.11, 0.48] | -13.4 | not shown |
| irra@2 | 14.53 | 3.663 | -14.2 [-18.6, -9.9] | -17.3 [-21.0, -13.7] | 8 / 57 | <1e-4 (<1e-4) | -0.35 | 0.14 [0.06, 0.30] | -18.0 | not shown |
| irra@1 | 13.66 | 3.937 | -15.1 [-20.1, -10.2] | -18.3 [-22.5, -14.2] | 14 / 66 | <1e-4 (<1e-4) | -0.38 | 0.21 [0.11, 0.38] | -19.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@16 | irra@8 | +2.6 | - | 20 / 11 | 0.15 (0.299) | - (-) |
| irra@16 | irra@4 | +9.9 | - | 45 / 11 | <1e-4 (<1e-4) | - (-) |
| irra@16 | irra@2 | +14.2 | - | 57 / 8 | <1e-4 (<1e-4) | - (-) |
| irra@16 | irra@1 | +15.1 | - | 66 / 14 | <1e-4 (<1e-4) | - (-) |
| irra@8 | irra@4 | +7.3 | - | 38 / 13 | 0.000621 (0.00311) | - (-) |
| irra@8 | irra@2 | +11.6 | - | 49 / 9 | <1e-4 (<1e-4) | - (-) |
| irra@8 | irra@1 | +12.5 | - | 58 / 15 | <1e-4 (<1e-4) | - (-) |
| irra@4 | irra@2 | +4.4 | - | 18 / 3 | 0.00149 (0.00596) | - (-) |
| irra@4 | irra@1 | +5.2 | - | 41 / 23 | 0.0328 (0.0983) | - (-) |
| irra@2 | irra@1 | +0.9 | - | 31 / 28 | 0.795 (0.795) | - (-) |

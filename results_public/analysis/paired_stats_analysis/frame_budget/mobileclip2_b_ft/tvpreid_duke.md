# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 41.46, 3.619 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@8 * | 41.04 | 3.376 | -0.4 [-2.2, +1.4] | -0.4 [-2.7, +1.7] | -0.7 [-2.1, +0.7] | 62 / 67 | 0.725 (0.725) | 0.774 (0.774) | -0.01 | 0.93 [0.64, 1.33] | -2.3 | equivalent |
| mobileclip2_b_ft@4 | 35.90 | 3.064 | -5.6 [-8.0, -3.2] | -5.6 [-8.6, -2.5] | -5.8 [-8.1, -3.6] | 78 / 145 | <1e-4 (<1e-4) | 0.0003 (0.0006) | -0.11 | 0.54 [0.40, 0.71] | -8.2 | not shown |
| mobileclip2_b_ft@2 | 30.93 | 3.107 | -10.5 [-13.3, -7.9] | -10.5 [-14.0, -7.0] | -11.1 [-13.9, -8.5] | 81 / 208 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.22 | 0.39 [0.30, 0.51] | -13.4 | not shown |
| mobileclip2_b_ft@1 | 26.12 | 3.357 | -15.3 [-18.1, -12.5] | -15.3 [-19.0, -11.7] | -14.8 [-17.7, -11.9] | 61 / 246 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.33 | 0.25 [0.18, 0.33] | -18.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@16 | mobileclip2_b_ft@8 | +0.4 | [-1.7, +2.7] | 67 / 62 | 0.725 (0.725) | 0.774 (0.774) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +5.6 | [+2.5, +8.6] | 145 / 78 | <1e-4 (<1e-4) | 0.0003 (0.0012) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +10.5 | [+7.0, +14.0] | 208 / 81 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +15.3 | [+11.7, +19.0] | 246 / 61 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@4 | +5.1 | [+2.5, +7.9] | 126 / 64 | <1e-4 (<1e-4) | 0.0003 (0.0012) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +10.1 | [+6.9, +13.3] | 191 / 69 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +14.9 | [+11.4, +18.4] | 238 / 58 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +5.0 | [+3.2, +6.9] | 80 / 20 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +9.8 | [+6.1, +13.4] | 214 / 96 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +4.8 | [+1.2, +8.5] | 186 / 128 | 0.00126 (0.00252) | 0.013 (0.026) |

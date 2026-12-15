# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:26+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b_ft@16 (R1 60.92, 3.93 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@4 * | 58.45 | 3.372 | -2.5 [-7.0, +2.1] | -2.5 [-8.1, +3.2] | -2.7 [-6.4, +0.9] | 18 / 25 | 0.36 (0.36) | 0.453 (0.453) | -0.05 | 0.72 [0.37, 1.37] | -7.0 | not shown |
| mobileclip2_b_ft@8 * | 57.75 | 2.898 | -3.2 [-6.3, +0.0] | -3.2 [-6.7, +0.0] | -2.2 [-4.4, -0.0] | 6 / 15 | 0.0784 (0.178) | 0.108 (0.325) | -0.06 | 0.40 [0.13, 1.09] | -6.0 | not shown |
| mobileclip2_b_ft@2 * | 55.99 | 3.455 | -4.9 [-9.5, -0.4] | -4.9 [-10.9, +1.1] | -4.6 [-8.6, -0.7] | 17 / 31 | 0.0595 (0.178) | 0.131 (0.325) | -0.10 | 0.55 [0.28, 1.02] | -9.9 | not shown |
| mobileclip2_b_ft@1 | 47.18 | 4.08 | -13.7 [-19.4, -8.1] | -13.7 [-20.8, -7.0] | -12.5 [-17.4, -7.9] | 15 / 54 | <1e-4 (<1e-4) | 0.0003 (0.0012) | -0.28 | 0.28 [0.15, 0.50] | -19.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@16, mobileclip2_b_ft@4, mobileclip2_b_ft@8, mobileclip2_b_ft@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@16 | mobileclip2_b_ft@4 | +2.5 | [-3.2, +8.1] | 25 / 18 | 0.36 (1) | 0.453 (1) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@8 | +3.2 | [+0.0, +6.7] | 15 / 6 | 0.0784 (0.357) | 0.108 (0.569) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@2 | +4.9 | [-1.1, +10.9] | 31 / 17 | 0.0595 (0.357) | 0.131 (0.569) |
| mobileclip2_b_ft@16 | mobileclip2_b_ft@1 | +13.7 | [+7.0, +20.8] | 54 / 15 | <1e-4 (<1e-4) | 0.0003 (0.003) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@8 | +0.7 | [-4.2, +5.6] | 19 / 17 | 0.868 (1) | 0.886 (1) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@2 | +2.5 | [+0.4, +4.9] | 9 / 2 | 0.0654 (0.357) | 0.0949 (0.569) |
| mobileclip2_b_ft@4 | mobileclip2_b_ft@1 | +11.3 | [+4.6, +18.0] | 46 / 14 | <1e-4 (0.00038) | 0.0012 (0.0108) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@2 | +1.8 | [-3.5, +7.0] | 23 / 18 | 0.533 (1) | 0.602 (1) |
| mobileclip2_b_ft@8 | mobileclip2_b_ft@1 | +10.6 | [+4.6, +16.9] | 43 / 13 | <1e-4 (0.000587) | 0.0027 (0.0216) |
| mobileclip2_b_ft@2 | mobileclip2_b_ft@1 | +8.8 | [+2.1, +15.5] | 43 / 18 | 0.00187 (0.0131) | 0.0184 (0.129) |

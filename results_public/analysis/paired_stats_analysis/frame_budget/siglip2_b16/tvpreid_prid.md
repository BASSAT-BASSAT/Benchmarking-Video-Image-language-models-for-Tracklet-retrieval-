# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:38+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16@16 (R1 27.11, 7.749 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 23.24 | 2.972 | -3.9 [-7.0, -1.1] | -3.9 [-7.4, -0.4] | -2.8 [-5.2, -0.5] | 4 / 15 | 0.0192 (0.0192) | 0.0509 (0.0509) | -0.09 | 0.27 [0.06, 0.84] | -7.0 | not shown |
| siglip2_b16@4 | 20.42 | 4.392 | -6.7 [-10.6, -2.8] | -6.7 [-11.6, -2.1] | -6.3 [-10.1, -2.5] | 7 / 26 | 0.00132 (0.00396) | 0.0106 (0.0318) | -0.16 | 0.27 [0.10, 0.64] | -10.9 | not shown |
| siglip2_b16@2 | 20.07 | 3.292 | -7.0 [-11.6, -2.5] | -7.0 [-12.7, -1.4] | -7.5 [-12.2, -3.0] | 11 / 31 | 0.00289 (0.00577) | 0.0217 (0.0434) | -0.17 | 0.35 [0.16, 0.73] | -12.0 | not shown |
| siglip2_b16@1 | 14.08 | 3.924 | -13.0 [-18.0, -8.1] | -13.0 [-19.4, -7.0] | -13.8 [-18.8, -9.0] | 8 / 45 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.33 | 0.18 [0.07, 0.38] | -18.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@16 | siglip2_b16@8 | +3.9 | [+0.4, +7.4] | 15 / 4 | 0.0192 (0.115) | 0.0509 (0.305) |
| siglip2_b16@16 | siglip2_b16@4 | +6.7 | [+2.1, +11.6] | 26 / 7 | 0.00132 (0.0105) | 0.0106 (0.0848) |
| siglip2_b16@16 | siglip2_b16@2 | +7.0 | [+1.4, +12.7] | 31 / 11 | 0.00289 (0.0202) | 0.0217 (0.152) |
| siglip2_b16@16 | siglip2_b16@1 | +13.0 | [+7.0, +19.4] | 45 / 8 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16@8 | siglip2_b16@4 | +2.8 | [-2.1, +7.7] | 21 / 13 | 0.229 (0.666) | 0.332 (0.997) |
| siglip2_b16@8 | siglip2_b16@2 | +3.2 | [-2.8, +9.2] | 26 / 17 | 0.222 (0.666) | 0.346 (0.997) |
| siglip2_b16@8 | siglip2_b16@1 | +9.2 | [+3.2, +15.1] | 37 / 11 | 0.000222 (0.002) | 0.0042 (0.0378) |
| siglip2_b16@4 | siglip2_b16@2 | +0.4 | [-2.8, +3.5] | 7 / 6 | 1 (1) | 1 (1) |
| siglip2_b16@4 | siglip2_b16@1 | +6.3 | [-0.4, +13.0] | 37 / 19 | 0.0222 (0.115) | 0.0816 (0.408) |
| siglip2_b16@2 | siglip2_b16@1 | +6.0 | [-1.1, +13.0] | 38 / 21 | 0.0363 (0.145) | 0.115 (0.459) |

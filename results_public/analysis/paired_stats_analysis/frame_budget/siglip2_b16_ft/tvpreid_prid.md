# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:50+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference siglip2_b16_ft@16 (R1 64.44, 4.045 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 66.55 | 2.771 | +2.1 [-1.4, +5.6] | +2.1 [-1.8, +6.0] | +0.8 [-1.6, +3.1] | 16 / 10 | 0.327 (0.327) | 0.375 (0.375) | +0.04 | 1.60 [0.68, 3.94] | -1.1 | non-inferior |
| siglip2_b16_ft@4 * | 59.86 | 2.884 | -4.6 [-9.2, +0.0] | -4.6 [-9.9, +0.7] | -3.5 [-6.7, -0.4] | 15 / 28 | 0.066 (0.132) | 0.107 (0.215) | -0.09 | 0.54 [0.27, 1.04] | -8.8 | not shown |
| siglip2_b16_ft@2 | 53.87 | 3.192 | -10.6 [-15.8, -5.6] | -10.6 [-16.5, -4.9] | -7.7 [-11.3, -4.1] | 14 / 44 | 0.0001 (0.000301) | 0.0006 (0.0018) | -0.22 | 0.32 [0.16, 0.59] | -15.5 | not shown |
| siglip2_b16_ft@1 | 49.30 | 3.563 | -15.1 [-20.1, -10.6] | -15.1 [-21.1, -9.5] | -11.9 [-16.1, -7.9] | 7 / 50 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.31 | 0.14 [0.05, 0.31] | -20.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8, siglip2_b16_ft@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 | siglip2_b16_ft@16 | +2.1 | [-1.8, +6.0] | 16 / 10 | 0.327 (0.327) | 0.375 (0.414) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +6.7 | [+1.8, +11.6] | 30 / 11 | 0.00432 (0.0173) | 0.014 (0.056) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +12.7 | [+7.0, +18.3] | 47 / 11 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +17.3 | [+10.9, +23.9] | 58 / 9 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +4.6 | [-0.7, +9.9] | 28 / 15 | 0.066 (0.198) | 0.107 (0.322) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +10.6 | [+4.9, +16.5] | 44 / 14 | 0.0001 (0.000703) | 0.0006 (0.0042) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +15.1 | [+9.5, +21.1] | 50 / 7 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +6.0 | [+2.8, +9.5] | 20 / 3 | 0.000488 (0.00244) | 0.0017 (0.0102) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +10.6 | [+3.9, +17.3] | 47 / 17 | 0.000227 (0.00136) | 0.0039 (0.0195) |
| siglip2_b16_ft@2 | siglip2_b16_ft@1 | +4.6 | [-1.8, +10.9] | 38 / 25 | 0.13 (0.26) | 0.207 (0.414) |

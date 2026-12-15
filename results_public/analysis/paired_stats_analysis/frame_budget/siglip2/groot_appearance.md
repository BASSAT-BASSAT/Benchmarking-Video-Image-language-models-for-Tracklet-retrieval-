# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:32+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference siglip2@16 (R1 27.62, 56.499 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 24.13 | 53.525 | -3.5 [-6.7, -0.3] | -3.4 [-5.6, -1.2] | 11 / 23 | 0.0576 (0.0576) | -0.08 | 0.48 [0.21, 1.02] | -6.1 | not shown |
| siglip2@4 | 17.73 | 53.849 | -9.9 [-14.2, -5.5] | -11.2 [-14.8, -7.6] | 14 / 48 | <1e-4 (<1e-4) | -0.24 | 0.29 [0.15, 0.54] | -13.7 | not shown |
| siglip2@1 | 16.57 | 54.389 | -11.0 [-16.0, -6.1] | -14.0 [-18.2, -9.9] | 22 / 60 | <1e-4 (<1e-4) | -0.27 | 0.37 [0.21, 0.61] | -15.4 | not shown |
| siglip2@2 | 13.37 | 53.575 | -14.2 [-18.9, -9.6] | -16.0 [-20.0, -12.0] | 12 / 61 | <1e-4 (<1e-4) | -0.36 | 0.20 [0.10, 0.37] | -18.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@16 | siglip2@8 | +3.5 | - | 23 / 11 | 0.0576 (0.173) | - (-) |
| siglip2@16 | siglip2@4 | +9.9 | - | 48 / 14 | <1e-4 (0.000139) | - (-) |
| siglip2@16 | siglip2@1 | +11.0 | - | 60 / 22 | <1e-4 (0.000226) | - (-) |
| siglip2@16 | siglip2@2 | +14.2 | - | 61 / 12 | <1e-4 (<1e-4) | - (-) |
| siglip2@8 | siglip2@4 | +6.4 | - | 31 / 9 | 0.00068 (0.00408) | - (-) |
| siglip2@8 | siglip2@1 | +7.6 | - | 50 / 24 | 0.00337 (0.0135) | - (-) |
| siglip2@8 | siglip2@2 | +10.8 | - | 47 / 10 | <1e-4 (<1e-4) | - (-) |
| siglip2@4 | siglip2@1 | +1.2 | - | 35 / 31 | 0.712 (0.712) | - (-) |
| siglip2@4 | siglip2@2 | +4.4 | - | 19 / 4 | 0.0026 (0.013) | - (-) |
| siglip2@1 | siglip2@2 | +3.2 | - | 42 / 31 | 0.242 (0.483) | - (-) |

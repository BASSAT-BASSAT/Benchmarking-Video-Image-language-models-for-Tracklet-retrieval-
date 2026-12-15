# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:06+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference xclip@16 (R1 2.03, 8.163 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@8 * | 2.03 | 5.837 | +0.0 [-1.7, +1.7] | -0.2 [-1.7, +1.2] | 4 / 4 | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -1.5 | equivalent |
| xclip@4 * | 1.45 | 10.943 | -0.6 [-2.6, +1.5] | -1.5 [-3.4, +0.3] | 5 / 7 | 0.774 (1) | -0.04 | 0.71 [0.18, 2.61] | -2.3 | equivalent |
| xclip@2 * | 0.87 | 20.257 | -1.2 [-2.9, +0.3] | -2.5 [-4.4, -0.7] | 2 / 6 | 0.289 (0.867) | -0.10 | 0.33 [0.03, 1.86] | -2.6 | equivalent |
| xclip@1 * | 0.29 | 44.58 | -1.7 [-3.2, -0.6] | -4.0 [-5.6, -2.5] | 0 / 6 | 0.0312 (0.125) | -0.18 | 0.08 [0.00, 0.85] | -2.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@8, xclip@4, xclip@2, xclip@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@16 | xclip@8 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |
| xclip@16 | xclip@4 | +0.6 | - | 7 / 5 | 0.774 (1) | - (-) |
| xclip@16 | xclip@2 | +1.2 | - | 6 / 2 | 0.289 (1) | - (-) |
| xclip@16 | xclip@1 | +1.7 | - | 6 / 0 | 0.0312 (0.312) | - (-) |
| xclip@8 | xclip@4 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@8 | xclip@2 | +1.2 | - | 7 / 3 | 0.344 (1) | - (-) |
| xclip@8 | xclip@1 | +1.7 | - | 6 / 0 | 0.0312 (0.312) | - (-) |
| xclip@4 | xclip@2 | +0.6 | - | 3 / 1 | 0.625 (1) | - (-) |
| xclip@4 | xclip@1 | +1.2 | - | 5 / 1 | 0.219 (1) | - (-) |
| xclip@2 | xclip@1 | +0.6 | - | 3 / 1 | 0.625 (1) | - (-) |

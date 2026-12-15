# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:05+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference xclip@16 (R1 1.45, 8.163 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@4 * | 1.74 | 10.943 | +0.3 [-1.2, +1.7] | -0.4 [-2.0, +1.2] | 4 / 3 | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -0.9 | equivalent |
| xclip@8 * | 0.87 | 5.837 | -0.6 [-2.3, +0.9] | +0.0 [-1.4, +1.4] | 3 / 5 | 0.727 (1) | -0.05 | 0.60 [0.09, 3.08] | -2.0 | equivalent |
| xclip@2 * | 0.87 | 20.257 | -0.6 [-2.3, +0.9] | -1.9 [-3.6, -0.2] | 3 / 5 | 0.727 (1) | -0.05 | 0.60 [0.09, 3.08] | -2.0 | equivalent |
| xclip@1 * | 0.29 | 44.58 | -1.2 [-2.6, +0.0] | -2.9 [-4.5, -1.4] | 1 / 5 | 0.219 (0.875) | -0.13 | 0.20 [0.00, 1.79] | -2.3 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@4, xclip@8, xclip@2, xclip@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@4 | xclip@16 | +0.3 | - | 4 / 3 | 1 (1) | - (-) |
| xclip@4 | xclip@8 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@4 | xclip@2 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@4 | xclip@1 | +1.5 | - | 6 / 1 | 0.125 (1) | - (-) |
| xclip@16 | xclip@8 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@16 | xclip@2 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@16 | xclip@1 | +1.2 | - | 5 / 1 | 0.219 (1) | - (-) |
| xclip@8 | xclip@2 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| xclip@8 | xclip@1 | +0.6 | - | 3 / 1 | 0.625 (1) | - (-) |
| xclip@2 | xclip@1 | +0.6 | - | 3 / 1 | 0.625 (1) | - (-) |

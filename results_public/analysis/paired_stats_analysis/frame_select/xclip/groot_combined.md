# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference xclip@uniform_8 (R1 2.03, 5.837 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@diverse_8 * | 3.20 | 5.682 | +1.2 [-0.3, +2.9] | +0.9 [-0.5, +2.5] | 6 / 2 | 0.289 (1) | +0.07 | 3.00 [0.54, 30.39] | -0.0 | equivalent |
| xclip@diverse_16 * | 2.62 | 8.147 | +0.6 [-1.5, +2.6] | +0.4 [-1.3, +2.2] | 7 / 5 | 0.774 (1) | +0.04 | 1.40 [0.38, 5.59] | -1.2 | equivalent |
| xclip@quality_8 * | 2.33 | 5.281 | +0.3 [-1.2, +1.7] | -0.1 [-1.6, +1.4] | 4 / 3 | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -0.9 | equivalent |
| xclip@quality_16 * | 2.33 | 8.169 | +0.3 [-1.7, +2.3] | -0.2 [-1.9, +1.6] | 6 / 5 | 1 (1) | +0.02 | 1.20 [0.31, 4.97] | -1.2 | equivalent |
| xclip@uniform_16 * | 2.03 | 8.163 | +0.0 [-1.7, +1.7] | +0.2 [-1.2, +1.7] | 4 / 4 | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -1.5 | equivalent |
| xclip@diverse_4 * | 1.74 | 11.237 | -0.3 [-2.3, +1.5] | -0.9 [-2.8, +1.0] | 5 / 6 | 1 (1) | -0.02 | 0.83 [0.20, 3.28] | -2.0 | equivalent |
| xclip@uniform_4 * | 1.45 | 10.943 | -0.6 [-2.3, +0.9] | -1.3 [-3.0, +0.4] | 3 / 5 | 0.727 (1) | -0.04 | 0.60 [0.09, 3.08] | -2.0 | equivalent |
| xclip@quality_4 * | 0.87 | 10.775 | -1.2 [-2.9, +0.3] | -2.0 [-3.7, -0.4] | 2 / 6 | 0.289 (1) | -0.10 | 0.33 [0.03, 1.86] | -2.6 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@diverse_8, xclip@diverse_16, xclip@quality_8, xclip@quality_16, xclip@uniform_16, xclip@diverse_4, xclip@uniform_4, xclip@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@diverse_8 | xclip@diverse_16 | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| xclip@diverse_8 | xclip@quality_8 | +0.9 | - | 4 / 1 | 0.375 (1) | - (-) |
| xclip@diverse_8 | xclip@quality_16 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@diverse_8 | xclip@uniform_16 | +1.2 | - | 8 / 4 | 0.388 (1) | - (-) |
| xclip@diverse_16 | xclip@quality_8 | +0.3 | - | 6 / 5 | 1 (1) | - (-) |
| xclip@diverse_16 | xclip@quality_16 | +0.3 | - | 5 / 4 | 1 (1) | - (-) |
| xclip@diverse_16 | xclip@uniform_16 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@quality_8 | xclip@quality_16 | +0.0 | - | 3 / 3 | 1 (1) | - (-) |
| xclip@quality_8 | xclip@uniform_16 | +0.3 | - | 5 / 4 | 1 (1) | - (-) |
| xclip@quality_16 | xclip@uniform_16 | +0.3 | - | 4 / 3 | 1 (1) | - (-) |

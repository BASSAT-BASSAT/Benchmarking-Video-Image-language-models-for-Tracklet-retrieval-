# Paired statistics: groot:action

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:39+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference xclip@ordered8 (R1 0.44, 4.854 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@shuffled8 * | 0.66 | 5.183 | +0.2 [+0.0, +0.7] | +0.1 [+0.0, +0.4] | 1 / 0 | 1 (1) | +0.03 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@reversed8 * | 0.44 | 5.142 | +0.0 [+0.0, +0.0] | -0.0 [-0.0, +0.0] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@repeat8 * | 0.22 | 41.225 | -0.2 [-1.1, +0.4] | -0.2 [-1.0, +0.7] | 1 / 2 | 1 (1) | -0.04 | 0.50 [0.01, 9.60] | -0.9 | equivalent |
| xclip@single * | 0.22 | 40.191 | -0.2 [-1.1, +0.4] | -0.2 [-1.0, +0.7] | 1 / 2 | 1 (1) | -0.04 | 0.50 [0.01, 9.60] | -0.9 | equivalent |
| xclip@protocol * | 0.22 | 7.873 | -0.2 [-0.7, +0.0] | -0.3 [-0.8, +0.1] | 0 / 1 | 1 (1) | -0.04 | 0.33 [0.00, 39.00] | -0.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@shuffled8, xclip@reversed8, xclip@repeat8, xclip@single, xclip@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@shuffled8 | xclip@ordered8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@shuffled8 | xclip@reversed8 | +0.2 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@shuffled8 | xclip@repeat8 | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| xclip@shuffled8 | xclip@single | +0.4 | - | 3 / 1 | 0.625 (1) | - (-) |
| xclip@ordered8 | xclip@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@repeat8 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@single | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| xclip@reversed8 | xclip@repeat8 | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| xclip@reversed8 | xclip@single | +0.2 | - | 2 / 1 | 1 (1) | - (-) |
| xclip@repeat8 | xclip@single | +0.0 | - | 0 / 0 | 1 (1) | - (-) |

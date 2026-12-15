# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:40+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference xclip@ordered8 (R1 2.62, 4.854 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@reversed8 * | 2.62 | 5.142 | +0.0 [+0.0, +0.0] | -0.1 [-0.3, +0.1] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@shuffled8 * | 2.33 | 5.183 | -0.3 [-0.9, +0.0] | -0.2 [-0.6, +0.0] | 0 / 1 | 1 (1) | -0.02 | 0.33 [0.00, 39.00] | -0.9 | equivalent |
| xclip@protocol * | 2.03 | 7.873 | -0.6 [-2.3, +1.2] | -0.0 [-1.6, +1.5] | 4 / 6 | 0.754 (1) | -0.04 | 0.67 [0.14, 2.81] | -2.0 | equivalent |
| xclip@repeat8 * | 1.16 | 41.225 | -1.5 [-3.5, +0.3] | -2.3 [-4.3, -0.5] | 3 / 8 | 0.227 (1) | -0.11 | 0.38 [0.06, 1.56] | -3.2 | equivalent |
| xclip@single * | 1.16 | 40.191 | -1.5 [-3.5, +0.3] | -2.3 [-4.3, -0.5] | 3 / 8 | 0.227 (1) | -0.11 | 0.38 [0.06, 1.56] | -3.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@reversed8, xclip@shuffled8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@ordered8 | xclip@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@shuffled8 | +0.3 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@protocol | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| xclip@ordered8 | xclip@repeat8 | +1.5 | - | 8 / 3 | 0.227 (1) | - (-) |
| xclip@reversed8 | xclip@shuffled8 | +0.3 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@reversed8 | xclip@protocol | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| xclip@reversed8 | xclip@repeat8 | +1.5 | - | 8 / 3 | 0.227 (1) | - (-) |
| xclip@shuffled8 | xclip@protocol | +0.3 | - | 5 / 4 | 1 (1) | - (-) |
| xclip@shuffled8 | xclip@repeat8 | +1.2 | - | 7 / 3 | 0.344 (1) | - (-) |
| xclip@protocol | xclip@repeat8 | +0.9 | - | 5 / 2 | 0.453 (1) | - (-) |

# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:39+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference xclip@ordered8 (R1 1.74, 4.854 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@shuffled8 * | 2.03 | 5.183 | +0.3 [+0.0, +0.9] | +0.1 [-0.2, +0.4] | 1 / 0 | 1 (1) | +0.02 | 3.00 [0.03, inf] | +0.0 | equivalent |
| xclip@reversed8 * | 1.74 | 5.142 | +0.0 [+0.0, +0.0] | -0.1 [-0.2, +0.1] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@protocol * | 1.45 | 7.873 | -0.3 [-2.3, +1.7] | -0.3 [-1.9, +1.2] | 5 / 6 | 1 (1) | -0.02 | 0.83 [0.20, 3.28] | -1.7 | equivalent |
| xclip@repeat8 * | 0.87 | 41.225 | -0.9 [-2.6, +0.9] | -2.2 [-4.0, -0.5] | 3 / 6 | 0.508 (1) | -0.08 | 0.50 [0.08, 2.34] | -2.3 | equivalent |
| xclip@single * | 0.87 | 40.191 | -0.9 [-2.6, +0.9] | -2.2 [-4.0, -0.5] | 3 / 6 | 0.508 (1) | -0.08 | 0.50 [0.08, 2.34] | -2.3 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@ordered8, xclip@shuffled8, xclip@reversed8, xclip@protocol, xclip@repeat8, xclip@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@shuffled8 | xclip@ordered8 | +0.3 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@shuffled8 | xclip@reversed8 | +0.3 | - | 1 / 0 | 1 (1) | - (-) |
| xclip@shuffled8 | xclip@protocol | +0.6 | - | 7 / 5 | 0.774 (1) | - (-) |
| xclip@shuffled8 | xclip@repeat8 | +1.2 | - | 7 / 3 | 0.344 (1) | - (-) |
| xclip@ordered8 | xclip@reversed8 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@protocol | +0.3 | - | 6 / 5 | 1 (1) | - (-) |
| xclip@ordered8 | xclip@repeat8 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@reversed8 | xclip@protocol | +0.3 | - | 6 / 5 | 1 (1) | - (-) |
| xclip@reversed8 | xclip@repeat8 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@protocol | xclip@repeat8 | +0.6 | - | 2 / 0 | 0.5 (1) | - (-) |

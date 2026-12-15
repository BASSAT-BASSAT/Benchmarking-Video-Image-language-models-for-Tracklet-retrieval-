# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:53+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference internvideo2@ordered8 (R1 18.60, 45.797 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@protocol * | 20.93 | 69.439 | +2.3 [-0.3, +5.2] | +1.6 [-0.1, +3.2] | 15 / 7 | 0.134 (0.535) | +0.06 | 2.14 [0.82, 6.21] | +0.0 | equivalent |
| internvideo2@shuffled8 * | 20.64 | 45.89 | +2.0 [+0.0, +4.4] | +1.0 [-0.1, +2.2] | 10 / 3 | 0.0923 (0.461) | +0.05 | 3.33 [0.86, 18.85] | +0.3 | equivalent |
| internvideo2@reversed8 * | 18.90 | 45.743 | +0.3 [-1.5, +2.0] | -0.0 [-0.9, +0.9] | 5 / 4 | 1 (1) | +0.01 | 1.25 [0.27, 6.30] | -1.2 | equivalent |
| internvideo2@repeat8 * | 18.02 | 366.536 | -0.6 [-4.1, +2.9] | -1.4 [-4.0, +1.2] | 19 / 21 | 0.875 (1) | -0.02 | 0.90 [0.46, 1.77] | -3.8 | equivalent |
| internvideo2@single * | 18.02 | 367.722 | -0.6 [-4.1, +2.9] | -1.4 [-4.0, +1.2] | 19 / 21 | 0.875 (1) | -0.02 | 0.90 [0.46, 1.77] | -3.8 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@ordered8, internvideo2@protocol, internvideo2@shuffled8, internvideo2@reversed8, internvideo2@repeat8, internvideo2@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@shuffled8 | +0.3 | - | 11 / 10 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@reversed8 | +2.0 | - | 15 / 8 | 0.21 (1) | - (-) |
| internvideo2@protocol | internvideo2@ordered8 | +2.3 | - | 15 / 7 | 0.134 (1) | - (-) |
| internvideo2@protocol | internvideo2@repeat8 | +2.9 | - | 26 / 16 | 0.164 (1) | - (-) |
| internvideo2@shuffled8 | internvideo2@reversed8 | +1.7 | - | 9 / 3 | 0.146 (1) | - (-) |
| internvideo2@shuffled8 | internvideo2@ordered8 | +2.0 | - | 10 / 3 | 0.0923 (0.923) | - (-) |
| internvideo2@shuffled8 | internvideo2@repeat8 | +2.6 | - | 25 / 16 | 0.211 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@ordered8 | +0.3 | - | 5 / 4 | 1 (1) | - (-) |
| internvideo2@reversed8 | internvideo2@repeat8 | +0.9 | - | 22 / 19 | 0.755 (1) | - (-) |
| internvideo2@ordered8 | internvideo2@repeat8 | +0.6 | - | 21 / 19 | 0.875 (1) | - (-) |

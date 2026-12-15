# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:40+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference internvideo2@protocol (R1 25.00, 69.439 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@native_fit * | 25.00 | 67.302 | +0.0 [-3.5, +3.2] | -1.0 [-3.4, +1.4] | 17 / 17 | 1 (1) | +0.00 | 1.00 [0.48, 2.08] | -2.9 | equivalent |
| internvideo2@native_clip * | 24.71 | 46.454 | -0.3 [-3.5, +2.9] | -0.8 [-2.8, +1.2] | 15 / 16 | 1 (1) | -0.01 | 0.94 [0.43, 2.02] | -2.9 | equivalent |
| internvideo2@native_clip_native_fit * | 22.97 | 44.671 | -2.0 [-5.5, +1.5] | -2.8 [-5.4, -0.2] | 15 / 22 | 0.324 (0.972) | -0.05 | 0.68 [0.33, 1.38] | -4.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@protocol, internvideo2@native_fit, internvideo2@native_clip, internvideo2@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@native_fit | +0.0 | - | 17 / 17 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@native_clip | +0.3 | - | 16 / 15 | 1 (1) | - (-) |
| internvideo2@protocol | internvideo2@native_clip_native_fit | +2.0 | - | 22 / 15 | 0.324 (1) | - (-) |
| internvideo2@native_fit | internvideo2@native_clip | +0.3 | - | 23 / 22 | 1 (1) | - (-) |
| internvideo2@native_fit | internvideo2@native_clip_native_fit | +2.0 | - | 17 / 10 | 0.248 (1) | - (-) |
| internvideo2@native_clip | internvideo2@native_clip_native_fit | +1.7 | - | 21 / 15 | 0.405 (1) | - (-) |

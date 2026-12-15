# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference xclip@protocol (R1 2.03, 8.163 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@native_clip * | 2.62 | 4.856 | +0.6 [-1.2, +2.3] | +0.0 [-1.5, +1.6] | 6 / 4 | 0.754 (1) | +0.04 | 1.50 [0.36, 7.23] | -0.9 | equivalent |
| xclip@native_fit * | 2.03 | 6.742 | +0.0 [-2.0, +2.0] | -0.1 [-2.2, +2.0] | 6 / 6 | 1 (1) | +0.00 | 1.00 [0.27, 3.74] | -1.7 | equivalent |
| xclip@native_clip_native_fit * | 1.45 | 4.233 | -0.6 [-2.3, +1.2] | -0.6 [-2.7, +1.4] | 4 / 6 | 0.754 (1) | -0.04 | 0.67 [0.14, 2.81] | -2.0 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@protocol, xclip@native_clip, xclip@native_fit, xclip@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@native_clip | xclip@protocol | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| xclip@native_clip | xclip@native_fit | +0.6 | - | 8 / 6 | 0.791 (1) | - (-) |
| xclip@native_clip | xclip@native_clip_native_fit | +1.2 | - | 9 / 5 | 0.424 (1) | - (-) |
| xclip@protocol | xclip@native_fit | +0.0 | - | 6 / 6 | 1 (1) | - (-) |
| xclip@protocol | xclip@native_clip_native_fit | +0.6 | - | 6 / 4 | 0.754 (1) | - (-) |
| xclip@native_fit | xclip@native_clip_native_fit | +0.6 | - | 4 / 2 | 0.688 (1) | - (-) |

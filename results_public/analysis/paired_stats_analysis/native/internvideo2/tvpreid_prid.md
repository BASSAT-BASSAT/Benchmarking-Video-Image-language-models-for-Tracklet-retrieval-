# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:40+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference internvideo2@protocol (R1 31.69, 68.877 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@native_clip * | 30.99 | 46.467 | -0.7 [-3.5, +2.1] | -0.7 [-4.2, +2.8] | -0.2 [-2.2, +1.8] | 7 / 9 | 0.804 (1) | 0.845 (1) | -0.02 | 0.78 [0.25, 2.35] | -3.5 | equivalent |
| internvideo2@native_clip_native_fit * | 30.63 | 44.766 | -1.1 [-4.2, +2.1] | -1.1 [-5.3, +3.2] | -0.5 [-3.2, +2.3] | 9 / 12 | 0.664 (1) | 0.742 (1) | -0.02 | 0.75 [0.28, 1.94] | -4.6 | equivalent |
| internvideo2@native_fit * | 28.87 | 66.925 | -2.8 [-6.0, +0.4] | -2.8 [-7.0, +1.4] | -1.2 [-3.8, +1.5] | 7 / 15 | 0.134 (0.401) | 0.262 (0.787) | -0.06 | 0.47 [0.16, 1.22] | -6.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@protocol, internvideo2@native_clip, internvideo2@native_clip_native_fit, internvideo2@native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@native_clip | +0.7 | [-2.8, +4.2] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| internvideo2@protocol | internvideo2@native_clip_native_fit | +1.1 | [-3.2, +5.3] | 12 / 9 | 0.664 (1) | 0.742 (1) |
| internvideo2@protocol | internvideo2@native_fit | +2.8 | [-1.4, +7.0] | 15 / 7 | 0.134 (0.803) | 0.262 (1) |
| internvideo2@native_clip | internvideo2@native_clip_native_fit | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| internvideo2@native_clip | internvideo2@native_fit | +2.1 | [-2.1, +6.3] | 15 / 9 | 0.307 (1) | 0.412 (1) |
| internvideo2@native_clip_native_fit | internvideo2@native_fit | +1.8 | [-1.4, +4.9] | 10 / 5 | 0.302 (1) | 0.389 (1) |

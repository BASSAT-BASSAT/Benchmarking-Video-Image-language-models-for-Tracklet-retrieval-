# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference xclip@protocol (R1 3.87, 8.699 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@native_clip * | 4.58 | 5.048 | +0.7 [-1.1, +2.8] | +0.7 [-1.1, +2.8] | -0.2 [-2.1, +1.8] | 5 / 3 | 0.727 (1) | 0.729 (1) | +0.04 | 1.67 [0.32, 10.73] | -1.1 | equivalent |
| xclip@native_fit * | 3.17 | 5.892 | -0.7 [-3.5, +2.1] | -0.7 [-3.9, +2.5] | -3.1 [-6.9, +0.8] | 7 / 9 | 0.804 (1) | 0.837 (1) | -0.04 | 0.78 [0.25, 2.35] | -3.5 | equivalent |
| xclip@native_clip_native_fit * | 2.82 | 4.005 | -1.1 [-3.9, +1.4] | -1.1 [-4.2, +2.1] | -4.3 [-8.1, -0.5] | 6 / 9 | 0.607 (1) | 0.672 (1) | -0.06 | 0.67 [0.20, 2.10] | -3.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@protocol, xclip@native_clip, xclip@native_fit, xclip@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@native_clip | xclip@protocol | +0.7 | [-1.1, +2.8] | 5 / 3 | 0.727 (1) | 0.729 (1) |
| xclip@native_clip | xclip@native_fit | +1.4 | [-2.1, +4.9] | 11 / 7 | 0.481 (1) | 0.583 (1) |
| xclip@native_clip | xclip@native_clip_native_fit | +1.8 | [-1.8, +5.3] | 11 / 6 | 0.332 (1) | 0.455 (1) |
| xclip@protocol | xclip@native_fit | +0.7 | [-2.5, +3.9] | 9 / 7 | 0.804 (1) | 0.837 (1) |
| xclip@protocol | xclip@native_clip_native_fit | +1.1 | [-2.1, +4.2] | 9 / 6 | 0.607 (1) | 0.672 (1) |
| xclip@native_fit | xclip@native_clip_native_fit | +0.4 | [-1.1, +1.8] | 3 / 2 | 1 (1) | 1 (1) |

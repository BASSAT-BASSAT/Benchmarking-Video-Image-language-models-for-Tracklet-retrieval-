# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:51+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference xclip@protocol (R1 18.60, 12.661 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@native_clip * | 20.93 | 8.94 | +2.3 [-3.9, +8.5] | +2.3 [-3.3, +8.4] | +2.3 [-4.0, +9.1] | +0.4 [-3.1, +4.2] | 9 / 6 | 0.607 (1) | 0.602 (1) | 0.653 (1) | +0.06 | 1.50 [0.48, 5.12] | -2.4 | non-inferior |
| xclip@native_fit * | 16.28 | 10.045 | -2.3 [-8.5, +3.9] | -2.3 [-8.4, +4.1] | -2.3 [-8.3, +3.4] | -5.8 [-10.8, -0.5] | 8 / 11 | 0.648 (1) | 0.628 (1) | 0.623 (1) | -0.06 | 0.73 [0.25, 1.99] | -7.4 | not shown |
| xclip@native_clip_native_fit * | 13.95 | 6.197 | -4.7 [-11.6, +2.3] | -4.7 [-11.5, +2.2] | -4.7 [-11.3, +1.7] | -8.0 [-13.5, -2.6] | 7 / 13 | 0.263 (0.79) | 0.268 (0.805) | 0.274 (0.821) | -0.13 | 0.54 [0.18, 1.45] | -10.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@protocol, xclip@native_clip, xclip@native_fit, xclip@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@native_clip | xclip@protocol | +2.3 | [-3.3, +8.4] | 9 / 6 | 0.607 (1) | 0.602 (1) |
| xclip@native_clip | xclip@native_fit | +4.7 | [-2.3, +11.9] | 15 / 9 | 0.307 (1) | 0.285 (1) |
| xclip@native_clip | xclip@native_clip_native_fit | +7.0 | [+0.0, +14.3] | 16 / 7 | 0.0931 (0.559) | 0.0917 (0.55) |
| xclip@protocol | xclip@native_fit | +2.3 | [-4.1, +8.4] | 11 / 8 | 0.648 (1) | 0.628 (1) |
| xclip@protocol | xclip@native_clip_native_fit | +4.7 | [-2.2, +11.5] | 13 / 7 | 0.263 (1) | 0.268 (1) |
| xclip@native_fit | xclip@native_clip_native_fit | +2.3 | [-2.2, +7.1] | 7 / 4 | 0.549 (1) | 0.518 (1) |

### alexandria:all - person level - captions `v2` - reference xclip@protocol (R1 22.48, 12.661 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@native_clip * | 24.81 | 8.94 | +2.3 [-3.9, +9.3] | +2.3 [-4.9, +9.7] | +2.3 [-4.7, +9.9] | +1.4 [-3.3, +6.3] | 11 / 8 | 0.648 (1) | 0.679 (1) | 0.678 (1) | +0.05 | 1.38 [0.50, 3.94] | -3.8 | non-inferior |
| xclip@native_fit * | 20.16 | 10.045 | -2.3 [-9.3, +4.7] | -2.3 [-9.8, +5.4] | -2.3 [-7.5, +3.2] | -4.1 [-10.6, +2.4] | 9 / 12 | 0.664 (1) | 0.695 (1) | 0.586 (1) | -0.06 | 0.75 [0.28, 1.94] | -8.5 | not shown |
| xclip@native_clip_native_fit * | 19.38 | 6.197 | -3.1 [-10.9, +4.7] | -3.1 [-11.6, +5.6] | -3.1 [-9.2, +3.3] | -4.9 [-12.3, +2.8] | 10 / 14 | 0.541 (1) | 0.598 (1) | 0.485 (1) | -0.08 | 0.71 [0.28, 1.73] | -10.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@protocol, xclip@native_clip, xclip@native_fit, xclip@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@native_clip | xclip@protocol | +2.3 | [-4.9, +9.7] | 11 / 8 | 0.648 (1) | 0.679 (1) |
| xclip@native_clip | xclip@native_fit | +4.7 | [-3.8, +13.7] | 16 / 10 | 0.327 (1) | 0.398 (1) |
| xclip@native_clip | xclip@native_clip_native_fit | +5.4 | [-3.7, +14.9] | 17 / 10 | 0.248 (1) | 0.327 (1) |
| xclip@protocol | xclip@native_fit | +2.3 | [-5.4, +9.8] | 12 / 9 | 0.664 (1) | 0.695 (1) |
| xclip@protocol | xclip@native_clip_native_fit | +3.1 | [-5.6, +11.6] | 14 / 10 | 0.541 (1) | 0.598 (1) |
| xclip@native_fit | xclip@native_clip_native_fit | +0.8 | [-6.2, +7.7] | 8 / 7 | 1 (1) | 1 (1) |

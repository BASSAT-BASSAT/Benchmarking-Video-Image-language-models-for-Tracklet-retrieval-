# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:39+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference internvideo2@protocol (R1 73.64, 71.17 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@native_clip * | 71.32 | 48.689 | -2.3 [-7.8, +2.3] | -2.3 [-7.5, +2.4] | -2.3 [-7.5, +3.1] | -1.2 [-4.1, +1.6] | 4 / 7 | 0.549 (1) | 0.545 (1) | 0.587 (1) | -0.05 | 0.57 [0.12, 2.25] | -6.6 | not shown |
| internvideo2@native_fit * | 71.32 | 65.816 | -2.3 [-9.3, +3.9] | -2.3 [-8.6, +4.0] | -2.3 [-10.3, +5.3] | -2.8 [-6.2, +0.7] | 8 / 11 | 0.648 (1) | 0.627 (1) | 0.705 (1) | -0.05 | 0.73 [0.25, 1.99] | -7.6 | not shown |
| internvideo2@native_clip_native_fit * | 68.22 | 44.984 | -5.4 [-12.4, +1.6] | -5.4 [-12.6, +1.6] | -5.4 [-12.5, +1.7] | -4.1 [-8.1, -0.1] | 8 / 15 | 0.21 (0.63) | 0.2 (0.6) | 0.236 (0.709) | -0.12 | 0.53 [0.20, 1.34] | -11.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@protocol, internvideo2@native_clip, internvideo2@native_fit, internvideo2@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@native_clip | +2.3 | [-2.4, +7.5] | 7 / 4 | 0.549 (1) | 0.545 (1) |
| internvideo2@protocol | internvideo2@native_fit | +2.3 | [-4.0, +8.6] | 11 / 8 | 0.648 (1) | 0.627 (1) |
| internvideo2@protocol | internvideo2@native_clip_native_fit | +5.4 | [-1.6, +12.6] | 15 / 8 | 0.21 (1) | 0.2 (1) |
| internvideo2@native_clip | internvideo2@native_fit | +0.0 | [-6.6, +6.3] | 10 / 10 | 1 (1) | 1 (1) |
| internvideo2@native_clip | internvideo2@native_clip_native_fit | +3.1 | [-3.3, +9.3] | 11 / 7 | 0.481 (1) | 0.475 (1) |
| internvideo2@native_fit | internvideo2@native_clip_native_fit | +3.1 | [-1.8, +8.3] | 8 / 4 | 0.388 (1) | 0.38 (1) |

### alexandria:all - person level - captions `v2` - reference internvideo2@protocol (R1 82.95, 71.17 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@native_clip * | 81.40 | 48.689 | -1.6 [-6.2, +2.3] | -1.6 [-5.9, +2.5] | -1.6 [-5.7, +2.6] | -1.0 [-3.4, +1.3] | 3 / 5 | 0.727 (1) | 0.722 (1) | 0.732 (1) | -0.04 | 0.60 [0.09, 3.08] | -5.2 | not shown |
| internvideo2@native_fit * | 80.62 | 65.816 | -2.3 [-8.5, +3.1] | -2.3 [-8.7, +3.9] | -2.3 [-9.3, +3.9] | -2.8 [-6.5, +0.7] | 6 / 9 | 0.607 (1) | 0.632 (1) | 0.655 (1) | -0.06 | 0.67 [0.20, 2.10] | -7.6 | not shown |
| internvideo2@native_clip_native_fit * | 77.52 | 44.984 | -5.4 [-11.6, +0.8] | -5.4 [-12.4, +1.5] | -5.4 [-12.0, +0.8] | -4.2 [-8.0, -0.5] | 6 / 13 | 0.167 (0.501) | 0.179 (0.538) | 0.175 (0.525) | -0.14 | 0.46 [0.14, 1.30] | -11.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@protocol, internvideo2@native_clip, internvideo2@native_fit, internvideo2@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@protocol | internvideo2@native_clip | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.722 (1) |
| internvideo2@protocol | internvideo2@native_fit | +2.3 | [-3.9, +8.7] | 9 / 6 | 0.607 (1) | 0.632 (1) |
| internvideo2@protocol | internvideo2@native_clip_native_fit | +5.4 | [-1.5, +12.4] | 13 / 6 | 0.167 (1) | 0.179 (1) |
| internvideo2@native_clip | internvideo2@native_fit | +0.8 | [-5.9, +7.4] | 9 / 8 | 1 (1) | 1 (1) |
| internvideo2@native_clip | internvideo2@native_clip_native_fit | +3.9 | [-2.5, +10.4] | 11 / 6 | 0.332 (1) | 0.352 (1) |
| internvideo2@native_fit | internvideo2@native_clip_native_fit | +3.1 | [-0.8, +7.4] | 6 / 2 | 0.289 (1) | 0.285 (1) |

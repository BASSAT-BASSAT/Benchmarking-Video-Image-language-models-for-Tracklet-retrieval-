# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference languagebind@protocol (R1 61.24, 40.688 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@native_clip * | 61.24 | 28.563 | +0.0 [-5.4, +5.4] | +0.0 [-5.7, +5.7] | +0.0 [-4.8, +4.8] | -0.4 [-3.5, +2.6] | 7 / 7 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.8 | equivalent |
| languagebind@native_fit * | 55.04 | 38.793 | -6.2 [-15.5, +3.1] | -6.2 [-14.5, +2.4] | -6.2 [-15.8, +3.1] | -6.1 [-11.8, -0.3] | 14 / 22 | 0.243 (0.486) | 0.218 (0.437) | 0.278 (0.557) | -0.13 | 0.64 [0.30, 1.30] | -13.3 | not shown |
| languagebind@native_clip_native_fit * | 52.71 | 26.295 | -8.5 [-17.8, +0.8] | -8.5 [-17.1, +0.0] | -8.5 [-18.4, +1.5] | -7.9 [-13.6, -2.2] | 14 / 25 | 0.108 (0.324) | 0.0807 (0.242) | 0.149 (0.447) | -0.17 | 0.56 [0.27, 1.12] | -15.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@protocol, languagebind@native_clip, languagebind@native_fit, languagebind@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@native_clip | +0.0 | [-5.7, +5.7] | 7 / 7 | 1 (1) | 1 (1) |
| languagebind@protocol | languagebind@native_fit | +6.2 | [-2.4, +14.5] | 22 / 14 | 0.243 (0.972) | 0.218 (0.874) |
| languagebind@protocol | languagebind@native_clip_native_fit | +8.5 | [+0.0, +17.1] | 25 / 14 | 0.108 (0.649) | 0.0807 (0.484) |
| languagebind@native_clip | languagebind@native_fit | +6.2 | [-2.5, +14.9] | 24 / 16 | 0.268 (0.972) | 0.228 (0.874) |
| languagebind@native_clip | languagebind@native_clip_native_fit | +8.5 | [+0.0, +17.1] | 26 / 15 | 0.117 (0.649) | 0.0822 (0.484) |
| languagebind@native_fit | languagebind@native_clip_native_fit | +2.3 | [-2.4, +7.7] | 8 / 5 | 0.581 (1) | 0.554 (1) |

### alexandria:all - person level - captions `v2` - reference languagebind@protocol (R1 74.42, 40.688 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@native_clip * | 72.87 | 28.563 | -1.6 [-7.8, +4.7] | -1.6 [-8.6, +5.4] | -1.6 [-7.0, +4.2] | -0.6 [-4.3, +3.1] | 7 / 9 | 0.804 (0.804) | 0.841 (0.841) | 0.795 (0.795) | -0.04 | 0.78 [0.25, 2.35] | -7.4 | not shown |
| languagebind@native_fit * | 69.77 | 38.793 | -4.7 [-13.2, +3.9] | -4.7 [-13.7, +4.0] | -4.7 [-13.2, +3.8] | -4.6 [-10.5, +1.0] | 12 / 18 | 0.362 (0.723) | 0.396 (0.792) | 0.391 (0.782) | -0.10 | 0.67 [0.29, 1.46] | -12.1 | not shown |
| languagebind@native_clip_native_fit * | 64.34 | 26.295 | -10.1 [-19.4, -0.8] | -10.1 [-20.5, +0.0] | -10.1 [-19.4, -1.5] | -7.5 [-14.3, -1.1] | 12 / 25 | 0.047 (0.141) | 0.0792 (0.238) | 0.0545 (0.163) | -0.22 | 0.48 [0.22, 0.99] | -18.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@protocol, languagebind@native_clip, languagebind@native_fit, languagebind@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@native_clip | +1.6 | [-5.4, +8.6] | 9 / 7 | 0.804 (1) | 0.841 (1) |
| languagebind@protocol | languagebind@native_fit | +4.7 | [-4.0, +13.7] | 18 / 12 | 0.362 (1) | 0.396 (1) |
| languagebind@protocol | languagebind@native_clip_native_fit | +10.1 | [+0.0, +20.5] | 25 / 12 | 0.047 (0.282) | 0.0792 (0.475) |
| languagebind@native_clip | languagebind@native_fit | +3.1 | [-5.8, +12.3] | 20 / 16 | 0.618 (1) | 0.617 (1) |
| languagebind@native_clip | languagebind@native_clip_native_fit | +8.5 | [-1.7, +19.4] | 26 / 15 | 0.117 (0.469) | 0.154 (0.617) |
| languagebind@native_fit | languagebind@native_clip_native_fit | +5.4 | [+0.0, +11.5] | 10 / 3 | 0.0923 (0.461) | 0.12 (0.602) |

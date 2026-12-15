# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:31+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2@protocol (R1 79.84, 54.685 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 1 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@native_fit * | 80.62 | 56.684 | +0.8 [-5.4, +7.0] | +0.8 [-4.9, +6.7] | +0.8 [-6.4, +7.5] | +0.6 [-2.7, +4.2] | 9 / 8 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.12 [0.39, 3.35] | -4.0 | non-inferior |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@protocol, siglip2@native_fit

Pairwise among the top 2 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@native_fit | siglip2@protocol | +0.8 | [-4.9, +6.7] | 9 / 8 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2@protocol (R1 90.70, 54.685 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 1 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@native_fit * | 93.02 | 56.684 | +2.3 [-2.3, +7.0] | +2.3 [-2.2, +6.9] | +2.3 [-3.2, +7.8] | +1.4 [-1.3, +4.1] | 6 / 3 | 0.508 (0.508) | 0.517 (0.517) | 0.598 (0.598) | +0.09 | 2.00 [0.43, 12.36] | -1.5 | non-inferior |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@protocol, siglip2@native_fit

Pairwise among the top 2 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@native_fit | siglip2@protocol | +2.3 | [-2.2, +6.9] | 6 / 3 | 0.508 (0.508) | 0.517 (0.517) |

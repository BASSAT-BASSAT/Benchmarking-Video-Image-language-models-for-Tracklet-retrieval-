# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:06+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference irra@ordered8 (R1 71.32, 5.687 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@reversed8 * | 71.32 | 5.7 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 71.32 | 5.742 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@protocol * | 69.77 | 5.67 | -1.6 [-6.2, +3.1] | -1.6 [-5.9, +2.5] | -1.6 [-6.1, +3.4] | -0.9 [-3.4, +1.4] | 4 / 6 | 0.754 (1) | 0.722 (1) | 0.756 (1) | -0.03 | 0.67 [0.14, 2.81] | -5.1 | not shown |
| irra@repeat8 * | 61.24 | 7.096 | -10.1 [-18.6, -1.6] | -10.1 [-18.3, -2.4] | -10.1 [-17.1, -2.9] | -8.8 [-14.3, -3.8] | 9 / 22 | 0.0294 (0.147) | 0.0221 (0.11) | 0.0221 (0.11) | -0.21 | 0.41 [0.17, 0.92] | -17.0 | not shown |
| irra@single * | 61.24 | 8.769 | -10.1 [-18.6, -1.6] | -10.1 [-18.3, -2.4] | -10.1 [-17.1, -2.9] | -8.8 [-14.3, -3.8] | 9 / 22 | 0.0294 (0.147) | 0.0221 (0.11) | 0.0221 (0.11) | -0.21 | 0.41 [0.17, 0.92] | -17.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@reversed8, irra@shuffled8, irra@protocol, irra@repeat8, irra@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@ordered8 | irra@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@protocol | +1.6 | [-2.5, +5.9] | 6 / 4 | 0.754 (1) | 0.722 (1) |
| irra@ordered8 | irra@repeat8 | +10.1 | [+2.4, +18.3] | 22 / 9 | 0.0294 (0.294) | 0.0221 (0.221) |
| irra@reversed8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@protocol | +1.6 | [-2.5, +5.9] | 6 / 4 | 0.754 (1) | 0.722 (1) |
| irra@reversed8 | irra@repeat8 | +10.1 | [+2.4, +18.3] | 22 / 9 | 0.0294 (0.294) | 0.0221 (0.221) |
| irra@shuffled8 | irra@protocol | +1.6 | [-2.5, +5.9] | 6 / 4 | 0.754 (1) | 0.722 (1) |
| irra@shuffled8 | irra@repeat8 | +10.1 | [+2.4, +18.3] | 22 / 9 | 0.0294 (0.294) | 0.0221 (0.221) |
| irra@protocol | irra@repeat8 | +8.5 | [+2.2, +15.5] | 17 / 6 | 0.0347 (0.294) | 0.0248 (0.221) |

### alexandria:all - person level - captions `v2` - reference irra@ordered8 (R1 86.82, 5.687 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@reversed8 * | 86.82 | 5.7 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@shuffled8 * | 86.82 | 5.742 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| irra@protocol * | 86.05 | 5.67 | -0.8 [-3.9, +2.3] | -0.8 [-4.1, +2.5] | -0.8 [-4.0, +2.6] | -0.6 [-2.5, +1.2] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.7 | equivalent |
| irra@repeat8 | 74.42 | 7.096 | -12.4 [-18.6, -6.2] | -12.4 [-20.0, -5.7] | -12.4 [-18.5, -6.1] | -8.9 [-14.1, -4.5] | 2 / 18 | 0.000402 (0.00201) | 0.0009 (0.0045) | 0.002 (0.01) | -0.32 | 0.11 [0.01, 0.46] | -18.6 | not shown |
| irra@single | 74.42 | 8.769 | -12.4 [-18.6, -6.2] | -12.4 [-20.0, -5.7] | -12.4 [-18.5, -6.1] | -8.9 [-14.1, -4.5] | 2 / 18 | 0.000402 (0.00201) | 0.0009 (0.0045) | 0.002 (0.01) | -0.32 | 0.11 [0.01, 0.46] | -18.6 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@ordered8, irra@reversed8, irra@shuffled8, irra@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@ordered8 | irra@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@protocol | +0.8 | [-2.5, +4.1] | 3 / 2 | 1 (1) | 1 (1) |
| irra@ordered8 | irra@repeat8 | +12.4 | [+5.7, +20.0] | 18 / 2 | 0.000402 (0.00362) | 0.0009 (0.009) |
| irra@reversed8 | irra@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@protocol | +0.8 | [-2.5, +4.1] | 3 / 2 | 1 (1) | 1 (1) |
| irra@reversed8 | irra@repeat8 | +12.4 | [+5.7, +20.0] | 18 / 2 | 0.000402 (0.00362) | 0.0009 (0.009) |
| irra@shuffled8 | irra@protocol | +0.8 | [-2.5, +4.1] | 3 / 2 | 1 (1) | 1 (1) |
| irra@shuffled8 | irra@repeat8 | +12.4 | [+5.7, +20.0] | 18 / 2 | 0.000402 (0.00362) | 0.0009 (0.009) |
| irra@protocol | irra@repeat8 | +11.6 | [+5.4, +18.9] | 16 / 1 | 0.000275 (0.00275) | 0.0009 (0.009) |

# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:26:27+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference languagebind@ordered8 (R1 61.24, 32.35 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@reversed8 * | 61.24 | 32.485 | +0.0 [-3.9, +4.7] | +0.0 [-4.3, +4.4] | +0.0 [-3.0, +3.1] | +0.6 [-2.1, +3.1] | 4 / 4 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -3.6 | equivalent |
| languagebind@protocol * | 61.24 | 47.544 | +0.0 [-5.4, +5.4] | +0.0 [-5.7, +5.7] | +0.0 [-4.8, +4.8] | +0.4 [-2.6, +3.5] | 7 / 7 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.8 | equivalent |
| languagebind@shuffled8 * | 60.47 | 31.667 | -0.8 [-4.7, +3.1] | -0.8 [-4.8, +3.2] | -0.8 [-3.9, +2.6] | -0.4 [-3.0, +2.1] | 3 / 4 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -4.0 | equivalent |
| languagebind@repeat8 | 48.84 | 256.589 | -12.4 [-20.2, -4.7] | -12.4 [-20.3, -4.8] | -12.4 [-19.1, -5.0] | -10.9 [-16.5, -5.7] | 7 / 23 | 0.00522 (0.0261) | 0.0051 (0.0255) | 0.0055 (0.0275) | -0.25 | 0.30 [0.11, 0.73] | -19.0 | not shown |
| languagebind@single | 48.84 | 259.469 | -12.4 [-20.2, -4.7] | -12.4 [-20.3, -4.8] | -12.4 [-19.1, -5.0] | -10.9 [-16.5, -5.7] | 7 / 23 | 0.00522 (0.0261) | 0.0051 (0.0255) | 0.0055 (0.0275) | -0.25 | 0.30 [0.11, 0.73] | -19.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@reversed8, languagebind@protocol, languagebind@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@reversed8 | languagebind@protocol | +0.0 | [-5.3, +5.2] | 6 / 6 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@ordered8 | +0.0 | [-4.3, +4.4] | 4 / 4 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@shuffled8 | +0.8 | [-2.5, +4.4] | 3 / 2 | 1 (1) | 1 (1) |
| languagebind@reversed8 | languagebind@repeat8 | +12.4 | [+5.1, +20.2] | 22 / 6 | 0.00372 (0.0335) | 0.0029 (0.0261) |
| languagebind@protocol | languagebind@ordered8 | +0.0 | [-5.7, +5.7] | 7 / 7 | 1 (1) | 1 (1) |
| languagebind@protocol | languagebind@shuffled8 | +0.8 | [-4.7, +6.3] | 7 / 6 | 1 (1) | 1 (1) |
| languagebind@protocol | languagebind@repeat8 | +12.4 | [+5.6, +19.7] | 21 / 5 | 0.00249 (0.0249) | 0.0017 (0.017) |
| languagebind@ordered8 | languagebind@shuffled8 | +0.8 | [-3.2, +4.8] | 4 / 3 | 1 (1) | 1 (1) |
| languagebind@ordered8 | languagebind@repeat8 | +12.4 | [+4.8, +20.3] | 23 / 7 | 0.00522 (0.0418) | 0.0051 (0.0357) |
| languagebind@shuffled8 | languagebind@repeat8 | +11.6 | [+4.6, +18.8] | 21 / 6 | 0.00592 (0.0418) | 0.0042 (0.0336) |

### alexandria:all - person level - captions `v2` - reference languagebind@ordered8 (R1 72.87, 32.35 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@protocol * | 74.42 | 47.544 | +1.6 [-4.7, +7.8] | +1.6 [-5.4, +8.6] | +1.6 [-4.2, +7.0] | +0.6 [-3.1, +4.3] | 9 / 7 | 0.804 (1) | 0.841 (1) | 0.795 (1) | +0.04 | 1.29 [0.43, 4.06] | -4.1 | non-inferior |
| languagebind@shuffled8 * | 72.87 | 31.667 | +0.0 [-4.7, +4.7] | +0.0 [-5.6, +6.3] | +0.0 [-4.0, +4.5] | +0.0 [-3.2, +3.4] | 5 / 5 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.23, 4.35] | -4.8 | non-inferior |
| languagebind@reversed8 * | 72.87 | 32.485 | +0.0 [-5.4, +5.4] | +0.0 [-6.0, +6.7] | +0.0 [-4.3, +4.4] | -0.1 [-3.5, +3.5] | 6 / 6 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.27, 3.74] | -5.1 | not shown |
| languagebind@repeat8 * | 65.12 | 256.589 | -7.8 [-15.5, +0.0] | -7.8 [-16.8, +0.8] | -7.8 [-14.4, -0.8] | -7.9 [-14.1, -2.2] | 9 / 19 | 0.0872 (0.436) | 0.118 (0.591) | 0.0622 (0.311) | -0.17 | 0.47 [0.19, 1.10] | -15.4 | not shown |
| languagebind@single * | 65.12 | 259.469 | -7.8 [-15.5, +0.0] | -7.8 [-16.8, +0.8] | -7.8 [-14.4, -0.8] | -7.9 [-14.1, -2.2] | 9 / 19 | 0.0872 (0.436) | 0.118 (0.591) | 0.0622 (0.311) | -0.17 | 0.47 [0.19, 1.10] | -15.4 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@ordered8, languagebind@protocol, languagebind@shuffled8, languagebind@reversed8, languagebind@repeat8, languagebind@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@shuffled8 | +1.6 | [-3.1, +6.5] | 6 / 4 | 0.754 (1) | 0.757 (1) |
| languagebind@protocol | languagebind@ordered8 | +1.6 | [-5.4, +8.6] | 9 / 7 | 0.804 (1) | 0.841 (1) |
| languagebind@protocol | languagebind@reversed8 | +1.6 | [-3.2, +6.4] | 6 / 4 | 0.754 (1) | 0.751 (1) |
| languagebind@protocol | languagebind@repeat8 | +9.3 | [+3.6, +15.7] | 16 / 4 | 0.0118 (0.118) | 0.0038 (0.038) |
| languagebind@shuffled8 | languagebind@ordered8 | +0.0 | [-5.6, +6.3] | 5 / 5 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@reversed8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| languagebind@shuffled8 | languagebind@repeat8 | +7.8 | [+1.6, +14.5] | 15 / 5 | 0.0414 (0.373) | 0.0305 (0.274) |
| languagebind@ordered8 | languagebind@reversed8 | +0.0 | [-6.7, +6.0] | 6 / 6 | 1 (1) | 1 (1) |
| languagebind@ordered8 | languagebind@repeat8 | +7.8 | [-0.8, +16.8] | 19 / 9 | 0.0872 (0.61) | 0.118 (0.828) |
| languagebind@reversed8 | languagebind@repeat8 | +7.8 | [+1.4, +15.0] | 16 / 6 | 0.0525 (0.42) | 0.0388 (0.31) |

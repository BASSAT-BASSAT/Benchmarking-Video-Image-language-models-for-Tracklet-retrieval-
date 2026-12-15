# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:41+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference irra@16 (R1 69.77, 5.67 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 71.32 | 5.764 | +1.6 [-3.1, +6.2] | +1.6 [-2.5, +5.9] | +1.6 [-3.4, +6.1] | +0.9 [-1.4, +3.4] | 6 / 4 | 0.754 (1) | 0.722 (1) | 0.756 (1) | +0.03 | 1.50 [0.36, 7.23] | -1.8 | non-inferior |
| irra@4 * | 68.99 | 5.637 | -0.8 [-7.8, +5.4] | -0.8 [-6.6, +5.1] | -0.8 [-6.5, +5.4] | -1.1 [-4.7, +2.5] | 9 / 10 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.90 [0.32, 2.46] | -5.7 | not shown |
| irra@2 * | 65.12 | 6.093 | -4.7 [-13.2, +3.1] | -4.7 [-12.1, +3.0] | -4.7 [-12.1, +3.3] | -4.8 [-9.7, +0.2] | 11 / 17 | 0.345 (1) | 0.335 (1) | 0.347 (1) | -0.10 | 0.65 [0.27, 1.46] | -10.9 | not shown |
| irra@1 | 58.14 | 7.857 | -11.6 [-20.9, -2.3] | -11.6 [-20.0, -3.7] | -11.6 [-21.1, -2.4] | -6.7 [-11.9, -1.7] | 12 / 27 | 0.0237 (0.0948) | 0.0119 (0.0476) | 0.0279 (0.112) | -0.24 | 0.44 [0.21, 0.91] | -18.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8, irra@4, irra@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@8 | irra@16 | +1.6 | [-2.5, +5.9] | 6 / 4 | 0.754 (1) | 0.722 (1) |
| irra@8 | irra@4 | +2.3 | [-2.5, +7.4] | 10 / 7 | 0.629 (1) | 0.551 (1) |
| irra@8 | irra@2 | +6.2 | [+0.0, +12.7] | 16 / 8 | 0.152 (1) | 0.124 (0.865) |
| irra@8 | irra@1 | +13.2 | [+5.5, +21.1] | 28 / 11 | 0.00948 (0.0948) | 0.003 (0.03) |
| irra@16 | irra@4 | +0.8 | [-5.1, +6.6] | 10 / 9 | 1 (1) | 1 (1) |
| irra@16 | irra@2 | +4.7 | [-3.0, +12.1] | 17 / 11 | 0.345 (1) | 0.335 (1) |
| irra@16 | irra@1 | +11.6 | [+3.7, +20.0] | 27 / 12 | 0.0237 (0.213) | 0.0119 (0.107) |
| irra@4 | irra@2 | +3.9 | [-1.5, +9.2] | 8 / 3 | 0.227 (1) | 0.274 (1) |
| irra@4 | irra@1 | +10.9 | [+1.7, +19.8] | 27 / 13 | 0.0385 (0.308) | 0.0322 (0.258) |
| irra@2 | irra@1 | +7.0 | [-2.3, +16.2] | 25 / 16 | 0.211 (1) | 0.19 (1) |

### alexandria:all - person level - captions `v2` - reference irra@16 (R1 86.05, 5.67 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@8 * | 86.82 | 5.764 | +0.8 [-2.3, +3.9] | +0.8 [-2.5, +4.1] | +0.8 [-2.6, +4.0] | +0.6 [-1.2, +2.5] | 3 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.50 [0.17, 17.96] | -2.2 | equivalent |
| irra@4 * | 83.72 | 5.637 | -2.3 [-8.5, +3.1] | -2.3 [-7.8, +3.1] | -2.3 [-8.0, +3.4] | -1.4 [-4.7, +1.8] | 6 / 9 | 0.607 (1) | 0.583 (1) | 0.618 (1) | -0.06 | 0.67 [0.20, 2.10] | -6.9 | not shown |
| irra@2 * | 81.40 | 6.093 | -4.7 [-11.6, +2.3] | -4.7 [-11.5, +1.8] | -4.7 [-11.5, +2.4] | -3.3 [-7.9, +1.1] | 8 / 14 | 0.286 (0.859) | 0.266 (0.797) | 0.311 (0.934) | -0.13 | 0.57 [0.21, 1.46] | -10.4 | not shown |
| irra@1 * | 75.97 | 7.857 | -10.1 [-17.8, -2.3] | -10.1 [-17.9, -2.9] | -10.1 [-17.0, -3.1] | -5.8 [-10.7, -1.2] | 7 / 20 | 0.0192 (0.0766) | 0.0172 (0.0688) | 0.0173 (0.0692) | -0.26 | 0.35 [0.13, 0.86] | -16.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@16, irra@8, irra@4, irra@2, irra@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@8 | irra@16 | +0.8 | [-2.5, +4.1] | 3 / 2 | 1 (1) | 1 (1) |
| irra@8 | irra@4 | +3.1 | [-0.8, +7.5] | 7 / 3 | 0.344 (1) | 0.298 (1) |
| irra@8 | irra@2 | +5.4 | [+0.0, +11.5] | 12 / 5 | 0.143 (1) | 0.125 (0.873) |
| irra@8 | irra@1 | +10.9 | [+4.3, +18.0] | 18 / 4 | 0.00434 (0.0434) | 0.0043 (0.043) |
| irra@16 | irra@4 | +2.3 | [-3.1, +7.8] | 9 / 6 | 0.607 (1) | 0.583 (1) |
| irra@16 | irra@2 | +4.7 | [-1.8, +11.5] | 14 / 8 | 0.286 (1) | 0.266 (1) |
| irra@16 | irra@1 | +10.1 | [+2.9, +17.9] | 20 / 7 | 0.0192 (0.172) | 0.0172 (0.155) |
| irra@4 | irra@2 | +2.3 | [-1.5, +6.6] | 5 / 2 | 0.453 (1) | 0.455 (1) |
| irra@4 | irra@1 | +7.8 | [+0.7, +15.6] | 19 / 9 | 0.0872 (0.697) | 0.0777 (0.622) |
| irra@2 | irra@1 | +5.4 | [-2.4, +13.4] | 19 / 12 | 0.281 (1) | 0.266 (1) |

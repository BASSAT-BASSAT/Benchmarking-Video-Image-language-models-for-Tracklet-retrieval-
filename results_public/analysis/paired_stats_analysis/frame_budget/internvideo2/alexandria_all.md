# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:25:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference internvideo2@16 (R1 73.64, 71.17 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 71.32 | 49.141 | -2.3 [-7.8, +2.3] | -2.3 [-7.5, +2.4] | -2.3 [-7.5, +3.1] | -1.2 [-4.1, +1.6] | 4 / 7 | 0.549 (0.549) | 0.545 (0.545) | 0.587 (0.587) | -0.05 | 0.57 [0.12, 2.25] | -6.6 | not shown |
| internvideo2@4 * | 67.44 | 97.348 | -6.2 [-12.4, +0.0] | -6.2 [-12.6, +0.0] | -6.2 [-13.7, +0.9] | -3.7 [-7.2, -0.3] | 5 / 13 | 0.0963 (0.289) | 0.0972 (0.292) | 0.176 (0.521) | -0.14 | 0.38 [0.11, 1.15] | -11.6 | not shown |
| internvideo2@1 * | 67.44 | 378.771 | -6.2 [-14.0, +2.3] | -6.2 [-13.4, +0.8] | -6.2 [-13.7, +1.6] | -5.9 [-10.6, -1.7] | 10 / 18 | 0.185 (0.37) | 0.134 (0.292) | 0.174 (0.521) | -0.14 | 0.56 [0.23, 1.27] | -12.2 | not shown |
| internvideo2@2 | 62.79 | 191.643 | -10.9 [-17.8, -4.7] | -10.9 [-17.0, -4.9] | -10.9 [-17.6, -4.2] | -7.9 [-12.0, -4.0] | 3 / 17 | 0.00258 (0.0103) | 0.0013 (0.0052) | 0.0094 (0.0376) | -0.23 | 0.18 [0.03, 0.61] | -16.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4, internvideo2@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +2.3 | [-2.4, +7.5] | 7 / 4 | 0.549 (1) | 0.545 (1) |
| internvideo2@16 | internvideo2@4 | +6.2 | [+0.0, +12.6] | 13 / 5 | 0.0963 (0.77) | 0.0972 (0.778) |
| internvideo2@16 | internvideo2@1 | +6.2 | [-0.8, +13.4] | 18 / 10 | 0.185 (1) | 0.134 (0.805) |
| internvideo2@16 | internvideo2@2 | +10.9 | [+4.9, +17.0] | 17 / 3 | 0.00258 (0.0258) | 0.0013 (0.013) |
| internvideo2@8 | internvideo2@4 | +3.9 | [-1.6, +9.2] | 9 / 4 | 0.267 (1) | 0.265 (1) |
| internvideo2@8 | internvideo2@1 | +3.9 | [-3.3, +11.5] | 16 / 11 | 0.442 (1) | 0.441 (1) |
| internvideo2@8 | internvideo2@2 | +8.5 | [+2.9, +14.5] | 14 / 3 | 0.0127 (0.115) | 0.0127 (0.114) |
| internvideo2@4 | internvideo2@1 | +0.0 | [-7.7, +7.8] | 15 / 15 | 1 (1) | 1 (1) |
| internvideo2@4 | internvideo2@2 | +4.7 | [+0.0, +9.5] | 8 / 2 | 0.109 (0.77) | 0.11 (0.778) |
| internvideo2@1 | internvideo2@2 | +4.7 | [-1.8, +11.6] | 16 / 10 | 0.327 (1) | 0.264 (1) |

### alexandria:all - person level - captions `v2` - reference internvideo2@16 (R1 82.95, 71.17 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 81.40 | 49.141 | -1.6 [-6.2, +2.3] | -1.6 [-5.9, +2.5] | -1.6 [-5.7, +2.6] | -1.0 [-3.4, +1.3] | 3 / 5 | 0.727 (0.909) | 0.722 (0.914) | 0.732 (0.974) | -0.04 | 0.60 [0.09, 3.08] | -5.2 | not shown |
| internvideo2@4 * | 79.84 | 97.348 | -3.1 [-9.3, +3.1] | -3.1 [-9.4, +3.0] | -3.1 [-9.2, +3.4] | -1.9 [-5.3, +1.3] | 6 / 10 | 0.454 (0.909) | 0.457 (0.914) | 0.487 (0.974) | -0.08 | 0.60 [0.18, 1.82] | -8.4 | not shown |
| internvideo2@1 * | 75.97 | 378.771 | -7.0 [-14.0, -0.8] | -7.0 [-13.7, -0.8] | -7.0 [-13.2, -0.8] | -6.3 [-10.5, -2.4] | 5 / 14 | 0.0636 (0.191) | 0.0614 (0.184) | 0.0669 (0.201) | -0.17 | 0.36 [0.10, 1.05] | -12.4 | not shown |
| internvideo2@2 | 73.64 | 191.643 | -9.3 [-15.5, -3.1] | -9.3 [-16.0, -3.0] | -9.3 [-16.0, -2.5] | -5.8 [-9.8, -1.9] | 4 / 16 | 0.0118 (0.0473) | 0.0111 (0.0444) | 0.0223 (0.0892) | -0.23 | 0.25 [0.06, 0.77] | -15.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4, internvideo2@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.722 (1) |
| internvideo2@16 | internvideo2@4 | +3.1 | [-3.0, +9.4] | 10 / 6 | 0.454 (1) | 0.457 (1) |
| internvideo2@16 | internvideo2@1 | +7.0 | [+0.8, +13.7] | 14 / 5 | 0.0636 (0.445) | 0.0614 (0.43) |
| internvideo2@16 | internvideo2@2 | +9.3 | [+3.0, +16.0] | 16 / 4 | 0.0118 (0.118) | 0.0111 (0.111) |
| internvideo2@8 | internvideo2@4 | +1.6 | [-2.6, +5.8] | 5 / 3 | 0.727 (1) | 0.731 (1) |
| internvideo2@8 | internvideo2@1 | +5.4 | [-0.8, +12.5] | 12 / 5 | 0.143 (0.861) | 0.199 (1) |
| internvideo2@8 | internvideo2@2 | +7.8 | [+2.2, +13.8] | 13 / 3 | 0.0213 (0.191) | 0.019 (0.171) |
| internvideo2@4 | internvideo2@1 | +3.9 | [-3.3, +11.6] | 12 / 7 | 0.359 (1) | 0.442 (1) |
| internvideo2@4 | internvideo2@2 | +6.2 | [+0.8, +12.1] | 10 / 2 | 0.0386 (0.309) | 0.0537 (0.43) |
| internvideo2@1 | internvideo2@2 | +2.3 | [-4.9, +9.8] | 11 / 8 | 0.648 (1) | 0.681 (1) |

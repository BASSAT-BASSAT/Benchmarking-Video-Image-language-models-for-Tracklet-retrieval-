# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:17+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2@16 (R1 79.84, 54.685 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 78.29 | 54.511 | -1.6 [-6.2, +2.3] | -1.6 [-5.8, +2.5] | -1.6 [-5.9, +2.4] | -0.9 [-3.2, +1.2] | 3 / 5 | 0.727 (1) | 0.721 (1) | 0.752 (1) | -0.04 | 0.60 [0.09, 3.08] | -5.1 | not shown |
| siglip2@4 * | 76.74 | 56.761 | -3.1 [-8.5, +2.3] | -3.1 [-8.5, +2.2] | -3.1 [-10.2, +3.0] | -3.0 [-6.0, +0.0] | 4 / 8 | 0.388 (1) | 0.388 (1) | 0.648 (1) | -0.08 | 0.50 [0.11, 1.87] | -7.7 | not shown |
| siglip2@1 * | 75.19 | 62.816 | -4.7 [-13.2, +3.9] | -4.7 [-12.3, +3.2] | -4.7 [-13.8, +4.4] | -4.0 [-8.9, +0.9] | 12 / 18 | 0.362 (1) | 0.339 (1) | 0.423 (1) | -0.11 | 0.67 [0.29, 1.46] | -11.1 | not shown |
| siglip2@2 | 70.54 | 57.066 | -9.3 [-17.1, -2.3] | -9.3 [-15.8, -3.1] | -9.3 [-18.6, -0.8] | -7.6 [-11.4, -3.8] | 6 / 18 | 0.0227 (0.0906) | 0.0116 (0.0464) | 0.0771 (0.308) | -0.22 | 0.33 [0.11, 0.88] | -14.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8, siglip2@4, siglip2@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@16 | siglip2@8 | +1.6 | [-2.5, +5.8] | 5 / 3 | 0.727 (1) | 0.721 (1) |
| siglip2@16 | siglip2@4 | +3.1 | [-2.2, +8.5] | 8 / 4 | 0.388 (1) | 0.388 (1) |
| siglip2@16 | siglip2@1 | +4.7 | [-3.2, +12.3] | 18 / 12 | 0.362 (1) | 0.339 (1) |
| siglip2@16 | siglip2@2 | +9.3 | [+3.1, +15.8] | 18 / 6 | 0.0227 (0.227) | 0.0116 (0.116) |
| siglip2@8 | siglip2@4 | +1.6 | [-3.2, +6.5] | 6 / 4 | 0.754 (1) | 0.753 (1) |
| siglip2@8 | siglip2@1 | +3.1 | [-4.6, +10.6] | 16 / 12 | 0.572 (1) | 0.564 (1) |
| siglip2@8 | siglip2@2 | +7.8 | [+2.1, +13.6] | 15 / 5 | 0.0414 (0.347) | 0.0219 (0.194) |
| siglip2@4 | siglip2@1 | +1.6 | [-5.5, +8.5] | 14 / 12 | 0.845 (1) | 0.833 (1) |
| siglip2@4 | siglip2@2 | +6.2 | [+1.7, +10.6] | 10 / 2 | 0.0386 (0.347) | 0.0216 (0.194) |
| siglip2@1 | siglip2@2 | +4.7 | [-2.1, +11.6] | 18 / 12 | 0.362 (1) | 0.269 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2@16 (R1 90.70, 54.685 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 90.70 | 54.511 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | -0.0 [-1.8, +1.6] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.4 | equivalent |
| siglip2@4 * | 87.60 | 56.761 | -3.1 [-7.8, +1.6] | -3.1 [-8.1, +1.6] | -3.1 [-8.6, +1.8] | -1.6 [-4.5, +1.0] | 3 / 7 | 0.344 (0.688) | 0.337 (0.674) | 0.494 (0.989) | -0.10 | 0.43 [0.07, 1.88] | -7.2 | not shown |
| siglip2@1 * | 85.27 | 62.816 | -5.4 [-12.4, +1.6] | -5.4 [-12.5, +0.9] | -5.4 [-13.8, +3.1] | -3.3 [-7.5, +0.6] | 7 / 14 | 0.189 (0.568) | 0.186 (0.557) | 0.303 (0.909) | -0.17 | 0.50 [0.17, 1.32] | -11.3 | not shown |
| siglip2@2 * | 82.95 | 57.066 | -7.8 [-13.2, -2.3] | -7.8 [-13.5, -2.4] | -7.8 [-13.9, -2.1] | -5.0 [-8.6, -1.7] | 2 / 12 | 0.0129 (0.0518) | 0.0128 (0.0512) | 0.0302 (0.121) | -0.23 | 0.17 [0.02, 0.75] | -12.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8, siglip2@4, siglip2@1, siglip2@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@16 | siglip2@8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@16 | siglip2@4 | +3.1 | [-1.6, +8.1] | 7 / 3 | 0.344 (1) | 0.337 (1) |
| siglip2@16 | siglip2@1 | +5.4 | [-0.9, +12.5] | 14 / 7 | 0.189 (1) | 0.186 (1) |
| siglip2@16 | siglip2@2 | +7.8 | [+2.4, +13.5] | 12 / 2 | 0.0129 (0.116) | 0.0128 (0.115) |
| siglip2@8 | siglip2@4 | +3.1 | [-0.8, +7.6] | 6 / 2 | 0.289 (1) | 0.291 (1) |
| siglip2@8 | siglip2@1 | +5.4 | [+0.0, +11.9] | 12 / 5 | 0.143 (1) | 0.142 (0.994) |
| siglip2@8 | siglip2@2 | +7.8 | [+3.1, +13.1] | 11 / 1 | 0.00635 (0.0635) | 0.0061 (0.061) |
| siglip2@4 | siglip2@1 | +2.3 | [-3.2, +8.4] | 9 / 6 | 0.607 (1) | 0.609 (1) |
| siglip2@4 | siglip2@2 | +4.7 | [+1.5, +8.6] | 6 / 0 | 0.0312 (0.25) | 0.0313 (0.25) |
| siglip2@1 | siglip2@2 | +2.3 | [-4.0, +8.6] | 10 / 7 | 0.629 (1) | 0.636 (1) |

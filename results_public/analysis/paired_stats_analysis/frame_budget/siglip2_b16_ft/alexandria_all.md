# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:41+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16_ft@16 (R1 83.72, 8.817 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 82.95 | 4.082 | -0.8 [-5.4, +3.9] | -0.8 [-4.9, +3.2] | -0.8 [-5.3, +3.7] | -0.9 [-3.1, +1.1] | 4 / 5 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -4.2 | equivalent |
| siglip2_b16_ft@4 * | 77.52 | 7.25 | -6.2 [-12.4, +0.0] | -6.2 [-12.1, +0.0] | -6.2 [-11.8, -0.7] | -5.0 [-8.3, -1.6] | 5 / 13 | 0.0963 (0.193) | 0.0793 (0.159) | 0.0754 (0.151) | -0.16 | 0.38 [0.11, 1.15] | -11.2 | not shown |
| siglip2_b16_ft@1 * | 75.19 | 41.379 | -8.5 [-15.5, -1.6] | -8.5 [-15.0, -1.7] | -8.5 [-14.7, -1.7] | -5.7 [-9.6, -1.9] | 6 / 17 | 0.0347 (0.139) | 0.0268 (0.107) | 0.0297 (0.119) | -0.21 | 0.35 [0.11, 0.94] | -13.9 | not shown |
| siglip2_b16_ft@2 * | 75.19 | 10.288 | -8.5 [-15.5, -1.6] | -8.5 [-15.4, -1.6] | -8.5 [-15.4, -1.7] | -7.3 [-11.4, -3.2] | 6 / 17 | 0.0347 (0.139) | 0.032 (0.107) | 0.0371 (0.119) | -0.21 | 0.35 [0.11, 0.94] | -14.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8, siglip2_b16_ft@4, siglip2_b16_ft@1, siglip2_b16_ft@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@16 | siglip2_b16_ft@8 | +0.8 | [-3.2, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +6.2 | [+0.0, +12.1] | 13 / 5 | 0.0963 (0.554) | 0.0793 (0.476) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +8.5 | [+1.7, +15.0] | 17 / 6 | 0.0347 (0.312) | 0.0268 (0.268) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +8.5 | [+1.6, +15.4] | 17 / 6 | 0.0347 (0.312) | 0.032 (0.288) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +5.4 | [+0.0, +10.9] | 10 / 3 | 0.0923 (0.554) | 0.0919 (0.476) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +7.8 | [+1.5, +14.1] | 17 / 7 | 0.0639 (0.447) | 0.0389 (0.311) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +7.8 | [+1.5, +14.3] | 14 / 4 | 0.0309 (0.309) | 0.0411 (0.311) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +2.3 | [-4.0, +8.5] | 13 / 10 | 0.678 (1) | 0.628 (1) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +2.3 | [-2.3, +6.7] | 6 / 3 | 0.508 (1) | 0.512 (1) |
| siglip2_b16_ft@1 | siglip2_b16_ft@2 | +0.0 | [-7.1, +7.1] | 14 / 14 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16_ft@16 (R1 94.57, 8.817 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@8 * | 94.57 | 4.082 | +0.0 [-3.1, +3.1] | +0.0 [-3.2, +3.1] | +0.0 [-3.1, +3.1] | -0.1 [-1.9, +1.5] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.5 | equivalent |
| siglip2_b16_ft@4 * | 91.47 | 7.25 | -3.1 [-7.8, +0.8] | -3.1 [-7.6, +0.8] | -3.1 [-7.3, +0.8] | -2.0 [-4.7, +0.4] | 2 / 6 | 0.289 (0.906) | 0.294 (0.912) | 0.313 (1) | -0.12 | 0.33 [0.03, 1.86] | -6.8 | not shown |
| siglip2_b16_ft@1 * | 91.47 | 41.379 | -3.1 [-7.8, +1.6] | -3.1 [-7.9, +1.6] | -3.1 [-8.0, +1.7] | -2.3 [-5.2, +0.4] | 3 / 7 | 0.344 (0.906) | 0.341 (0.912) | 0.399 (1) | -0.12 | 0.43 [0.07, 1.88] | -7.1 | not shown |
| siglip2_b16_ft@2 * | 90.70 | 10.288 | -3.9 [-9.3, +0.8] | -3.9 [-9.2, +0.8] | -3.9 [-9.7, +1.5] | -2.6 [-5.9, +0.3] | 3 / 8 | 0.227 (0.906) | 0.228 (0.912) | 0.338 (1) | -0.15 | 0.38 [0.06, 1.56] | -8.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@16, siglip2_b16_ft@8, siglip2_b16_ft@4, siglip2_b16_ft@1, siglip2_b16_ft@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@16 | siglip2_b16_ft@8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@4 | +3.1 | [-0.8, +7.6] | 6 / 2 | 0.289 (1) | 0.294 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@1 | +3.1 | [-1.6, +7.9] | 7 / 3 | 0.344 (1) | 0.341 (1) |
| siglip2_b16_ft@16 | siglip2_b16_ft@2 | +3.9 | [-0.8, +9.2] | 8 / 3 | 0.227 (1) | 0.228 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@4 | +3.1 | [-0.8, +7.5] | 6 / 2 | 0.289 (1) | 0.294 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@1 | +3.1 | [-1.6, +7.9] | 7 / 3 | 0.344 (1) | 0.333 (1) |
| siglip2_b16_ft@8 | siglip2_b16_ft@2 | +3.9 | [-0.8, +9.1] | 8 / 3 | 0.227 (1) | 0.229 (1) |
| siglip2_b16_ft@4 | siglip2_b16_ft@1 | +0.0 | [-4.5, +4.4] | 4 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@4 | siglip2_b16_ft@2 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@1 | siglip2_b16_ft@2 | +0.8 | [-4.8, +6.3] | 7 / 6 | 1 (1) | 1 (1) |

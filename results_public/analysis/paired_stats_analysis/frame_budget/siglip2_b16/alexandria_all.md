# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:30:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16@16 (R1 72.09, 15.537 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 72.87 | 4.432 | +0.8 [-3.1, +4.7] | +0.8 [-3.2, +4.9] | +0.8 [-3.4, +5.8] | -0.2 [-2.6, +2.4] | 4 / 3 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.5 | equivalent |
| siglip2_b16@1 * | 69.77 | 37.761 | -2.3 [-10.9, +6.2] | -2.3 [-10.7, +5.6] | -2.3 [-10.1, +5.6] | -2.4 [-7.7, +2.6] | 14 / 17 | 0.72 (1) | 0.71 (1) | 0.707 (1) | -0.05 | 0.82 [0.38, 1.78] | -9.4 | not shown |
| siglip2_b16@4 * | 69.77 | 28.079 | -2.3 [-7.8, +3.1] | -2.3 [-7.0, +2.2] | -2.3 [-8.3, +3.3] | -2.5 [-5.2, +0.2] | 5 / 8 | 0.581 (1) | 0.512 (1) | 0.62 (1) | -0.05 | 0.62 [0.16, 2.17] | -6.2 | not shown |
| siglip2_b16@2 * | 68.22 | 53.591 | -3.9 [-10.1, +1.6] | -3.9 [-9.0, +0.8] | -3.9 [-10.3, +2.2] | -4.6 [-8.1, -1.3] | 5 / 10 | 0.302 (1) | 0.225 (0.899) | 0.342 (1) | -0.08 | 0.50 [0.13, 1.61] | -8.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8, siglip2_b16@1, siglip2_b16@4, siglip2_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@8 | siglip2_b16@16 | +0.8 | [-3.2, +4.9] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2_b16@8 | siglip2_b16@1 | +3.1 | [-4.8, +11.3] | 17 / 13 | 0.585 (1) | 0.576 (1) |
| siglip2_b16@8 | siglip2_b16@4 | +3.1 | [-2.4, +8.8] | 11 / 7 | 0.481 (1) | 0.419 (1) |
| siglip2_b16@8 | siglip2_b16@2 | +4.7 | [-0.8, +10.5] | 13 / 7 | 0.263 (1) | 0.179 (1) |
| siglip2_b16@16 | siglip2_b16@1 | +2.3 | [-5.6, +10.7] | 17 / 14 | 0.72 (1) | 0.71 (1) |
| siglip2_b16@16 | siglip2_b16@4 | +2.3 | [-2.2, +7.0] | 8 / 5 | 0.581 (1) | 0.512 (1) |
| siglip2_b16@16 | siglip2_b16@2 | +3.9 | [-0.8, +9.0] | 10 / 5 | 0.302 (1) | 0.225 (1) |
| siglip2_b16@1 | siglip2_b16@4 | +0.0 | [-7.6, +7.5] | 15 / 15 | 1 (1) | 1 (1) |
| siglip2_b16@1 | siglip2_b16@2 | +1.6 | [-6.5, +9.6] | 19 / 17 | 0.868 (1) | 0.852 (1) |
| siglip2_b16@4 | siglip2_b16@2 | +1.6 | [-2.1, +5.4] | 5 / 3 | 0.727 (1) | 0.687 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16@16 (R1 85.27, 15.537 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16@8 * | 88.37 | 4.432 | +3.1 [-0.8, +7.0] | +3.1 [+0.7, +6.4] | +3.1 [-0.8, +7.6] | +1.6 [+0.1, +3.5] | 5 / 1 | 0.219 (0.875) | 0.128 (0.51) | 0.307 (1) | +0.09 | 5.00 [0.56, 236.49] | +0.8 | non-inferior |
| siglip2_b16@1 * | 86.05 | 37.761 | +0.8 [-6.2, +7.8] | +0.8 [-6.5, +7.8] | +0.8 [-5.1, +7.5] | +0.1 [-4.0, +4.2] | 10 / 9 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.11 [0.41, 3.09] | -5.2 | not shown |
| siglip2_b16@4 * | 85.27 | 28.079 | +0.0 [-3.9, +3.9] | +0.0 [-4.3, +4.2] | +0.0 [-4.2, +4.4] | +0.1 [-2.4, +2.5] | 4 / 4 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.19, 5.37] | -3.8 | equivalent |
| siglip2_b16@2 * | 82.17 | 53.591 | -3.1 [-8.5, +2.3] | -3.1 [-8.1, +1.6] | -3.1 [-8.7, +2.4] | -2.3 [-5.5, +0.5] | 4 / 8 | 0.388 (1) | 0.344 (1) | 0.423 (1) | -0.08 | 0.50 [0.11, 1.87] | -7.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16@16, siglip2_b16@8, siglip2_b16@1, siglip2_b16@4, siglip2_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16@8 | siglip2_b16@1 | +2.3 | [-3.8, +9.1] | 10 / 7 | 0.629 (1) | 0.633 (1) |
| siglip2_b16@8 | siglip2_b16@4 | +3.1 | [-1.6, +8.1] | 7 / 3 | 0.344 (1) | 0.347 (1) |
| siglip2_b16@8 | siglip2_b16@16 | +3.1 | [+0.7, +6.4] | 5 / 1 | 0.219 (1) | 0.128 (1) |
| siglip2_b16@8 | siglip2_b16@2 | +6.2 | [+1.7, +11.2] | 11 / 3 | 0.0574 (0.574) | 0.0215 (0.215) |
| siglip2_b16@1 | siglip2_b16@4 | +0.8 | [-7.0, +8.3] | 11 / 10 | 1 (1) | 1 (1) |
| siglip2_b16@1 | siglip2_b16@16 | +0.8 | [-6.5, +7.8] | 10 / 9 | 1 (1) | 1 (1) |
| siglip2_b16@1 | siglip2_b16@2 | +3.9 | [-4.1, +11.8] | 15 / 10 | 0.424 (1) | 0.445 (1) |
| siglip2_b16@4 | siglip2_b16@16 | +0.0 | [-4.3, +4.2] | 4 / 4 | 1 (1) | 1 (1) |
| siglip2_b16@4 | siglip2_b16@2 | +3.1 | [-0.8, +7.6] | 6 / 2 | 0.289 (1) | 0.292 (1) |
| siglip2_b16@16 | siglip2_b16@2 | +3.1 | [-1.6, +8.1] | 8 / 4 | 0.388 (1) | 0.344 (1) |

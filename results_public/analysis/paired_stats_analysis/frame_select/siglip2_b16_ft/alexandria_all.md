# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:46+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference siglip2_b16_ft@uniform_8 (R1 82.95, 4.082 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_16 * | 83.72 | 8.817 | +0.8 [-3.9, +5.4] | +0.8 [-3.2, +4.9] | +0.8 [-3.7, +5.3] | +0.9 [-1.1, +3.1] | 5 / 4 | 1 (1) | 1 (1) | 1 (1) | +0.02 | 1.25 [0.27, 6.30] | -2.4 | equivalent |
| siglip2_b16_ft@diverse_16 * | 82.17 | 6.112 | -0.8 [-3.9, +2.3] | -0.8 [-4.3, +2.4] | -0.8 [-4.3, +2.6] | -0.1 [-2.2, +1.9] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.8 | equivalent |
| siglip2_b16_ft@diverse_8 * | 82.17 | 5.662 | -0.8 [-3.9, +2.3] | -0.8 [-4.2, +2.5] | -0.8 [-4.1, +2.5] | -0.7 [-2.5, +1.0] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.7 | equivalent |
| siglip2_b16_ft@diverse_4 * | 82.17 | 6.155 | -0.8 [-5.4, +3.9] | -0.8 [-5.3, +3.9] | -0.8 [-5.4, +3.6] | -1.8 [-4.7, +1.0] | 4 / 5 | 1 (1) | 1 (1) | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -4.5 | equivalent |
| siglip2_b16_ft@quality_16 * | 80.62 | 7.546 | -2.3 [-8.5, +3.9] | -2.3 [-7.6, +3.2] | -2.3 [-8.2, +3.4] | -1.1 [-3.9, +1.8] | 6 / 9 | 0.607 (1) | 0.582 (1) | 0.609 (1) | -0.06 | 0.67 [0.20, 2.10] | -6.8 | not shown |
| siglip2_b16_ft@quality_4 * | 77.52 | 18.921 | -5.4 [-12.4, +1.6] | -5.4 [-11.0, +0.0] | -5.4 [-11.6, +0.8] | -3.2 [-6.3, +0.1] | 6 / 13 | 0.167 (1) | 0.122 (0.731) | 0.161 (0.967) | -0.14 | 0.46 [0.14, 1.30] | -10.0 | not shown |
| siglip2_b16_ft@uniform_4 * | 77.52 | 7.25 | -5.4 [-10.9, +0.0] | -5.4 [-10.9, +0.0] | -5.4 [-10.8, +0.0] | -4.0 [-7.2, -1.0] | 3 / 10 | 0.0923 (0.646) | 0.0919 (0.643) | 0.0889 (0.622) | -0.14 | 0.30 [0.05, 1.17] | -10.0 | not shown |
| siglip2_b16_ft@quality_8 * | 76.74 | 8.77 | -6.2 [-12.4, +0.0] | -6.2 [-11.1, -1.5] | -6.2 [-11.6, -0.8] | -3.6 [-6.2, -1.0] | 4 / 12 | 0.0768 (0.615) | 0.0399 (0.319) | 0.0576 (0.461) | -0.16 | 0.33 [0.08, 1.10] | -10.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@uniform_16, siglip2_b16_ft@diverse_16, siglip2_b16_ft@diverse_8, siglip2_b16_ft@diverse_4, siglip2_b16_ft@quality_16, siglip2_b16_ft@quality_4, siglip2_b16_ft@uniform_4, siglip2_b16_ft@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@uniform_8 | +0.8 | [-3.2, +4.9] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_16 | +1.6 | [-3.3, +6.2] | 6 / 4 | 0.754 (1) | 0.764 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_8 | +1.6 | [-3.2, +6.4] | 7 / 5 | 0.774 (1) | 0.763 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_4 | +1.6 | [-4.2, +7.2] | 10 / 8 | 0.815 (1) | 0.788 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_16 | +0.8 | [-2.4, +4.3] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_8 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_4 | +0.8 | [-3.9, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@diverse_8 | +0.0 | [-4.4, +4.2] | 4 / 4 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@diverse_4 | +0.0 | [-5.7, +5.7] | 6 / 6 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_8 | siglip2_b16_ft@diverse_4 | +0.0 | [-4.5, +4.2] | 4 / 4 | 1 (1) | 1 (1) |

### alexandria:all - person level - captions `v2` - reference siglip2_b16_ft@uniform_8 (R1 94.57, 4.082 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2_b16_ft@quality_16 * | 96.12 | 7.546 | +1.6 [-1.6, +4.7] | +1.6 [-1.5, +4.9] | +1.6 [-1.4, +4.7] | +0.9 [-0.7, +2.8] | 3 / 1 | 0.625 (1) | 0.631 (1) | 0.629 (1) | +0.07 | 3.00 [0.24, 157.49] | -0.8 | equivalent |
| siglip2_b16_ft@uniform_16 * | 94.57 | 8.817 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.2] | +0.0 [-3.1, +3.1] | +0.1 [-1.5, +1.9] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.5 | equivalent |
| siglip2_b16_ft@diverse_16 * | 93.80 | 6.112 | -0.8 [-3.1, +1.6] | -0.8 [-3.6, +1.6] | -0.8 [-3.6, +1.7] | -0.4 [-2.1, +1.1] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.50 [0.01, 9.60] | -3.1 | equivalent |
| siglip2_b16_ft@quality_4 * | 93.80 | 18.921 | -0.8 [-3.9, +2.3] | -0.8 [-4.2, +2.5] | -0.8 [-4.0, +2.6] | -0.5 [-2.5, +1.5] | 2 / 3 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.67 [0.06, 5.82] | -3.7 | equivalent |
| siglip2_b16_ft@diverse_4 * | 93.80 | 6.155 | -0.8 [-3.9, +1.6] | -0.8 [-3.5, +1.7] | -0.8 [-3.4, +1.6] | -0.9 [-2.9, +0.7] | 1 / 2 | 1 (1) | 1 (1) | 1 (1) | -0.03 | 0.50 [0.01, 9.60] | -3.1 | equivalent |
| siglip2_b16_ft@diverse_8 * | 93.02 | 5.662 | -1.6 [-3.9, +0.0] | -1.6 [-4.1, +0.0] | -1.6 [-3.8, +0.0] | -0.9 [-2.2, -0.0] | 0 / 2 | 0.5 (1) | 0.502 (1) | 0.502 (1) | -0.06 | 0.20 [0.00, 5.32] | -3.5 | equivalent |
| siglip2_b16_ft@quality_8 * | 92.25 | 8.77 | -2.3 [-6.2, +0.8] | -2.3 [-6.0, +0.8] | -2.3 [-5.9, +0.8] | -1.3 [-3.3, +0.4] | 1 / 4 | 0.375 (1) | 0.373 (1) | 0.375 (1) | -0.09 | 0.25 [0.01, 2.53] | -5.3 | not shown |
| siglip2_b16_ft@uniform_4 * | 91.47 | 7.25 | -3.1 [-7.8, +0.8] | -3.1 [-7.5, +0.8] | -3.1 [-7.3, +0.8] | -1.9 [-4.6, +0.6] | 2 / 6 | 0.289 (1) | 0.294 (1) | 0.309 (1) | -0.12 | 0.33 [0.03, 1.86] | -6.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2_b16_ft@uniform_8, siglip2_b16_ft@quality_16, siglip2_b16_ft@uniform_16, siglip2_b16_ft@diverse_16, siglip2_b16_ft@quality_4, siglip2_b16_ft@diverse_4, siglip2_b16_ft@diverse_8, siglip2_b16_ft@quality_8, siglip2_b16_ft@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@uniform_16 | +1.6 | [+0.0, +4.1] | 2 / 0 | 0.5 (1) | 0.496 (1) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@uniform_8 | +1.6 | [-1.5, +4.9] | 3 / 1 | 0.625 (1) | 0.631 (1) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@diverse_16 | +2.3 | [+0.0, +5.4] | 3 / 0 | 0.25 (1) | 0.247 (1) |
| siglip2_b16_ft@quality_16 | siglip2_b16_ft@quality_4 | +2.3 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.251 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@uniform_8 | +0.0 | [-3.1, +3.2] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@diverse_16 | +0.8 | [-1.7, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_16 | siglip2_b16_ft@quality_4 | +0.8 | [-1.6, +3.4] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@diverse_16 | +0.8 | [-1.6, +3.6] | 2 / 1 | 1 (1) | 1 (1) |
| siglip2_b16_ft@uniform_8 | siglip2_b16_ft@quality_4 | +0.8 | [-2.5, +4.2] | 3 / 2 | 1 (1) | 1 (1) |
| siglip2_b16_ft@diverse_16 | siglip2_b16_ft@quality_4 | +0.0 | [-3.2, +3.1] | 2 / 2 | 1 (1) | 1 (1) |

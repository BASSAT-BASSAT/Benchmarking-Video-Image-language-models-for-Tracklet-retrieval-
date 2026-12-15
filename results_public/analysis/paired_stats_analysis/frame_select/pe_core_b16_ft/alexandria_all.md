# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:11+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_b16_ft@uniform_8 (R1 83.72, 3.987 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@diverse_8 * | 83.72 | 5.082 | +0.0 [-3.1, +3.1] | +0.0 [-3.1, +3.1] | +0.0 [-3.0, +3.2] | -0.0 [-1.7, +1.9] | 2 / 2 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.4 | equivalent |
| pe_core_b16_ft@diverse_16 * | 82.17 | 4.961 | -1.6 [-3.9, +0.0] | -1.6 [-4.0, +0.0] | -1.6 [-4.8, +0.0] | -0.2 [-1.6, +0.9] | 0 / 2 | 0.5 (1) | 0.499 (1) | 1 (1) | -0.04 | 0.20 [0.00, 5.32] | -3.6 | equivalent |
| pe_core_b16_ft@uniform_16 * | 82.17 | 7.826 | -1.6 [-4.7, +1.6] | -1.6 [-4.8, +1.4] | -1.6 [-4.5, +1.6] | -0.5 [-2.2, +1.1] | 1 / 3 | 0.625 (1) | 0.623 (1) | 0.627 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.1 | equivalent |
| pe_core_b16_ft@quality_16 | 77.52 | 6.964 | -6.2 [-10.9, -1.6] | -6.2 [-10.1, -2.4] | -6.2 [-10.9, -1.6] | -3.0 [-5.4, -0.8] | 1 / 9 | 0.0215 (0.129) | 0.0074 (0.0444) | 0.0308 (0.216) | -0.16 | 0.11 [0.00, 0.80] | -9.4 | not shown |
| pe_core_b16_ft@quality_4 * | 77.52 | 16.578 | -6.2 [-11.6, -0.8] | -6.2 [-11.3, -1.6] | -6.2 [-11.7, +0.0] | -3.4 [-6.3, -0.7] | 3 / 11 | 0.0574 (0.229) | 0.0349 (0.14) | 0.0937 (0.375) | -0.16 | 0.27 [0.05, 1.03] | -10.4 | not shown |
| pe_core_b16_ft@uniform_4 | 77.52 | 9.703 | -6.2 [-10.9, -1.6] | -6.2 [-10.4, -2.4] | -6.2 [-11.0, -1.5] | -4.2 [-6.6, -2.1] | 1 / 9 | 0.0215 (0.129) | 0.0085 (0.0444) | 0.0544 (0.326) | -0.16 | 0.11 [0.00, 0.80] | -9.7 | not shown |
| pe_core_b16_ft@quality_8 | 75.97 | 6.84 | -7.8 [-13.2, -2.3] | -7.8 [-12.7, -3.3] | -7.8 [-15.5, -0.8] | -4.2 [-6.9, -1.8] | 2 / 12 | 0.0129 (0.0906) | 0.0025 (0.0175) | 0.0717 (0.358) | -0.19 | 0.17 [0.02, 0.75] | -11.8 | not shown |
| pe_core_b16_ft@diverse_4 | 75.19 | 5.112 | -8.5 [-13.2, -3.9] | -8.5 [-13.2, -4.2] | -8.5 [-14.5, -2.8] | -5.6 [-8.5, -2.9] | 0 / 11 | 0.000977 (0.00781) | 0.0012 (0.0096) | 0.0148 (0.118) | -0.21 | 0.04 [0.00, 0.40] | -12.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@diverse_8, pe_core_b16_ft@diverse_16, pe_core_b16_ft@uniform_16, pe_core_b16_ft@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_8 | +0.0 | [-3.1, +3.1] | 2 / 2 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_16 | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.499 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +1.6 | [-1.4, +4.8] | 3 / 1 | 0.625 (1) | 0.623 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_16 | +6.2 | [+2.4, +10.1] | 9 / 1 | 0.0215 (0.215) | 0.0074 (0.074) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@diverse_16 | +1.6 | [-2.3, +5.4] | 4 / 2 | 0.688 (1) | 0.69 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@uniform_16 | +1.6 | [-2.5, +5.9] | 5 / 3 | 0.727 (1) | 0.727 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@quality_16 | +6.2 | [+1.6, +11.3] | 10 / 2 | 0.0386 (0.347) | 0.0366 (0.329) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@uniform_16 | +0.0 | [-3.7, +3.9] | 3 / 3 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@quality_16 | +4.7 | [+0.0, +9.2] | 9 / 3 | 0.146 (1) | 0.109 (0.762) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_16 | +4.7 | [+0.9, +8.8] | 8 / 2 | 0.109 (0.875) | 0.0586 (0.469) |

### alexandria:all - person level - captions `v2` - reference pe_core_b16_ft@uniform_8 (R1 95.35, 3.987 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@diverse_8 * | 95.35 | 5.082 | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.0 [-2.3, +2.3] | +0.1 [-1.2, +1.6] | 1 / 1 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -1.7 | equivalent |
| pe_core_b16_ft@diverse_16 * | 94.57 | 4.961 | -0.8 [-2.3, +0.0] | -0.8 [-2.5, +0.0] | -0.8 [-2.6, +0.0] | -0.2 [-1.2, +0.6] | 0 / 1 | 1 (1) | 1 (1) | 1 (1) | -0.04 | 0.33 [0.00, 39.00] | -2.3 | equivalent |
| pe_core_b16_ft@uniform_16 * | 93.80 | 7.826 | -1.6 [-3.9, +0.0] | -1.6 [-4.0, +0.0] | -1.6 [-3.8, +0.0] | -0.9 [-2.1, -0.0] | 0 / 2 | 0.5 (1) | 0.49 (1) | 0.495 (1) | -0.07 | 0.20 [0.00, 5.32] | -3.4 | equivalent |
| pe_core_b16_ft@quality_16 * | 91.47 | 6.964 | -3.9 [-7.8, -0.8] | -3.9 [-8.3, -0.7] | -3.9 [-6.9, -0.9] | -1.9 [-4.5, +0.1] | 0 / 5 | 0.0625 (0.312) | 0.124 (0.622) | 0.061 (0.405) | -0.16 | 0.09 [0.00, 1.09] | -7.5 | not shown |
| pe_core_b16_ft@quality_4 * | 91.47 | 16.578 | -3.9 [-7.8, +0.0] | -3.9 [-8.8, +0.0] | -3.9 [-8.0, +0.0] | -2.0 [-4.7, +0.3] | 1 / 6 | 0.125 (0.5) | 0.189 (0.757) | 0.18 (0.718) | -0.16 | 0.17 [0.00, 1.37] | -8.0 | not shown |
| pe_core_b16_ft@quality_8 * | 90.70 | 6.84 | -4.7 [-8.5, -1.6] | -4.7 [-9.4, -0.8] | -4.7 [-8.0, -1.6] | -2.3 [-4.7, -0.4] | 0 / 6 | 0.0312 (0.219) | 0.0604 (0.362) | 0.0279 (0.223) | -0.19 | 0.08 [0.00, 0.85] | -8.6 | not shown |
| pe_core_b16_ft@uniform_4 * | 90.70 | 9.703 | -4.7 [-8.5, -1.6] | -4.7 [-8.7, -1.5] | -4.7 [-8.4, -0.9] | -2.6 [-4.9, -0.8] | 0 / 6 | 0.0312 (0.219) | 0.0302 (0.211) | 0.0579 (0.405) | -0.19 | 0.08 [0.00, 0.85] | -7.9 | not shown |
| pe_core_b16_ft@diverse_4 * | 89.92 | 5.112 | -5.4 [-10.1, -2.3] | -5.4 [-9.7, -1.7] | -5.4 [-9.9, -1.5] | -3.4 [-6.0, -1.2] | 0 / 7 | 0.0156 (0.125) | 0.0166 (0.133) | 0.0594 (0.405) | -0.21 | 0.07 [0.00, 0.69] | -9.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@diverse_8, pe_core_b16_ft@diverse_16, pe_core_b16_ft@uniform_16, pe_core_b16_ft@quality_16, pe_core_b16_ft@quality_4, pe_core_b16_ft@quality_8, pe_core_b16_ft@uniform_4, pe_core_b16_ft@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@uniform_8 | +0.0 | [-2.3, +2.3] | 1 / 1 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@diverse_16 | +0.8 | [-1.7, +3.5] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@uniform_16 | +1.6 | [-1.5, +4.7] | 3 / 1 | 0.625 (1) | 0.619 (1) |
| pe_core_b16_ft@diverse_8 | pe_core_b16_ft@quality_16 | +3.9 | [+0.0, +8.8] | 6 / 1 | 0.125 (1) | 0.189 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@diverse_16 | +0.8 | [+0.0, +2.5] | 1 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@uniform_16 | +1.6 | [+0.0, +4.0] | 2 / 0 | 0.5 (1) | 0.49 (1) |
| pe_core_b16_ft@uniform_8 | pe_core_b16_ft@quality_16 | +3.9 | [+0.7, +8.3] | 5 / 0 | 0.0625 (0.625) | 0.124 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@uniform_16 | +0.8 | [-1.6, +3.4] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@quality_16 | +3.1 | [+0.7, +6.5] | 4 / 0 | 0.125 (1) | 0.124 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_16 | +2.3 | [+0.0, +6.3] | 4 / 1 | 0.375 (1) | 0.507 (1) |

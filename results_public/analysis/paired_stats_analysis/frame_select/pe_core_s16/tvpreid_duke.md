# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:09+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 5.89, 4.719 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@quality_16 * | 7.63 | 5.391 | +1.7 [+0.3, +3.2] | +1.7 [+0.0, +3.6] | +1.6 [+0.2, +3.1] | 50 / 29 | 0.0238 (0.143) | 0.0671 (0.403) | +0.07 | 1.72 [1.07, 2.83] | +0.2 | equivalent |
| pe_core_s16@uniform_16 * | 7.46 | 4.808 | +1.6 [+0.3, +2.8] | +1.6 [+0.1, +3.1] | +1.8 [+0.6, +3.0] | 40 / 21 | 0.0204 (0.143) | 0.055 (0.385) | +0.06 | 1.90 [1.10, 3.40] | +0.3 | equivalent |
| pe_core_s16@quality_8 * | 7.13 | 5.533 | +1.2 [-0.2, +2.7] | +1.2 [-0.6, +3.1] | +0.8 [-0.8, +2.3] | 49 / 34 | 0.124 (0.619) | 0.212 (1) | +0.05 | 1.44 [0.91, 2.30] | -0.2 | equivalent |
| pe_core_s16@diverse_16 * | 6.30 | 5.185 | +0.4 [-0.7, +1.5] | +0.4 [-0.8, +1.7] | +0.3 [-0.7, +1.3] | 26 / 21 | 0.56 (1) | 0.634 (1) | +0.02 | 1.24 [0.67, 2.31] | -0.7 | equivalent |
| pe_core_s16@quality_4 * | 5.97 | 4.997 | +0.1 [-1.3, +1.5] | +0.1 [-1.7, +1.8] | -1.2 [-2.7, +0.4] | 39 / 38 | 1 (1) | 1 (1) | +0.00 | 1.03 [0.64, 1.65] | -1.3 | equivalent |
| pe_core_s16@diverse_8 * | 5.56 | 4.881 | -0.3 [-1.4, +0.7] | -0.3 [-1.6, +0.9] | -0.8 [-1.8, +0.2] | 21 / 25 | 0.659 (1) | 0.707 (1) | -0.01 | 0.84 [0.45, 1.56] | -1.4 | equivalent |
| pe_core_s16@uniform_4 * | 5.14 | 4.848 | -0.7 [-2.0, +0.5] | -0.7 [-2.2, +0.7] | -2.1 [-3.4, -0.8] | 26 / 35 | 0.306 (1) | 0.386 (1) | -0.03 | 0.74 [0.43, 1.27] | -2.0 | equivalent |
| pe_core_s16@diverse_4 * | 4.15 | 5.028 | -1.7 [-3.0, -0.6] | -1.7 [-3.2, -0.4] | -2.9 [-4.1, -1.7] | 16 / 37 | 0.00549 (0.0439) | 0.0178 (0.142) | -0.08 | 0.43 [0.22, 0.80] | -2.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@quality_16, pe_core_s16@uniform_16, pe_core_s16@quality_8, pe_core_s16@diverse_16, pe_core_s16@quality_4, pe_core_s16@diverse_8, pe_core_s16@uniform_4, pe_core_s16@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@quality_16 | pe_core_s16@uniform_16 | +0.2 | [-1.3, +1.7] | 33 / 31 | 0.901 (1) | 0.915 (1) |
| pe_core_s16@quality_16 | pe_core_s16@quality_8 | +0.5 | [-0.7, +1.8] | 24 / 18 | 0.441 (1) | 0.532 (1) |
| pe_core_s16@quality_16 | pe_core_s16@diverse_16 | +1.3 | [-0.3, +3.1] | 44 / 28 | 0.0764 (0.611) | 0.151 (1) |
| pe_core_s16@quality_16 | pe_core_s16@quality_4 | +1.7 | [+0.2, +3.1] | 37 / 17 | 0.00907 (0.0907) | 0.0309 (0.309) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_8 | +0.3 | [-1.2, +1.9] | 36 / 32 | 0.716 (1) | 0.766 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_16 | +1.2 | [-0.3, +2.7] | 38 / 24 | 0.098 (0.686) | 0.162 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_4 | +1.5 | [-0.2, +3.2] | 49 / 31 | 0.0567 (0.51) | 0.12 (1) |
| pe_core_s16@quality_8 | pe_core_s16@diverse_16 | +0.8 | [-0.7, +2.5] | 40 / 30 | 0.282 (1) | 0.366 (1) |
| pe_core_s16@quality_8 | pe_core_s16@quality_4 | +1.2 | [-0.6, +2.8] | 42 / 28 | 0.12 (0.718) | 0.214 (1) |
| pe_core_s16@diverse_16 | pe_core_s16@quality_4 | +0.3 | [-1.5, +2.2] | 42 / 38 | 0.738 (1) | 0.79 (1) |

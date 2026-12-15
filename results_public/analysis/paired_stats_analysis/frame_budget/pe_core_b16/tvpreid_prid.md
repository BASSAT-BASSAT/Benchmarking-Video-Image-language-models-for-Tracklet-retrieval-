# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:29:55+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16@16 (R1 34.51, 9.782 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@4 * | 30.99 | 3.068 | -3.5 [-7.7, +0.7] | -3.5 [-8.8, +1.4] | -4.4 [-8.0, -1.0] | 13 / 23 | 0.132 (0.132) | 0.229 (0.229) | -0.08 | 0.57 [0.26, 1.16] | -8.1 | not shown |
| pe_core_b16@8 | 30.63 | 3.779 | -3.9 [-6.3, -1.4] | -3.9 [-7.0, -1.1] | -2.7 [-4.6, -0.9] | 1 / 12 | 0.00342 (0.0103) | 0.0146 (0.0438) | -0.08 | 0.08 [0.00, 0.56] | -6.3 | not shown |
| pe_core_b16@2 * | 28.87 | 3.403 | -5.6 [-10.2, -1.1] | -5.6 [-11.3, +0.0] | -6.5 [-10.7, -2.5] | 14 / 30 | 0.0226 (0.0453) | 0.0697 (0.139) | -0.12 | 0.47 [0.23, 0.91] | -10.6 | not shown |
| pe_core_b16@1 | 25.00 | 4.319 | -9.5 [-14.1, -4.9] | -9.5 [-15.8, -3.5] | -10.7 [-15.1, -6.5] | 10 / 37 | <1e-4 (0.000394) | 0.0025 (0.01) | -0.21 | 0.27 [0.12, 0.55] | -14.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@4, pe_core_b16@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@16 | pe_core_b16@4 | +3.5 | [-1.4, +8.8] | 23 / 13 | 0.132 (0.53) | 0.229 (0.918) |
| pe_core_b16@16 | pe_core_b16@8 | +3.9 | [+1.1, +7.0] | 12 / 1 | 0.00342 (0.0308) | 0.0146 (0.131) |
| pe_core_b16@16 | pe_core_b16@2 | +5.6 | [+0.0, +11.3] | 30 / 14 | 0.0226 (0.17) | 0.0697 (0.548) |
| pe_core_b16@16 | pe_core_b16@1 | +9.5 | [+3.5, +15.8] | 37 / 10 | <1e-4 (0.000985) | 0.0025 (0.025) |
| pe_core_b16@4 | pe_core_b16@8 | +0.4 | [-4.6, +5.3] | 18 / 17 | 1 (1) | 1 (1) |
| pe_core_b16@4 | pe_core_b16@2 | +2.1 | [+0.0, +4.6] | 7 / 1 | 0.0703 (0.352) | 0.154 (0.768) |
| pe_core_b16@4 | pe_core_b16@1 | +6.0 | [-0.4, +12.3] | 33 / 16 | 0.0213 (0.17) | 0.0809 (0.548) |
| pe_core_b16@8 | pe_core_b16@2 | +1.8 | [-3.5, +7.0] | 23 / 18 | 0.533 (1) | 0.605 (1) |
| pe_core_b16@8 | pe_core_b16@1 | +5.6 | [+0.0, +11.6] | 30 / 14 | 0.0226 (0.17) | 0.0685 (0.548) |
| pe_core_b16@2 | pe_core_b16@1 | +3.9 | [-2.1, +9.9] | 29 / 18 | 0.144 (0.53) | 0.257 (0.918) |

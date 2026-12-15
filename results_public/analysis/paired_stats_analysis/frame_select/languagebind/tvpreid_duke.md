# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:03+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 12.94, 24.337 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@uniform_16 * | 13.27 | 36.448 | +0.3 [-1.3, +2.0] | +0.3 [-1.7, +2.4] | +0.7 [-0.8, +2.2] | 55 / 51 | 0.771 (0.771) | 0.81 (0.81) | +0.01 | 1.08 [0.72, 1.61] | -1.4 | equivalent |
| languagebind@quality_8 * | 11.11 | 24.154 | -1.8 [-3.6, -0.1] | -1.8 [-4.1, +0.4] | -1.7 [-3.5, +0.0] | 48 / 70 | 0.0527 (0.105) | 0.119 (0.237) | -0.06 | 0.69 [0.46, 1.00] | -3.6 | equivalent |
| languagebind@diverse_16 * | 11.03 | 36.909 | -1.9 [-3.5, -0.4] | -1.9 [-3.8, -0.1] | -2.0 [-3.5, -0.4] | 33 / 56 | 0.0192 (0.0767) | 0.0564 (0.226) | -0.06 | 0.59 [0.37, 0.92] | -3.5 | equivalent |
| languagebind@quality_16 * | 10.86 | 36.37 | -2.1 [-3.8, -0.3] | -2.1 [-4.3, +0.1] | -1.3 [-3.2, +0.5] | 47 / 72 | 0.0274 (0.0821) | 0.0654 (0.226) | -0.06 | 0.65 [0.44, 0.96] | -3.9 | equivalent |
| languagebind@diverse_8 * | 10.86 | 24.889 | -2.1 [-3.6, -0.7] | -2.1 [-4.0, -0.2] | -2.8 [-4.3, -1.3] | 30 / 55 | 0.00884 (0.0442) | 0.032 (0.16) | -0.06 | 0.55 [0.34, 0.87] | -3.6 | equivalent |
| languagebind@diverse_4 | 8.54 | 48.931 | -4.4 [-6.0, -2.8] | -4.4 [-6.4, -2.4] | -6.3 [-8.1, -4.6] | 24 / 77 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.14 | 0.31 [0.19, 0.50] | -6.1 | not shown |
| languagebind@quality_4 | 7.55 | 49.17 | -5.4 [-7.2, -3.6] | -5.4 [-7.5, -3.2] | -6.2 [-8.1, -4.2] | 29 / 94 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.18 | 0.31 [0.20, 0.47] | -7.2 | not shown |
| languagebind@uniform_4 | 7.21 | 48.753 | -5.7 [-7.5, -4.0] | -5.7 [-7.9, -3.6] | -7.1 [-9.0, -5.4] | 23 / 92 | <1e-4 (<1e-4) | <1e-4 (0.0008) | -0.19 | 0.25 [0.15, 0.40] | -7.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@uniform_16, languagebind@quality_8, languagebind@diverse_16, languagebind@quality_16, languagebind@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@uniform_16 | languagebind@uniform_8 | +0.3 | [-1.7, +2.4] | 55 / 51 | 0.771 (1) | 0.81 (1) |
| languagebind@uniform_16 | languagebind@quality_8 | +2.2 | [-0.2, +4.4] | 76 / 50 | 0.0255 (0.179) | 0.0773 (0.464) |
| languagebind@uniform_16 | languagebind@diverse_16 | +2.2 | [+0.3, +4.2] | 63 / 36 | 0.00863 (0.0863) | 0.0286 (0.286) |
| languagebind@uniform_16 | languagebind@quality_16 | +2.4 | [+0.2, +4.6] | 72 / 43 | 0.00874 (0.0863) | 0.0346 (0.311) |
| languagebind@uniform_8 | languagebind@quality_8 | +1.8 | [-0.4, +4.1] | 70 / 48 | 0.0527 (0.264) | 0.119 (0.593) |
| languagebind@uniform_8 | languagebind@diverse_16 | +1.9 | [+0.1, +3.8] | 56 / 33 | 0.0192 (0.153) | 0.0564 (0.451) |
| languagebind@uniform_8 | languagebind@quality_16 | +2.1 | [-0.1, +4.3] | 72 / 47 | 0.0274 (0.179) | 0.0654 (0.458) |
| languagebind@quality_8 | languagebind@diverse_16 | +0.1 | [-2.1, +2.2] | 58 / 57 | 1 (1) | 1 (1) |
| languagebind@quality_8 | languagebind@quality_16 | +0.2 | [-1.7, +2.2] | 49 / 46 | 0.838 (1) | 0.868 (1) |
| languagebind@diverse_16 | languagebind@quality_16 | +0.2 | [-2.0, +2.3] | 57 / 55 | 0.925 (1) | 0.941 (1) |

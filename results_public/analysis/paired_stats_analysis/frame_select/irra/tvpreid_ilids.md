# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference irra@uniform_8 (R1 24.00, 3.821 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@diverse_8 * | 26.00 | 4.05 | +2.0 [-2.0, +6.0] | +2.0 [-2.0, +6.0] | +1.0 [-2.1, +4.2] | 6 / 3 | 0.508 (1) | 0.505 (1) | +0.05 | 2.00 [0.43, 12.36] | -1.3 | non-inferior |
| irra@diverse_16 * | 24.00 | 3.858 | +0.0 [-4.7, +4.7] | +0.0 [-6.0, +6.0] | -0.4 [-4.1, +3.3] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -5.3 | not shown |
| irra@uniform_16 * | 24.00 | 3.882 | +0.0 [-4.7, +4.7] | +0.0 [-6.0, +6.0] | -0.9 [-4.3, +2.7] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -4.7 | equivalent |
| irra@quality_8 * | 24.00 | 3.979 | +0.0 [-5.3, +5.3] | +0.0 [-5.3, +5.3] | -1.8 [-6.2, +2.5] | 8 / 8 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.33, 3.06] | -4.7 | equivalent |
| irra@quality_16 * | 22.67 | 4.371 | -1.3 [-6.7, +4.0] | -1.3 [-7.3, +4.7] | -2.9 [-6.9, +1.1] | 7 / 9 | 0.804 (1) | 0.84 (1) | -0.03 | 0.78 [0.25, 2.35] | -6.0 | not shown |
| irra@uniform_4 * | 19.33 | 4.791 | -4.7 [-10.0, +0.7] | -4.7 [-10.7, +0.7] | -3.6 [-7.3, +0.0] | 5 / 12 | 0.143 (0.861) | 0.174 (1) | -0.11 | 0.42 [0.11, 1.27] | -9.3 | not shown |
| irra@diverse_4 * | 16.67 | 4.598 | -7.3 [-12.7, -2.0] | -7.3 [-14.0, -0.7] | -6.7 [-11.4, -2.2] | 4 / 15 | 0.0192 (0.154) | 0.06 (0.48) | -0.18 | 0.27 [0.06, 0.84] | -13.3 | not shown |
| irra@quality_4 * | 16.67 | 4.539 | -7.3 [-13.3, -1.3] | -7.3 [-14.7, -0.7] | -7.0 [-12.4, -2.1] | 6 / 17 | 0.0347 (0.243) | 0.0713 (0.499) | -0.18 | 0.35 [0.11, 0.94] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@diverse_8, irra@diverse_16, irra@uniform_16, irra@quality_8, irra@quality_16, irra@uniform_4, irra@diverse_4, irra@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@diverse_8 | irra@uniform_8 | +2.0 | [-2.0, +6.0] | 6 / 3 | 0.508 (1) | 0.505 (1) |
| irra@diverse_8 | irra@diverse_16 | +2.0 | [-3.3, +8.0] | 9 / 6 | 0.607 (1) | 0.658 (1) |
| irra@diverse_8 | irra@uniform_16 | +2.0 | [-3.3, +7.3] | 8 / 5 | 0.581 (1) | 0.64 (1) |
| irra@diverse_8 | irra@quality_8 | +2.0 | [-3.3, +7.3] | 9 / 6 | 0.607 (1) | 0.626 (1) |
| irra@uniform_8 | irra@diverse_16 | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@uniform_8 | irra@uniform_16 | +0.0 | [-6.0, +6.0] | 7 / 7 | 1 (1) | 1 (1) |
| irra@uniform_8 | irra@quality_8 | +0.0 | [-5.3, +5.3] | 8 / 8 | 1 (1) | 1 (1) |
| irra@diverse_16 | irra@uniform_16 | +0.0 | [-3.3, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| irra@diverse_16 | irra@quality_8 | +0.0 | [-7.3, +7.3] | 12 / 12 | 1 (1) | 1 (1) |
| irra@uniform_16 | irra@quality_8 | +0.0 | [-7.3, +7.3] | 10 / 10 | 1 (1) | 1 (1) |

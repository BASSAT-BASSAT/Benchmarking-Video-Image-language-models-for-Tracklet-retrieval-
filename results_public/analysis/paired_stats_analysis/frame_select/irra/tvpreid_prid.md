# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:45+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference irra@uniform_8 (R1 47.54, 3.669 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@diverse_8 * | 52.82 | 3.782 | +5.3 [+2.1, +8.8] | +5.3 [+1.1, +9.5] | +2.7 [+0.3, +5.3] | 20 / 5 | 0.00408 (0.0326) | 0.0224 (0.179) | +0.11 | 4.00 [1.46, 13.64] | +1.8 | non-inferior |
| irra@uniform_16 * | 50.35 | 3.599 | +2.8 [-0.7, +6.3] | +2.8 [-1.1, +7.0] | +1.9 [-0.4, +4.4] | 16 / 8 | 0.152 (1) | 0.237 (1) | +0.06 | 2.00 [0.81, 5.40] | -0.4 | non-inferior |
| irra@uniform_4 * | 50.35 | 3.748 | +2.8 [-1.4, +7.0] | +2.8 [-2.8, +8.5] | +1.9 [-1.6, +5.4] | 24 / 16 | 0.268 (1) | 0.397 (1) | +0.06 | 1.50 [0.76, 3.02] | -1.8 | non-inferior |
| irra@diverse_16 * | 49.65 | 4.294 | +2.1 [-1.4, +5.6] | +2.1 [-2.1, +6.7] | +0.4 [-2.3, +3.3] | 16 / 10 | 0.327 (1) | 0.441 (1) | +0.04 | 1.60 [0.68, 3.94] | -1.4 | non-inferior |
| irra@quality_16 * | 47.54 | 4.046 | +0.0 [-3.5, +3.5] | +0.0 [-4.2, +4.6] | -0.8 [-3.4, +1.9] | 14 / 14 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.44, 2.26] | -3.5 | equivalent |
| irra@diverse_4 * | 46.83 | 4.002 | -0.7 [-5.3, +3.9] | -0.7 [-6.7, +5.3] | -0.7 [-4.5, +3.1] | 21 / 23 | 0.88 (1) | 0.909 (1) | -0.01 | 0.91 [0.48, 1.73] | -5.6 | not shown |
| irra@quality_8 * | 45.42 | 3.847 | -2.1 [-6.0, +1.8] | -2.1 [-7.0, +2.8] | -2.3 [-5.2, +0.7] | 13 / 19 | 0.377 (1) | 0.497 (1) | -0.04 | 0.68 [0.31, 1.46] | -6.3 | not shown |
| irra@quality_4 * | 44.72 | 4.022 | -2.8 [-7.4, +2.1] | -2.8 [-9.2, +3.5] | -3.7 [-7.9, +0.6] | 20 / 28 | 0.312 (1) | 0.44 (1) | -0.06 | 0.71 [0.38, 1.31] | -8.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@diverse_8, irra@uniform_16, irra@uniform_4, irra@diverse_16, irra@quality_16, irra@diverse_4, irra@quality_8, irra@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@diverse_8 | irra@uniform_16 | +2.5 | [-1.1, +6.3] | 15 / 8 | 0.21 (1) | 0.275 (1) |
| irra@diverse_8 | irra@uniform_4 | +2.5 | [-2.8, +7.7] | 22 / 15 | 0.324 (1) | 0.427 (1) |
| irra@diverse_8 | irra@diverse_16 | +3.2 | [-1.4, +7.7] | 19 / 10 | 0.136 (1) | 0.234 (1) |
| irra@diverse_8 | irra@uniform_8 | +5.3 | [+1.1, +9.5] | 20 / 5 | 0.00408 (0.0408) | 0.0224 (0.224) |
| irra@uniform_16 | irra@uniform_4 | +0.0 | [-5.6, +5.3] | 19 / 19 | 1 (1) | 1 (1) |
| irra@uniform_16 | irra@diverse_16 | +0.7 | [-2.5, +3.9] | 10 / 8 | 0.815 (1) | 0.828 (1) |
| irra@uniform_16 | irra@uniform_8 | +2.8 | [-1.1, +7.0] | 16 / 8 | 0.152 (1) | 0.237 (1) |
| irra@uniform_4 | irra@diverse_16 | +0.7 | [-5.6, +7.0] | 26 / 24 | 0.888 (1) | 0.911 (1) |
| irra@uniform_4 | irra@uniform_8 | +2.8 | [-2.8, +8.5] | 24 / 16 | 0.268 (1) | 0.397 (1) |
| irra@diverse_16 | irra@uniform_8 | +2.1 | [-2.1, +6.7] | 16 / 10 | 0.327 (1) | 0.441 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:08+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference languagebind@uniform_8 (R1 12.67, 24.422 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@diverse_16 * | 14.00 | 37.053 | +1.3 [-2.7, +5.3] | +1.3 [-4.0, +6.7] | +1.3 [-2.0, +4.8] | 6 / 4 | 0.754 (1) | 0.812 (1) | +0.04 | 1.50 [0.36, 7.23] | -2.7 | non-inferior |
| languagebind@diverse_8 * | 12.00 | 24.447 | -0.7 [-3.3, +2.0] | -0.7 [-3.3, +2.0] | -0.2 [-2.1, +1.6] | 2 / 3 | 1 (1) | 1 (1) | -0.02 | 0.67 [0.06, 5.82] | -3.3 | equivalent |
| languagebind@uniform_4 * | 11.33 | 49.245 | -1.3 [-6.0, +3.3] | -1.3 [-8.0, +4.7] | -0.9 [-6.0, +3.9] | 6 / 8 | 0.791 (1) | 0.835 (1) | -0.04 | 0.75 [0.21, 2.46] | -6.7 | not shown |
| languagebind@quality_16 * | 11.33 | 36.755 | -1.3 [-5.3, +2.0] | -1.3 [-6.0, +2.7] | -1.1 [-3.7, +1.2] | 3 / 5 | 0.727 (1) | 0.765 (1) | -0.04 | 0.60 [0.09, 3.08] | -4.7 | equivalent |
| languagebind@uniform_16 * | 10.67 | 35.746 | -2.0 [-6.7, +2.0] | -2.0 [-8.0, +3.3] | -0.4 [-4.0, +3.0] | 4 / 7 | 0.549 (1) | 0.643 (1) | -0.06 | 0.57 [0.12, 2.25] | -6.7 | not shown |
| languagebind@quality_8 * | 10.67 | 24.312 | -2.0 [-5.3, +1.3] | -2.0 [-6.0, +1.3] | -1.7 [-4.9, +1.0] | 2 / 5 | 0.453 (1) | 0.527 (1) | -0.06 | 0.40 [0.04, 2.44] | -5.3 | not shown |
| languagebind@diverse_4 * | 8.00 | 49.42 | -4.7 [-9.3, +0.0] | -4.7 [-10.7, +0.7] | -4.0 [-8.3, -0.0] | 3 / 10 | 0.0923 (0.646) | 0.189 (1) | -0.15 | 0.30 [0.05, 1.17] | -10.0 | not shown |
| languagebind@quality_4 * | 7.33 | 49.01 | -5.3 [-9.3, -1.3] | -5.3 [-10.7, -0.7] | -4.3 [-8.7, -0.3] | 1 / 9 | 0.0215 (0.172) | 0.078 (0.624) | -0.18 | 0.11 [0.00, 0.80] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@uniform_8, languagebind@diverse_16, languagebind@diverse_8, languagebind@uniform_4, languagebind@quality_16, languagebind@uniform_16, languagebind@quality_8, languagebind@diverse_4, languagebind@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@diverse_16 | languagebind@uniform_8 | +1.3 | [-4.0, +6.7] | 6 / 4 | 0.754 (1) | 0.812 (1) |
| languagebind@diverse_16 | languagebind@diverse_8 | +2.0 | [-3.3, +7.3] | 7 / 4 | 0.549 (1) | 0.646 (1) |
| languagebind@diverse_16 | languagebind@uniform_4 | +2.7 | [-3.3, +8.7] | 8 / 4 | 0.388 (1) | 0.526 (1) |
| languagebind@diverse_16 | languagebind@quality_16 | +2.7 | [-0.7, +6.7] | 5 / 1 | 0.219 (1) | 0.31 (1) |
| languagebind@uniform_8 | languagebind@diverse_8 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| languagebind@uniform_8 | languagebind@uniform_4 | +1.3 | [-4.7, +8.0] | 8 / 6 | 0.791 (1) | 0.835 (1) |
| languagebind@uniform_8 | languagebind@quality_16 | +1.3 | [-2.7, +6.0] | 5 / 3 | 0.727 (1) | 0.765 (1) |
| languagebind@diverse_8 | languagebind@uniform_4 | +0.7 | [-5.3, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| languagebind@diverse_8 | languagebind@quality_16 | +0.7 | [-4.0, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| languagebind@uniform_4 | languagebind@quality_16 | +0.0 | [-5.3, +5.3] | 5 / 5 | 1 (1) | 1 (1) |

# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:27:25+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference siglip2@16 (R1 18.00, 54.298 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| siglip2@8 * | 18.67 | 54.179 | +0.7 [-2.7, +4.0] | +0.7 [-3.3, +4.7] | -0.9 [-3.7, +1.8] | 4 / 3 | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.7 | equivalent |
| siglip2@4 * | 18.67 | 54.468 | +0.7 [-2.7, +4.0] | +0.7 [-2.7, +4.0] | -0.9 [-4.1, +2.0] | 4 / 3 | 1 (1) | 1 (1) | +0.02 | 1.33 [0.23, 9.10] | -2.0 | equivalent |
| siglip2@1 * | 17.33 | 58.262 | -0.7 [-6.7, +5.3] | -0.7 [-8.0, +6.7] | -1.7 [-7.5, +3.9] | 10 / 11 | 1 (1) | 1 (1) | -0.02 | 0.91 [0.35, 2.36] | -7.3 | not shown |
| siglip2@2 * | 16.67 | 55.759 | -1.3 [-5.3, +2.7] | -1.3 [-6.0, +3.3] | -2.6 [-6.5, +0.9] | 4 / 6 | 0.754 (1) | 0.786 (1) | -0.04 | 0.67 [0.14, 2.81] | -5.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): siglip2@16, siglip2@8, siglip2@4, siglip2@1, siglip2@2

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| siglip2@8 | siglip2@4 | +0.0 | [-2.7, +2.7] | 2 / 2 | 1 (1) | 1 (1) |
| siglip2@8 | siglip2@16 | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@8 | siglip2@1 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.837 (1) |
| siglip2@8 | siglip2@2 | +2.0 | [-1.3, +6.0] | 5 / 2 | 0.453 (1) | 0.532 (1) |
| siglip2@4 | siglip2@16 | +0.7 | [-2.7, +4.0] | 4 / 3 | 1 (1) | 1 (1) |
| siglip2@4 | siglip2@1 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.852 (1) |
| siglip2@4 | siglip2@2 | +2.0 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.5 (1) |
| siglip2@16 | siglip2@1 | +0.7 | [-6.7, +8.0] | 11 / 10 | 1 (1) | 1 (1) |
| siglip2@16 | siglip2@2 | +1.3 | [-3.3, +6.0] | 6 / 4 | 0.754 (1) | 0.786 (1) |
| siglip2@1 | siglip2@2 | +0.7 | [-6.7, +8.0] | 10 / 9 | 1 (1) | 1 (1) |

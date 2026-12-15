# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 14.00, 47.476 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@uniform_4 * | 11.33 | 94.513 | -2.7 [-6.7, +0.7] | -2.7 [-8.0, +2.0] | -1.6 [-5.3, +2.2] | 2 / 6 | 0.289 (0.898) | 0.435 (1) | -0.08 | 0.33 [0.03, 1.86] | -6.7 | not shown |
| internvideo2@diverse_8 * | 10.67 | 47.492 | -3.3 [-6.7, +0.0] | -3.3 [-7.3, +0.0] | -1.6 [-4.7, +1.3] | 1 / 6 | 0.125 (0.75) | 0.191 (1) | -0.10 | 0.17 [0.00, 1.37] | -6.7 | not shown |
| internvideo2@diverse_16 * | 10.67 | 71.237 | -3.3 [-7.3, +0.7] | -3.3 [-8.7, +1.3] | -2.2 [-5.7, +1.4] | 2 / 7 | 0.18 (0.898) | 0.315 (1) | -0.10 | 0.29 [0.03, 1.50] | -7.3 | not shown |
| internvideo2@uniform_16 * | 10.67 | 70.525 | -3.3 [-7.3, +0.7] | -3.3 [-8.0, +1.3] | -2.2 [-5.6, +1.2] | 2 / 7 | 0.18 (0.898) | 0.288 (1) | -0.10 | 0.29 [0.03, 1.50] | -7.3 | not shown |
| internvideo2@quality_16 * | 10.67 | 71.253 | -3.3 [-8.0, +1.3] | -3.3 [-9.3, +2.7] | -2.9 [-7.6, +1.9] | 4 / 9 | 0.267 (0.898) | 0.393 (1) | -0.10 | 0.44 [0.10, 1.59] | -8.7 | not shown |
| internvideo2@diverse_4 * | 10.67 | 94.4 | -3.3 [-7.3, +0.0] | -3.3 [-8.0, +1.3] | -3.2 [-7.1, +0.8] | 2 / 7 | 0.18 (0.898) | 0.281 (1) | -0.10 | 0.29 [0.03, 1.50] | -7.3 | not shown |
| internvideo2@quality_8 * | 9.33 | 48.26 | -4.7 [-8.7, -1.3] | -4.7 [-9.3, -0.7] | -4.6 [-8.8, -0.7] | 1 / 8 | 0.0391 (0.273) | 0.065 (0.455) | -0.15 | 0.12 [0.00, 0.93] | -8.7 | not shown |
| internvideo2@quality_4 * | 8.00 | 94.573 | -6.0 [-10.7, -2.0] | -6.0 [-10.7, -2.0] | -5.0 [-9.3, -0.9] | 1 / 10 | 0.0117 (0.0938) | 0.0203 (0.162) | -0.19 | 0.10 [0.00, 0.70] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@uniform_4, internvideo2@diverse_8, internvideo2@diverse_16, internvideo2@uniform_16, internvideo2@quality_16, internvideo2@diverse_4, internvideo2@quality_8, internvideo2@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@uniform_8 | internvideo2@uniform_4 | +2.7 | [-2.0, +8.0] | 6 / 2 | 0.289 (1) | 0.435 (1) |
| internvideo2@uniform_8 | internvideo2@diverse_8 | +3.3 | [+0.0, +7.3] | 6 / 1 | 0.125 (1) | 0.191 (1) |
| internvideo2@uniform_8 | internvideo2@diverse_16 | +3.3 | [-1.3, +8.7] | 7 / 2 | 0.18 (1) | 0.315 (1) |
| internvideo2@uniform_8 | internvideo2@uniform_16 | +3.3 | [-1.3, +8.0] | 7 / 2 | 0.18 (1) | 0.288 (1) |
| internvideo2@uniform_4 | internvideo2@diverse_8 | +0.7 | [-4.0, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| internvideo2@uniform_4 | internvideo2@diverse_16 | +0.7 | [-5.3, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| internvideo2@uniform_4 | internvideo2@uniform_16 | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| internvideo2@diverse_8 | internvideo2@diverse_16 | +0.0 | [-3.3, +2.7] | 2 / 2 | 1 (1) | 1 (1) |
| internvideo2@diverse_8 | internvideo2@uniform_16 | +0.0 | [-3.3, +2.7] | 3 / 3 | 1 (1) | 1 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_16 | +0.0 | [-2.0, +2.0] | 1 / 1 | 1 (1) | 1 (1) |

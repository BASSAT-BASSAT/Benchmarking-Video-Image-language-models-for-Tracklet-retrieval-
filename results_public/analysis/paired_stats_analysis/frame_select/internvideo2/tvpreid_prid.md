# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:23+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 30.99, 47.249 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@diverse_16 * | 33.10 | 70.825 | +2.1 [-0.4, +4.6] | +2.1 [-0.4, +4.9] | +1.1 [-0.5, +2.8] | 9 / 3 | 0.146 (0.73) | 0.207 (1) | +0.05 | 3.00 [0.75, 17.23] | +0.0 | equivalent |
| internvideo2@uniform_16 * | 31.69 | 68.877 | +0.7 [-2.1, +3.5] | +0.7 [-2.8, +4.2] | +0.2 [-1.8, +2.2] | 9 / 7 | 0.804 (1) | 0.845 (1) | +0.02 | 1.29 [0.43, 4.06] | -2.1 | equivalent |
| internvideo2@quality_16 * | 31.34 | 71.044 | +0.4 [-2.8, +3.5] | +0.4 [-3.2, +3.9] | +0.4 [-2.2, +2.8] | 10 / 9 | 1 (1) | 1 (1) | +0.01 | 1.11 [0.41, 3.09] | -2.8 | equivalent |
| internvideo2@quality_8 * | 29.23 | 47.441 | -1.8 [-4.6, +0.7] | -1.8 [-5.3, +1.4] | -1.3 [-3.6, +0.8] | 5 / 10 | 0.302 (0.905) | 0.413 (1) | -0.04 | 0.50 [0.13, 1.61] | -4.6 | equivalent |
| internvideo2@diverse_8 * | 28.87 | 47.549 | -2.1 [-4.6, +0.4] | -2.1 [-5.3, +1.1] | -0.9 [-3.0, +1.0] | 4 / 10 | 0.18 (0.73) | 0.297 (1) | -0.05 | 0.40 [0.09, 1.39] | -4.9 | equivalent |
| internvideo2@uniform_4 * | 28.17 | 94.341 | -2.8 [-5.3, -0.4] | -2.8 [-6.0, +0.0] | -1.4 [-3.4, +0.4] | 3 / 11 | 0.0574 (0.402) | 0.122 (0.853) | -0.06 | 0.27 [0.05, 1.03] | -5.6 | not shown |
| internvideo2@quality_4 * | 27.82 | 95.529 | -3.2 [-6.3, +0.0] | -3.2 [-7.0, +0.4] | -2.3 [-5.0, +0.1] | 6 / 15 | 0.0784 (0.47) | 0.138 (0.853) | -0.07 | 0.40 [0.13, 1.09] | -6.3 | not shown |
| internvideo2@diverse_4 * | 27.11 | 94.751 | -3.9 [-6.7, -1.1] | -3.9 [-7.4, -0.7] | -2.0 [-4.3, +0.1] | 3 / 14 | 0.0127 (0.102) | 0.0423 (0.338) | -0.09 | 0.21 [0.04, 0.77] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@diverse_16, internvideo2@uniform_16, internvideo2@quality_16, internvideo2@quality_8, internvideo2@diverse_8, internvideo2@uniform_4, internvideo2@quality_4, internvideo2@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@diverse_16 | internvideo2@uniform_16 | +1.4 | [+0.0, +3.2] | 5 / 1 | 0.219 (1) | 0.221 (1) |
| internvideo2@diverse_16 | internvideo2@quality_16 | +1.8 | [-0.7, +4.6] | 8 / 3 | 0.227 (1) | 0.278 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_8 | +2.1 | [-0.4, +4.9] | 9 / 3 | 0.146 (1) | 0.207 (1) |
| internvideo2@diverse_16 | internvideo2@quality_8 | +3.9 | [+0.7, +7.4] | 14 / 3 | 0.0127 (0.127) | 0.0315 (0.315) |
| internvideo2@uniform_16 | internvideo2@quality_16 | +0.4 | [-2.1, +2.8] | 5 / 4 | 1 (1) | 1 (1) |
| internvideo2@uniform_16 | internvideo2@uniform_8 | +0.7 | [-2.8, +4.2] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| internvideo2@uniform_16 | internvideo2@quality_8 | +2.5 | [-0.7, +5.6] | 10 / 3 | 0.0923 (0.831) | 0.196 (1) |
| internvideo2@quality_16 | internvideo2@uniform_8 | +0.4 | [-3.2, +3.9] | 10 / 9 | 1 (1) | 1 (1) |
| internvideo2@quality_16 | internvideo2@quality_8 | +2.1 | [+0.4, +4.6] | 8 / 2 | 0.109 (0.875) | 0.107 (0.964) |
| internvideo2@uniform_8 | internvideo2@quality_8 | +1.8 | [-1.4, +5.3] | 10 / 5 | 0.302 (1) | 0.413 (1) |

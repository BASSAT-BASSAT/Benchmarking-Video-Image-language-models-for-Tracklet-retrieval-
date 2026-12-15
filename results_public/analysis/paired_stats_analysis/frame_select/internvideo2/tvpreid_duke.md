# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:20+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference internvideo2@uniform_8 (R1 16.83, 47.488 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@quality_16 * | 18.57 | 71.25 | +1.7 [+0.0, +3.5] | +1.7 [-0.4, +3.9] | +1.7 [+0.1, +3.4] | 68 / 47 | 0.0617 (0.37) | 0.131 (0.787) | +0.05 | 1.45 [0.98, 2.15] | +0.0 | equivalent |
| internvideo2@uniform_16 * | 17.58 | 70.949 | +0.7 [-0.8, +2.3] | +0.7 [-1.2, +2.7] | +1.5 [+0.1, +2.9] | 53 / 44 | 0.417 (1) | 0.501 (1) | +0.02 | 1.20 [0.79, 1.84] | -0.9 | equivalent |
| internvideo2@diverse_16 * | 17.50 | 71.677 | +0.7 [-1.0, +2.4] | +0.7 [-1.4, +2.8] | +0.7 [-0.9, +2.3] | 60 / 52 | 0.509 (1) | 0.589 (1) | +0.02 | 1.15 [0.78, 1.71] | -1.1 | equivalent |
| internvideo2@quality_8 * | 17.25 | 47.486 | +0.4 [-1.2, +2.1] | +0.4 [-1.7, +2.5] | +0.3 [-1.3, +1.9] | 53 / 48 | 0.691 (1) | 0.754 (1) | +0.01 | 1.10 [0.73, 1.67] | -1.3 | equivalent |
| internvideo2@quality_4 * | 15.92 | 95.002 | -0.9 [-2.9, +1.2] | -0.9 [-3.4, +1.5] | -1.3 [-3.2, +0.6] | 69 / 80 | 0.413 (1) | 0.517 (1) | -0.02 | 0.86 [0.62, 1.21] | -3.0 | equivalent |
| internvideo2@uniform_4 * | 15.51 | 94.762 | -1.3 [-3.1, +0.4] | -1.3 [-3.5, +0.7] | -2.3 [-4.1, -0.6] | 49 / 65 | 0.16 (0.799) | 0.237 (1) | -0.04 | 0.75 [0.51, 1.11] | -3.1 | equivalent |
| internvideo2@diverse_8 * | 14.68 | 47.685 | -2.2 [-3.7, -0.7] | -2.2 [-4.0, -0.3] | -2.1 [-3.5, -0.6] | 32 / 58 | 0.00805 (0.0563) | 0.0249 (0.174) | -0.06 | 0.55 [0.35, 0.86] | -3.7 | equivalent |
| internvideo2@diverse_4 | 13.52 | 94.973 | -3.3 [-5.1, -1.6] | -3.3 [-5.4, -1.2] | -3.6 [-5.4, -1.9] | 39 / 79 | 0.000293 (0.00234) | 0.0029 (0.0232) | -0.09 | 0.49 [0.33, 0.73] | -5.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@uniform_8, internvideo2@quality_16, internvideo2@uniform_16, internvideo2@diverse_16, internvideo2@quality_8, internvideo2@quality_4, internvideo2@uniform_4, internvideo2@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@quality_16 | internvideo2@uniform_16 | +1.0 | [-1.1, +3.0] | 59 / 47 | 0.285 (1) | 0.373 (1) |
| internvideo2@quality_16 | internvideo2@diverse_16 | +1.1 | [-1.1, +3.2] | 62 / 49 | 0.255 (1) | 0.365 (1) |
| internvideo2@quality_16 | internvideo2@quality_8 | +1.3 | [-0.3, +3.1] | 47 / 31 | 0.0888 (0.799) | 0.15 (1) |
| internvideo2@quality_16 | internvideo2@uniform_8 | +1.7 | [-0.4, +3.9] | 68 / 47 | 0.0617 (0.617) | 0.131 (1) |
| internvideo2@uniform_16 | internvideo2@diverse_16 | +0.1 | [-1.7, +1.8] | 41 / 40 | 1 (1) | 1 (1) |
| internvideo2@uniform_16 | internvideo2@quality_8 | +0.3 | [-1.7, +2.3] | 53 / 49 | 0.767 (1) | 0.806 (1) |
| internvideo2@uniform_16 | internvideo2@uniform_8 | +0.7 | [-1.2, +2.7] | 53 / 44 | 0.417 (1) | 0.501 (1) |
| internvideo2@diverse_16 | internvideo2@quality_8 | +0.2 | [-2.0, +2.5] | 62 / 59 | 0.856 (1) | 0.884 (1) |
| internvideo2@diverse_16 | internvideo2@uniform_8 | +0.7 | [-1.4, +2.8] | 60 / 52 | 0.509 (1) | 0.589 (1) |
| internvideo2@quality_8 | internvideo2@uniform_8 | +0.4 | [-1.7, +2.5] | 53 / 48 | 0.691 (1) | 0.754 (1) |

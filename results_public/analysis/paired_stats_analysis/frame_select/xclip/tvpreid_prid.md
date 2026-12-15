# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference xclip@uniform_8 (R1 4.58, 5.297 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@diverse_8 * | 6.69 | 5.328 | +2.1 [+0.0, +4.6] | +2.1 [-0.4, +4.9] | +2.1 [+0.0, +4.4] | 8 / 2 | 0.109 (0.875) | 0.183 (1) | +0.09 | 4.00 [0.80, 38.67] | +0.0 | equivalent |
| xclip@uniform_4 * | 4.93 | 10.296 | +0.4 [-1.8, +2.8] | +0.4 [-2.1, +2.8] | -0.7 [-2.9, +1.5] | 6 / 5 | 1 (1) | 1 (1) | +0.02 | 1.20 [0.31, 4.97] | -1.8 | equivalent |
| xclip@quality_8 * | 4.23 | 5.691 | -0.4 [-2.1, +1.4] | -0.4 [-2.1, +1.4] | +0.2 [-1.6, +2.0] | 3 / 4 | 1 (1) | 1 (1) | -0.02 | 0.75 [0.11, 4.43] | -1.8 | equivalent |
| xclip@diverse_4 * | 4.23 | 10.388 | -0.4 [-2.5, +1.8] | -0.4 [-2.8, +2.1] | -1.5 [-3.8, +0.9] | 4 / 5 | 1 (1) | 1 (1) | -0.02 | 0.80 [0.16, 3.72] | -2.5 | equivalent |
| xclip@uniform_16 * | 3.87 | 8.699 | -0.7 [-2.8, +1.1] | -0.7 [-2.8, +1.1] | +0.2 [-1.8, +2.1] | 3 / 5 | 0.727 (1) | 0.729 (1) | -0.04 | 0.60 [0.09, 3.08] | -2.5 | equivalent |
| xclip@quality_16 * | 3.87 | 7.721 | -0.7 [-2.8, +1.1] | -0.7 [-2.8, +1.4] | -0.6 [-2.5, +1.4] | 3 / 5 | 0.727 (1) | 0.761 (1) | -0.04 | 0.60 [0.09, 3.08] | -2.5 | equivalent |
| xclip@diverse_16 * | 3.52 | 8.155 | -1.1 [-3.2, +1.1] | -1.1 [-3.5, +1.4] | -0.8 [-2.7, +1.1] | 3 / 6 | 0.508 (1) | 0.594 (1) | -0.05 | 0.50 [0.08, 2.34] | -3.2 | equivalent |
| xclip@quality_4 * | 3.17 | 10.282 | -1.4 [-3.5, +0.7] | -1.4 [-3.9, +1.1] | -2.3 [-4.7, -0.1] | 3 / 7 | 0.344 (1) | 0.444 (1) | -0.07 | 0.43 [0.07, 1.88] | -3.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@diverse_8, xclip@uniform_4, xclip@quality_8, xclip@diverse_4, xclip@uniform_16, xclip@quality_16, xclip@diverse_16, xclip@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@diverse_8 | xclip@uniform_4 | +1.8 | [-1.1, +4.9] | 9 / 4 | 0.267 (1) | 0.392 (1) |
| xclip@diverse_8 | xclip@uniform_8 | +2.1 | [-0.4, +4.9] | 8 / 2 | 0.109 (0.984) | 0.183 (1) |
| xclip@diverse_8 | xclip@quality_8 | +2.5 | [-0.4, +5.6] | 10 / 3 | 0.0923 (0.923) | 0.165 (1) |
| xclip@diverse_8 | xclip@diverse_4 | +2.5 | [-0.7, +6.0] | 11 / 4 | 0.118 (0.984) | 0.219 (1) |
| xclip@uniform_4 | xclip@uniform_8 | +0.4 | [-2.1, +2.8] | 6 / 5 | 1 (1) | 1 (1) |
| xclip@uniform_4 | xclip@quality_8 | +0.7 | [-1.4, +3.2] | 5 / 3 | 0.727 (1) | 0.761 (1) |
| xclip@uniform_4 | xclip@diverse_4 | +0.7 | [-1.1, +2.5] | 4 / 2 | 0.688 (1) | 0.687 (1) |
| xclip@uniform_8 | xclip@quality_8 | +0.4 | [-1.4, +2.1] | 4 / 3 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@diverse_4 | +0.4 | [-2.1, +2.8] | 5 / 4 | 1 (1) | 1 (1) |
| xclip@quality_8 | xclip@diverse_4 | +0.0 | [-1.8, +1.8] | 3 / 3 | 1 (1) | 1 (1) |

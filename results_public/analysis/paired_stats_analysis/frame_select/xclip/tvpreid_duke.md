# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:18+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference xclip@uniform_8 (R1 1.33, 5.441 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@diverse_16 * | 1.91 | 10.272 | +0.6 [-0.1, +1.3] | +0.6 [-0.2, +1.5] | +0.0 [-0.7, +0.9] | 13 / 6 | 0.167 (1) | 0.272 (1) | +0.05 | 2.17 [0.77, 6.95] | -0.1 | equivalent |
| xclip@diverse_8 * | 1.82 | 6.904 | +0.5 [+0.0, +1.1] | +0.5 [-0.1, +1.2] | +0.0 [-0.6, +0.8] | 8 / 2 | 0.109 (0.875) | 0.184 (1) | +0.04 | 4.00 [0.80, 38.67] | +0.0 | equivalent |
| xclip@uniform_16 * | 1.74 | 9.455 | +0.4 [-0.2, +1.1] | +0.4 [-0.3, +1.2] | +0.1 [-0.7, +0.9] | 11 / 6 | 0.332 (1) | 0.417 (1) | +0.03 | 1.83 [0.62, 6.04] | -0.2 | equivalent |
| xclip@diverse_4 * | 1.74 | 13.177 | +0.4 [-0.4, +1.2] | +0.4 [-0.6, +1.4] | -0.1 [-1.0, +0.9] | 15 / 10 | 0.424 (1) | 0.515 (1) | +0.03 | 1.50 [0.63, 3.73] | -0.4 | equivalent |
| xclip@quality_16 * | 1.33 | 10.281 | +0.0 [-0.7, +0.7] | +0.0 [-0.9, +0.9] | -0.2 [-1.2, +0.7] | 11 / 11 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.39, 2.54] | -0.7 | equivalent |
| xclip@quality_8 * | 1.16 | 6.784 | -0.2 [-1.0, +0.7] | -0.2 [-1.2, +0.8] | -0.3 [-1.3, +0.8] | 11 / 13 | 0.839 (1) | 0.869 (1) | -0.01 | 0.85 [0.34, 2.05] | -1.0 | equivalent |
| xclip@quality_4 * | 0.91 | 11.458 | -0.4 [-1.2, +0.3] | -0.4 [-1.4, +0.6] | -0.8 [-1.8, +0.2] | 9 / 14 | 0.405 (1) | 0.513 (1) | -0.04 | 0.64 [0.25, 1.59] | -1.2 | equivalent |
| xclip@uniform_4 * | 0.91 | 11.548 | -0.4 [-1.2, +0.4] | -0.4 [-1.4, +0.6] | -0.9 [-1.8, +0.1] | 9 / 14 | 0.405 (1) | 0.502 (1) | -0.04 | 0.64 [0.25, 1.59] | -1.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@diverse_16, xclip@diverse_8, xclip@uniform_16, xclip@diverse_4, xclip@quality_16, xclip@quality_8, xclip@quality_4, xclip@uniform_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@diverse_16 | xclip@diverse_8 | +0.1 | [-0.7, +0.8] | 9 / 8 | 1 (1) | 1 (1) |
| xclip@diverse_16 | xclip@uniform_16 | +0.2 | [-0.7, +0.9] | 10 / 8 | 0.815 (1) | 0.845 (1) |
| xclip@diverse_16 | xclip@diverse_4 | +0.2 | [-0.9, +1.2] | 16 / 14 | 0.856 (1) | 0.881 (1) |
| xclip@diverse_16 | xclip@uniform_8 | +0.6 | [-0.2, +1.5] | 13 / 6 | 0.167 (1) | 0.272 (1) |
| xclip@diverse_8 | xclip@uniform_16 | +0.1 | [-0.7, +0.7] | 8 / 7 | 1 (1) | 1 (1) |
| xclip@diverse_8 | xclip@diverse_4 | +0.1 | [-0.9, +1.1] | 13 / 12 | 1 (1) | 1 (1) |
| xclip@diverse_8 | xclip@uniform_8 | +0.5 | [-0.1, +1.2] | 8 / 2 | 0.109 (1) | 0.184 (1) |
| xclip@uniform_16 | xclip@diverse_4 | +0.0 | [-1.0, +1.0] | 12 / 12 | 1 (1) | 1 (1) |
| xclip@uniform_16 | xclip@uniform_8 | +0.4 | [-0.3, +1.2] | 11 / 6 | 0.332 (1) | 0.417 (1) |
| xclip@diverse_4 | xclip@uniform_8 | +0.4 | [-0.6, +1.4] | 15 / 10 | 0.424 (1) | 0.515 (1) |

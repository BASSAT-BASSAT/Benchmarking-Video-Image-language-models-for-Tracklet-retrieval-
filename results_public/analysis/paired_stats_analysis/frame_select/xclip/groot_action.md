# Paired statistics: groot:action

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:21+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:action - tracklet level - captions `default` - reference xclip@uniform_8 (R1 0.22, 5.837 ms/frame)

n = 454 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@diverse_8 * | 0.22 | 5.682 | +0.0 [-0.7, +0.7] | +0.1 [-0.3, +0.6] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| xclip@quality_8 * | 0.22 | 5.281 | +0.0 [-0.7, +0.7] | +0.1 [-0.5, +0.7] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| xclip@diverse_16 * | 0.22 | 8.147 | +0.0 [-0.7, +0.7] | +0.0 [-0.6, +0.7] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| xclip@uniform_4 * | 0.22 | 10.943 | +0.0 [-0.7, +0.7] | -0.1 [-0.8, +0.6] | 1 / 1 | 1 (1) | +0.00 | 1.00 [0.01, 78.50] | -0.4 | equivalent |
| xclip@uniform_16 * | 0.22 | 8.163 | +0.0 [+0.0, +0.0] | -0.1 [-0.5, +0.2] | 0 / 0 | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| xclip@diverse_4 * | 0.00 | 11.237 | -0.2 [-0.7, +0.0] | -0.1 [-0.7, +0.5] | 0 / 1 | 1 (1) | -0.09 | 0.33 [0.00, 39.00] | -0.7 | equivalent |
| xclip@quality_16 * | 0.00 | 8.169 | -0.2 [-0.7, +0.0] | -0.2 [-0.6, +0.2] | 0 / 1 | 1 (1) | -0.09 | 0.33 [0.00, 39.00] | -0.7 | equivalent |
| xclip@quality_4 * | 0.00 | 10.775 | -0.2 [-0.7, +0.0] | -0.3 [-0.9, +0.3] | 0 / 1 | 1 (1) | -0.09 | 0.33 [0.00, 39.00] | -0.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@diverse_8, xclip@quality_8, xclip@diverse_16, xclip@uniform_4, xclip@uniform_16, xclip@diverse_4, xclip@quality_16, xclip@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@diverse_8 | xclip@quality_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@diverse_8 | xclip@diverse_16 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@diverse_8 | xclip@uniform_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@diverse_8 | xclip@uniform_4 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@quality_8 | xclip@diverse_16 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@quality_8 | xclip@uniform_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@quality_8 | xclip@uniform_4 | +0.0 | - | 0 / 0 | 1 (1) | - (-) |
| xclip@diverse_16 | xclip@uniform_8 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@diverse_16 | xclip@uniform_4 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |
| xclip@uniform_8 | xclip@uniform_4 | +0.0 | - | 1 / 1 | 1 (1) | - (-) |

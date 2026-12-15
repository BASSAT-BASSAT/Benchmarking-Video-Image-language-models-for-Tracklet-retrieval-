# Paired statistics: groot:appearance

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:23+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:appearance - tracklet level - captions `default` - reference xclip@uniform_8 (R1 0.87, 5.837 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| xclip@quality_16 * | 3.49 | 8.169 | +2.6 [+0.6, +4.9] | +1.6 [-0.2, +3.6] | 12 / 3 | 0.0352 (0.281) | +0.19 | 4.00 [1.08, 22.09] | +0.9 | equivalent |
| xclip@diverse_8 * | 2.62 | 5.682 | +1.7 [-0.3, +3.8] | +1.2 [-0.3, +2.8] | 9 / 3 | 0.146 (1) | +0.14 | 3.00 [0.75, 17.23] | +0.0 | equivalent |
| xclip@diverse_16 * | 2.03 | 8.147 | +1.2 [-0.6, +2.9] | +0.4 [-1.2, +2.1] | 7 / 3 | 0.344 (1) | +0.10 | 2.33 [0.53, 13.98] | -0.3 | equivalent |
| xclip@quality_4 * | 2.03 | 10.775 | +1.2 [-0.6, +2.9] | -0.5 [-2.2, +1.3] | 7 / 3 | 0.344 (1) | +0.10 | 2.33 [0.53, 13.98] | -0.3 | equivalent |
| xclip@uniform_4 * | 1.74 | 10.943 | +0.9 [-0.9, +2.6] | -0.4 [-2.0, +1.2] | 6 / 3 | 0.508 (1) | +0.08 | 2.00 [0.43, 12.36] | -0.6 | equivalent |
| xclip@diverse_4 * | 1.45 | 11.237 | +0.6 [-0.9, +2.3] | -0.0 [-1.7, +1.6] | 5 / 3 | 0.727 (1) | +0.05 | 1.67 [0.32, 10.73] | -0.9 | equivalent |
| xclip@uniform_16 * | 1.45 | 8.163 | +0.6 [-0.9, +2.3] | -0.0 [-1.4, +1.4] | 5 / 3 | 0.727 (1) | +0.05 | 1.67 [0.32, 10.73] | -0.9 | equivalent |
| xclip@quality_8 * | 1.16 | 5.281 | +0.3 [-1.2, +1.7] | -0.4 [-1.7, +1.0] | 4 / 3 | 1 (1) | +0.03 | 1.33 [0.23, 9.10] | -0.9 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@quality_16, xclip@diverse_8, xclip@diverse_16, xclip@quality_4, xclip@uniform_4, xclip@diverse_4, xclip@uniform_16, xclip@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@quality_16 | xclip@diverse_8 | +0.9 | - | 7 / 4 | 0.549 (1) | - (-) |
| xclip@quality_16 | xclip@diverse_16 | +1.5 | - | 7 / 2 | 0.18 (1) | - (-) |
| xclip@quality_16 | xclip@quality_4 | +1.5 | - | 8 / 3 | 0.227 (1) | - (-) |
| xclip@quality_16 | xclip@uniform_4 | +1.7 | - | 9 / 3 | 0.146 (1) | - (-) |
| xclip@diverse_8 | xclip@diverse_16 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@diverse_8 | xclip@quality_4 | +0.6 | - | 5 / 3 | 0.727 (1) | - (-) |
| xclip@diverse_8 | xclip@uniform_4 | +0.9 | - | 6 / 3 | 0.508 (1) | - (-) |
| xclip@diverse_16 | xclip@quality_4 | +0.0 | - | 4 / 4 | 1 (1) | - (-) |
| xclip@diverse_16 | xclip@uniform_4 | +0.3 | - | 6 / 5 | 1 (1) | - (-) |
| xclip@quality_4 | xclip@uniform_4 | +0.3 | - | 5 / 4 | 1 (1) | - (-) |

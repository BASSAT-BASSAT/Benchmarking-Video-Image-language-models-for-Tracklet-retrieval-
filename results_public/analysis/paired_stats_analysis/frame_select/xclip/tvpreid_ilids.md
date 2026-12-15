# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:35+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference xclip@uniform_8 (R1 4.00, 5.781 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@quality_4 * | 4.00 | 10.793 | +0.0 [-4.0, +4.0] | +0.0 [-4.0, +4.7] | -1.7 [-6.4, +3.1] | 5 / 5 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.23, 4.35] | -3.3 | equivalent |
| xclip@uniform_4 * | 4.00 | 11.667 | +0.0 [-3.3, +3.3] | +0.0 [-3.3, +4.0] | -2.0 [-5.7, +1.7] | 3 / 3 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.13, 7.47] | -2.7 | equivalent |
| xclip@quality_8 * | 3.33 | 5.977 | -0.7 [-4.0, +2.7] | -0.7 [-4.7, +3.3] | -0.5 [-4.3, +3.3] | 3 / 4 | 1 (1) | 1 (1) | -0.04 | 0.75 [0.11, 4.43] | -4.0 | equivalent |
| xclip@uniform_16 * | 3.33 | 8.487 | -0.7 [-3.3, +2.0] | -0.7 [-3.3, +2.0] | -0.7 [-3.6, +2.1] | 2 / 3 | 1 (1) | 1 (1) | -0.04 | 0.67 [0.06, 5.82] | -3.3 | equivalent |
| xclip@diverse_4 * | 3.33 | 11.835 | -0.7 [-4.0, +2.7] | -0.7 [-4.0, +2.7] | -2.6 [-6.5, +1.1] | 3 / 4 | 1 (1) | 1 (1) | -0.04 | 0.75 [0.11, 4.43] | -3.3 | equivalent |
| xclip@quality_16 * | 2.67 | 8.121 | -1.3 [-5.3, +2.7] | -1.3 [-5.3, +2.7] | -1.1 [-4.9, +2.8] | 3 / 5 | 0.727 (1) | 0.764 (1) | -0.07 | 0.60 [0.09, 3.08] | -4.7 | equivalent |
| xclip@diverse_16 * | 2.67 | 8.653 | -1.3 [-4.0, +1.3] | -1.3 [-4.0, +1.3] | -1.7 [-4.4, +0.9] | 1 / 3 | 0.625 (1) | 0.628 (1) | -0.07 | 0.33 [0.01, 4.15] | -3.3 | equivalent |
| xclip@diverse_8 * | 2.00 | 5.502 | -2.0 [-5.3, +0.7] | -2.0 [-5.3, +0.7] | -1.7 [-4.9, +1.3] | 1 / 4 | 0.375 (1) | 0.372 (1) | -0.12 | 0.25 [0.01, 2.53] | -4.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@uniform_8, xclip@quality_4, xclip@uniform_4, xclip@quality_8, xclip@uniform_16, xclip@diverse_4, xclip@quality_16, xclip@diverse_16, xclip@diverse_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@uniform_8 | xclip@quality_4 | +0.0 | [-4.7, +4.0] | 5 / 5 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@uniform_4 | +0.0 | [-4.0, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@quality_8 | +0.7 | [-3.3, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| xclip@uniform_8 | xclip@uniform_16 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@quality_4 | xclip@uniform_4 | +0.0 | [-4.7, +4.7] | 4 / 4 | 1 (1) | 1 (1) |
| xclip@quality_4 | xclip@quality_8 | +0.7 | [-2.0, +3.3] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@quality_4 | xclip@uniform_16 | +0.7 | [-2.7, +4.7] | 4 / 3 | 1 (1) | 1 (1) |
| xclip@uniform_4 | xclip@quality_8 | +0.7 | [-4.0, +5.3] | 5 / 4 | 1 (1) | 1 (1) |
| xclip@uniform_4 | xclip@uniform_16 | +0.7 | [-2.7, +4.0] | 3 / 2 | 1 (1) | 1 (1) |
| xclip@quality_8 | xclip@uniform_16 | +0.0 | [-3.3, +3.3] | 3 / 3 | 1 (1) | 1 (1) |

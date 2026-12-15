# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:42+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference irra@uniform_8 (R1 32.75, 3.922 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| irra@uniform_16 * | 34.33 | 3.742 | +1.6 [-0.2, +3.4] | +1.6 [-0.7, +3.9] | +1.4 [+0.0, +2.9] | 73 / 54 | 0.11 (0.439) | 0.2 (0.802) | +0.03 | 1.35 [0.94, 1.96] | -0.3 | equivalent |
| irra@quality_16 * | 33.42 | 3.812 | +0.7 [-1.2, +2.7] | +0.7 [-1.7, +3.1] | +0.7 [-0.9, +2.4] | 77 / 69 | 0.563 (1) | 0.645 (1) | +0.01 | 1.12 [0.80, 1.57] | -1.3 | equivalent |
| irra@quality_8 * | 33.17 | 3.878 | +0.4 [-1.6, +2.4] | +0.4 [-2.0, +3.0] | +0.4 [-1.2, +2.1] | 76 / 71 | 0.742 (1) | 0.798 (1) | +0.01 | 1.07 [0.76, 1.50] | -1.7 | equivalent |
| irra@diverse_16 * | 33.17 | 3.849 | +0.4 [-1.3, +2.2] | +0.4 [-1.8, +2.7] | +0.2 [-1.3, +1.6] | 65 / 60 | 0.721 (1) | 0.772 (1) | +0.01 | 1.08 [0.75, 1.57] | -1.5 | equivalent |
| irra@diverse_8 * | 30.93 | 3.711 | -1.8 [-3.6, +0.0] | -1.8 [-4.1, +0.4] | -2.1 [-3.6, -0.6] | 48 / 70 | 0.0527 (0.264) | 0.125 (0.623) | -0.04 | 0.69 [0.46, 1.00] | -3.7 | equivalent |
| irra@quality_4 * | 29.77 | 3.78 | -3.0 [-5.2, -0.7] | -3.0 [-5.8, -0.1] | -3.2 [-5.2, -1.1] | 79 / 115 | 0.0118 (0.0707) | 0.0479 (0.287) | -0.06 | 0.69 [0.51, 0.92] | -5.4 | not shown |
| irra@uniform_4 | 28.69 | 3.866 | -4.1 [-6.1, -2.0] | -4.1 [-6.8, -1.4] | -4.6 [-6.6, -2.7] | 57 / 106 | 0.000153 (0.00107) | 0.003 (0.021) | -0.09 | 0.54 [0.38, 0.75] | -6.4 | not shown |
| irra@diverse_4 | 28.11 | 3.956 | -4.6 [-6.8, -2.5] | -4.6 [-7.4, -1.9] | -6.3 [-8.3, -4.2] | 63 / 119 | <1e-4 (0.000321) | 0.0011 (0.0088) | -0.10 | 0.53 [0.38, 0.72] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): irra@uniform_8, irra@uniform_16, irra@quality_16, irra@quality_8, irra@diverse_16, irra@diverse_8, irra@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| irra@uniform_16 | irra@quality_16 | +0.9 | [-1.3, +3.2] | 72 / 61 | 0.386 (1) | 0.474 (1) |
| irra@uniform_16 | irra@quality_8 | +1.2 | [-1.1, +3.5] | 71 / 57 | 0.25 (1) | 0.352 (1) |
| irra@uniform_16 | irra@diverse_16 | +1.2 | [-1.0, +3.3] | 64 / 50 | 0.223 (1) | 0.321 (1) |
| irra@uniform_16 | irra@uniform_8 | +1.6 | [-0.7, +3.9] | 73 / 54 | 0.11 (1) | 0.2 (1) |
| irra@quality_16 | irra@quality_8 | +0.2 | [-1.6, +2.1] | 47 / 44 | 0.834 (1) | 0.863 (1) |
| irra@quality_16 | irra@diverse_16 | +0.2 | [-2.2, +2.7] | 73 / 70 | 0.867 (1) | 0.888 (1) |
| irra@quality_16 | irra@uniform_8 | +0.7 | [-1.7, +3.1] | 77 / 69 | 0.563 (1) | 0.645 (1) |
| irra@quality_8 | irra@diverse_16 | +0.0 | [-2.4, +2.5] | 71 / 71 | 1 (1) | 1 (1) |
| irra@quality_8 | irra@uniform_8 | +0.4 | [-2.0, +3.0] | 76 / 71 | 0.742 (1) | 0.798 (1) |
| irra@diverse_16 | irra@uniform_8 | +0.4 | [-1.8, +2.7] | 65 / 60 | 0.721 (1) | 0.772 (1) |

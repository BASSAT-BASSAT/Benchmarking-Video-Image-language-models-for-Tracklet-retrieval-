# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:31:13+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference xclip@16 (R1 3.87, 8.699 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@2 * | 5.63 | 20.756 | +1.8 [-1.1, +4.6] | +1.8 [-1.1, +4.9] | -1.4 [-4.3, +1.5] | 11 / 6 | 0.332 (1) | 0.368 (1) | +0.08 | 1.83 [0.62, 6.04] | -0.7 | equivalent |
| xclip@4 * | 4.93 | 10.296 | +1.1 [-1.1, +3.5] | +1.1 [-1.4, +3.9] | -0.8 [-3.2, +1.6] | 7 / 4 | 0.549 (1) | 0.591 (1) | +0.05 | 1.75 [0.44, 8.15] | -1.1 | equivalent |
| xclip@8 * | 4.58 | 5.297 | +0.7 [-1.1, +2.8] | +0.7 [-1.1, +2.8] | -0.2 [-2.1, +1.8] | 5 / 3 | 0.727 (1) | 0.729 (1) | +0.04 | 1.67 [0.32, 10.73] | -1.1 | equivalent |
| xclip@1 * | 3.87 | 41.496 | +0.0 [-2.5, +2.5] | +0.0 [-2.5, +2.8] | -2.5 [-5.3, +0.4] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -2.1 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@2, xclip@4, xclip@8, xclip@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@2 | xclip@4 | +0.7 | [-1.1, +2.5] | 4 / 2 | 0.688 (1) | 0.69 (1) |
| xclip@2 | xclip@8 | +1.1 | [-2.1, +4.2] | 9 / 6 | 0.607 (1) | 0.647 (1) |
| xclip@2 | xclip@16 | +1.8 | [-1.1, +4.9] | 11 / 6 | 0.332 (1) | 0.368 (1) |
| xclip@2 | xclip@1 | +1.8 | [-0.7, +4.6] | 8 / 3 | 0.227 (1) | 0.309 (1) |
| xclip@4 | xclip@8 | +0.4 | [-2.1, +2.8] | 6 / 5 | 1 (1) | 1 (1) |
| xclip@4 | xclip@16 | +1.1 | [-1.4, +3.9] | 7 / 4 | 0.549 (1) | 0.591 (1) |
| xclip@4 | xclip@1 | +1.1 | [-1.4, +3.5] | 6 / 3 | 0.508 (1) | 0.59 (1) |
| xclip@8 | xclip@16 | +0.7 | [-1.1, +2.8] | 5 / 3 | 0.727 (1) | 0.729 (1) |
| xclip@8 | xclip@1 | +0.7 | [-2.5, +3.9] | 8 / 6 | 0.791 (1) | 0.825 (1) |
| xclip@16 | xclip@1 | +0.0 | [-2.8, +2.5] | 7 / 7 | 1 (1) | 1 (1) |

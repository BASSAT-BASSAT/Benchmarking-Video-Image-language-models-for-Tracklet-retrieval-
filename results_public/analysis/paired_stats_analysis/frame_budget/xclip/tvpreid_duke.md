# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:28:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference xclip@16 (R1 1.74, 9.455 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xclip@8 * | 1.33 | 5.441 | -0.4 [-1.1, +0.2] | -0.4 [-1.2, +0.3] | -0.1 [-0.9, +0.7] | 6 / 11 | 0.332 (0.332) | 0.417 (0.417) | -0.03 | 0.55 [0.17, 1.61] | -1.1 | equivalent |
| xclip@4 * | 0.91 | 11.548 | -0.8 [-1.7, +0.0] | -0.8 [-1.9, +0.2] | -1.0 [-2.0, +0.0] | 9 / 19 | 0.0872 (0.174) | 0.171 (0.343) | -0.07 | 0.47 [0.19, 1.10] | -1.7 | equivalent |
| xclip@1 * | 0.50 | 45.602 | -1.2 [-2.1, -0.5] | -1.2 [-2.2, -0.3] | -1.7 [-2.8, -0.7] | 4 / 19 | 0.0026 (0.0078) | 0.0198 (0.0594) | -0.12 | 0.21 [0.05, 0.63] | -2.1 | equivalent |
| xclip@2 | 0.41 | 22.058 | -1.3 [-2.2, -0.6] | -1.3 [-2.4, -0.3] | -1.8 [-3.0, -0.7] | 4 / 20 | 0.00154 (0.00618) | 0.0119 (0.0476) | -0.14 | 0.20 [0.05, 0.60] | -2.2 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): xclip@16, xclip@8, xclip@4, xclip@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| xclip@16 | xclip@8 | +0.4 | [-0.3, +1.2] | 11 / 6 | 0.332 (1) | 0.417 (1) |
| xclip@16 | xclip@4 | +0.8 | [-0.2, +1.9] | 19 / 9 | 0.0872 (0.436) | 0.171 (0.857) |
| xclip@16 | xclip@1 | +1.2 | [+0.3, +2.2] | 19 / 4 | 0.0026 (0.0234) | 0.0198 (0.178) |
| xclip@16 | xclip@2 | +1.3 | [+0.3, +2.4] | 20 / 4 | 0.00154 (0.0154) | 0.0119 (0.119) |
| xclip@8 | xclip@4 | +0.4 | [-0.6, +1.4] | 14 / 9 | 0.405 (1) | 0.502 (1) |
| xclip@8 | xclip@1 | +0.8 | [+0.1, +1.7] | 13 / 3 | 0.0213 (0.154) | 0.0627 (0.502) |
| xclip@8 | xclip@2 | +0.9 | [+0.0, +1.8] | 15 / 4 | 0.0192 (0.154) | 0.0675 (0.502) |
| xclip@4 | xclip@1 | +0.4 | [-0.4, +1.2] | 11 / 6 | 0.332 (1) | 0.43 (1) |
| xclip@4 | xclip@2 | +0.5 | [+0.1, +1.0] | 6 / 0 | 0.0312 (0.188) | 0.0662 (0.502) |
| xclip@1 | xclip@2 | +0.1 | [-0.6, +0.7] | 6 / 5 | 1 (1) | 1 (1) |

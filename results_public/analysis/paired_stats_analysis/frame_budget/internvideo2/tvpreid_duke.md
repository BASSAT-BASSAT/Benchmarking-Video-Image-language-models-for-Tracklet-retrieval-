# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T12:28:58+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference internvideo2@16 (R1 17.58, 70.949 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| internvideo2@8 * | 16.83 | 47.488 | -0.7 [-2.3, +0.8] | -0.7 [-2.7, +1.2] | -1.5 [-2.9, -0.1] | 44 / 53 | 0.417 (0.417) | 0.501 (0.501) | -0.02 | 0.83 [0.54, 1.26] | -2.3 | equivalent |
| internvideo2@4 * | 15.51 | 94.762 | -2.1 [-4.1, -0.1] | -2.1 [-4.6, +0.4] | -3.8 [-5.8, -1.8] | 61 / 86 | 0.0474 (0.0948) | 0.123 (0.247) | -0.06 | 0.71 [0.50, 1.00] | -4.2 | equivalent |
| internvideo2@2 | 10.70 | 189.084 | -6.9 [-9.0, -4.7] | -6.9 [-9.6, -4.1] | -9.1 [-11.5, -6.7] | 47 / 130 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.20 | 0.36 [0.25, 0.51] | -9.2 | not shown |
| internvideo2@1 | 9.37 | 377.486 | -8.2 [-10.4, -6.1] | -8.2 [-11.0, -5.5] | -10.4 [-13.0, -7.9] | 43 / 142 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.24 | 0.30 [0.21, 0.43] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): internvideo2@16, internvideo2@8, internvideo2@4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| internvideo2@16 | internvideo2@8 | +0.7 | [-1.2, +2.7] | 53 / 44 | 0.417 (0.479) | 0.501 (0.712) |
| internvideo2@16 | internvideo2@4 | +2.1 | [-0.4, +4.6] | 86 / 61 | 0.0474 (0.19) | 0.123 (0.494) |
| internvideo2@16 | internvideo2@2 | +6.9 | [+4.1, +9.6] | 130 / 47 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@16 | internvideo2@1 | +8.2 | [+5.5, +11.0] | 142 / 43 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@8 | internvideo2@4 | +1.3 | [-0.7, +3.5] | 65 / 49 | 0.16 (0.479) | 0.237 (0.712) |
| internvideo2@8 | internvideo2@2 | +6.1 | [+3.6, +8.7] | 115 / 41 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@8 | internvideo2@1 | +7.5 | [+4.8, +10.1] | 130 / 40 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@4 | internvideo2@2 | +4.8 | [+2.8, +6.9] | 81 / 23 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@4 | internvideo2@1 | +6.1 | [+3.6, +8.7] | 117 / 43 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| internvideo2@2 | internvideo2@1 | +1.3 | [-1.1, +3.7] | 78 / 62 | 0.205 (0.479) | 0.328 (0.712) |

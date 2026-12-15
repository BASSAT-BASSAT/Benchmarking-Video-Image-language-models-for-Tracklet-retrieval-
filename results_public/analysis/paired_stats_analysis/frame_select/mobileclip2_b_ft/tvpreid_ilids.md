# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:29:46+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference mobileclip2_b_ft@uniform_8 (R1 31.33, 3.431 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@diverse_16 * | 38.67 | 4.412 | +7.3 [+2.0, +12.7] | +7.3 [+1.3, +14.0] | +4.9 [+1.1, +8.9] | 14 / 3 | 0.0127 (0.102) | 0.042 (0.336) | +0.15 | 4.67 [1.30, 25.33] | +2.0 | non-inferior |
| mobileclip2_b_ft@diverse_8 * | 36.00 | 4.154 | +4.7 [+0.7, +9.3] | +4.7 [+0.0, +10.0] | +3.1 [-0.0, +6.7] | 9 / 2 | 0.0654 (0.458) | 0.147 (1) | +0.10 | 4.50 [0.93, 42.80] | +0.7 | non-inferior |
| mobileclip2_b_ft@uniform_16 * | 34.67 | 4.315 | +3.3 [-0.7, +8.0] | +3.3 [-2.0, +8.7] | +2.3 [-0.9, +5.5] | 8 / 3 | 0.227 (1) | 0.346 (1) | +0.07 | 2.67 [0.64, 15.61] | -1.3 | non-inferior |
| mobileclip2_b_ft@quality_16 * | 34.00 | 4.026 | +2.7 [-2.0, +7.3] | +2.7 [-2.7, +8.7] | +0.4 [-3.1, +4.2] | 8 / 4 | 0.388 (1) | 0.495 (1) | +0.06 | 2.00 [0.54, 9.08] | -2.0 | non-inferior |
| mobileclip2_b_ft@uniform_4 * | 33.33 | 3.732 | +2.0 [-2.7, +6.7] | +2.0 [-3.3, +7.3] | +1.6 [-2.3, +5.5] | 8 / 5 | 0.581 (1) | 0.64 (1) | +0.04 | 1.60 [0.46, 6.22] | -2.7 | non-inferior |
| mobileclip2_b_ft@diverse_4 * | 32.67 | 4.804 | +1.3 [-4.0, +6.7] | +1.3 [-4.7, +7.3] | +0.1 [-3.6, +3.7] | 9 / 7 | 0.804 (1) | 0.833 (1) | +0.03 | 1.29 [0.43, 4.06] | -4.0 | non-inferior |
| mobileclip2_b_ft@quality_4 * | 32.00 | 3.419 | +0.7 [-6.7, +8.0] | +0.7 [-8.0, +8.7] | -0.2 [-5.7, +5.3] | 15 / 14 | 1 (1) | 1 (1) | +0.01 | 1.07 [0.48, 2.40] | -6.7 | not shown |
| mobileclip2_b_ft@quality_8 * | 30.67 | 4.094 | -0.7 [-6.0, +4.7] | -0.7 [-7.3, +6.0] | -1.5 [-5.7, +3.0] | 8 / 9 | 1 (1) | 1 (1) | -0.01 | 0.89 [0.30, 2.60] | -6.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@uniform_8, mobileclip2_b_ft@diverse_16, mobileclip2_b_ft@diverse_8, mobileclip2_b_ft@uniform_16, mobileclip2_b_ft@quality_16, mobileclip2_b_ft@uniform_4, mobileclip2_b_ft@diverse_4, mobileclip2_b_ft@quality_4, mobileclip2_b_ft@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@diverse_8 | +2.7 | [+0.0, +6.0] | 5 / 1 | 0.219 (1) | 0.219 (1) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_16 | +4.0 | [+0.7, +8.0] | 6 / 0 | 0.0312 (0.312) | 0.0669 (0.669) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@quality_16 | +4.7 | [+0.7, +9.3] | 8 / 1 | 0.0391 (0.352) | 0.0694 (0.669) |
| mobileclip2_b_ft@diverse_16 | mobileclip2_b_ft@uniform_4 | +5.3 | [-2.0, +12.7] | 15 / 7 | 0.134 (1) | 0.235 (1) |
| mobileclip2_b_ft@diverse_8 | mobileclip2_b_ft@uniform_16 | +1.3 | [-2.0, +5.3] | 4 / 2 | 0.688 (1) | 0.751 (1) |
| mobileclip2_b_ft@diverse_8 | mobileclip2_b_ft@quality_16 | +2.0 | [-2.0, +6.7] | 6 / 3 | 0.508 (1) | 0.572 (1) |
| mobileclip2_b_ft@diverse_8 | mobileclip2_b_ft@uniform_4 | +2.7 | [-4.0, +10.0] | 12 / 8 | 0.503 (1) | 0.596 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@quality_16 | +0.7 | [-4.7, +5.3] | 6 / 5 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@uniform_16 | mobileclip2_b_ft@uniform_4 | +1.3 | [-6.0, +8.7] | 10 / 8 | 0.815 (1) | 0.852 (1) |
| mobileclip2_b_ft@quality_16 | mobileclip2_b_ft@uniform_4 | +0.7 | [-6.7, +8.0] | 11 / 10 | 1 (1) | 1 (1) |

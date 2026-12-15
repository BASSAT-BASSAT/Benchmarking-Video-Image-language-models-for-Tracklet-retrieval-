# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:45+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference mobileclip2_b_ft@ordered8 (R1 31.33, 3.085 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol * | 34.67 | 4.315 | +3.3 [-0.7, +8.0] | +3.3 [-2.0, +8.7] | +2.3 [-0.9, +5.5] | 8 / 3 | 0.227 (1) | 0.346 (1) | +0.07 | 2.67 [0.64, 15.61] | -1.3 | non-inferior |
| mobileclip2_b_ft@reversed8 * | 31.33 | 3.079 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@shuffled8 * | 31.33 | 3.11 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| mobileclip2_b_ft@repeat8 * | 30.00 | 4.785 | -1.3 [-6.7, +4.0] | -1.3 [-8.0, +5.3] | -2.3 [-6.9, +2.1] | 7 / 9 | 0.804 (1) | 0.845 (1) | -0.03 | 0.78 [0.25, 2.35] | -6.7 | not shown |
| mobileclip2_b_ft@single * | 30.00 | 24.767 | -1.3 [-6.7, +4.0] | -1.3 [-8.0, +5.3] | -2.3 [-6.9, +2.1] | 7 / 9 | 0.804 (1) | 0.845 (1) | -0.03 | 0.78 [0.25, 2.35] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b_ft@ordered8, mobileclip2_b_ft@protocol, mobileclip2_b_ft@reversed8, mobileclip2_b_ft@shuffled8, mobileclip2_b_ft@repeat8, mobileclip2_b_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@ordered8 | +3.3 | [-2.0, +8.7] | 8 / 3 | 0.227 (1) | 0.346 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@reversed8 | +3.3 | [-2.0, +8.7] | 8 / 3 | 0.227 (1) | 0.346 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@shuffled8 | +3.3 | [-2.0, +8.7] | 8 / 3 | 0.227 (1) | 0.346 (1) |
| mobileclip2_b_ft@protocol | mobileclip2_b_ft@repeat8 | +4.7 | [-2.0, +12.0] | 13 / 6 | 0.167 (1) | 0.27 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@ordered8 | mobileclip2_b_ft@repeat8 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b_ft@reversed8 | mobileclip2_b_ft@repeat8 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.845 (1) |
| mobileclip2_b_ft@shuffled8 | mobileclip2_b_ft@repeat8 | +1.3 | [-5.3, +8.0] | 9 / 7 | 0.804 (1) | 0.845 (1) |

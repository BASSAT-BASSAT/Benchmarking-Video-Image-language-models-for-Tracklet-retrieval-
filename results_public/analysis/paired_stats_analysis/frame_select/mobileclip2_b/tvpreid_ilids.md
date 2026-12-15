# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:32:27+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference mobileclip2_b@uniform_8 (R1 14.00, 3.112 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_4 * | 18.00 | 3.102 | +4.0 [+0.7, +8.0] | +4.0 [+0.0, +8.7] | +1.5 [-1.8, +4.9] | 7 / 1 | 0.0703 (0.562) | 0.157 (1) | +0.11 | 7.00 [0.90, 315.48] | +0.7 | non-inferior |
| mobileclip2_b@diverse_16 * | 15.33 | 3.003 | +1.3 [-2.0, +4.7] | +1.3 [-2.0, +4.7] | +2.4 [+0.1, +4.9] | 4 / 2 | 0.688 (1) | 0.689 (1) | +0.04 | 2.00 [0.29, 22.11] | -1.3 | equivalent |
| mobileclip2_b@uniform_16 * | 15.33 | 10.33 | +1.3 [-2.0, +4.7] | +1.3 [-2.0, +4.7] | +2.1 [+0.1, +4.2] | 4 / 2 | 0.688 (1) | 0.689 (1) | +0.04 | 2.00 [0.29, 22.11] | -1.3 | equivalent |
| mobileclip2_b@diverse_4 * | 15.33 | 3.513 | +1.3 [-1.3, +4.0] | +1.3 [-1.3, +4.0] | -0.3 [-3.0, +1.9] | 3 / 1 | 0.625 (1) | 0.623 (1) | +0.04 | 3.00 [0.24, 157.49] | -0.7 | equivalent |
| mobileclip2_b@diverse_8 * | 14.00 | 3.079 | +0.0 [-2.7, +2.7] | +0.0 [-2.7, +2.7] | +0.4 [-1.4, +2.2] | 2 / 2 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.0 | equivalent |
| mobileclip2_b@quality_16 * | 14.00 | 2.963 | +0.0 [-2.7, +2.7] | +0.0 [-2.7, +2.7] | -1.1 [-3.0, +0.9] | 2 / 2 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.07, 13.80] | -2.0 | equivalent |
| mobileclip2_b@quality_8 * | 14.00 | 3.079 | +0.0 [-3.3, +3.3] | +0.0 [-3.3, +3.3] | -1.4 [-4.1, +1.2] | 3 / 3 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.13, 7.47] | -2.7 | equivalent |
| mobileclip2_b@quality_4 * | 13.33 | 3.368 | -0.7 [-3.3, +1.3] | -0.7 [-3.3, +1.3] | -0.8 [-2.6, +0.8] | 1 / 2 | 1 (1) | 1 (1) | -0.02 | 0.50 [0.01, 9.60] | -2.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@uniform_8, mobileclip2_b@uniform_4, mobileclip2_b@diverse_16, mobileclip2_b@uniform_16, mobileclip2_b@diverse_4, mobileclip2_b@diverse_8, mobileclip2_b@quality_16, mobileclip2_b@quality_8, mobileclip2_b@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@uniform_4 | mobileclip2_b@diverse_16 | +2.7 | [-2.0, +8.0] | 7 / 3 | 0.344 (1) | 0.475 (1) |
| mobileclip2_b@uniform_4 | mobileclip2_b@uniform_16 | +2.7 | [-2.0, +8.0] | 7 / 3 | 0.344 (1) | 0.475 (1) |
| mobileclip2_b@uniform_4 | mobileclip2_b@diverse_4 | +2.7 | [+0.0, +6.7] | 4 / 0 | 0.125 (1) | 0.504 (1) |
| mobileclip2_b@uniform_4 | mobileclip2_b@diverse_8 | +4.0 | [+0.0, +9.3] | 7 / 1 | 0.0703 (0.703) | 0.185 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@uniform_16 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@diverse_4 | +0.0 | [-4.0, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@diverse_16 | mobileclip2_b@diverse_8 | +1.3 | [-1.3, +4.0] | 3 / 1 | 0.625 (1) | 0.628 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_4 | +0.0 | [-4.0, +3.3] | 3 / 3 | 1 (1) | 1 (1) |
| mobileclip2_b@uniform_16 | mobileclip2_b@diverse_8 | +1.3 | [-1.3, +4.0] | 3 / 1 | 0.625 (1) | 0.628 (1) |
| mobileclip2_b@diverse_4 | mobileclip2_b@diverse_8 | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.755 (1) |

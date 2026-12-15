# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:30+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 56.69, 2.879 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 56.69 | 2.847 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 56.69 | 2.839 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 56.34 | 4.562 | -0.4 [-3.5, +2.8] | -0.4 [-4.2, +3.5] | -0.9 [-3.2, +1.5] | 10 / 11 | 1 (1) | 1 (1) | -0.01 | 0.91 [0.35, 2.36] | -3.5 | equivalent |
| pe_core_b16_ft@repeat8 * | 53.87 | 3.996 | -2.8 [-7.0, +1.4] | -2.8 [-8.1, +2.1] | -3.1 [-6.6, +0.4] | 16 / 24 | 0.268 (1) | 0.355 (1) | -0.06 | 0.67 [0.33, 1.31] | -7.0 | not shown |
| pe_core_b16_ft@single * | 53.87 | 18.248 | -2.8 [-7.0, +1.4] | -2.8 [-8.1, +2.1] | -3.1 [-6.6, +0.4] | 16 / 24 | 0.268 (1) | 0.355 (1) | -0.06 | 0.67 [0.33, 1.31] | -7.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol, pe_core_b16_ft@repeat8, pe_core_b16_ft@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +2.8 | [-2.1, +8.1] | 24 / 16 | 0.268 (1) | 0.355 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +2.8 | [-2.1, +8.1] | 24 / 16 | 0.268 (1) | 0.355 (1) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +0.4 | [-3.5, +4.2] | 11 / 10 | 1 (1) | 1 (1) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +2.8 | [-2.1, +8.1] | 24 / 16 | 0.268 (1) | 0.355 (1) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +2.5 | [-2.8, +8.1] | 26 / 19 | 0.371 (1) | 0.451 (1) |

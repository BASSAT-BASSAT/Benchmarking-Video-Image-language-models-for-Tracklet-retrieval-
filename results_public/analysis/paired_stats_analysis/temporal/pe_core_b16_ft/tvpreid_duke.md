# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:14+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 35.32, 2.875 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@protocol * | 37.65 | 2.624 | +2.3 [+0.5, +4.1] | +2.3 [+0.3, +4.3] | +1.7 [+0.3, +3.1] | 76 / 48 | 0.015 (0.045) | 0.0349 (0.105) | +0.05 | 1.58 [1.09, 2.32] | +0.6 | equivalent |
| pe_core_b16_ft@reversed8 * | 35.32 | 2.834 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 35.32 | 2.981 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@repeat8 | 30.35 | 3.233 | -5.0 [-7.4, -2.6] | -5.0 [-7.9, -2.1] | -5.4 [-7.5, -3.3] | 82 / 142 | <1e-4 (0.000369) | 0.0009 (0.0045) | -0.11 | 0.58 [0.43, 0.76] | -7.5 | not shown |
| pe_core_b16_ft@single | 30.35 | 3.208 | -5.0 [-7.4, -2.6] | -5.0 [-7.9, -2.1] | -5.4 [-7.5, -3.3] | 82 / 142 | <1e-4 (0.000369) | 0.0009 (0.0045) | -0.11 | 0.58 [0.43, 0.76] | -7.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@protocol, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@protocol | pe_core_b16_ft@ordered8 | +2.3 | [+0.3, +4.3] | 76 / 48 | 0.015 (0.0899) | 0.0349 (0.209) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@reversed8 | +2.3 | [+0.3, +4.3] | 76 / 48 | 0.015 (0.0899) | 0.0349 (0.209) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@shuffled8 | +2.3 | [+0.3, +4.3] | 76 / 48 | 0.015 (0.0899) | 0.0349 (0.209) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +7.3 | [+4.5, +10.2] | 156 / 68 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +5.0 | [+2.1, +7.9] | 142 / 82 | <1e-4 (0.000663) | 0.0009 (0.0081) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +5.0 | [+2.1, +7.9] | 142 / 82 | <1e-4 (0.000663) | 0.0009 (0.0081) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +5.0 | [+2.1, +7.9] | 142 / 82 | <1e-4 (0.000663) | 0.0009 (0.0081) |

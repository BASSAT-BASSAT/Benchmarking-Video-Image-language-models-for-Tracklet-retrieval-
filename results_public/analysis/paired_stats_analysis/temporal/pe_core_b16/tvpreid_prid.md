# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:01+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 30.63, 3.07 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@protocol * | 34.51 | 9.782 | +3.9 [+1.4, +6.3] | +3.9 [+1.1, +7.0] | +2.7 [+0.9, +4.6] | 12 / 1 | 0.00342 (0.0171) | 0.0146 (0.073) | +0.08 | 12.00 [1.78, 512.97] | +1.4 | non-inferior |
| pe_core_b16@reversed8 * | 30.63 | 3.605 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 30.63 | 2.892 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@repeat8 * | 27.11 | 3.8 | -3.5 [-7.7, +0.7] | -3.5 [-8.8, +1.8] | -4.3 [-7.8, -0.8] | 13 / 23 | 0.132 (0.53) | 0.24 (0.958) | -0.08 | 0.57 [0.26, 1.16] | -7.8 | not shown |
| pe_core_b16@single * | 27.11 | 110.784 | -3.5 [-7.7, +0.7] | -3.5 [-8.8, +1.8] | -4.3 [-7.8, -0.8] | 13 / 23 | 0.132 (0.53) | 0.24 (0.958) | -0.08 | 0.57 [0.26, 1.16] | -7.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@protocol, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@repeat8, pe_core_b16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@protocol | pe_core_b16@ordered8 | +3.9 | [+1.1, +7.0] | 12 / 1 | 0.00342 (0.0308) | 0.0146 (0.131) |
| pe_core_b16@protocol | pe_core_b16@reversed8 | +3.9 | [+1.1, +7.0] | 12 / 1 | 0.00342 (0.0308) | 0.0146 (0.131) |
| pe_core_b16@protocol | pe_core_b16@shuffled8 | +3.9 | [+1.1, +7.0] | 12 / 1 | 0.00342 (0.0308) | 0.0146 (0.131) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +7.4 | [+2.5, +12.7] | 28 / 7 | 0.000508 (0.00508) | 0.0065 (0.065) |
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +3.5 | [-1.8, +8.8] | 23 / 13 | 0.132 (0.795) | 0.24 (1) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +3.5 | [-1.8, +8.8] | 23 / 13 | 0.132 (0.795) | 0.24 (1) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +3.5 | [-1.8, +8.8] | 23 / 13 | 0.132 (0.795) | 0.24 (1) |

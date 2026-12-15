# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:23:59+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 13.43, 3.276 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@protocol * | 14.59 | 2.969 | +1.2 [-0.3, +2.7] | +1.2 [-0.5, +2.9] | +1.1 [-0.0, +2.3] | 49 / 35 | 0.156 (0.467) | 0.212 (0.635) | +0.03 | 1.40 [0.89, 2.23] | -0.2 | equivalent |
| pe_core_b16@reversed8 * | 13.43 | 3.392 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 13.43 | 3.43 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@repeat8 | 10.20 | 4.234 | -3.2 [-5.1, -1.3] | -3.2 [-5.5, -0.9] | -4.9 [-6.7, -3.0] | 47 / 86 | 0.000913 (0.00457) | 0.0063 (0.0315) | -0.10 | 0.55 [0.37, 0.79] | -5.1 | not shown |
| pe_core_b16@single | 10.20 | 3.311 | -3.2 [-5.1, -1.3] | -3.2 [-5.5, -0.9] | -4.9 [-6.7, -3.0] | 47 / 86 | 0.000913 (0.00457) | 0.0063 (0.0315) | -0.10 | 0.55 [0.37, 0.79] | -5.1 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@protocol, pe_core_b16@reversed8, pe_core_b16@shuffled8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@protocol | pe_core_b16@ordered8 | +1.2 | [-0.5, +2.9] | 49 / 35 | 0.156 (0.934) | 0.212 (1) |
| pe_core_b16@protocol | pe_core_b16@reversed8 | +1.2 | [-0.5, +2.9] | 49 / 35 | 0.156 (0.934) | 0.212 (1) |
| pe_core_b16@protocol | pe_core_b16@shuffled8 | +1.2 | [-0.5, +2.9] | 49 / 35 | 0.156 (0.934) | 0.212 (1) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +4.4 | [+2.1, +6.7] | 93 / 40 | <1e-4 (<1e-4) | 0.0004 (0.004) |
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +3.2 | [+0.9, +5.5] | 86 / 47 | 0.000913 (0.00822) | 0.0063 (0.0567) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +3.2 | [+0.9, +5.5] | 86 / 47 | 0.000913 (0.00822) | 0.0063 (0.0567) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +3.2 | [+0.9, +5.5] | 86 / 47 | 0.000913 (0.00822) | 0.0063 (0.0567) |

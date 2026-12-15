# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16@16 (R1 14.59, 2.969 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 13.43 | 3.304 | -1.2 [-2.7, +0.3] | -1.2 [-2.9, +0.5] | -1.1 [-2.3, +0.0] | 35 / 49 | 0.156 (0.156) | 0.212 (0.212) | -0.03 | 0.71 [0.45, 1.12] | -2.6 | equivalent |
| pe_core_b16@4 | 11.36 | 3.399 | -3.2 [-5.1, -1.4] | -3.2 [-5.6, -1.0] | -4.5 [-6.5, -2.6] | 47 / 86 | 0.000913 (0.00183) | 0.0067 (0.0134) | -0.10 | 0.55 [0.37, 0.79] | -5.1 | not shown |
| pe_core_b16@1 | 10.53 | 3.852 | -4.1 [-6.1, -2.1] | -4.1 [-6.6, -1.7] | -6.4 [-8.6, -4.3] | 54 / 103 | 0.000114 (0.000341) | 0.0009 (0.0027) | -0.12 | 0.52 [0.37, 0.74] | -6.1 | not shown |
| pe_core_b16@2 | 9.45 | 3.288 | -5.1 [-7.1, -3.2] | -5.1 [-7.6, -2.7] | -7.4 [-9.6, -5.2] | 44 / 106 | <1e-4 (<1e-4) | <1e-4 (0.0004) | -0.16 | 0.42 [0.29, 0.60] | -7.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@16 | pe_core_b16@8 | +1.2 | [-0.5, +2.9] | 49 / 35 | 0.156 (0.467) | 0.212 (0.635) |
| pe_core_b16@16 | pe_core_b16@4 | +3.2 | [+1.0, +5.6] | 86 / 47 | 0.000913 (0.00548) | 0.0067 (0.0402) |
| pe_core_b16@16 | pe_core_b16@1 | +4.1 | [+1.7, +6.6] | 103 / 54 | 0.000114 (0.000909) | 0.0009 (0.0072) |
| pe_core_b16@16 | pe_core_b16@2 | +5.1 | [+2.7, +7.6] | 106 / 44 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_b16@8 | pe_core_b16@4 | +2.1 | [+0.3, +3.9] | 59 / 34 | 0.0124 (0.0496) | 0.0257 (0.103) |
| pe_core_b16@8 | pe_core_b16@1 | +2.9 | [+0.6, +5.3] | 91 / 56 | 0.00487 (0.0244) | 0.019 (0.095) |
| pe_core_b16@8 | pe_core_b16@2 | +4.0 | [+2.0, +6.1] | 82 / 34 | <1e-4 (<1e-4) | 0.0002 (0.0018) |
| pe_core_b16@4 | pe_core_b16@1 | +0.8 | [-1.5, +3.2] | 79 / 69 | 0.46 (0.624) | 0.533 (0.798) |
| pe_core_b16@4 | pe_core_b16@2 | +1.9 | [+0.7, +3.2] | 32 / 9 | 0.000431 (0.00302) | 0.0021 (0.0147) |
| pe_core_b16@1 | pe_core_b16@2 | +1.1 | [-1.2, +3.4] | 77 / 64 | 0.312 (0.624) | 0.399 (0.798) |

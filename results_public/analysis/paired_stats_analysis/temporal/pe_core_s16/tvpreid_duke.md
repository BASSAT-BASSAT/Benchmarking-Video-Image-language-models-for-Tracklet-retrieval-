# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_s16@ordered8 (R1 5.89, 5.7 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@protocol * | 7.46 | 4.808 | +1.6 [+0.3, +2.8] | +1.6 [+0.1, +3.1] | +1.8 [+0.6, +3.0] | 40 / 21 | 0.0204 (0.102) | 0.055 (0.275) | +0.06 | 1.90 [1.10, 3.40] | +0.3 | equivalent |
| pe_core_s16@reversed8 * | 5.89 | 5.742 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 5.89 | 5.562 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@repeat8 * | 5.72 | 6.139 | -0.2 [-1.7, +1.4] | -0.2 [-2.1, +1.7] | -1.4 [-3.2, +0.4] | 44 / 46 | 0.916 (1) | 0.93 (1) | -0.01 | 0.96 [0.62, 1.48] | -1.7 | equivalent |
| pe_core_s16@single * | 5.72 | 5.912 | -0.2 [-1.7, +1.4] | -0.2 [-2.1, +1.7] | -1.4 [-3.2, +0.4] | 44 / 46 | 0.916 (1) | 0.93 (1) | -0.01 | 0.96 [0.62, 1.48] | -1.7 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@protocol, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@protocol | pe_core_s16@ordered8 | +1.6 | [+0.1, +3.1] | 40 / 21 | 0.0204 (0.204) | 0.055 (0.55) |
| pe_core_s16@protocol | pe_core_s16@reversed8 | +1.6 | [+0.1, +3.1] | 40 / 21 | 0.0204 (0.204) | 0.055 (0.55) |
| pe_core_s16@protocol | pe_core_s16@shuffled8 | +1.6 | [+0.1, +3.1] | 40 / 21 | 0.0204 (0.204) | 0.055 (0.55) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +1.7 | [-0.2, +3.6] | 57 / 36 | 0.0375 (0.263) | 0.0846 (0.592) |
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +0.2 | [-1.7, +2.1] | 46 / 44 | 0.916 (1) | 0.93 (1) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +0.2 | [-1.7, +2.1] | 46 / 44 | 0.916 (1) | 0.93 (1) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +0.2 | [-1.7, +2.1] | 46 / 44 | 0.916 (1) | 0.93 (1) |

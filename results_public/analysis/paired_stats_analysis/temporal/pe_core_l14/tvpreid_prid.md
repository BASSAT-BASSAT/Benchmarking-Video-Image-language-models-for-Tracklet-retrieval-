# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 34.86, 22.076 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@protocol * | 36.27 | 30.494 | +1.4 [-2.1, +4.9] | +1.4 [-2.5, +5.3] | +0.4 [-1.8, +2.6] | 15 / 11 | 0.557 (1) | 0.605 (1) | +0.03 | 1.36 [0.59, 3.28] | -1.8 | equivalent |
| pe_core_l14@reversed8 * | 34.86 | 21.174 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 34.86 | 21.964 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@repeat8 * | 34.15 | 23.765 | -0.7 [-4.9, +3.5] | -0.7 [-6.3, +4.9] | -1.9 [-5.9, +2.1] | 19 / 21 | 0.875 (1) | 0.899 (1) | -0.01 | 0.90 [0.46, 1.77] | -5.3 | not shown |
| pe_core_l14@single * | 34.15 | 240.597 | -0.7 [-4.9, +3.5] | -0.7 [-6.3, +4.9] | -1.9 [-5.9, +2.1] | 19 / 21 | 0.875 (1) | 0.899 (1) | -0.01 | 0.90 [0.46, 1.77] | -5.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@protocol, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@protocol | pe_core_l14@ordered8 | +1.4 | [-2.5, +5.3] | 15 / 11 | 0.557 (1) | 0.605 (1) |
| pe_core_l14@protocol | pe_core_l14@reversed8 | +1.4 | [-2.5, +5.3] | 15 / 11 | 0.557 (1) | 0.605 (1) |
| pe_core_l14@protocol | pe_core_l14@shuffled8 | +1.4 | [-2.5, +5.3] | 15 / 11 | 0.557 (1) | 0.605 (1) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +2.1 | [-3.2, +7.4] | 22 / 16 | 0.418 (1) | 0.504 (1) |
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +0.7 | [-4.9, +6.3] | 21 / 19 | 0.875 (1) | 0.899 (1) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +0.7 | [-4.9, +6.3] | 21 / 19 | 0.875 (1) | 0.899 (1) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +0.7 | [-4.9, +6.3] | 21 / 19 | 0.875 (1) | 0.899 (1) |

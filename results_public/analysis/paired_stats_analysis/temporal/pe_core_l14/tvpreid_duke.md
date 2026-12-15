# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:28+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 16.58, 21.265 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@reversed8 * | 16.58 | 21.29 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 16.58 | 21.324 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@protocol * | 16.17 | 21.403 | -0.4 [-1.8, +1.0] | -0.4 [-2.0, +1.2] | +0.5 [-0.7, +1.7] | 34 / 39 | 0.64 (1) | 0.69 (1) | -0.01 | 0.87 [0.53, 1.42] | -1.7 | equivalent |
| pe_core_l14@repeat8 | 11.86 | 21.993 | -4.7 [-6.6, -2.9] | -4.7 [-6.9, -2.6] | -4.6 [-6.5, -2.7] | 37 / 94 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.14 | 0.39 [0.26, 0.58] | -6.5 | not shown |
| pe_core_l14@single | 11.86 | 22.321 | -4.7 [-6.6, -2.9] | -4.7 [-6.9, -2.6] | -4.6 [-6.5, -2.7] | 37 / 94 | <1e-4 (<1e-4) | <1e-4 (0.0005) | -0.14 | 0.39 [0.26, 0.58] | -6.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@protocol | +0.4 | [-1.2, +2.0] | 39 / 34 | 0.64 (1) | 0.69 (1) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +4.7 | [+2.6, +6.9] | 94 / 37 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@protocol | +0.4 | [-1.2, +2.0] | 39 / 34 | 0.64 (1) | 0.69 (1) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +4.7 | [+2.6, +6.9] | 94 / 37 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_l14@shuffled8 | pe_core_l14@protocol | +0.4 | [-1.2, +2.0] | 39 / 34 | 0.64 (1) | 0.69 (1) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +4.7 | [+2.6, +6.9] | 94 / 37 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +4.3 | [+2.1, +6.6] | 94 / 42 | <1e-4 (<1e-4) | 0.0002 (0.0014) |

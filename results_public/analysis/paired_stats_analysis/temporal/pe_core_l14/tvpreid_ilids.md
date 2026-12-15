# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_l14@ordered8 (R1 20.00, 21.767 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_l14@protocol * | 21.33 | 36.073 | +1.3 [-4.0, +6.7] | +1.3 [-5.3, +8.7] | +1.4 [-2.8, +6.1] | 10 / 8 | 0.815 (1) | 0.855 (1) | +0.03 | 1.25 [0.44, 3.64] | -4.7 | non-inferior |
| pe_core_l14@reversed8 * | 20.00 | 23.066 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@shuffled8 * | 20.00 | 22.697 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_l14@repeat8 * | 16.00 | 25.761 | -4.0 [-9.3, +1.3] | -4.0 [-10.7, +2.7] | -3.5 [-8.2, +1.3] | 6 / 12 | 0.238 (1) | 0.334 (1) | -0.10 | 0.50 [0.15, 1.44] | -10.0 | not shown |
| pe_core_l14@single * | 16.00 | 408.52 | -4.0 [-9.3, +1.3] | -4.0 [-10.7, +2.7] | -3.5 [-8.2, +1.3] | 6 / 12 | 0.238 (1) | 0.334 (1) | -0.10 | 0.50 [0.15, 1.44] | -10.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_l14@ordered8, pe_core_l14@protocol, pe_core_l14@reversed8, pe_core_l14@shuffled8, pe_core_l14@repeat8, pe_core_l14@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_l14@protocol | pe_core_l14@ordered8 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |
| pe_core_l14@protocol | pe_core_l14@reversed8 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |
| pe_core_l14@protocol | pe_core_l14@shuffled8 | +1.3 | [-5.3, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |
| pe_core_l14@protocol | pe_core_l14@repeat8 | +5.3 | [-0.7, +11.3] | 12 / 4 | 0.0768 (0.768) | 0.133 (1) |
| pe_core_l14@ordered8 | pe_core_l14@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@ordered8 | pe_core_l14@repeat8 | +4.0 | [-2.7, +10.7] | 12 / 6 | 0.238 (1) | 0.334 (1) |
| pe_core_l14@reversed8 | pe_core_l14@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_l14@reversed8 | pe_core_l14@repeat8 | +4.0 | [-2.7, +10.7] | 12 / 6 | 0.238 (1) | 0.334 (1) |
| pe_core_l14@shuffled8 | pe_core_l14@repeat8 | +4.0 | [-2.7, +10.7] | 12 / 6 | 0.238 (1) | 0.334 (1) |

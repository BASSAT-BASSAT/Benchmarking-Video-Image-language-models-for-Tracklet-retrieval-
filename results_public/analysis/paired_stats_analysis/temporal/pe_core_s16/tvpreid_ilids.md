# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T10:24:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_s16@ordered8 (R1 15.33, 5.988 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@reversed8 * | 15.33 | 5.929 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 15.33 | 5.875 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@protocol * | 14.00 | 18.122 | -1.3 [-4.0, +1.3] | -1.3 [-4.7, +1.3] | -0.5 [-2.9, +1.6] | 1 / 3 | 0.625 (1) | 0.751 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.0 | equivalent |
| pe_core_s16@repeat8 * | 12.00 | 7.777 | -3.3 [-6.7, -0.7] | -3.3 [-6.7, -0.7] | -4.1 [-7.0, -1.5] | 0 / 5 | 0.0625 (0.312) | 0.0621 (0.31) | -0.10 | 0.09 [0.00, 1.09] | -6.0 | not shown |
| pe_core_s16@single * | 12.00 | 242.903 | -3.3 [-6.7, -0.7] | -3.3 [-6.7, -0.7] | -4.1 [-7.0, -1.5] | 0 / 5 | 0.0625 (0.312) | 0.0621 (0.31) | -0.10 | 0.09 [0.00, 1.09] | -6.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@protocol, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@protocol | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.751 (1) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +3.3 | [+0.7, +6.7] | 5 / 0 | 0.0625 (0.625) | 0.0621 (0.621) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@reversed8 | pe_core_s16@protocol | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.751 (1) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +3.3 | [+0.7, +6.7] | 5 / 0 | 0.0625 (0.625) | 0.0621 (0.621) |
| pe_core_s16@shuffled8 | pe_core_s16@protocol | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.751 (1) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +3.3 | [+0.7, +6.7] | 5 / 0 | 0.0625 (0.625) | 0.0621 (0.621) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +2.0 | [-0.7, +5.3] | 4 / 1 | 0.375 (1) | 0.373 (1) |

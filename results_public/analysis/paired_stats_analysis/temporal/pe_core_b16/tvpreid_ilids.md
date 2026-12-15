# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:16+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16@ordered8 (R1 23.33, 3.723 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@reversed8 * | 23.33 | 3.461 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@shuffled8 * | 23.33 | 3.584 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16@protocol * | 19.33 | 16.45 | -4.0 [-8.7, +0.7] | -4.0 [-10.7, +2.0] | -1.7 [-6.0, +2.4] | 4 / 10 | 0.18 (0.539) | 0.323 (0.97) | -0.10 | 0.40 [0.09, 1.39] | -9.3 | not shown |
| pe_core_b16@repeat8 | 14.00 | 5.608 | -9.3 [-14.7, -4.0] | -9.3 [-16.0, -3.3] | -6.6 [-11.3, -2.2] | 2 / 16 | 0.00131 (0.00656) | 0.0067 (0.0335) | -0.24 | 0.12 [0.01, 0.53] | -14.7 | not shown |
| pe_core_b16@single | 14.00 | 220.509 | -9.3 [-14.7, -4.0] | -9.3 [-16.0, -3.3] | -6.6 [-11.3, -2.2] | 2 / 16 | 0.00131 (0.00656) | 0.0067 (0.0335) | -0.24 | 0.12 [0.01, 0.53] | -14.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@ordered8, pe_core_b16@reversed8, pe_core_b16@shuffled8, pe_core_b16@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@ordered8 | pe_core_b16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@ordered8 | pe_core_b16@protocol | +4.0 | [-2.0, +10.7] | 10 / 4 | 0.18 (1) | 0.323 (1) |
| pe_core_b16@ordered8 | pe_core_b16@repeat8 | +9.3 | [+3.3, +16.0] | 16 / 2 | 0.00131 (0.0131) | 0.0067 (0.067) |
| pe_core_b16@reversed8 | pe_core_b16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16@reversed8 | pe_core_b16@protocol | +4.0 | [-2.0, +10.7] | 10 / 4 | 0.18 (1) | 0.323 (1) |
| pe_core_b16@reversed8 | pe_core_b16@repeat8 | +9.3 | [+3.3, +16.0] | 16 / 2 | 0.00131 (0.0131) | 0.0067 (0.067) |
| pe_core_b16@shuffled8 | pe_core_b16@protocol | +4.0 | [-2.0, +10.7] | 10 / 4 | 0.18 (1) | 0.323 (1) |
| pe_core_b16@shuffled8 | pe_core_b16@repeat8 | +9.3 | [+3.3, +16.0] | 16 / 2 | 0.00131 (0.0131) | 0.0067 (0.067) |
| pe_core_b16@protocol | pe_core_b16@repeat8 | +5.3 | [-1.3, +12.7] | 14 / 6 | 0.115 (0.807) | 0.201 (1) |

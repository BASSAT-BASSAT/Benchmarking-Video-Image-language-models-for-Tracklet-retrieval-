# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16_ft@ordered8 (R1 40.00, 2.999 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@reversed8 * | 40.00 | 3.059 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@shuffled8 * | 40.00 | 3.06 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_b16_ft@protocol * | 39.33 | 5.397 | -0.7 [-5.3, +3.3] | -0.7 [-6.0, +4.7] | -0.6 [-4.0, +2.9] | 5 / 6 | 1 (1) | 1 (1) | -0.01 | 0.83 [0.20, 3.28] | -4.7 | equivalent |
| pe_core_b16_ft@repeat8 | 24.00 | 5.377 | -16.0 [-23.3, -8.0] | -16.0 [-25.3, -6.7] | -11.5 [-18.6, -4.7] | 7 / 31 | 0.000116 (0.000581) | 0.0023 (0.0115) | -0.35 | 0.23 [0.08, 0.52] | -24.0 | not shown |
| pe_core_b16_ft@single | 24.00 | 31.488 | -16.0 [-23.3, -8.0] | -16.0 [-25.3, -6.7] | -11.5 [-18.6, -4.7] | 7 / 31 | 0.000116 (0.000581) | 0.0023 (0.0115) | -0.35 | 0.23 [0.08, 0.52] | -24.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@ordered8, pe_core_b16_ft@reversed8, pe_core_b16_ft@shuffled8, pe_core_b16_ft@protocol

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@protocol | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16_ft@ordered8 | pe_core_b16_ft@repeat8 | +16.0 | [+6.7, +25.3] | 31 / 7 | 0.000116 (0.00116) | 0.0023 (0.023) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@protocol | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16_ft@reversed8 | pe_core_b16_ft@repeat8 | +16.0 | [+6.7, +25.3] | 31 / 7 | 0.000116 (0.00116) | 0.0023 (0.023) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@protocol | +0.7 | [-4.7, +6.0] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_b16_ft@shuffled8 | pe_core_b16_ft@repeat8 | +16.0 | [+6.7, +25.3] | 31 / 7 | 0.000116 (0.00116) | 0.0023 (0.023) |
| pe_core_b16_ft@protocol | pe_core_b16_ft@repeat8 | +15.3 | [+6.7, +24.7] | 29 / 6 | 0.000117 (0.00116) | 0.0027 (0.023) |

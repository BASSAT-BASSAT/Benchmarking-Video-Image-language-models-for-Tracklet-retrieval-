# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_budget, protocol shawaf-protocol-1.0, generated 2026-12-15T10:26:37+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_b16@16 (R1 19.33, 16.45 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 4 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@8 * | 23.33 | 3.57 | +4.0 [-0.7, +8.7] | +4.0 [-2.0, +10.7] | +1.7 [-2.4, +6.0] | 10 / 4 | 0.18 (0.539) | 0.323 (0.97) | +0.10 | 2.50 [0.72, 10.92] | -1.3 | non-inferior |
| pe_core_b16@4 * | 20.67 | 3.859 | +1.3 [-4.0, +6.7] | +1.3 [-6.0, +8.7] | +0.3 [-4.9, +5.3] | 10 / 8 | 0.815 (1) | 0.855 (1) | +0.03 | 1.25 [0.44, 3.64] | -4.7 | non-inferior |
| pe_core_b16@2 * | 18.00 | 3.938 | -1.3 [-8.0, +4.7] | -1.3 [-9.3, +6.7] | -2.4 [-8.5, +3.6] | 11 / 13 | 0.839 (1) | 0.871 (1) | -0.03 | 0.85 [0.34, 2.05] | -8.0 | not shown |
| pe_core_b16@1 * | 12.00 | 5.554 | -7.3 [-13.3, -1.3] | -7.3 [-14.7, -0.7] | -6.8 [-12.4, -1.6] | 5 / 16 | 0.0266 (0.106) | 0.0814 (0.326) | -0.20 | 0.31 [0.09, 0.89] | -13.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@16, pe_core_b16@8, pe_core_b16@4, pe_core_b16@2, pe_core_b16@1

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@8 | pe_core_b16@4 | +2.7 | [-1.3, +7.3] | 6 / 2 | 0.289 (0.898) | 0.406 (1) |
| pe_core_b16@8 | pe_core_b16@16 | +4.0 | [-2.0, +10.7] | 10 / 4 | 0.18 (0.898) | 0.323 (1) |
| pe_core_b16@8 | pe_core_b16@2 | +5.3 | [+0.0, +11.3] | 11 / 3 | 0.0574 (0.402) | 0.115 (0.806) |
| pe_core_b16@8 | pe_core_b16@1 | +11.3 | [+4.7, +19.3] | 19 / 2 | 0.000221 (0.00221) | 0.0048 (0.048) |
| pe_core_b16@4 | pe_core_b16@16 | +1.3 | [-6.0, +8.7] | 10 / 8 | 0.815 (1) | 0.855 (1) |
| pe_core_b16@4 | pe_core_b16@2 | +2.7 | [-0.7, +6.7] | 5 / 1 | 0.219 (0.898) | 0.309 (1) |
| pe_core_b16@4 | pe_core_b16@1 | +8.7 | [+1.3, +16.7] | 18 / 5 | 0.0106 (0.0956) | 0.0512 (0.461) |
| pe_core_b16@16 | pe_core_b16@2 | +1.3 | [-6.7, +9.3] | 13 / 11 | 0.839 (1) | 0.871 (1) |
| pe_core_b16@16 | pe_core_b16@1 | +7.3 | [+0.7, +14.7] | 16 / 5 | 0.0266 (0.213) | 0.0814 (0.651) |
| pe_core_b16@2 | pe_core_b16@1 | +6.0 | [-2.0, +14.0] | 17 / 8 | 0.108 (0.647) | 0.206 (1) |

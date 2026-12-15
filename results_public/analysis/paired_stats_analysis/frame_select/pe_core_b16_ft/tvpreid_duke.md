# Paired statistics: tvpreid:duke

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:33:24+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference pe_core_b16_ft@uniform_8 (R1 35.32, 3.693 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_16 * | 37.65 | 2.624 | +2.3 [+0.5, +4.1] | +2.3 [+0.3, +4.3] | +1.7 [+0.3, +3.1] | 76 / 48 | 0.015 (0.105) | 0.0349 (0.244) | +0.05 | 1.58 [1.09, 2.32] | +0.6 | equivalent |
| pe_core_b16_ft@quality_16 * | 37.06 | 3.9 | +1.7 [-0.3, +3.8] | +1.7 [-0.7, +4.2] | +0.8 [-1.0, +2.5] | 92 / 71 | 0.117 (0.401) | 0.184 (0.664) | +0.04 | 1.30 [0.94, 1.79] | -0.3 | equivalent |
| pe_core_b16_ft@diverse_16 * | 36.98 | 3.645 | +1.7 [-0.2, +3.6] | +1.7 [-0.6, +3.9] | +1.2 [-0.3, +2.6] | 77 / 57 | 0.1 (0.401) | 0.166 (0.664) | +0.03 | 1.35 [0.95, 1.94] | -0.2 | equivalent |
| pe_core_b16_ft@quality_8 * | 35.57 | 3.932 | +0.2 [-1.8, +2.2] | +0.2 [-2.2, +2.7] | -0.3 [-2.0, +1.4] | 81 / 78 | 0.874 (1) | 0.896 (1) | +0.01 | 1.04 [0.75, 1.44] | -1.8 | equivalent |
| pe_core_b16_ft@diverse_8 * | 34.66 | 4.013 | -0.7 [-2.7, +1.3] | -0.7 [-3.0, +1.7] | -1.2 [-2.7, +0.4] | 70 / 78 | 0.565 (1) | 0.629 (1) | -0.01 | 0.90 [0.64, 1.26] | -2.7 | equivalent |
| pe_core_b16_ft@uniform_4 * | 33.00 | 3.456 | -2.3 [-4.6, -0.2] | -2.3 [-5.1, +0.2] | -3.6 [-5.5, -1.8] | 78 / 106 | 0.0462 (0.277) | 0.103 (0.617) | -0.05 | 0.74 [0.54, 1.00] | -4.6 | equivalent |
| pe_core_b16_ft@quality_4 * | 32.92 | 3.38 | -2.4 [-4.7, -0.2] | -2.4 [-5.2, +0.4] | -3.3 [-5.4, -1.2] | 86 / 115 | 0.048 (0.277) | 0.113 (0.617) | -0.05 | 0.75 [0.56, 1.00] | -4.8 | equivalent |
| pe_core_b16_ft@diverse_4 * | 31.09 | 2.992 | -4.2 [-6.6, -1.8] | -4.2 [-7.2, -1.3] | -5.3 [-7.5, -3.3] | 86 / 137 | 0.000776 (0.00621) | 0.0066 (0.0528) | -0.09 | 0.63 [0.47, 0.83] | -6.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16_ft@uniform_8, pe_core_b16_ft@uniform_16, pe_core_b16_ft@quality_16, pe_core_b16_ft@diverse_16, pe_core_b16_ft@quality_8, pe_core_b16_ft@diverse_8, pe_core_b16_ft@uniform_4, pe_core_b16_ft@quality_4, pe_core_b16_ft@diverse_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_16 | +0.6 | [-1.6, +2.7] | 67 / 60 | 0.595 (1) | 0.652 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@diverse_16 | +0.7 | [-1.5, +2.8] | 68 / 60 | 0.536 (1) | 0.603 (1) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@quality_8 | +2.1 | [-0.2, +4.4] | 84 / 59 | 0.0444 (0.399) | 0.0912 (0.821) |
| pe_core_b16_ft@uniform_16 | pe_core_b16_ft@uniform_8 | +2.3 | [+0.3, +4.3] | 76 / 48 | 0.015 (0.15) | 0.0349 (0.349) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@diverse_16 | +0.1 | [-2.4, +2.6] | 78 / 77 | 1 (1) | 1 (1) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@quality_8 | +1.5 | [-0.2, +3.2] | 52 / 34 | 0.0662 (0.529) | 0.104 (0.83) |
| pe_core_b16_ft@quality_16 | pe_core_b16_ft@uniform_8 | +1.7 | [-0.7, +4.2] | 92 / 71 | 0.117 (0.703) | 0.184 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@quality_8 | +1.4 | [-1.1, +4.0] | 89 / 72 | 0.207 (1) | 0.301 (1) |
| pe_core_b16_ft@diverse_16 | pe_core_b16_ft@uniform_8 | +1.7 | [-0.6, +3.9] | 77 / 57 | 0.1 (0.703) | 0.166 (1) |
| pe_core_b16_ft@quality_8 | pe_core_b16_ft@uniform_8 | +0.2 | [-2.2, +2.7] | 81 / 78 | 0.874 (1) | 0.896 (1) |

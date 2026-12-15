# Paired statistics: tvpreid:ilids

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T10:31:10+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 15.33, 4.867 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 * | 14.00 | 18.122 | -1.3 [-4.0, +1.3] | -1.3 [-4.7, +1.3] | -0.5 [-2.9, +1.6] | 1 / 3 | 0.625 (1) | 0.751 (1) | -0.04 | 0.33 [0.01, 4.15] | -4.0 | equivalent |
| pe_core_s16@diverse_16 * | 13.33 | 6.631 | -2.0 [-4.7, +0.0] | -2.0 [-5.3, +0.0] | -1.1 [-3.5, +0.8] | 0 / 3 | 0.25 (1) | 0.501 (1) | -0.06 | 0.14 [0.00, 2.42] | -4.7 | equivalent |
| pe_core_s16@diverse_8 * | 12.67 | 5.113 | -2.7 [-6.0, +0.0] | -2.7 [-6.0, +0.0] | -1.4 [-3.8, +0.5] | 1 / 5 | 0.219 (1) | 0.257 (1) | -0.08 | 0.20 [0.00, 1.79] | -5.3 | not shown |
| pe_core_s16@quality_4 * | 12.67 | 5.284 | -2.7 [-7.3, +2.0] | -2.7 [-8.7, +2.7] | -2.2 [-6.5, +1.9] | 4 / 8 | 0.388 (1) | 0.522 (1) | -0.08 | 0.50 [0.11, 1.87] | -8.0 | not shown |
| pe_core_s16@uniform_4 * | 12.00 | 5.816 | -3.3 [-8.7, +1.3] | -3.3 [-10.0, +2.7] | -3.3 [-7.9, +0.8] | 5 / 10 | 0.302 (1) | 0.418 (1) | -0.10 | 0.50 [0.13, 1.61] | -8.7 | not shown |
| pe_core_s16@diverse_4 * | 11.33 | 5.396 | -4.0 [-8.7, +0.7] | -4.0 [-10.0, +1.3] | -2.9 [-6.7, +0.6] | 3 / 9 | 0.146 (0.876) | 0.238 (1) | -0.12 | 0.33 [0.06, 1.34] | -8.7 | not shown |
| pe_core_s16@quality_16 * | 11.33 | 5.255 | -4.0 [-8.0, -0.7] | -4.0 [-8.7, +0.0] | -3.2 [-6.4, -0.4] | 1 / 7 | 0.0703 (0.492) | 0.152 (1) | -0.12 | 0.14 [0.00, 1.11] | -8.0 | not shown |
| pe_core_s16@quality_8 * | 10.67 | 5.154 | -4.7 [-8.7, -0.7] | -4.7 [-10.0, +0.0] | -3.9 [-7.9, -0.6] | 1 / 8 | 0.0391 (0.312) | 0.126 (1) | -0.14 | 0.12 [0.00, 0.93] | -9.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@uniform_16, pe_core_s16@diverse_16, pe_core_s16@diverse_8, pe_core_s16@quality_4, pe_core_s16@uniform_4, pe_core_s16@diverse_4, pe_core_s16@quality_16, pe_core_s16@quality_8

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@uniform_8 | pe_core_s16@uniform_16 | +1.3 | [-1.3, +4.7] | 3 / 1 | 0.625 (1) | 0.751 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_16 | +2.0 | [+0.0, +5.3] | 3 / 0 | 0.25 (1) | 0.501 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_8 | +2.7 | [+0.0, +6.0] | 5 / 1 | 0.219 (1) | 0.257 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@quality_4 | +2.7 | [-2.7, +8.7] | 8 / 4 | 0.388 (1) | 0.522 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_16 | +0.7 | [+0.0, +2.0] | 1 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_8 | +1.3 | [-1.3, +4.0] | 3 / 1 | 0.625 (1) | 0.625 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_4 | +1.3 | [-4.7, +7.3] | 7 / 5 | 0.774 (1) | 0.827 (1) |
| pe_core_s16@diverse_16 | pe_core_s16@diverse_8 | +0.7 | [-1.3, +2.7] | 2 / 1 | 1 (1) | 1 (1) |
| pe_core_s16@diverse_16 | pe_core_s16@quality_4 | +0.7 | [-4.7, +6.7] | 6 / 5 | 1 (1) | 1 (1) |
| pe_core_s16@diverse_8 | pe_core_s16@quality_4 | +0.0 | [-4.7, +4.7] | 4 / 4 | 1 (1) | 1 (1) |

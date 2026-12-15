# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/frame_select, protocol shawaf-protocol-1.0, generated 2026-12-15T12:34:04+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_s16@uniform_8 (R1 15.49, 4.875 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 8 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@uniform_16 * | 15.49 | 12.057 | +0.0 [-2.5, +2.5] | +0.0 [-3.2, +3.2] | -0.2 [-2.2, +1.8] | 7 / 7 | 1 (1) | 1 (1) | +0.00 | 1.00 [0.30, 3.34] | -2.5 | equivalent |
| pe_core_s16@diverse_8 * | 14.79 | 6.622 | -0.7 [-2.8, +1.4] | -0.7 [-3.5, +1.8] | -0.7 [-2.5, +1.0] | 4 / 6 | 0.754 (1) | 0.798 (1) | -0.02 | 0.67 [0.14, 2.81] | -2.8 | equivalent |
| pe_core_s16@uniform_4 * | 14.79 | 5.038 | -0.7 [-3.9, +2.5] | -0.7 [-4.6, +3.2] | -1.6 [-4.5, +1.1] | 9 / 11 | 0.824 (1) | 0.865 (1) | -0.02 | 0.82 [0.30, 2.17] | -3.9 | equivalent |
| pe_core_s16@quality_8 * | 14.44 | 4.949 | -1.1 [-4.2, +2.1] | -1.1 [-4.9, +3.2] | -2.2 [-5.0, +0.6] | 9 / 12 | 0.664 (1) | 0.739 (1) | -0.03 | 0.75 [0.28, 1.94] | -4.2 | equivalent |
| pe_core_s16@diverse_16 * | 13.73 | 4.785 | -1.8 [-4.6, +1.1] | -1.8 [-5.6, +1.8] | -1.0 [-3.1, +1.0] | 6 / 11 | 0.332 (1) | 0.446 (1) | -0.05 | 0.55 [0.17, 1.61] | -4.9 | equivalent |
| pe_core_s16@quality_16 * | 13.73 | 5.379 | -1.8 [-4.6, +1.1] | -1.8 [-5.6, +2.1] | -1.7 [-4.7, +1.1] | 7 / 12 | 0.359 (1) | 0.501 (1) | -0.05 | 0.58 [0.19, 1.61] | -4.9 | equivalent |
| pe_core_s16@diverse_4 * | 11.97 | 5.333 | -3.5 [-7.0, +0.0] | -3.5 [-8.5, +1.1] | -3.6 [-6.8, -0.5] | 9 / 19 | 0.0872 (0.61) | 0.188 (1) | -0.10 | 0.47 [0.19, 1.10] | -7.4 | not shown |
| pe_core_s16@quality_4 * | 11.97 | 5.254 | -3.5 [-6.3, -1.1] | -3.5 [-7.0, -0.4] | -3.8 [-6.7, -1.1] | 3 / 13 | 0.0213 (0.17) | 0.0768 (0.614) | -0.10 | 0.23 [0.04, 0.84] | -6.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@uniform_8, pe_core_s16@uniform_16, pe_core_s16@diverse_8, pe_core_s16@uniform_4, pe_core_s16@quality_8, pe_core_s16@diverse_16, pe_core_s16@quality_16, pe_core_s16@diverse_4, pe_core_s16@quality_4

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@uniform_8 | pe_core_s16@uniform_16 | +0.0 | [-3.2, +3.2] | 7 / 7 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@diverse_8 | +0.7 | [-1.8, +3.5] | 6 / 4 | 0.754 (1) | 0.798 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@uniform_4 | +0.7 | [-3.2, +4.6] | 11 / 9 | 0.824 (1) | 0.865 (1) |
| pe_core_s16@uniform_8 | pe_core_s16@quality_8 | +1.1 | [-3.2, +4.9] | 12 / 9 | 0.664 (1) | 0.739 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@diverse_8 | +0.7 | [-2.1, +3.9] | 8 / 6 | 0.791 (1) | 0.822 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@uniform_4 | +0.7 | [-3.2, +4.6] | 12 / 10 | 0.832 (1) | 0.864 (1) |
| pe_core_s16@uniform_16 | pe_core_s16@quality_8 | +1.1 | [-1.4, +3.9] | 8 / 5 | 0.581 (1) | 0.618 (1) |
| pe_core_s16@diverse_8 | pe_core_s16@uniform_4 | +0.0 | [-3.9, +3.9] | 10 / 10 | 1 (1) | 1 (1) |
| pe_core_s16@diverse_8 | pe_core_s16@quality_8 | +0.4 | [-3.2, +3.5] | 9 / 8 | 1 (1) | 1 (1) |
| pe_core_s16@uniform_4 | pe_core_s16@quality_8 | +0.4 | [-3.9, +4.2] | 10 / 9 | 1 (1) | 1 (1) |

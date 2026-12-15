# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:47+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference pe_core_b16@protocol (R1 34.51, 9.782 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 1 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_b16@native_fit * | 33.45 | 3.284 | -1.1 [-2.8, +0.4] | -1.1 [-2.8, +0.4] | -1.0 [-2.2, +0.2] | 1 / 4 | 0.375 (0.375) | 0.367 (0.367) | -0.02 | 0.25 [0.01, 2.53] | -2.5 | equivalent |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_b16@protocol, pe_core_b16@native_fit

Pairwise among the top 2 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_b16@protocol | pe_core_b16@native_fit | +1.1 | [-0.4, +2.8] | 4 / 1 | 0.375 (0.375) | 0.367 (0.367) |

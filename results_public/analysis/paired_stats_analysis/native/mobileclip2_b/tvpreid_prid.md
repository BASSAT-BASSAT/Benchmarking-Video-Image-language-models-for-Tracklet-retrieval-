# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:29+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference mobileclip2_b@protocol (R1 25.35, 6.653 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 1 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@native_fit | 14.79 | 3.474 | -10.6 [-15.1, -6.0] | -10.6 [-16.2, -4.9] | -12.6 [-17.8, -7.5] | 8 / 38 | <1e-4 (<1e-4) | 0.0005 (0.0005) | -0.27 | 0.21 [0.08, 0.46] | -15.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@protocol

Pairwise among the top 2 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | mobileclip2_b@native_fit | +10.6 | [+4.9, +16.2] | 38 / 8 | <1e-4 (<1e-4) | 0.0005 (0.0005) |

# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:45+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference mobileclip2_b@protocol (R1 21.80, 4.374 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 1 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| mobileclip2_b@native_fit | 12.50 | 2.875 | -9.3 [-12.8, -5.8] | -10.0 [-12.9, -7.3] | 5 / 37 | <1e-4 (<1e-4) | -0.25 | 0.14 [0.04, 0.34] | -12.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): mobileclip2_b@protocol

Pairwise among the top 2 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| mobileclip2_b@protocol | mobileclip2_b@native_fit | +9.3 | - | 37 / 5 | <1e-4 (<1e-4) | - (-) |

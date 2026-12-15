# Paired statistics: groot:combined

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T10:32:43+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### groot:combined - tracklet level - captions `default` - reference languagebind@protocol (R1 21.51, 37.526 ms/frame)

n = 344 queries. Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: exact McNemar; Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (query bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dmAP [CI query] | model-only / ref-only | McNemar p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@native_clip * | 20.64 | 25.335 | -0.9 [-3.5, +1.7] | -1.1 [-3.1, +0.8] | 10 / 13 | 0.678 (0.678) | -0.02 | 0.77 [0.30, 1.90] | -3.2 | equivalent |
| languagebind@native_clip_native_fit | 15.70 | 24.778 | -5.8 [-9.6, -2.0] | -7.1 [-10.2, -3.9] | 13 / 33 | 0.00453 (0.00907) | -0.15 | 0.39 [0.19, 0.77] | -9.0 | not shown |
| languagebind@native_fit | 14.24 | 37.489 | -7.3 [-11.0, -3.5] | -8.4 [-11.3, -5.5] | 11 / 36 | 0.000346 (0.00104) | -0.19 | 0.31 [0.14, 0.61] | -10.5 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@protocol, languagebind@native_clip

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI  | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@protocol | languagebind@native_clip | +0.9 | - | 13 / 10 | 0.678 (0.849) | - (-) |
| languagebind@protocol | languagebind@native_clip_native_fit | +5.8 | - | 33 / 13 | 0.00453 (0.0181) | - (-) |
| languagebind@protocol | languagebind@native_fit | +7.3 | - | 36 / 11 | 0.000346 (0.00208) | - (-) |
| languagebind@native_clip | languagebind@native_clip_native_fit | +4.9 | - | 29 / 12 | 0.0115 (0.0345) | - (-) |
| languagebind@native_clip | languagebind@native_fit | +6.4 | - | 34 / 12 | 0.00164 (0.00821) | - (-) |
| languagebind@native_clip_native_fit | languagebind@native_fit | +1.5 | - | 15 / 10 | 0.424 (0.849) | - (-) |

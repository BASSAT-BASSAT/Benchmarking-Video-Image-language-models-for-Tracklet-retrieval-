# Paired statistics: tvpreid:prid

Source /kaggle/working/_paired_view/native, protocol shawaf-protocol-1.0, generated 2026-12-15T12:35:27+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference languagebind@protocol (R1 19.72, 35.417 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 3 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| languagebind@native_clip * | 21.13 | 25.64 | +1.4 [-1.8, +4.6] | +1.4 [-2.1, +5.3] | +0.9 [-1.4, +3.2] | 12 / 8 | 0.503 (0.503) | 0.588 (0.588) | +0.03 | 1.50 [0.56, 4.23] | -1.8 | equivalent |
| languagebind@native_fit * | 14.44 | 36.816 | -5.3 [-9.2, -1.1] | -5.3 [-10.6, +0.0] | -7.8 [-12.2, -3.5] | 10 / 25 | 0.0167 (0.0333) | 0.0714 (0.143) | -0.14 | 0.40 [0.17, 0.86] | -9.9 | not shown |
| languagebind@native_clip_native_fit * | 12.68 | 24.902 | -7.0 [-11.6, -2.8] | -7.0 [-13.0, -1.1] | -10.0 [-14.8, -5.3] | 11 / 31 | 0.00289 (0.00866) | 0.0253 (0.0759) | -0.19 | 0.35 [0.16, 0.73] | -12.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): languagebind@protocol, languagebind@native_clip, languagebind@native_fit, languagebind@native_clip_native_fit

Pairwise among the top 4 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| languagebind@native_clip | languagebind@protocol | +1.4 | [-2.1, +5.3] | 12 / 8 | 0.503 (0.767) | 0.588 (1) |
| languagebind@native_clip | languagebind@native_fit | +6.7 | [+1.1, +12.7] | 30 / 11 | 0.00432 (0.0173) | 0.0353 (0.141) |
| languagebind@native_clip | languagebind@native_clip_native_fit | +8.5 | [+3.2, +14.4] | 32 / 8 | 0.000182 (0.00109) | 0.0059 (0.0354) |
| languagebind@protocol | languagebind@native_fit | +5.3 | [+0.0, +10.6] | 25 / 10 | 0.0167 (0.05) | 0.0714 (0.214) |
| languagebind@protocol | languagebind@native_clip_native_fit | +7.0 | [+1.1, +13.0] | 31 / 11 | 0.00289 (0.0144) | 0.0253 (0.126) |
| languagebind@native_fit | languagebind@native_clip_native_fit | +1.8 | [-2.5, +6.0] | 13 / 8 | 0.383 (0.767) | 0.503 (1) |

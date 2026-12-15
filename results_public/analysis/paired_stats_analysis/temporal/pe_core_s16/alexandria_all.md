# Paired statistics: alexandria:all

Source /kaggle/working/_paired_view/temporal, protocol shawaf-protocol-1.0, generated 2026-12-15T12:27:46+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### alexandria:all - tracklet level - captions `v2` - reference pe_core_s16@ordered8 (R1 66.67, 6.672 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@protocol * | 70.54 | 21.631 | +3.9 [-0.8, +8.5] | +3.9 [+0.0, +7.9] | +3.9 [+0.0, +7.9] | +1.8 [-0.4, +4.2] | 7 / 2 | 0.18 (0.539) | 0.119 (0.357) | 0.123 (0.368) | +0.08 | 3.50 [0.67, 34.53] | +0.8 | non-inferior |
| pe_core_s16@reversed8 * | 66.67 | 7.104 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 66.67 | 7.182 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@repeat8 * | 57.36 | 9.974 | -9.3 [-17.1, -1.6] | -9.3 [-16.0, -3.0] | -9.3 [-17.1, -1.6] | -8.3 [-12.6, -4.3] | 7 / 19 | 0.029 (0.145) | 0.0123 (0.0615) | 0.049 (0.245) | -0.19 | 0.37 [0.13, 0.92] | -14.9 | not shown |
| pe_core_s16@single * | 57.36 | 158.808 | -9.3 [-17.1, -1.6] | -9.3 [-16.0, -3.0] | -9.3 [-17.1, -1.6] | -8.3 [-12.6, -4.3] | 7 / 19 | 0.029 (0.145) | 0.0123 (0.0615) | 0.049 (0.245) | -0.19 | 0.37 [0.13, 0.92] | -14.9 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@protocol, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@protocol | pe_core_s16@ordered8 | +3.9 | [+0.0, +7.9] | 7 / 2 | 0.18 (1) | 0.119 (0.715) |
| pe_core_s16@protocol | pe_core_s16@reversed8 | +3.9 | [+0.0, +7.9] | 7 / 2 | 0.18 (1) | 0.119 (0.715) |
| pe_core_s16@protocol | pe_core_s16@shuffled8 | +3.9 | [+0.0, +7.9] | 7 / 2 | 0.18 (1) | 0.119 (0.715) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +13.2 | [+7.4, +19.4] | 20 / 3 | 0.000488 (0.00488) | 0.0002 (0.002) |
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +9.3 | [+3.0, +16.0] | 19 / 7 | 0.029 (0.261) | 0.0123 (0.111) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +9.3 | [+3.0, +16.0] | 19 / 7 | 0.029 (0.261) | 0.0123 (0.111) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +9.3 | [+3.0, +16.0] | 19 / 7 | 0.029 (0.261) | 0.0123 (0.111) |

### alexandria:all - person level - captions `v2` - reference pe_core_s16@ordered8 (R1 82.17, 6.672 ms/frame)

n = 129 queries; person clusters = 91 (person_id from data/alexandria/captions.csv (identity across clips)); clip clusters = 45 (track_id prefix before '/' (video clip)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 5 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dR1 [CI clip] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | sign-flip clip p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pe_core_s16@protocol * | 83.72 | 21.631 | +1.6 [-1.6, +4.7] | +1.6 [-1.5, +4.8] | +1.6 [-1.5, +4.6] | +0.2 [-1.5, +2.1] | 3 / 1 | 0.625 (1) | 0.618 (1) | 0.627 (1) | +0.04 | 3.00 [0.24, 157.49] | -0.8 | equivalent |
| pe_core_s16@reversed8 * | 82.17 | 7.104 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@shuffled8 * | 82.17 | 7.182 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) | 1 (1) | +0.00 | 1.00 | +0.0 | equivalent |
| pe_core_s16@repeat8 * | 70.54 | 9.974 | -11.6 [-18.6, -3.9] | -11.6 [-21.5, -3.0] | -11.6 [-19.5, -3.9] | -8.1 [-13.6, -3.1] | 5 / 20 | 0.00408 (0.0204) | 0.0203 (0.101) | 0.0115 (0.0575) | -0.28 | 0.25 [0.07, 0.69] | -19.8 | not shown |
| pe_core_s16@single * | 70.54 | 158.808 | -11.6 [-18.6, -3.9] | -11.6 [-21.5, -3.0] | -11.6 [-19.5, -3.9] | -8.1 [-13.6, -3.1] | 5 / 20 | 0.00408 (0.0204) | 0.0203 (0.101) | 0.0115 (0.0575) | -0.28 | 0.25 [0.07, 0.69] | -19.8 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): pe_core_s16@ordered8, pe_core_s16@protocol, pe_core_s16@reversed8, pe_core_s16@shuffled8, pe_core_s16@repeat8, pe_core_s16@single

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| pe_core_s16@protocol | pe_core_s16@ordered8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.618 (1) |
| pe_core_s16@protocol | pe_core_s16@reversed8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.618 (1) |
| pe_core_s16@protocol | pe_core_s16@shuffled8 | +1.6 | [-1.5, +4.8] | 3 / 1 | 0.625 (1) | 0.618 (1) |
| pe_core_s16@protocol | pe_core_s16@repeat8 | +13.2 | [+5.1, +22.5] | 19 / 2 | 0.000221 (0.00221) | 0.0019 (0.019) |
| pe_core_s16@ordered8 | pe_core_s16@reversed8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@ordered8 | pe_core_s16@repeat8 | +11.6 | [+3.0, +21.5] | 20 / 5 | 0.00408 (0.0367) | 0.0203 (0.183) |
| pe_core_s16@reversed8 | pe_core_s16@shuffled8 | +0.0 | [+0.0, +0.0] | 0 / 0 | 1 (1) | 1 (1) |
| pe_core_s16@reversed8 | pe_core_s16@repeat8 | +11.6 | [+3.0, +21.5] | 20 / 5 | 0.00408 (0.0367) | 0.0203 (0.183) |
| pe_core_s16@shuffled8 | pe_core_s16@repeat8 | +11.6 | [+3.0, +21.5] | 20 / 5 | 0.00408 (0.0367) | 0.0203 (0.183) |

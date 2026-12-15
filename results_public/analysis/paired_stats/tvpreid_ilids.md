# Paired statistics: tvpreid:ilids

Source origin/kaggle-results, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:04+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:ilids - tracklet level - captions `default` - reference IRRA ViT-B/16 (R1 24.00, 4.36 ms/frame)

n = 150 queries; person clusters = 75 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 16 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PE-L/14 * | 21.33 | 41.446 | -2.7 [-10.7, +5.3] | -2.7 [-12.7, +7.3] | -1.2 [-9.0, +6.8] | 17 / 21 | 0.627 (0.627) | 0.71 (0.977) | -0.06 | 0.81 [0.40, 1.61] | -11.3 | not shown |
| PE-B/16 * | 19.33 | 15.236 | -4.7 [-11.3, +2.0] | -4.7 [-12.7, +3.3] | -4.8 [-11.9, +2.2] | 9 / 16 | 0.23 (0.601) | 0.348 (0.977) | -0.11 | 0.56 [0.22, 1.35] | -11.3 | not shown |
| DFN2B-CLIP-L/14 * | 18.67 | 19.926 | -5.3 [-12.7, +1.3] | -5.3 [-14.7, +3.3] | -7.7 [-15.6, -0.0] | 11 / 19 | 0.2 (0.601) | 0.326 (0.977) | -0.13 | 0.58 [0.25, 1.28] | -12.7 | not shown |
| SigLIP 2 So400m * | 18.00 | 56.347 | -6.0 [-12.7, +0.7] | -6.0 [-14.0, +2.0] | -5.4 [-12.0, +1.1] | 8 / 17 | 0.108 (0.431) | 0.195 (0.948) | -0.15 | 0.47 [0.18, 1.15] | -12.7 | not shown |
| Perception Encoder T/16 * | 16.00 | 16.319 | -8.0 [-16.0, +0.0] | -8.0 [-18.7, +2.7] | -11.2 [-20.5, -1.8] | 13 / 25 | 0.073 (0.365) | 0.19 (0.948) | -0.20 | 0.52 [0.24, 1.06] | -16.7 | not shown |
| SigLIP2-B/16 * | 15.33 | 13.426 | -8.7 [-16.0, -1.3] | -8.7 [-18.7, +1.3] | -8.8 [-16.7, -1.0] | 11 / 24 | 0.041 (0.246) | 0.125 (0.751) | -0.22 | 0.46 [0.20, 0.97] | -16.7 | not shown |
| MobileCLIP2-B * | 15.33 | 11.184 | -8.7 [-16.0, -2.0] | -8.7 [-17.3, +0.0] | -9.3 [-16.5, -2.4] | 8 / 21 | 0.0241 (0.193) | 0.0814 (0.576) | -0.22 | 0.38 [0.15, 0.90] | -16.0 | not shown |
| EVA02-CLIP-L/14-336 * | 15.33 | 55.569 | -8.7 [-15.3, -2.0] | -8.7 [-17.3, +0.0] | -10.1 [-17.2, -3.0] | 8 / 21 | 0.0241 (0.193) | 0.072 (0.576) | -0.22 | 0.38 [0.15, 0.90] | -16.0 | not shown |
| Perception Encoder S/16 * | 14.00 | 16.942 | -10.0 [-16.7, -4.0] | -10.0 [-18.7, -2.0] | -11.5 [-19.0, -4.1] | 6 / 21 | 0.00592 (0.0533) | 0.0357 (0.321) | -0.26 | 0.29 [0.09, 0.73] | -17.3 | not shown |
| Qwen3-VL-Embedding-2B * | 12.00 | 72.434 | -12.0 [-19.3, -4.7] | -12.0 [-22.0, -2.0] | -11.9 [-19.4, -4.6] | 8 / 26 | 0.00294 (0.0294) | 0.024 (0.24) | -0.32 | 0.31 [0.12, 0.70] | -20.0 | not shown |
| InternVideo2 CLIP-S | 10.67 | 70.574 | -13.3 [-20.0, -6.7] | -13.3 [-22.0, -5.3] | -11.8 [-19.4, -4.6] | 4 / 24 | 0.00018 (0.00216) | 0.0036 (0.0432) | -0.36 | 0.17 [0.04, 0.49] | -20.7 | not shown |
| LanguageBind Video * | 10.67 | 40.856 | -13.3 [-20.7, -6.7] | -13.3 [-22.7, -4.7] | -13.1 [-20.8, -5.5] | 5 / 25 | 0.000325 (0.00357) | 0.0073 (0.0803) | -0.36 | 0.20 [0.06, 0.53] | -20.7 | not shown |
| Jina CLIP v2 | 9.33 | 170.308 | -14.7 [-21.3, -8.7] | -14.7 [-23.3, -6.7] | -16.9 [-24.2, -10.0] | 3 / 25 | <1e-4 (0.000357) | 0.0013 (0.0169) | -0.40 | 0.12 [0.02, 0.39] | -22.0 | not shown |
| OpenAI CLIP ViT-L/14 | 6.00 | 14.417 | -18.0 [-25.3, -11.3] | -18.0 [-27.3, -9.3] | -19.0 [-27.2, -10.8] | 3 / 30 | <1e-4 (<1e-4) | 0.0004 (0.0056) | -0.53 | 0.10 [0.02, 0.32] | -25.3 | not shown |
| X-CLIP Base/32 | 3.33 | 7.619 | -20.7 [-28.0, -13.3] | -20.7 [-30.0, -12.0] | -24.6 [-33.3, -15.8] | 3 / 34 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.66 | 0.09 [0.02, 0.28] | -28.7 | not shown |
| InternVideo2-1B-s2 | 3.33 | 57.5 | -20.7 [-28.7, -13.3] | -20.7 [-30.7, -11.3] | -25.2 [-34.5, -16.0] | 5 / 36 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.66 | 0.14 [0.04, 0.36] | -29.3 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): IRRA ViT-B/16, PE-L/14, PE-B/16, DFN2B-CLIP-L/14, SigLIP 2 So400m, Perception Encoder T/16, SigLIP2-B/16, MobileCLIP2-B, EVA02-CLIP-L/14-336, Perception Encoder S/16, Qwen3-VL-Embedding-2B, LanguageBind Video

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| IRRA ViT-B/16 | PE-L/14 | +2.7 | [-7.3, +12.7] | 21 / 17 | 0.627 (1) | 0.71 (1) |
| IRRA ViT-B/16 | PE-B/16 | +4.7 | [-3.3, +12.7] | 16 / 9 | 0.23 (1) | 0.348 (1) |
| IRRA ViT-B/16 | DFN2B-CLIP-L/14 | +5.3 | [-3.3, +14.7] | 19 / 11 | 0.2 (1) | 0.326 (1) |
| IRRA ViT-B/16 | SigLIP 2 So400m | +6.0 | [-2.0, +14.0] | 17 / 8 | 0.108 (1) | 0.195 (1) |
| PE-L/14 | PE-B/16 | +2.0 | [-8.0, +12.0] | 17 / 14 | 0.72 (1) | 0.793 (1) |
| PE-L/14 | DFN2B-CLIP-L/14 | +2.7 | [-5.3, +11.3] | 14 / 10 | 0.541 (1) | 0.644 (1) |
| PE-L/14 | SigLIP 2 So400m | +3.3 | [-4.7, +11.3] | 14 / 9 | 0.405 (1) | 0.517 (1) |
| PE-B/16 | DFN2B-CLIP-L/14 | +0.7 | [-6.7, +8.0] | 11 / 10 | 1 (1) | 1 (1) |
| PE-B/16 | SigLIP 2 So400m | +1.3 | [-6.7, +9.3] | 12 / 10 | 0.832 (1) | 0.87 (1) |
| DFN2B-CLIP-L/14 | SigLIP 2 So400m | +0.7 | [-5.3, +6.7] | 8 / 7 | 1 (1) | 1 (1) |

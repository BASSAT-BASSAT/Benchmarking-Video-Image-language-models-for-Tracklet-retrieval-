# Paired statistics: rstpreid:test

Source origin/kaggle-results, protocol shawaf-protocol-1.0, generated 2026-12-15T12:25:52+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### rstpreid:test - tracklet level - captions `default` - reference SigLIP 2 So400m (R1 41.75, 56.333 ms/frame)

n = 2000 queries; person clusters = 200 (image id prefix before '_' = person id (2 captions x 5 images per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 16 comparisons. several positives per query: per-query AP is not stored in .ranks.json; delta mAP not computed (delta MRR shown instead). NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dMRR [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IRRA ViT-B/16 * | 40.80 | 8.251 | -0.9 [-3.5, +1.6] | -0.9 [-5.2, +3.2] | -0.5 [-4.1, +3.0] | 319 / 338 | 0.483 (0.483) | 0.684 (0.749) | -0.02 | 0.94 [0.81, 1.10] | -4.5 | equivalent |
| PE-L/14 * | 40.15 | 78.531 | -1.6 [-3.9, +0.7] | -1.6 [-5.0, +1.8] | -1.9 [-4.9, +1.0] | 247 / 279 | 0.176 (0.353) | 0.374 (0.749) | -0.03 | 0.89 [0.74, 1.05] | -4.5 | equivalent |
| Qwen3-VL-Embedding-2B | 33.75 | 930.226 | -8.0 [-10.3, -5.7] | -8.0 [-11.7, -4.2] | -7.5 [-10.6, -4.4] | 215 / 375 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.17 | 0.57 [0.48, 0.68] | -11.2 | not shown |
| PE-B/16 | 33.50 | 21.125 | -8.2 [-10.6, -6.0] | -8.2 [-12.0, -4.5] | -7.8 [-10.9, -4.7] | 200 / 365 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.17 | 0.55 [0.46, 0.65] | -11.3 | not shown |
| SigLIP2-B/16 | 31.60 | 16.504 | -10.2 [-12.3, -8.0] | -10.2 [-13.1, -7.1] | -9.9 [-12.5, -7.4] | 160 / 363 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.21 | 0.44 [0.36, 0.53] | -12.7 | not shown |
| MobileCLIP2-B | 30.70 | 13.786 | -11.1 [-13.2, -8.8] | -11.1 [-14.6, -7.7] | -11.0 [-13.9, -8.1] | 159 / 380 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.23 | 0.42 [0.35, 0.50] | -13.9 | not shown |
| InternVideo2 CLIP-S | 28.75 | 446.445 | -13.0 [-15.2, -10.7] | -13.0 [-16.9, -9.2] | -12.5 [-16.0, -9.2] | 167 / 427 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.27 | 0.39 [0.33, 0.47] | -16.3 | not shown |
| DFN2B-CLIP-L/14 | 28.10 | 23.28 | -13.7 [-16.0, -11.3] | -13.7 [-17.4, -10.0] | -12.8 [-15.9, -9.7] | 157 / 430 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.29 | 0.37 [0.30, 0.44] | -16.8 | not shown |
| EVA02-CLIP-L/14-336 | 24.60 | 56.012 | -17.1 [-19.5, -14.9] | -17.1 [-21.1, -13.1] | -16.0 [-19.2, -12.7] | 129 / 472 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.37 | 0.27 [0.22, 0.33] | -20.5 | not shown |
| LanguageBind Video | 22.45 | 270.322 | -19.3 [-21.6, -17.0] | -19.3 [-23.1, -15.4] | -18.8 [-22.2, -15.4] | 119 / 505 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.42 | 0.24 [0.19, 0.29] | -22.5 | not shown |
| Perception Encoder S/16 | 21.35 | 28.126 | -20.4 [-22.8, -18.1] | -20.4 [-24.4, -16.4] | -19.8 [-23.1, -16.5] | 126 / 534 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.44 | 0.24 [0.19, 0.29] | -23.7 | not shown |
| Jina CLIP v2 | 20.70 | 172.233 | -21.1 [-23.4, -18.8] | -21.1 [-24.9, -17.2] | -20.9 [-24.5, -17.4] | 126 / 547 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.46 | 0.23 [0.19, 0.28] | -24.2 | not shown |
| Perception Encoder T/16 | 17.55 | 24.729 | -24.2 [-26.6, -21.8] | -24.2 [-27.9, -20.4] | -25.1 [-28.4, -21.7] | 109 / 593 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.54 | 0.18 [0.15, 0.23] | -27.4 | not shown |
| OpenAI CLIP ViT-L/14 | 15.45 | 17.427 | -26.3 [-28.6, -24.0] | -26.3 [-30.1, -22.4] | -27.5 [-30.8, -24.1] | 86 / 612 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.60 | 0.14 [0.11, 0.18] | -29.6 | not shown |
| InternVideo2-1B-s2 | 6.45 | 326.59 | -35.3 [-37.5, -33.1] | -35.3 [-39.4, -31.4] | -39.6 [-43.4, -35.8] | 38 / 744 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.89 | 0.05 [0.04, 0.07] | -38.7 | not shown |
| X-CLIP Base/32 | 3.20 | 88.196 | -38.5 [-40.8, -36.3] | -38.5 [-42.6, -34.5] | -45.0 [-48.6, -41.3] | 22 / 793 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -1.05 | 0.03 [0.02, 0.04] | -42.0 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): SigLIP 2 So400m, IRRA ViT-B/16, PE-L/14

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| SigLIP 2 So400m | IRRA ViT-B/16 | +1.0 | [-3.2, +5.2] | 338 / 319 | 0.483 (1) | 0.684 (1) |
| SigLIP 2 So400m | PE-L/14 | +1.6 | [-1.8, +5.0] | 279 / 247 | 0.176 (0.706) | 0.374 (1) |
| SigLIP 2 So400m | Qwen3-VL-Embedding-2B | +8.0 | [+4.2, +11.7] | 375 / 215 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| SigLIP 2 So400m | PE-B/16 | +8.2 | [+4.5, +12.0] | 365 / 200 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| IRRA ViT-B/16 | PE-L/14 | +0.6 | [-3.5, +4.8] | 338 / 325 | 0.641 (1) | 0.778 (1) |
| IRRA ViT-B/16 | Qwen3-VL-Embedding-2B | +7.0 | [+2.4, +11.6] | 420 / 279 | <1e-4 (<1e-4) | 0.0029 (0.0145) |
| IRRA ViT-B/16 | PE-B/16 | +7.3 | [+3.3, +11.4] | 406 / 260 | <1e-4 (<1e-4) | 0.0005 (0.003) |
| PE-L/14 | Qwen3-VL-Embedding-2B | +6.4 | [+2.8, +9.9] | 341 / 213 | <1e-4 (<1e-4) | 0.0002 (0.0014) |
| PE-L/14 | PE-B/16 | +6.7 | [+3.9, +9.5] | 295 / 162 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| Qwen3-VL-Embedding-2B | PE-B/16 | +0.3 | [-3.7, +4.2] | 291 / 286 | 0.868 (1) | 0.915 (1) |

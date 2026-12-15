# Paired statistics: tvpreid:duke

Source origin/kaggle-results, protocol shawaf-protocol-1.0, generated 2026-12-15T12:25:34+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:duke - tracklet level - captions `default` - reference IRRA ViT-B/16 (R1 34.33, 4.244 ms/frame)

n = 1206 queries; person clusters = 603 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 16 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SigLIP 2 So400m | 22.55 | 60.249 | -11.8 [-14.6, -9.0] | -11.8 [-15.3, -8.4] | -12.9 [-15.7, -10.1] | 80 / 222 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.26 | 0.36 [0.28, 0.47] | -14.7 | not shown |
| InternVideo2 CLIP-S | 17.58 | 70.682 | -16.7 [-19.7, -13.9] | -16.7 [-20.5, -13.1] | -19.1 [-22.1, -16.2] | 65 / 267 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.39 | 0.24 [0.18, 0.32] | -19.8 | not shown |
| MobileCLIP2-B | 16.75 | 3.277 | -17.6 [-20.3, -14.9] | -17.6 [-21.1, -14.1] | -19.7 [-22.6, -16.9] | 53 / 265 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.41 | 0.20 [0.15, 0.27] | -20.6 | not shown |
| PE-L/14 | 16.17 | 22.208 | -18.2 [-20.9, -15.4] | -18.2 [-21.6, -14.6] | -19.6 [-22.5, -16.8] | 58 / 277 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.42 | 0.21 [0.15, 0.28] | -21.1 | not shown |
| DFN2B-CLIP-L/14 | 15.92 | 7.906 | -18.4 [-21.1, -15.8] | -18.4 [-22.0, -15.0] | -20.5 [-23.5, -17.7] | 48 / 270 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.43 | 0.18 [0.13, 0.24] | -21.4 | not shown |
| EVA02-CLIP-L/14-336 | 14.84 | 28.957 | -19.5 [-22.3, -16.7] | -19.5 [-23.2, -15.8] | -22.8 [-25.9, -19.7] | 60 / 295 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.46 | 0.20 [0.15, 0.27] | -22.6 | not shown |
| PE-B/16 | 14.59 | 3.162 | -19.7 [-22.6, -17.0] | -19.7 [-23.4, -16.2] | -22.0 [-25.0, -19.2] | 55 / 293 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.47 | 0.19 [0.14, 0.25] | -22.9 | not shown |
| Qwen3-VL-Embedding-2B | 14.34 | 72.316 | -20.0 [-22.8, -17.3] | -20.0 [-23.6, -16.4] | -23.2 [-26.3, -20.2] | 50 / 291 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.48 | 0.17 [0.12, 0.23] | -23.1 | not shown |
| SigLIP2-B/16 | 13.68 | 3.037 | -20.6 [-23.5, -17.8] | -20.6 [-24.3, -17.0] | -22.5 [-25.5, -19.5] | 53 / 302 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.49 | 0.18 [0.13, 0.24] | -23.8 | not shown |
| LanguageBind Video | 13.27 | 40.963 | -21.1 [-24.0, -18.2] | -21.1 [-24.9, -17.4] | -24.4 [-27.5, -21.4] | 54 / 308 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.51 | 0.18 [0.13, 0.23] | -24.3 | not shown |
| Perception Encoder S/16 | 7.46 | 5.147 | -26.9 [-29.7, -24.1] | -26.9 [-30.5, -23.3] | -31.4 [-34.6, -28.4] | 26 / 350 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.70 | 0.07 [0.05, 0.11] | -29.9 | not shown |
| OpenAI CLIP ViT-L/14 | 6.80 | 14.704 | -27.5 [-30.3, -24.9] | -27.5 [-31.3, -24.0] | -33.0 [-36.2, -30.0] | 23 / 355 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.72 | 0.06 [0.04, 0.10] | -30.6 | not shown |
| Perception Encoder T/16 | 5.97 | 5.084 | -28.4 [-31.3, -25.5] | -28.4 [-32.2, -24.6] | -33.4 [-36.7, -30.2] | 32 / 374 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.76 | 0.09 [0.06, 0.12] | -31.6 | not shown |
| Jina CLIP v2 | 5.72 | 171.087 | -28.6 [-31.4, -26.0] | -28.6 [-32.3, -25.0] | -34.3 [-37.5, -31.2] | 22 / 367 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.77 | 0.06 [0.04, 0.09] | -31.7 | not shown |
| InternVideo2-1B-s2 | 2.07 | 56.021 | -32.3 [-35.1, -29.5] | -32.3 [-35.9, -28.7] | -42.0 [-45.3, -38.9] | 8 / 397 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.96 | 0.02 [0.01, 0.04] | -35.3 | not shown |
| X-CLIP Base/32 | 1.74 | 7.818 | -32.6 [-35.3, -29.9] | -32.6 [-36.2, -29.0] | -42.6 [-45.8, -39.5] | 6 / 399 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.99 | 0.02 [0.01, 0.03] | -35.7 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): IRRA ViT-B/16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| IRRA ViT-B/16 | SigLIP 2 So400m | +11.8 | [+8.4, +15.3] | 222 / 80 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| IRRA ViT-B/16 | InternVideo2 CLIP-S | +16.7 | [+13.1, +20.5] | 267 / 65 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| IRRA ViT-B/16 | MobileCLIP2-B | +17.6 | [+14.1, +21.1] | 265 / 53 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| IRRA ViT-B/16 | PE-L/14 | +18.2 | [+14.6, +21.6] | 277 / 58 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| SigLIP 2 So400m | InternVideo2 CLIP-S | +5.0 | [+2.1, +7.9] | 143 / 83 | <1e-4 (0.000318) | 0.0013 (0.0052) |
| SigLIP 2 So400m | MobileCLIP2-B | +5.8 | [+3.2, +8.4] | 131 / 61 | <1e-4 (<1e-4) | 0.0002 (0.0012) |
| SigLIP 2 So400m | PE-L/14 | +6.4 | [+3.5, +9.4] | 151 / 74 | <1e-4 (<1e-4) | 0.0002 (0.0012) |
| InternVideo2 CLIP-S | MobileCLIP2-B | +0.8 | [-2.2, +3.8] | 107 / 97 | 0.529 (1) | 0.617 (1) |
| InternVideo2 CLIP-S | PE-L/14 | +1.4 | [-1.8, +4.6] | 131 / 114 | 0.307 (0.92) | 0.42 (1) |
| MobileCLIP2-B | PE-L/14 | +0.6 | [-2.4, +3.6] | 113 / 106 | 0.685 (1) | 0.742 (1) |

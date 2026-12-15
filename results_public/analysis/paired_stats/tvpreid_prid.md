# Paired statistics: tvpreid:prid

Source origin/kaggle-results, protocol shawaf-protocol-1.0, generated 2026-12-15T10:22:02+00:00 by `scripts/paired_stats.py`. Method: `docs/analysis/statistics.md`. Non-inferiority margin 5 R1 points (configs/analysis.json; to be confirmed by the author).

### tvpreid:prid - tracklet level - captions `default` - reference IRRA ViT-B/16 (R1 50.35, 3.709 ms/frame)

n = 284 queries; person clusters = 142 (query track id = gallery person id (2 captions per person)). Delta = model - reference, Rank-1 points, 95% paired bootstrap CI (10000 resamples, seed 0). Primary test: cluster sign-flip (person); Holm over the 16 comparisons. one positive per query: AP = 1/rank, so delta mAP = delta MRR. NI: one-sided 95% lower bound of delta R1 (cluster person bootstrap) vs -5.

| model | R1 | ms/frame | dR1 [CI query] | dR1 [CI person] | dmAP [CI person] | model-only / ref-only | McNemar p (Holm) | sign-flip person p (Holm) | Cohen's h | OR disc. [95% CI] | NI (d=5) LB | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SigLIP 2 So400m | 37.32 | 52.979 | -13.0 [-19.4, -6.7] | -13.0 [-21.5, -4.6] | -10.9 [-17.2, -4.7] | 28 / 65 | 0.000158 (0.000158) | 0.0043 (0.0043) | -0.26 | 0.43 [0.27, 0.68] | -20.1 | not shown |
| PE-L/14 | 36.27 | 30.375 | -14.1 [-20.8, -7.4] | -14.1 [-22.5, -5.6] | -13.4 [-19.7, -7.1] | 28 / 68 | <1e-4 (0.000109) | 0.0014 (0.0028) | -0.29 | 0.41 [0.26, 0.65] | -21.1 | not shown |
| PE-B/16 | 34.15 | 8.472 | -16.2 [-22.2, -9.9] | -16.2 [-24.3, -7.7] | -15.6 [-21.4, -9.7] | 21 / 67 | <1e-4 (<1e-4) | 0.0003 (0.0016) | -0.33 | 0.31 [0.18, 0.52] | -22.9 | not shown |
| InternVideo2 CLIP-S | 31.69 | 70.158 | -18.7 [-25.0, -12.3] | -18.7 [-27.1, -10.2] | -20.8 [-27.0, -14.4] | 21 / 74 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.38 | 0.28 [0.17, 0.47] | -26.1 | not shown |
| Qwen3-VL-Embedding-2B | 29.58 | 72.034 | -20.8 [-27.1, -14.4] | -20.8 [-29.2, -12.3] | -21.3 [-27.7, -14.8] | 19 / 78 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.43 | 0.24 [0.14, 0.41] | -27.8 | not shown |
| SigLIP2-B/16 | 27.11 | 7.008 | -23.2 [-29.6, -16.9] | -23.2 [-31.3, -15.1] | -24.3 [-30.6, -17.8] | 16 / 82 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.48 | 0.20 [0.11, 0.34] | -29.9 | not shown |
| EVA02-CLIP-L/14-336 | 25.70 | 40.826 | -24.6 [-31.0, -18.3] | -24.6 [-33.5, -15.8] | -22.2 [-28.6, -15.6] | 18 / 88 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.51 | 0.20 [0.12, 0.34] | -32.0 | not shown |
| MobileCLIP2-B | 25.35 | 6.142 | -25.0 [-31.3, -18.7] | -25.0 [-33.5, -16.5] | -26.1 [-32.5, -19.6] | 15 / 86 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.52 | 0.17 [0.09, 0.30] | -32.0 | not shown |
| DFN2B-CLIP-L/14 | 24.65 | 15.227 | -25.7 [-32.0, -19.4] | -25.7 [-33.8, -17.6] | -26.2 [-32.1, -20.2] | 14 / 87 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.54 | 0.16 [0.08, 0.28] | -32.4 | not shown |
| OpenAI CLIP ViT-L/14 | 21.13 | 14.181 | -29.2 [-35.9, -22.5] | -29.2 [-37.7, -20.4] | -30.2 [-37.2, -23.2] | 17 / 100 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.62 | 0.17 [0.10, 0.29] | -36.3 | not shown |
| LanguageBind Video | 19.72 | 40.537 | -30.6 [-37.0, -24.3] | -30.6 [-39.1, -22.5] | -32.4 [-39.0, -25.8] | 11 / 98 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.66 | 0.11 [0.05, 0.21] | -37.7 | not shown |
| Perception Encoder S/16 | 15.49 | 13.768 | -34.9 [-40.8, -28.9] | -34.9 [-42.6, -27.1] | -37.0 [-43.1, -30.9] | 5 / 104 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.77 | 0.05 [0.02, 0.12] | -41.5 | not shown |
| Perception Encoder T/16 | 14.44 | 14.53 | -35.9 [-42.3, -29.6] | -35.9 [-44.0, -27.5] | -37.4 [-43.7, -31.1] | 8 / 110 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.80 | 0.07 [0.03, 0.15] | -43.0 | not shown |
| Jina CLIP v2 | 12.68 | 170.212 | -37.7 [-44.0, -31.3] | -37.7 [-45.8, -29.6] | -39.8 [-46.2, -33.5] | 7 / 114 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -0.85 | 0.06 [0.02, 0.13] | -44.7 | not shown |
| InternVideo2-1B-s2 | 4.23 | 56.456 | -46.1 [-52.5, -39.8] | -46.1 [-54.2, -37.7] | -52.2 [-58.4, -45.8] | 5 / 136 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -1.16 | 0.04 [0.01, 0.09] | -52.8 | not shown |
| X-CLIP Base/32 | 3.87 | 7.913 | -46.5 [-52.5, -40.5] | -46.5 [-54.6, -38.4] | -52.1 [-58.5, -45.6] | 4 / 136 | <1e-4 (<1e-4) | <1e-4 (0.0016) | -1.18 | 0.03 [0.01, 0.08] | -53.2 | not shown |

`*` = not distinguishable from the reference (Holm-adjusted primary test p >= 0.05).

**Statistically indistinguishable top group** (reference + models not distinguishable from it): IRRA ViT-B/16

Pairwise among the top 5 by R1 (one Holm family):

| A | B | dR1 (A-B) | CI person | A-only / B-only | McNemar p (Holm) | sign-flip p (Holm) |
|---|---|---|---|---|---|---|
| IRRA ViT-B/16 | SigLIP 2 So400m | +13.0 | [+4.6, +21.5] | 65 / 28 | 0.000158 (0.0011) | 0.0043 (0.0301) |
| IRRA ViT-B/16 | PE-L/14 | +14.1 | [+5.6, +22.5] | 68 / 28 | <1e-4 (0.000437) | 0.0014 (0.0112) |
| IRRA ViT-B/16 | PE-B/16 | +16.2 | [+7.7, +24.3] | 67 / 21 | <1e-4 (<1e-4) | 0.0003 (0.0027) |
| IRRA ViT-B/16 | InternVideo2 CLIP-S | +18.7 | [+10.2, +27.1] | 74 / 21 | <1e-4 (<1e-4) | <1e-4 (0.001) |
| SigLIP 2 So400m | PE-L/14 | +1.1 | [-6.3, +8.1] | 40 / 37 | 0.82 (1) | 0.85 (1) |
| SigLIP 2 So400m | PE-B/16 | +3.2 | [-4.9, +11.3] | 47 / 38 | 0.386 (1) | 0.499 (1) |
| SigLIP 2 So400m | InternVideo2 CLIP-S | +5.6 | [-1.4, +13.0] | 39 / 23 | 0.0559 (0.335) | 0.15 (0.898) |
| PE-L/14 | PE-B/16 | +2.1 | [-4.2, +8.5] | 29 / 23 | 0.488 (1) | 0.581 (1) |
| PE-L/14 | InternVideo2 CLIP-S | +4.6 | [-2.5, +11.6] | 41 / 28 | 0.148 (0.74) | 0.256 (1) |
| PE-B/16 | InternVideo2 CLIP-S | +2.5 | [-5.3, +10.2] | 38 / 31 | 0.47 (1) | 0.597 (1) |

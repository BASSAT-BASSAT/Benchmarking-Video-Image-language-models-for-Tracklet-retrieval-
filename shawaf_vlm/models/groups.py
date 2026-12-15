"""Encoder groups for Kaggle notebooks, Colab, and the Gradio demo."""

from __future__ import annotations

# Tier-A zero-shot matrix (one Kaggle session per group; incompatible transformers pins).
MODEL_GROUPS: dict[str, tuple[str, ...]] = {
    "base": (
        "siglip2",
        "pe_core_l14",
        "irra",
        "internvideo2",
        "internvideo2_s2_1b",
        "xclip",
        "languagebind",
    ),
    "extended_modern": (
        "openai_clip_vit_l14",
        "jina_clip_v2",
        "qwen3_vl_embed_2b",
    ),
    "extended_gme": ("gme_qwen2_vl_2b",),
    # Separate env: pip install -e ".[embeddinggemma2]" (Sentence Transformers + recent transformers).
    "embeddinggemma2": ("embeddinggemma2",),
    # Off-the-shelf smaller encoders for the ingestion-speed sweep. Not part of Tier-A headlines.
    # mobileclip2_s2 / mobileclip2_s4 are left out: under open_clip 3.3 / timm 1.0.27
    # their fastvit_mci towers fail a zero-shot sanity check (chance-level retrieval).
    "ingestion_fast": (
        "pe_core_b16",
        "pe_core_s16",
        "pe_core_t16",
        "mobileclip2_b",
    ),
    # General CLIP models in PE-L's size class (open_clip).
    "clip_large": (
        "eva02_clip_l14",
        "dfn_clip_l14",
    ),
    # Every working zero-shot model of the paper, all under configs/protocol.json
    # (notebooks/zero_shot_all_kaggle.ipynb). mobileclip2_s2/s4 are kept to record that
    # they fail the sanity check (KNOWN_BROKEN); their rows are labelled, not ranked.
    "paper_zero_shot": (
        "pe_core_l14",
        "pe_core_b16",
        "pe_core_s16",
        "pe_core_t16",
        "siglip2",
        "siglip2_b16",
        "mobileclip2_b",
        "mobileclip2_s2",
        "mobileclip2_s4",
        "openai_clip_vit_l14",
        "eva02_clip_l14",
        "dfn_clip_l14",
        "irra",
        "internvideo2",
        "internvideo2_s2_1b",
        "xclip",
        "languagebind",
        "jina_clip_v2",
        "qwen3_vl_embed_2b",
        # gme_qwen2_vl_2b dropped from the paper (2026-12-14); its loader still works.
        # embeddinggemma2 dropped (2026-12-15): one Kaggle session (12 h on 2x T4) did not finish it.
    ),
}

# pip profile each paper_zero_shot model runs in (incompatible transformers pins);
# the zero-shot notebook installs one profile at a time and runs its models in fresh processes.
ENV_PROFILE: dict[str, str] = {
    "openai_clip_vit_l14": "modern",
    "jina_clip_v2": "modern",
    "qwen3_vl_embed_2b": "modern",
    "gme_qwen2_vl_2b": "gme",
    "embeddinggemma2": "embeddinggemma2",
}
ENV_PROFILE_ORDER: tuple[str, ...] = ("base", "modern", "gme", "embeddinggemma2")

# Fail a zero-shot sanity check under open_clip 3.3 / timm 1.0.27 (chance-level retrieval).
KNOWN_BROKEN: dict[str, str] = {
    "mobileclip2_s2": "fastvit_mci tower fails the zero-shot sanity check under open_clip 3.3 / timm 1.0.27",
    "mobileclip2_s4": "fastvit_mci tower fails the zero-shot sanity check under open_clip 3.3 / timm 1.0.27",
}


def env_profile(model: str) -> str:
    return ENV_PROFILE.get(model, "base")

# Registry keys kept for manual runs but excluded from standard benchmark groups.
OPT_IN_MODELS: tuple[str, ...] = ("internvideo2_clip_1b",)


def models_for_group(group: str | None) -> tuple[str, ...] | None:
    if group is None or group == "all":
        return None
    if group not in MODEL_GROUPS:
        raise KeyError(f"Unknown model group {group!r}")
    return MODEL_GROUPS[group]

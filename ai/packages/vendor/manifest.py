"""Package version, model cards, event-label version, and config hash.

The hash covers this card, not the weight files. Weight bytes are hashed only
when a local checkpoint exists and the caller asks for it.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

PACKAGE_NAME = "shawaf-backend"
PACKAGE_VERSION = "1.0.0"

EVENT_LABELS = ("fight", "fall", "crowd_formation", "fire", "running")
LABEL_VERSION = "events-v1"
EVENT_PROMPTS = {
    "fight": "a fight",
    "fall": "a person falling",
    "crowd_formation": "a crowd forming",
    "fire": "a fire",
    "running": "a person running",
}

# expected_dim is the published PE-Core-B/16 width. The index manifest records
# the width of the vectors actually written, and search uses that width.
MODELS = {
    "pe_core_b16": {
        "label": "Perception Encoder B/16",
        "checkpoint": "timm/PE-Core-B-16",
        "weights": "hf-hub:timm/PE-Core-B-16",
        "local_env": None,
        "image_size": 224,
        "fit": "native",
        "expected_dim": 1024,
        "role": "Default public checkpoint. No local file required.",
    },
    "pe_core_b16_ft": {
        "label": "Perception Encoder B/16 fine-tuned",
        "checkpoint": "local:SHAWAF_PE_B16_FT",
        "weights": "results/finetune/pe_b16_run_a2/best.pt",
        "local_env": "SHAWAF_PE_B16_FT",
        "image_size": 224,
        "fit": "native",
        "expected_dim": 1024,
        "role": (
            "Shipped fine-tuned PE-B. Defaults to results/finetune/pe_b16_run_a2/best.pt; "
            "override with SHAWAF_PE_B16_FT."
        ),
    },
}

METRIC = "cosine"
NORMALIZED = True
POOLING = "mean"


def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def sha256_file(path: Path | str) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return "sha256:" + digest.hexdigest()


def _config_body() -> dict:
    return {
        "package": PACKAGE_NAME,
        "package_version": PACKAGE_VERSION,
        "models": MODELS,
        "event_labels": list(EVENT_LABELS),
        "event_prompts": EVENT_PROMPTS,
        "label_version": LABEL_VERSION,
        "embedding_space": {
            "metric": METRIC,
            "normalized": NORMALIZED,
            "pooling": POOLING,
        },
        "phase": 1,
        "identity_reference": None,
    }


def config_sha256() -> str:
    raw = json.dumps(_config_body(), sort_keys=True, separators=(",", ":")).encode("utf-8")
    return sha256_bytes(raw)


def _weight_sha256(model_key: str) -> str | None:
    card = MODELS[model_key]
    env_name = card.get("local_env")
    if not env_name:
        return None
    raw = os.environ.get(env_name, "").strip()
    if not raw:
        return None
    path = Path(raw)
    if not path.is_file():
        return None
    return sha256_file(path)


def package_manifest(*, hash_weights: bool = False) -> dict:
    """Card the backend stores next to a deployment. No person ids."""

    models = {}
    for key, card in MODELS.items():
        entry = dict(card)
        entry["sha256"] = _weight_sha256(key) if hash_weights else None
        models[key] = entry
    body = _config_body()
    body["models"] = models
    body["config_sha256"] = config_sha256()
    body["interfaces"] = {
        "index": "ai.packages.index.index_video",
        "search": "ai.packages.search.search",
        "events": "ai.packages.events.detect_events",
    }
    return body

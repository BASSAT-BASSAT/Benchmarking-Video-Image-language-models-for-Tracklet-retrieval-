"""``search``: embed ``query_text`` and rank indexed tracks.

Hits carry a track id, not a person id. ``identity_reference`` is null.
Captioning does not run here; captions were written by ``index_video``.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from ai.packages.vendor.encoder import load_encoder
from ai.packages.vendor.manifest import PACKAGE_NAME, PACKAGE_VERSION
from ai.packages.vendor.reid import cosine_scores, public_hit, sanitize
from ai.packages.vendor.store import load_index
from ai.packages.vendor.vectors import l2_rows


def search(
    query_text: str,
    *,
    index_dir: str | Path,
    top_k: int = 5,
    encoder=None,
) -> dict:
    """Rank tracks in ``index_dir`` by cosine similarity to ``query_text``.

    The query string is embedded as given. No person id is returned.
    """

    if top_k < 1:
        raise ValueError("top_k must be >= 1")
    manifest, vectors = load_index(index_dir)
    tracks = list(manifest.get("tracks") or [])
    if vectors.shape[0] != len(tracks):
        raise ValueError(
            f"index has {len(tracks)} tracks and {vectors.shape[0]} vectors"
        )
    if not tracks or vectors.size == 0:
        hits = []
    else:
        model_key = manifest["model"]["key"]
        enc = encoder if encoder is not None else load_encoder(model_key)
        query = l2_rows(np.asarray(enc.encode_texts([str(query_text)]), dtype=np.float32))[0]
        width = int(manifest["embedding_space"]["dim"])
        if query.shape[0] != width:
            raise ValueError(f"query dim {query.shape[0]} does not match index dim {width}")
        matrix = l2_rows(vectors)
        scores = cosine_scores(query, matrix)
        order = np.argsort(-scores)[:top_k]
        hits = [public_hit(tracks[int(index)], float(scores[int(index)])) for index in order]
    return sanitize(
        {
            "package": PACKAGE_NAME,
            "package_version": PACKAGE_VERSION,
            "query_text": str(query_text),
            "identity_reference": None,
            "embedding_space": dict(manifest["embedding_space"]),
            "hits": hits,
        }
    )

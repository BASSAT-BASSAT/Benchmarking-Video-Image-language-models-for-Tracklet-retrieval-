"""Vocabulary labels written while indexing. Query text is not handled here."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from ai.packages.vendor.vectors import l2_rows


def caption_track(
    encoder,
    vector: np.ndarray,
    vocabulary: Sequence[str] | None,
    *,
    threshold: float,
) -> list[dict]:
    if not vocabulary:
        return []
    labels = [str(item) for item in vocabulary]
    text = l2_rows(np.asarray(encoder.encode_texts(labels), dtype=np.float32))
    image = l2_rows(np.asarray(vector, dtype=np.float32).reshape(1, -1))[0]
    scores = text @ image
    kept = []
    for label, score in zip(labels, scores, strict=True):
        value = float(score)
        if value >= threshold:
            kept.append({"label": label, "score": value})
    kept.sort(key=lambda row: row["score"], reverse=True)
    return kept

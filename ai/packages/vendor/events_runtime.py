"""Zero-shot scores for the five live labels.

Same cosine space as search. No tracking, no person id, no cooldown.
"""

from __future__ import annotations

import numpy as np

from ai.packages.vendor.manifest import EVENT_LABELS, EVENT_PROMPTS, LABEL_VERSION
from ai.packages.vendor.reid import sanitize
from ai.packages.vendor.vectors import l2_rows


def score_events(encoder, frame_paths: list, *, threshold: float) -> dict:
    if not frame_paths:
        return {"label_scores": _zero_labels(), "detections": []}
    clips = [[path] for path in frame_paths]
    frames = l2_rows(np.asarray(encoder.encode_videos(clips), dtype=np.float32))
    prompts = [EVENT_PROMPTS[label] for label in EVENT_LABELS]
    texts = l2_rows(np.asarray(encoder.encode_texts(prompts), dtype=np.float32))
    if frames.shape[1] != texts.shape[1]:
        raise ValueError(
            f"frame dim {frames.shape[1]} does not match label dim {texts.shape[1]}"
        )
    sims = frames @ texts.T
    detections = []
    peaks = np.max(sims, axis=0)
    for frame_index, row in enumerate(sims):
        for label_index, label in enumerate(EVENT_LABELS):
            score = float(row[label_index])
            if score >= threshold:
                detections.append(
                    {
                        "label": label,
                        "score": score,
                        "frame_index": int(frame_index),
                    }
                )
    label_scores = [
        {"label": label, "score": float(peaks[index])}
        for index, label in enumerate(EVENT_LABELS)
    ]
    return sanitize(
        {
            "label_version": LABEL_VERSION,
            "label_scores": label_scores,
            "detections": detections,
        }
    )


def _zero_labels() -> list[dict]:
    return [{"label": label, "score": 0.0} for label in EVENT_LABELS]

"""Local numpy index. No vector-database client and no network service."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from ai.packages.vendor.manifest import sha256_file
from ai.packages.vendor.reid import sanitize


def save_index(
    index_dir: Path | str,
    *,
    manifest: dict,
    tracks: list[dict],
    vectors: np.ndarray,
) -> dict:
    """Write ``manifest.json``, ``tracks.json``, ``vectors.npz``.

    ``manifest.sha256`` is the hash of ``manifest.json``. The manifest names
    the hashes of the other two files and does not include its own hash.
    """

    root = Path(index_dir)
    root.mkdir(parents=True, exist_ok=True)
    public_tracks = sanitize(tracks)
    body = sanitize(manifest)
    body["tracks"] = public_tracks

    vectors_path = root / "vectors.npz"
    tracks_path = root / "tracks.json"
    manifest_path = root / "manifest.json"
    np.savez_compressed(vectors_path, vectors=np.asarray(vectors, dtype=np.float32))
    tracks_path.write_text(json.dumps(public_tracks, indent=2), encoding="utf-8")
    body["artifacts"] = {
        "vectors": {"path": "vectors.npz", "sha256": sha256_file(vectors_path)},
        "tracks": {"path": "tracks.json", "sha256": sha256_file(tracks_path)},
    }
    manifest_path.write_text(json.dumps(body, indent=2), encoding="utf-8")
    (root / "manifest.sha256").write_text(sha256_file(manifest_path) + "\n", encoding="utf-8")
    return body


def load_index(index_dir: Path | str) -> tuple[dict, np.ndarray]:
    root = Path(index_dir)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    vectors = np.load(root / "vectors.npz")["vectors"].astype(np.float32)
    return sanitize(manifest), vectors

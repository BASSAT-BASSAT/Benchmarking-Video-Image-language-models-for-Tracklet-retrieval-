"""Frozen evaluation protocol (``configs/protocol.json``), shared by every evaluation.

Zero-shot and fine-tuned runs read the same file, and every result file records
``protocol_version``; ``scripts/build_leaderboard.py`` refuses to mix versions.
Override the file with ``SHAWAF_PROTOCOL`` (tests, ablations).
"""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

PROTOCOL_ENV = "SHAWAF_PROTOCOL"


def protocol_path() -> Path:
    raw = os.environ.get(PROTOCOL_ENV, "").strip()
    if raw:
        return Path(raw)
    return Path(__file__).resolve().parents[1] / "configs" / "protocol.json"


@lru_cache(maxsize=8)
def _load(path: str) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for key in ("version", "gallery", "fit", "pool", "query_mode", "instructions"):
        if key not in data:
            raise ValueError(f"{path}: protocol is missing {key!r}")
    return data


def load_protocol() -> dict[str, Any]:
    return _load(str(protocol_path()))


def protocol_version() -> str:
    return str(load_protocol()["version"])


def gallery_settings() -> dict[str, Any]:
    return dict(load_protocol()["gallery"])


def query_instruction() -> str:
    """The one neutral query-side instruction every instruction-tuned embedder uses."""

    return str(load_protocol()["instructions"]["query"])


def gallery_instruction() -> str:
    """Gallery-side instruction, only for models whose input format requires one."""

    return str(load_protocol()["instructions"].get("gallery", ""))


def instruction_models() -> tuple[str, ...]:
    return tuple(load_protocol()["instructions"].get("query_models", ()))


def with_prefix(instruction: str, texts: list[str]) -> list[str]:
    """``"<instruction> <text>"`` for prefix-style prompts (no instruction -> unchanged)."""

    if not instruction:
        return list(texts)
    return [f"{instruction} {t}" for t in texts]


def stamp(payload: dict[str, Any]) -> dict[str, Any]:
    """Add ``protocol_version`` (and the protocol body) to a result payload."""

    proto = load_protocol()
    payload["protocol_version"] = proto["version"]
    payload.setdefault("protocol", {k: v for k, v in proto.items() if k not in ("description",)})
    return payload


def wise_alphas() -> list[float]:
    """WiSE-FT grid (0 = zero-shot weights, 1 = fine-tuned)."""

    return [float(a) for a in load_protocol()["wise_ft"]["alphas"]]


def shipped_alpha() -> float:
    """The WiSE-FT alpha every fine-tuned family is reported at (fixed, not selected)."""

    return float(load_protocol()["wise_ft"]["shipped_alpha"])


def select_wise_alpha(val_r1_by_alpha: dict[float, float]) -> float:
    """Protocol rule: highest mean val Rank-1; ties go to the larger alpha."""

    if not val_r1_by_alpha:
        raise ValueError("no alpha scores")
    return max(val_r1_by_alpha, key=lambda a: (round(float(val_r1_by_alpha[a]), 6), float(a)))


def letterbox_frame(src: Path, cache_dir: Path, fill: tuple[int, int, int]) -> Path:
    """Pad one crop to a square with ``fill`` (lossless PNG in ``cache_dir``); cached by path."""

    import hashlib

    from PIL import Image

    src = Path(src)
    key = hashlib.sha1(str(src.resolve()).encode("utf-8")).hexdigest()[:20]
    out = Path(cache_dir) / key[:2] / f"{key}.png"
    if out.is_file():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as image:
        rgb = image.convert("RGB")
    w, h = rgb.size
    side = max(w, h)
    canvas = Image.new("RGB", (side, side), tuple(fill))
    canvas.paste(rgb, ((side - w) // 2, (side - h) // 2))
    # Unique temp name: several eval processes (one per GPU) share this cache and
    # may pad the same crop at once; os.replace keeps the final file atomic.
    import uuid

    tmp = out.with_name(f"{key}.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp.png")
    try:
        canvas.save(tmp, format="PNG")
        try:
            os.replace(tmp, out)
        except PermissionError:  # Windows: another writer holds ``out`` open, so it already exists
            if not out.is_file():
                raise
    finally:
        if tmp.exists():
            tmp.unlink(missing_ok=True)
    return out


def apply_fit_to_windows(windows: list[list[Path]], cache_dir: Path | None, fit: str | None = None) -> list[list[Path]]:
    """Protocol fit at the data level: every model sees the same pre-padded frames.

    ``fit='native'`` (ablation) returns the windows unchanged.
    """

    proto = load_protocol()
    mode = fit or proto["fit"]["mode"]
    if mode == "native":
        return windows
    if mode != "letterbox":
        raise ValueError(f"protocol fit {mode!r} not supported")
    if cache_dir is None:
        raise ValueError("letterbox fit needs a cache_dir for padded frames")
    fill = tuple(int(v) for v in proto["fit"].get("fill_rgb", (127, 127, 127)))
    memo: dict[str, Path] = {}
    out = []
    for window in windows:
        padded = []
        for path in window:
            k = str(path)
            if k not in memo:
                memo[k] = letterbox_frame(Path(path), cache_dir, fill)
            padded.append(memo[k])
        out.append(padded)
    return out

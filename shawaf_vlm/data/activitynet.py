"""ActivityNet Captions (``friedrichor/ActivityNet_Captions``): optional "general video" set.

Not part of the person-retrieval headline: it only shows how each model handles
generic text-to-video retrieval under the same frozen protocol. ``paragraph`` =
one query per video (its sentences joined), ``sentence`` = one query per event.

The videos ship as an ~42 GB split tar; :func:`prepare_activitynet` streams it
once (one part on disk at a time) and keeps only a seeded sample of the split.
"""

from __future__ import annotations

import io
import json
import os
import random
import shutil
import tarfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from shawaf_vlm.data.hub_video import load_hub_video_split
from shawaf_vlm.data.tv_mars import TVMarsSplits

ANET_REPO = "friedrichor/ActivityNet_Captions"
ANET_PARTS = [f"ActivityNet_Videos.tar.part-{i:03d}" for i in range(8)]
ROOT_ENV = "SHAWAF_ACTIVITYNET_ROOT"
SPLIT_NAME = "test"


def default_root() -> Path:
    raw = os.environ.get(ROOT_ENV, "").strip()
    return Path(raw) if raw else Path.home() / ".cache" / "shawaf_vlm" / "ActivityNet_Captions"


class _PartStream(io.RawIOBase):
    """The split tar as one byte stream; downloads one part ahead, deletes finished parts."""

    def __init__(self, names, dest: Path, token: str | None = None) -> None:
        from huggingface_hub import hf_hub_download

        self._download = hf_hub_download
        self.names, self.dest, self.token = list(names), Path(dest), token
        self.dest.mkdir(parents=True, exist_ok=True)
        self.pool = ThreadPoolExecutor(max_workers=1)
        self.index, self.handle, self.current = -1, None, None
        self.pending = self.pool.submit(self._fetch, self.names[0])

    def _fetch(self, name: str) -> Path:
        return Path(self._download(repo_id=ANET_REPO, filename=name, repo_type="dataset",
                                   token=self.token, local_dir=str(self.dest)))

    def _open_next(self) -> bool:
        self.index += 1
        if self.pending is None:
            return False
        path = self.pending.result()
        nxt = self.index + 1
        self.pending = self.pool.submit(self._fetch, self.names[nxt]) if nxt < len(self.names) else None
        self.current, self.handle = path, path.open("rb")
        return True

    def _finish_part(self) -> None:
        if self.handle is not None:
            self.handle.close()
            self.handle = None
        if self.current is not None:
            self.current.unlink(missing_ok=True)
            self.current = None

    def readable(self) -> bool:
        return True

    def readinto(self, buffer) -> int:
        while True:
            if self.handle is None and not self._open_next():
                return 0
            count = self.handle.readinto(buffer)
            if count:
                return count
            self._finish_part()

    def close(self) -> None:
        if not self.closed:
            self._finish_part()
            if self.pending is not None:
                self.pending.cancel()
            self.pool.shutdown(wait=True)
            shutil.rmtree(self.dest, ignore_errors=True)
        super().close()


def prepare_activitynet(
    root: Path | str | None = None,
    split: str = "val1",
    max_videos: int | None = 1000,
    seed: int = 0,
    token: str | None = None,
) -> Path:
    """Download a seeded sample of ``split`` and write ``metadata/{paragraph,sentence}-test.jsonl``."""

    from huggingface_hub import hf_hub_download

    root = Path(root) if root is not None else default_root()
    videos, meta = root / "videos", root / "metadata"
    if (meta / f"paragraph-{SPLIT_NAME}.jsonl").is_file():
        return root
    table = hf_hub_download(repo_id=ANET_REPO, filename=f"activitynet_captions_{split}.json",
                            repo_type="dataset", token=token)
    rows = json.loads(Path(table).read_text(encoding="utf-8"))
    seen, unique = set(), []
    for row in rows:
        if row["video_id"] not in seen:
            seen.add(row["video_id"])
            unique.append(row)
    if max_videos is not None and len(unique) > max_videos:
        picked = sorted(random.Random(seed).sample(range(len(unique)), max_videos))
        unique = [unique[i] for i in picked]
    videos.mkdir(parents=True, exist_ok=True)
    have = {p.stem: p for p in videos.iterdir() if p.is_file() and p.suffix != ".tmp"}
    remaining = {r["video_id"] for r in unique} - set(have)
    if remaining:
        stream = _PartStream(ANET_PARTS, root / "_parts", token=token)
        try:
            reader = io.BufferedReader(stream, buffer_size=8 * 1024 * 1024)
            with tarfile.open(fileobj=reader, mode="r|") as archive:
                for member in archive:
                    stem = Path(member.name).stem
                    if not member.isfile() or stem not in remaining:
                        continue
                    target = videos / Path(member.name).name
                    tmp = target.with_name(target.name + ".tmp")
                    with archive.extractfile(member) as src, tmp.open("wb") as out:
                        shutil.copyfileobj(src, out, 4 * 1024 * 1024)
                    os.replace(tmp, target)
                    remaining.discard(stem)
                    have[stem] = target
                    if not remaining:
                        break
        finally:
            stream.close()
    meta.mkdir(parents=True, exist_ok=True)
    kept = [r for r in unique if r["video_id"] in have]
    for subset in ("paragraph", "sentence"):
        with (meta / f"{subset}-{SPLIT_NAME}.jsonl").open("w", encoding="utf-8") as handle:
            for row in kept:
                caps = [row["caption"].strip()] if subset == "paragraph" else [
                    s.strip() for s in row["sentences"] if s and s.strip()]
                handle.write(json.dumps({"video": f"videos/{have[row['video_id']].name}",
                                         "video_id": row["video_id"], "captions": caps, "subset": split}) + "\n")
    return root


def load_activitynet(config: str = "paragraph", root: Path | str | None = None) -> TVMarsSplits:
    base = Path(root) if root is not None else default_root()
    return load_hub_video_split(base, config=config, split=SPLIT_NAME, source=f"activitynet:{config}",
                                missing=lambda d: FileNotFoundError(f"{d}; run prepare_activitynet()"),
                                name="ActivityNet Captions")

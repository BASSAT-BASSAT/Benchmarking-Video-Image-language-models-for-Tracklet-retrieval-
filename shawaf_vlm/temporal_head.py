"""Temporal head on a frozen image encoder (CLIP4Clip-style "seqTransf").

The image encoder (fine-tuned PE-B at the protocol's shipped WiSE alpha) encodes every
frame once and stays frozen. A small transformer over the frame embeddings of one
window learns how frames relate in time:

    clip = normalize(mean(frames) + gate * mean(transformer(frames + position)))

``gate`` starts at 0, so an untrained head is exactly the protocol's mean pooling. Any
change in retrieval therefore comes from temporal modelling alone: same backbone, same
frames, same text tower.
"""

from __future__ import annotations

import random
from collections import OrderedDict
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from shawaf_vlm.sampling import sliding_windows

HEAD_VERSION = "temporal-head-1"


class TemporalHead(nn.Module):
    def __init__(self, dim: int, layers: int = 2, heads: int = 8, max_len: int = 16, dropout: float = 0.1) -> None:
        super().__init__()
        self.config = dict(dim=dim, layers=layers, heads=heads, max_len=max_len, dropout=dropout)
        self.pos = nn.Parameter(torch.zeros(max_len, dim))
        nn.init.normal_(self.pos, std=0.02)
        layer = nn.TransformerEncoderLayer(
            d_model=dim, nhead=heads, dim_feedforward=4 * dim, dropout=dropout,
            batch_first=True, norm_first=True, activation="gelu",
        )
        self.encoder = nn.TransformerEncoder(layer, num_layers=layers, enable_nested_tensor=False)
        self.gate = nn.Parameter(torch.zeros(()))

    def forward(self, frames: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        """``frames`` (B, T, D) frame embeddings; ``mask`` (B, T) True = real frame. Returns (B, D), L2-normed."""

        b, t, _ = frames.shape
        if t > self.pos.shape[0]:
            raise ValueError(f"window of {t} frames > max_len {self.pos.shape[0]}")
        if mask is None:
            mask = torch.ones(b, t, dtype=torch.bool, device=frames.device)
        w = mask.unsqueeze(-1).to(frames.dtype)
        count = w.sum(1).clamp_min(1.0)
        base = (frames * w).sum(1) / count
        hidden = self.encoder(frames + self.pos[:t], src_key_padding_mask=~mask)
        delta = (hidden * w).sum(1) / count
        return F.normalize(base + self.gate * delta, dim=-1)


def save_head(head: TemporalHead, path: Path, **meta) -> None:
    torch.save({"version": HEAD_VERSION, "config": head.config, "state": head.state_dict(), "meta": meta}, path)


def load_head(path: Path, device: str = "cpu") -> TemporalHead:
    payload = torch.load(path, map_location="cpu", weights_only=False)
    if payload.get("version") != HEAD_VERSION:
        raise ValueError(f"{path}: unknown temporal head version {payload.get('version')!r}")
    head = TemporalHead(**payload["config"])
    head.load_state_dict(payload["state"])
    return head.to(device).eval()


def pad_windows(rows: list[list[int]], feats: torch.Tensor, device) -> tuple[torch.Tensor, torch.Tensor]:
    """Stack frame rows of each window into (B, T, D) plus a validity mask."""

    t = max(len(r) for r in rows)
    out = torch.zeros(len(rows), t, feats.shape[1], dtype=feats.dtype)
    mask = torch.zeros(len(rows), t, dtype=torch.bool)
    for i, r in enumerate(rows):
        out[i, : len(r)] = feats[r]
        mask[i, : len(r)] = True
    return out.to(device), mask.to(device)


def sequence_windows(samples, window: int = 8, stride: int = 4) -> "OrderedDict[str, dict]":
    """Group frame rows by video (``person_id``), frame order by file name, then slide windows.

    Returns ``{video: {"frames": [image paths], "windows": [[frame idx, ...]], "captions": [...]}}``.
    """

    videos: "OrderedDict[str, dict]" = OrderedDict()
    for s in samples:
        v = videos.setdefault(s.person_id, {"frames": [], "captions": list(s.captions), "base_dir": s.base_dir})
        v["frames"].append(s.image)
    for v in videos.values():
        v["frames"] = sorted(set(v["frames"]))
        idx = [Path(str(i)) for i in range(len(v["frames"]))]
        v["windows"] = [[int(p.name) for p in w] for w in sliding_windows(idx, window=window, stride=stride)]
    return videos


def multi_positive_nce(clip: torch.Tensor, text: torch.Tensor, pids: list[str], scale: float) -> torch.Tensor:
    """Symmetric InfoNCE where every pair with the same video id is a positive."""

    logits = scale * clip @ text.t()
    same = torch.tensor([[a == b for b in pids] for a in pids], device=clip.device)
    def side(lg):
        log_p = lg.log_softmax(dim=1)
        return -(torch.logsumexp(log_p.masked_fill(~same, float("-inf")), dim=1)).mean()
    return 0.5 * (side(logits) + side(logits.t()))


@torch.no_grad()
def retrieval_r1(head, videos, frame_feats, frame_index, text_feats, cap_index, device, shuffle=False, seed=0):
    """Rank-1 / mAP-free quick val: each caption vs every video, video score = max over its windows."""

    rng = random.Random(seed)
    names = list(videos)
    vid_vecs = []
    for name in names:
        v = videos[name]
        rows = []
        for win in v["windows"]:
            r = [frame_index[(name, i)] for i in win]
            if shuffle:
                r = r[:]
                rng.shuffle(r)
            rows.append(r)
        x, m = pad_windows(rows, frame_feats, device)
        vid_vecs.append(head(x, m))
    hits = total = 0
    for qi, name in enumerate(names):
        for c in videos[name]["captions"]:
            q = text_feats[cap_index[c]].to(device)
            scores = torch.stack([(vv @ q).max() for vv in vid_vecs])
            hits += int(int(scores.argmax()) == qi)
            total += 1
    return 100.0 * hits / max(total, 1)


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

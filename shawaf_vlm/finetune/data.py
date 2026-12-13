"""Person-description fine-tune samples from packaged jsonl."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path

from PIL import Image
from torch.utils.data import Dataset, Sampler

# Never train on these *sources* (held-out eval / gated).
# TVPReid *train/val* packaging uses source ``tvpreid`` and is allowed.
FORBIDDEN_SOURCES = frozenset(
    {
        "alexandria",
        "groot",
        "tv_mars",
        "rstpreid_test",
        "tvpreid_test",
    }
)


@dataclass(frozen=True)
class FinetuneSample:
    image: str
    person_id: str
    captions: tuple[str, ...]
    split: str
    source: str
    base_dir: str = ""  # package folder that contains images/
    # Samples with the same non-empty group are positives for each other even
    # across person_ids: action crops whose captions say the same thing
    # ("a person sitting and talking to someone") must not be in-batch negatives.
    group: str = ""


def load_jsonl(path: Path | str) -> list[FinetuneSample]:
    """Load ``train.jsonl`` / ``val.jsonl`` written by ``build_finetune_dataset``."""

    root = Path(path)
    base_dir = str(root.parent.resolve())
    rows: list[FinetuneSample] = []
    with root.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            source = str(record.get("source") or root.parent.name)
            if source.lower() in FORBIDDEN_SOURCES:
                raise ValueError(f"Refusing to load forbidden training source {source!r}")
            captions = record.get("captions") or []
            if isinstance(captions, str):
                captions = [captions]
            captions = tuple(str(c).strip() for c in captions if str(c).strip())
            if not captions:
                continue
            rows.append(
                FinetuneSample(
                    image=str(record["image"]),
                    person_id=str(record["person_id"]),
                    captions=captions,
                    split=str(record.get("split") or "train"),
                    source=source,
                    base_dir=str(record.get("base_dir") or base_dir),
                    group=str(record.get("group") or ""),
                )
            )
    return rows


def merge_sources(jsonl_paths: list[Path | str]) -> list[FinetuneSample]:
    rows: list[FinetuneSample] = []
    for path in jsonl_paths:
        rows.extend(load_jsonl(path))
    return rows


# Sources whose rows of one person_id are consecutive frames of ONE video (file names
# ``<person_id>_fNNN.jpg``). Only these may be stacked into clips; every other source is a
# single crop (PEDES crops lack temporal neighbours, HICO-DET is stills, AVA keyframes).
SEQUENCE_SOURCES = frozenset({"tvpreid"})


def sequence_index(samples: list[FinetuneSample]) -> dict[str, list[int]]:
    """person_id -> row indices in frame order, for ``SEQUENCE_SOURCES`` rows only."""

    out: dict[str, list[int]] = {}
    for index, sample in enumerate(samples):
        if sample.source in SEQUENCE_SOURCES:
            out.setdefault(sample.person_id, []).append(index)
    for pid, rows in out.items():
        rows.sort(key=lambda i: samples[i].image)
    return out


def clip_rows(index: int, samples: list[FinetuneSample], sequences: dict[str, list[int]], num_frames: int) -> list[int]:
    """Row indices of a ``num_frames`` clip for row ``index``.

    A sequence row gets a window of consecutive frames of its own video around it
    (last frame repeated if the video is shorter); any other row is repeated.
    """

    sample = samples[index]
    frames = sequences.get(sample.person_id) if sample.source in SEQUENCE_SOURCES else None
    if not frames:
        return [index] * num_frames
    pos = frames.index(index)
    start = max(0, min(pos - num_frames // 2, len(frames) - num_frames))
    window = frames[start : start + num_frames]
    return window + [window[-1]] * (num_frames - len(window))


class PersonCaptionDataset(Dataset):
    """One image (or a ``num_frames`` clip) + one randomly chosen caption per ``__getitem__``.

    With ``num_frames`` > 1 the pixel item is ``(T, C, H, W)``: see :func:`clip_rows`.
    """

    def __init__(
        self,
        samples: list[FinetuneSample],
        *,
        image_root: Path | str,
        preprocess,
        augment: bool = True,
        seed: int = 0,
        short_caption_prob: float = 0.0,
        num_frames: int = 1,
    ) -> None:
        self.samples = list(samples)
        self.num_frames = max(1, int(num_frames))
        self._sequences = sequence_index(self.samples) if self.num_frames > 1 else {}
        self.short_caption_prob = float(short_caption_prob)
        self.image_root = Path(image_root)
        self.preprocess = preprocess
        self.augment = augment
        self._rng = random.Random(seed)
        self._pid_to_int = {
            pid: index for index, pid in enumerate(sorted({s.person_id for s in self.samples}))
        }
        self._group_to_int = {
            g: index for index, g in enumerate(sorted({s.group for s in self.samples if s.group}))
        }

    def __len__(self) -> int:
        return len(self.samples)

    def person_id_int(self, person_id: str) -> int:
        return self._pid_to_int[person_id]

    def __getitem__(self, index: int):
        sample = self.samples[index]
        caption = self._rng.choice(sample.captions)
        if self.augment and self.short_caption_prob > 0 and self._rng.random() < self.short_caption_prob:
            caption = shorten_caption(caption, self._rng)
        if self.num_frames > 1:
            pixel = self._clip(index)
        else:
            path = _resolve_image(sample, self.image_root)
            image = Image.open(path).convert("RGB")
            if self.augment:
                image = _train_augment(image, self._rng)
            pixel = self.preprocess(image)
        group = self._group_to_int.get(sample.group, -1) if sample.group else -1
        return pixel, caption, self.person_id_int(sample.person_id), group


def _clip_of(dataset: "PersonCaptionDataset", index: int):
    import torch

    rows = clip_rows(index, dataset.samples, dataset._sequences, dataset.num_frames)
    cache: dict[int, object] = {}
    # One augmentation draw per clip (same flip / erase on every frame).
    flip = dataset.augment and dataset._rng.random() < 0.5
    erase_seed = dataset._rng.random() if dataset.augment and dataset._rng.random() < 0.5 else None
    frames = []
    for row in rows:
        if row not in cache:
            image = Image.open(_resolve_image(dataset.samples[row], dataset.image_root)).convert("RGB")
            if flip:
                image = image.transpose(Image.FLIP_LEFT_RIGHT)
            if erase_seed is not None:
                image = _random_erase(image, random.Random(erase_seed))
            cache[row] = dataset.preprocess(image)
        frames.append(cache[row])
    return torch.stack(frames, dim=0)


PersonCaptionDataset._clip = _clip_of  # type: ignore[attr-defined]


def shorten_caption(caption: str, rng: random.Random) -> str:
    """Keep the first sentence or two (eval queries are ~14 tokens; train captions ~32+).

    "The man wears a grey jacket and blue jeans. He carries a black bag." ->
    "The man wears a grey jacket and blue jeans."
    """

    parts = [p.strip() for p in caption.replace("!", ".").split(".") if p.strip()]
    if len(parts) <= 1:
        words = caption.split()
        if len(words) <= 12:
            return caption
        return " ".join(words[: rng.randint(8, 12)])
    keep = 1 if rng.random() < 0.7 else 2
    return ". ".join(parts[:keep]) + "."


def _resolve_image(sample: FinetuneSample, image_root: Path) -> Path:
    candidates = [
        Path(sample.image),
        image_root / sample.image,
    ]
    if sample.base_dir:
        candidates.append(Path(sample.base_dir) / sample.image)
    for path in candidates:
        if path.is_file():
            return path
    raise FileNotFoundError(
        f"Missing image {sample.image!r} (tried {[str(c) for c in candidates]})"
    )


def _train_augment(image: Image.Image, rng: random.Random) -> Image.Image:
    if rng.random() < 0.5:
        image = image.transpose(Image.FLIP_LEFT_RIGHT)
    if rng.random() < 0.5:
        image = _random_erase(image, rng)
    return image


def _random_erase(image: Image.Image, rng: random.Random, area_ratio: float = 0.2) -> Image.Image:
    width, height = image.size
    erase_w = max(1, int(width * (area_ratio ** 0.5) * rng.uniform(0.5, 1.0)))
    erase_h = max(1, int(height * (area_ratio ** 0.5) * rng.uniform(0.5, 1.0)))
    left = rng.randint(0, max(0, width - erase_w))
    top = rng.randint(0, max(0, height - erase_h))
    patch = Image.new(
        "RGB",
        (erase_w, erase_h),
        (rng.randint(0, 255), rng.randint(0, 255), rng.randint(0, 255)),
    )
    out = image.copy()
    out.paste(patch, (left, top))
    return out


class IdentityBalancedSampler(Sampler[int]):
    """Each epoch draws ``per_identity`` random rows per person_id.

    TVPReid windows yield dozens of near-duplicate frames per video while an
    RSTPReid identity has a handful of images; sampling per identity keeps the
    sources balanced and turns the extra frames into temporal augmentation.

    ``contiguous=True`` keeps an identity's rows next to each other (P x K
    batches), so every batch holds real positives for the identity-aware losses.
    With ``world_size > 1`` each rank takes its slice of every global batch of
    ``batch_size * world_size`` rows; ``batch_size`` must be a multiple of
    ``per_identity`` so groups are not split across GPUs.
    """

    def __init__(
        self,
        samples: list[FinetuneSample],
        per_identity: int = 2,
        seed: int = 0,
        *,
        contiguous: bool = False,
        batch_size: int | None = None,
        rank: int = 0,
        world_size: int = 1,
    ) -> None:
        groups: dict[str, list[int]] = {}
        for index, sample in enumerate(samples):
            groups.setdefault(sample.person_id, []).append(index)
        self.groups = list(groups.values())
        self.per_identity = max(1, int(per_identity))
        self.seed = seed
        self.contiguous = bool(contiguous)
        self.batch_size = batch_size
        self.rank = int(rank)
        self.world_size = max(1, int(world_size))
        if self.world_size > 1 and not batch_size:
            raise ValueError("batch_size is required when world_size > 1")
        self._epoch = 0

    def _global_len(self) -> int:
        return len(self.groups) * self.per_identity

    def __len__(self) -> int:
        if self.world_size == 1:
            return self._global_len()
        global_bs = self.batch_size * self.world_size
        return (self._global_len() // global_bs) * self.batch_size

    def __iter__(self):
        rng = random.Random(self.seed + self._epoch)
        self._epoch += 1
        chunks: list[list[int]] = []
        for members in self.groups:
            if len(members) >= self.per_identity:
                chunks.append(rng.sample(members, self.per_identity))
            else:
                chunks.append([rng.choice(members) for _ in range(self.per_identity)])
        if self.contiguous:
            rng.shuffle(chunks)
            picks = [i for chunk in chunks for i in chunk]
        else:
            picks = [i for chunk in chunks for i in chunk]
            rng.shuffle(picks)
        if self.world_size == 1:
            return iter(picks)
        bs = self.batch_size
        global_bs = bs * self.world_size
        mine: list[int] = []
        for start in range(0, (len(picks) // global_bs) * global_bs, global_bs):
            offset = start + self.rank * bs
            mine.extend(picks[offset : offset + bs])
        return iter(mine)


def collate_batch(batch):
    import torch

    pixels = torch.stack([item[0] for item in batch], dim=0)
    captions = [item[1] for item in batch]
    person_ids = torch.tensor([item[2] for item in batch], dtype=torch.long)
    groups = torch.tensor([item[3] if len(item) > 3 else -1 for item in batch], dtype=torch.long)
    return pixels, captions, person_ids, groups

"""CPU tests for fine-tune loss, packaging helpers, and a tiny train smoke."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import torch
from PIL import Image

from shawaf_vlm.finetune.checkpoint import load_finetuned_pe_state, save_finetune_checkpoint
from shawaf_vlm.finetune.data import FinetuneSample, PersonCaptionDataset, load_jsonl
from shawaf_vlm.finetune.losses import identity_infonce


def test_identity_infonce_identical_features_is_finite() -> None:
    feats = torch.randn(4, 8)
    ids = torch.tensor([0, 0, 1, 1])
    loss = identity_infonce(feats, feats, ids, logit_scale=10.0)
    assert torch.isfinite(loss)
    assert float(loss) >= 0.0


def test_identity_infonce_grads_flow() -> None:
    image = torch.randn(3, 5, requires_grad=True)
    text = torch.randn(3, 5, requires_grad=True)
    ids = torch.arange(3)
    loss = identity_infonce(image, text, ids)
    loss.backward()
    assert image.grad is not None and float(image.grad.abs().sum()) > 0


def test_load_jsonl_rejects_forbidden_source(tmp_path: Path) -> None:
    path = tmp_path / "train.jsonl"
    path.write_text(
        json.dumps(
            {
                "image": "images/a.jpg",
                "person_id": "alexandria_1",
                "captions": ["a person"],
                "split": "train",
                "source": "alexandria",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="forbidden"):
        load_jsonl(path)


def test_load_jsonl_allows_tvpreid_train_source(tmp_path: Path) -> None:
    path = tmp_path / "train.jsonl"
    path.write_text(
        json.dumps(
            {
                "image": "images/a.jpg",
                "person_id": "tvpreid_prid_1",
                "captions": ["a person in black"],
                "split": "train",
                "source": "tvpreid",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    rows = load_jsonl(path)
    assert len(rows) == 1 and rows[0].source == "tvpreid"


def test_person_caption_dataset_and_checkpoint_roundtrip(tmp_path: Path) -> None:
    img = tmp_path / "images"
    img.mkdir()
    Image.new("RGB", (32, 64), color=(10, 20, 30)).save(img / "a.jpg")
    samples = [
        FinetuneSample(
            image="images/a.jpg",
            person_id="rstpreid_1",
            captions=("a boy in black", "boy wearing black"),
            split="train",
            source="rstpreid",
        )
    ]

    def preprocess(image):
        import torchvision.transforms.functional as TF

        return TF.to_tensor(image.resize((16, 16)))

    ds = PersonCaptionDataset(samples, image_root=tmp_path, preprocess=preprocess, augment=False)
    pixel, caption, pid, group = ds[0]
    assert group == -1
    assert pixel.shape[0] == 3
    assert isinstance(caption, str) and caption
    assert int(pid) == 0

    model = torch.nn.Linear(3, 3)
    ckpt = tmp_path / "best.pt"
    save_finetune_checkpoint(
        ckpt,
        model,
        base_key="pe_core_b16",
        base_checkpoint="hf-hub:timm/PE-Core-B-16",
        epoch=0,
        metrics={"val_loss": 1.0},
    )
    fresh = torch.nn.Linear(3, 3)
    meta = load_finetuned_pe_state(ckpt, fresh, strict=True)
    assert meta["base_key"] == "pe_core_b16"
    assert meta["epoch"] == 0


def test_train_pe_smoke_max_steps(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    open_clip = pytest.importorskip("open_clip")

    # Tiny fake open_clip stand-in so the test stays offline and fast.
    class _Tok:
        def __call__(self, texts):
            return torch.zeros(len(texts), 4, dtype=torch.long)

    class _Fake(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.visual = torch.nn.Linear(3 * 8 * 8, 8)
            self.text = torch.nn.Linear(4, 8)
            self.logit_scale = torch.nn.Parameter(torch.tensor(2.0))

        def encode_image(self, pixels):
            flat = pixels.reshape(pixels.shape[0], -1)
            return self.visual(flat)

        def encode_text(self, tokens):
            return self.text(tokens.float())

    def fake_create(name):
        model = _Fake()

        def preprocess(image):
            import torchvision.transforms.functional as TF

            return TF.to_tensor(image.resize((8, 8)))

        return model, preprocess

    monkeypatch.setattr(open_clip, "create_model_from_pretrained", fake_create)
    monkeypatch.setattr(open_clip, "get_tokenizer", lambda name: _Tok())

    images = tmp_path / "images"
    images.mkdir()
    rows = []
    for i in range(4):
        Image.new("RGB", (24, 48), color=(i * 40, 10, 10)).save(images / f"{i}.jpg")
        rows.append(
            {
                "image": f"images/{i}.jpg",
                "person_id": f"rstpreid_{i // 2}",
                "captions": [f"person {i} in black"],
                "split": "train",
                "source": "rstpreid",
            }
        )
    train_jsonl = tmp_path / "train.jsonl"
    train_jsonl.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    from shawaf_vlm.finetune.train import FinetuneConfig, train_pe

    out = tmp_path / "out"
    best = train_pe(
        FinetuneConfig(
            base_key="pe_core_b16",
            train_jsonl=[str(train_jsonl)],
            val_jsonl=[str(train_jsonl)],
            image_root=str(tmp_path),
            output_dir=str(out),
            epochs=1,
            batch_size=2,
            device="cpu",
            max_steps=2,
            num_workers=0,
            log_every=1,
            warmup_steps=0,
            use_lora=False,
            unfreeze_last_blocks=None,
        )
    )
    assert Path(best).is_file()


def test_drop_blocks_and_checkpoint_roundtrip(tmp_path: Path) -> None:
    from shawaf_vlm.finetune.prune import SkipBlocks, drop_blocks, tower_blocks

    def build():
        model = torch.nn.Module()
        model.visual = torch.nn.Module()
        model.visual.trunk = torch.nn.Module()
        model.visual.trunk.blocks = torch.nn.ModuleList(torch.nn.Linear(4, 4) for _ in range(6))
        model.text = torch.nn.Module()
        model.text.transformer = torch.nn.Module()
        model.text.transformer.resblocks = torch.nn.ModuleList(torch.nn.Linear(4, 4) for _ in range(8))
        return model

    model = build()
    keep_ref = model.visual.trunk.blocks[5]
    with SkipBlocks(model, "vision", [1, 2]):
        assert type(tower_blocks(model, "vision")[1]).__name__ == "_Identity"
    assert tower_blocks(model, "vision")[1] is not None and len(tower_blocks(model, "vision")) == 6

    drop_blocks(model, "vision", [0, 3])
    drop_blocks(model, "text", [7])
    assert len(model.visual.trunk.blocks) == 4 and model.visual.trunk.blocks[3] is keep_ref
    assert len(model.text.transformer.resblocks) == 7

    ckpt = tmp_path / "pruned.pt"
    save_finetune_checkpoint(
        ckpt, model, base_key="pe_core_b16", base_checkpoint="x", epoch=0,
        extra={"pruned": {"vision": [0, 3], "text": [7]}},
    )
    fresh = build()
    load_finetuned_pe_state(ckpt, fresh, strict=True)
    assert len(fresh.visual.trunk.blocks) == 4
    assert torch.equal(fresh.visual.trunk.blocks[3].weight, keep_ref.weight)


def test_distill_loss_zero_when_student_matches_teacher() -> None:
    from shawaf_vlm.finetune.losses import distill_loss

    img, txt = torch.randn(4, 8), torch.randn(4, 8)
    assert float(distill_loss(img, txt, img, txt, logit_scale=10.0)) < 1e-5
    assert float(distill_loss(img, txt, torch.randn(4, 8), txt, logit_scale=10.0)) > 0.0


def test_identity_balanced_sampler_draws_per_identity() -> None:
    from shawaf_vlm.finetune.data import IdentityBalancedSampler

    samples = [
        FinetuneSample(image=f"{i}.jpg", person_id="tvp_a", captions=("x",), split="train", source="tvpreid")
        for i in range(50)
    ] + [
        FinetuneSample(image="r.jpg", person_id="rstp_b", captions=("y",), split="train", source="rstpreid")
    ]
    sampler = IdentityBalancedSampler(samples, per_identity=2, seed=0)
    picks = list(sampler)
    assert len(picks) == len(sampler) == 4
    assert sum(1 for i in picks if samples[i].person_id == "tvp_a") == 2
    assert sum(1 for i in picks if samples[i].person_id == "rstp_b") == 2


def test_lora_wraps_vision_attn_and_exports_merged_keys() -> None:
    from shawaf_vlm.finetune.lora import LoRALinear, apply_lora, lora_export_state_dict

    class Block(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.attn = torch.nn.Module()
            self.attn.qkv = torch.nn.Linear(8, 24)
            self.attn.proj = torch.nn.Linear(8, 8)

    class Fake(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.visual = torch.nn.Sequential(Block(), Block())
            self.transformer = torch.nn.Module()
            self.transformer.resblocks = torch.nn.ModuleList([Block()])

    model = Fake()
    # named paths: visual.0.attn.qkv etc. — Sequential uses indices
    wrapped = apply_lora(model, rank=4, on_text=True)
    assert wrapped, "expected LoRA targets"
    assert all(isinstance(model.get_submodule(n), LoRALinear) for n in wrapped)
    exported = lora_export_state_dict(model)
    assert any(k.endswith("attn.qkv.weight") or k.endswith("qkv.weight") for k in exported)
    assert not any("lora_A" in k for k in exported)


def test_pk_sampler_shards_global_batches_without_splitting_identities():
    import random

    from shawaf_vlm.finetune.data import FinetuneSample, IdentityBalancedSampler

    rows = [FinetuneSample(f"{p}_{i}.jpg", f"p{p}", ("c",), "train", "rstpreid") for p in range(20) for i in range(3)]
    bs, world = 4, 2
    shards = [list(IdentityBalancedSampler(rows, 2, seed=1, contiguous=True, batch_size=bs, rank=r, world_size=world))
              for r in range(world)]
    assert len(shards[0]) == len(shards[1]) == (40 // (bs * world)) * bs
    assert not set(shards[0]) & set(shards[1])
    for shard in shards:
        for start in range(0, len(shard), 2):  # every K=2 pair is one identity
            assert rows[shard[start]].person_id == rows[shard[start + 1]].person_id
    random.seed(0)


def test_shorten_caption_keeps_first_sentence():
    import random

    from shawaf_vlm.finetune.data import shorten_caption

    rng = random.Random(0)
    out = {shorten_caption("A man in a grey jacket. He carries a bag. He walks.", rng) for _ in range(30)}
    assert "A man in a grey jacket." in out
    assert all(o.startswith("A man in a grey jacket") for o in out)


def test_sdm_loss_prefers_matching_pairs():
    import torch

    from shawaf_vlm.finetune.losses import sdm_loss

    torch.manual_seed(0)
    image = torch.randn(8, 16)
    ids = torch.arange(8) // 2
    good = sdm_loss(image, image + 0.01 * torch.randn(8, 16), ids, logit_scale=20.0)
    bad = sdm_loss(image, torch.randn(8, 16), ids, logit_scale=20.0)
    assert good < bad


def test_lora_weight_property_trains_through_direct_weight_reads():
    import torch
    import torch.nn.functional as F

    from shawaf_vlm.finetune.lora import LoRALinear

    layer = LoRALinear(torch.nn.Linear(6, 4), rank=2)
    torch.nn.init.normal_(layer.lora_B)
    x = torch.randn(3, 6)
    # Same output whether a caller uses forward() or reads .weight (like nn.MultiheadAttention).
    assert torch.allclose(layer(x), F.linear(x, layer.weight, layer.bias), atol=1e-6)
    F.linear(x, layer.weight, layer.bias).sum().backward()
    assert layer.lora_A.grad is not None and layer.lora_B.grad is not None


def test_simple_resize_spec_accepts_pe_preprocess_and_rejects_letterbox():
    from torchvision import transforms as T

    from shawaf_vlm.models.frame_encoders import rect_preprocess, simple_resize_spec

    pe = T.Compose([T.Resize((224, 224)), T.ToTensor(), T.Normalize([0.5] * 3, [0.5] * 3)])
    assert simple_resize_spec(pe) == (224, 224, (0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
    assert simple_resize_spec(rect_preprocess(pe, (256, 128)))[:2] == (256, 128)
    assert simple_resize_spec(T.Compose([T.Resize(224), T.CenterCrop(224), T.ToTensor()])) is None


def test_positive_mask_groups_link_different_identities():
    from shawaf_vlm.finetune.losses import positive_mask

    ids = torch.tensor([0, 0, 1, 2])
    groups = torch.tensor([-1, -1, 5, 5])
    m = positive_mask(ids, groups)
    assert m[0, 1] and m[2, 3] and m[3, 2]
    assert not m[0, 2] and not m[1, 3]
    # -1 never matches another -1 across identities
    m2 = positive_mask(torch.tensor([0, 1]), torch.tensor([-1, -1]))
    assert not m2[0, 1]


def test_action_captions_are_clean_phrases():
    import random

    from shawaf_vlm.finetune.action_captions import (
        ava_captions, ava_signature, hico_captions, hico_phrases, hico_signature,
    )

    rng = random.Random(0)
    caps = ava_captions(["walk", "carry/hold (an object)"], rng, n=3)
    assert caps and all(isinstance(c, str) and c for c in caps)
    assert ava_signature(["walk"]) == ava_signature(["walk"])
    pairs = [("sitting on", "chair"), ("lying on", "chair"), ("holding", "cell_phone"), ("talking on", "cell_phone")]
    assert hico_phrases(pairs) == ["talking on a phone", "sitting on a chair"]  # one verb per object
    assert hico_phrases([("riding", "x_y"), ("feeding", "x_y")]) == hico_phrases([("feeding", "x_y"), ("riding", "x_y")])
    assert hico_phrases([("aa", "dog"), ("bb", "dog")]) == hico_phrases([("bb", "dog"), ("aa", "dog")])
    for c in hico_captions(pairs, rng, n=3):
        assert " and and " not in c and "lying" not in c
    assert hico_signature(pairs) == hico_signature(list(reversed(pairs)))

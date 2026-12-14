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


def test_lora_text_mha_in_proj_gets_grads_through_encode_path():
    """Text MultheadAttention fused QKV must train when on_text=True."""

    import torch

    from shawaf_vlm.finetune.lora import LoRAInProj, apply_lora, lora_export_state_dict

    class FakeText(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.visual = torch.nn.Module()
            self.visual.attn = torch.nn.Module()
            self.visual.attn.qkv = torch.nn.Linear(8, 24)
            self.visual.attn.proj = torch.nn.Linear(8, 8)
            self.transformer = torch.nn.Module()
            block = torch.nn.Module()
            block.attn = torch.nn.MultiheadAttention(8, 2, batch_first=True)
            self.transformer.resblocks = torch.nn.ModuleList([block])

        def encode_text(self, tokens: torch.Tensor) -> torch.Tensor:
            # tokens unused; drive the patched MHA like open_clip residual blocks.
            x = torch.randn(2, 5, 8, requires_grad=True)
            out, _ = self.transformer.resblocks[0].attn(x, x, x, need_weights=False)
            return out.mean(dim=1)

    model = FakeText()
    wrapped = apply_lora(model, rank=2, on_text=True)
    assert any(w.endswith("in_proj_lora") for w in wrapped)
    attn = model.transformer.resblocks[0].attn
    assert isinstance(attn.in_proj_lora, LoRAInProj)
    tokens = torch.randint(0, 10, (2, 5))
    model.encode_text(tokens).sum().backward()
    assert attn.in_proj_lora.lora_A.grad is not None
    assert attn.in_proj_lora.lora_B.grad is not None
    exported = lora_export_state_dict(model)
    assert any(k.endswith("in_proj_weight") for k in exported)
    assert not any("in_proj_lora" in k for k in exported)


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


def test_wise_ft_alpha_interpolates_between_base_and_finetune(tmp_path: Path) -> None:
    from shawaf_vlm.finetune.checkpoint import wise_ft_blend

    def make() -> torch.nn.Module:
        torch.manual_seed(0)
        net = torch.nn.Sequential(torch.nn.Linear(4, 3), torch.nn.LayerNorm(3))
        net.register_buffer("steps", torch.tensor(7))
        return net

    base_state = {k: v.clone() for k, v in make().state_dict().items()}
    tuned = make()
    with torch.no_grad():
        for p in tuned.parameters():
            p.add_(1.0)
        tuned.steps.fill_(99)
    ckpt = tmp_path / "ft.pt"
    save_finetune_checkpoint(ckpt, tuned, base_key="toy", base_checkpoint="toy", epoch=0)

    for alpha, shift in ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0)):
        model = make()
        meta = load_finetuned_pe_state(ckpt, model, strict=True, alpha=alpha)
        assert meta["wise_ft_alpha"] == alpha
        for key, value in model.state_dict().items():
            if key == "steps":
                assert int(value) == 99  # integer buffers come from the checkpoint
            else:
                assert torch.allclose(value, base_state[key] + shift)

    with pytest.raises(ValueError):
        wise_ft_blend(base_state, tuned.state_dict(), 1.5)


def test_wise_ft_alpha_env_default(monkeypatch: pytest.MonkeyPatch) -> None:
    from shawaf_vlm.finetune.checkpoint import wise_ft_alpha_from_env

    monkeypatch.delenv("SHAWAF_FT_ALPHA", raising=False)
    assert wise_ft_alpha_from_env() == 1.0
    monkeypatch.setenv("SHAWAF_FT_ALPHA", "0.25")
    assert wise_ft_alpha_from_env() == 0.25


# ---------------------------------------------------------------- model families

class _FakeIV2(torch.nn.Module):
    """Module names shaped like InternVideo2 CLIP-S (vision_encoder.blocks / text_encoder.transformer)."""

    def __init__(self, dim: int = 8):
        super().__init__()
        self.vision_encoder = torch.nn.Module()
        self.vision_encoder.patch_embed = torch.nn.Linear(3, dim)
        block = torch.nn.Module()
        block.attn = torch.nn.Module()
        block.attn.qkv = torch.nn.Linear(dim, dim)
        block.attn.proj = torch.nn.Linear(dim, dim)
        block.mlp = torch.nn.Module()
        block.mlp.fc1 = torch.nn.Linear(dim, dim)
        block.mlp.fc2 = torch.nn.Linear(dim, dim)
        self.vision_encoder.blocks = torch.nn.ModuleList([block])
        self.vision_encoder.clip_projector = torch.nn.Linear(dim, dim)
        self.vision_align = torch.nn.Linear(dim, dim)
        self.text_encoder = torch.nn.Module()
        self.text_encoder.embedding_layer = torch.nn.Embedding(16, dim)
        tblock = torch.nn.Module()
        mha = torch.nn.Module()
        mha.qkv_proj = torch.nn.Linear(dim, dim)
        mha.out_proj = torch.nn.Linear(dim, dim)
        tblock.pre_norm_mha = torch.nn.ModuleList([torch.nn.LayerNorm(dim), mha])
        tblock.pre_norm_ffn = torch.nn.Sequential(
            torch.nn.LayerNorm(dim), torch.nn.Linear(dim, dim), torch.nn.GELU(), torch.nn.Dropout(0.0), torch.nn.Linear(dim, dim)
        )
        self.text_encoder.transformer = torch.nn.ModuleList([tblock])
        self.temp = torch.nn.Parameter(torch.tensor(0.0121))
        self.tokenizer = lambda texts: torch.tensor([[len(t) % 16, 1, 2] for t in texts])
        self.seen_shapes: list[tuple[int, ...]] = []

    def encode_vision(self, video):  # (B, T, C, H, W)
        self.seen_shapes.append(tuple(video.shape))
        x = self.vision_encoder.patch_embed(video.mean(dim=(3, 4)))  # B, T, D
        blk = self.vision_encoder.blocks[0]
        x = x + blk.attn.proj(blk.attn.qkv(x)) + blk.mlp.fc2(blk.mlp.fc1(x))
        return self.vision_align(self.vision_encoder.clip_projector(x.mean(1)))

    def encode_text(self, tokens):
        x = self.text_encoder.embedding_layer(tokens)
        blk = self.text_encoder.transformer[0]
        mha = blk.pre_norm_mha[1]
        x = x + mha.out_proj(mha.qkv_proj(blk.pre_norm_mha[0](x)))
        x = x + blk.pre_norm_ffn(x)
        return x.mean(1)


def test_internvideo2_lora_targets_cover_both_towers():
    from shawaf_vlm.finetune.families import internvideo2_lora_targets

    model = _FakeIV2()
    attn = internvideo2_lora_targets(model, on_text=True, mlp=False)
    assert attn == [
        "vision_encoder.blocks.0.attn.qkv", "vision_encoder.blocks.0.attn.proj",
        "text_encoder.transformer.0.pre_norm_mha.1.qkv_proj", "text_encoder.transformer.0.pre_norm_mha.1.out_proj",
    ]
    full = internvideo2_lora_targets(model, on_text=True, mlp=True)
    assert "vision_encoder.blocks.0.mlp.fc1" in full and "text_encoder.transformer.0.pre_norm_ffn.4" in full
    assert not any("clip_projector" in t for t in full)
    assert all(t.startswith("vision_encoder") for t in internvideo2_lora_targets(model, on_text=False, mlp=True))


def test_logit_scale_of_reads_internvideo2_temperature():
    import math

    from shawaf_vlm.finetune.families import is_temperature_param, logit_scale_of

    model = _FakeIV2()
    assert math.isclose(float(logit_scale_of(model, "cpu").exp()), 1 / 0.0121, rel_tol=1e-4)
    assert is_temperature_param("internvideo2", "temp")
    assert not is_temperature_param("internvideo2", "text_encoder.temperature_proj")


def _rows(tmp_path: Path) -> list:
    images = tmp_path / "images"
    images.mkdir(exist_ok=True)
    rows = []
    for f in range(5):  # one TVPReid video, 5 frames
        name = f"images/tvpreid_prid_v1_f{f:03d}.jpg"
        Image.new("RGB", (16, 32), color=(f * 50, 0, 0)).save(tmp_path / name)
        rows.append(FinetuneSample(name, "tvpreid_prid_v1", ("a man walking",), "train", "tvpreid"))
    for i in range(3):  # three crops of one RSTPReid identity: different cameras, never one clip
        name = f"images/rstp_{i}.jpg"
        Image.new("RGB", (16, 32), color=(0, i * 80, 0)).save(tmp_path / name)
        rows.append(FinetuneSample(name, "rstpreid_7", ("a woman in green",), "train", "rstpreid"))
    return rows


def test_clip_rows_use_real_sequences_only(tmp_path: Path):
    from shawaf_vlm.finetune.data import clip_rows, sequence_index

    rows = _rows(tmp_path)
    seq = sequence_index(rows)
    assert list(seq) == ["tvpreid_prid_v1"]
    assert clip_rows(0, rows, seq, 3) == [0, 1, 2]
    assert clip_rows(4, rows, seq, 3) == [2, 3, 4]
    assert clip_rows(2, rows, seq, 8) == [0, 1, 2, 3, 4, 4, 4, 4]  # short video: pad with last frame
    assert clip_rows(6, rows, seq, 4) == [6, 6, 6, 6]  # a crop is repeated, never mixed with its identity's other crops


def test_person_caption_dataset_returns_clips(tmp_path: Path):
    import torchvision.transforms.functional as TF

    rows = _rows(tmp_path)
    ds = PersonCaptionDataset(rows, image_root=tmp_path, preprocess=lambda im: TF.to_tensor(im.resize((8, 8))),
                              augment=True, num_frames=4)
    clip, caption, pid, group = ds[1]
    assert clip.shape == (4, 3, 8, 8)
    assert not torch.equal(clip[0], clip[1])  # consecutive real frames differ
    still, *_ = ds[6]
    assert all(torch.equal(still[0], still[k]) for k in range(4))
    single = PersonCaptionDataset(rows, image_root=tmp_path, preprocess=lambda im: TF.to_tensor(im.resize((8, 8))))
    assert single[0][0].shape == (3, 8, 8)


def _write_train_jsonl(tmp_path: Path) -> Path:
    rows = _rows(tmp_path)
    path = tmp_path / "train.jsonl"
    path.write_text("\n".join(json.dumps({"image": r.image, "person_id": r.person_id, "captions": list(r.captions),
                                          "split": "train", "source": r.source}) for r in rows) + "\n", encoding="utf-8")
    return path


def test_train_internvideo2_family_smoke(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from shawaf_vlm.finetune import families
    from shawaf_vlm.finetune.train import FinetuneConfig, train_pe

    fake = _FakeIV2()
    monkeypatch.setattr(families, "build_internvideo2", lambda checkpoint=None: fake)
    train_jsonl = _write_train_jsonl(tmp_path)
    out = tmp_path / "out"
    best = train_pe(FinetuneConfig(
        family="internvideo2", num_frames=2, train_jsonl=[str(train_jsonl)], val_jsonl=[str(train_jsonl)],
        image_root=str(tmp_path), output_dir=str(out), epochs=1, batch_size=4, samples_per_identity=2,
        device="cpu", max_steps=2, num_workers=0, log_every=1, warmup_steps=0, use_lora=True, lora_rank=2,
        lora_mlp=True, train_vision_head=True, grad_checkpoint=True, fit="letterbox", sdm_weight=1.0,
    ))
    assert any(s[1] == 2 for s in fake.seen_shapes), "training items must be 2-frame clips"
    payload = torch.load(best, map_location="cpu", weights_only=False)
    assert payload["base_key"] == "internvideo2"
    assert payload["extra"]["family"] == "internvideo2" and payload["extra"]["num_frames"] == 2
    keys = set(payload["state_dict"])
    assert "vision_encoder.blocks.0.attn.qkv.weight" in keys
    assert not any("lora_" in k or ".base." in k for k in keys)
    assert not fake.temp.requires_grad  # temperature frozen like PE's logit_scale

    # Eval-side WiSE load into a fresh model: alpha 0 = base weights.
    fresh = _FakeIV2()
    base_w = fresh.vision_encoder.blocks[0].attn.qkv.weight.detach().clone()
    load_finetuned_pe_state(best, fresh, strict=False, alpha=0.0)
    assert torch.allclose(fresh.vision_encoder.blocks[0].attn.qkv.weight, base_w)


def test_train_mobileclip2_family_resolves_config(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    open_clip = pytest.importorskip("open_clip")
    from shawaf_vlm.finetune.train import BASE_CHECKPOINTS, FinetuneConfig, resolve_family, train_pe

    created = []

    class _Fake(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.visual = torch.nn.Linear(3 * 8 * 8, 8)
            self.text = torch.nn.Linear(4, 8)
            self.logit_scale = torch.nn.Parameter(torch.tensor(2.0))

        def encode_image(self, pixels):
            return self.visual(pixels.reshape(pixels.shape[0], -1))

        def encode_text(self, tokens):
            return self.text(tokens.float())

    def fake_create(name):
        created.append(name)
        import torchvision.transforms.functional as TF

        return _Fake(), (lambda im: TF.to_tensor(im.resize((8, 8))))

    monkeypatch.setattr(open_clip, "create_model_from_pretrained", fake_create)
    monkeypatch.setattr(open_clip, "get_tokenizer", lambda name: (lambda texts: torch.zeros(len(texts), 4)))
    cfg = FinetuneConfig(family="mobileclip2_b")
    assert resolve_family(cfg) == "mobileclip2_b" and cfg.base_key == "mobileclip2_b"
    with pytest.raises(KeyError):
        resolve_family(FinetuneConfig(family="siglip2"))  # So400m: zero-shot only
    train_jsonl = _write_train_jsonl(tmp_path)
    best = train_pe(FinetuneConfig(
        family="mobileclip2_b", train_jsonl=[str(train_jsonl)], image_root=str(tmp_path),
        output_dir=str(tmp_path / "o"), epochs=1, batch_size=4, device="cpu", max_steps=1, num_workers=0,
        warmup_steps=0, use_lora=False, unfreeze_last_blocks=None, fit="native",
    ))
    assert created == [BASE_CHECKPOINTS["mobileclip2_b"]] == ["hf-hub:timm/MobileCLIP2-B-OpenCLIP"]
    assert torch.load(best, map_location="cpu", weights_only=False)["extra"]["num_frames"] == 1


def test_paper_families_have_registry_keys_and_envs():
    from shawaf_vlm.finetune.families import FAMILIES, PAPER_FAMILIES
    from shawaf_vlm.models.registry import all_specs

    specs = all_specs()
    assert PAPER_FAMILIES == ("pe_core_b16", "mobileclip2_b", "siglip2_b16")
    for fam in PAPER_FAMILIES:
        info = FAMILIES[fam]
        assert fam in specs and info.ft_registry_key in specs
        assert specs[info.ft_registry_key].checkpoint == f"local:{info.ft_env}"
    assert FAMILIES["siglip2_b16"].head_prefixes == ("visual.trunk.attn_pool",)

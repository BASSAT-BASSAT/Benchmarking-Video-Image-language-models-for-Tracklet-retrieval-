"""Temporal head: starts as mean pooling, becomes order-aware once the gate opens."""

import torch
import torch.nn.functional as F

from shawaf_vlm.finetune.data import FinetuneSample
from shawaf_vlm.temporal_head import TemporalHead, load_head, multi_positive_nce, pad_windows, save_head, sequence_windows


def test_untrained_head_is_mean_pooling():
    torch.manual_seed(0)
    x = F.normalize(torch.randn(3, 8, 32), dim=-1)
    head = TemporalHead(32, layers=1, heads=4).eval()
    assert torch.allclose(head(x), F.normalize(x.mean(1), dim=-1), atol=1e-6)


def test_open_gate_is_order_sensitive_and_masks_padding():
    torch.manual_seed(0)
    x = F.normalize(torch.randn(2, 8, 32), dim=-1)
    head = TemporalHead(32, layers=1, heads=4, dropout=0.0).eval()
    with torch.no_grad():
        head.gate.fill_(1.0)
    assert not torch.allclose(head(x), head(x.flip(1)), atol=1e-4)
    padded = torch.cat([x[:1, :5], torch.zeros(1, 3, 32)], dim=1)
    mask = torch.tensor([[True] * 5 + [False] * 3])
    assert torch.allclose(head(padded, mask), head(x[:1, :5]), atol=1e-5)


def test_save_load_roundtrip(tmp_path):
    head = TemporalHead(16, layers=1, heads=2)
    with torch.no_grad():
        head.gate.fill_(0.3)
    save_head(head, tmp_path / "h.pt", val_r1=1.0)
    back = load_head(tmp_path / "h.pt")
    x = torch.randn(1, 4, 16)
    assert torch.allclose(back(x), head.eval()(x), atol=1e-6)


def test_sequence_windows_and_loss():
    rows = [FinetuneSample(image=f"images/v{v}_f{i:03d}.jpg", person_id=f"v{v}", captions=(f"cap {v}",),
                           split="train", source="tvpreid") for v in range(2) for i in reversed(range(12))]
    vids = sequence_windows(rows, window=8, stride=4)
    assert list(vids) == ["v0", "v1"] and vids["v0"]["frames"][0].endswith("f000.jpg")
    assert vids["v0"]["windows"] == [list(range(0, 8)), list(range(4, 12))]
    feats = F.normalize(torch.randn(24, 16), dim=-1)
    x, m = pad_windows([[0, 1, 2], [3, 4]], feats, "cpu")
    assert x.shape == (2, 3, 16) and m.tolist() == [[True] * 3, [True, True, False]]
    clip, text = F.normalize(torch.randn(4, 16), dim=-1), F.normalize(torch.randn(4, 16), dim=-1)
    loss = multi_positive_nce(clip, text, ["a", "a", "b", "c"], 100.0)
    assert torch.isfinite(loss) and loss > 0

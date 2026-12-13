"""Pure parts of the deployment benchmark (no GPU, no checkpoints)."""

from __future__ import annotations

import numpy as np
import pytest

from shawaf_vlm import deploy_bench as db

PROTO = {"window": 8, "stride": 4, "max_frames": 16, "sample_fps": 8.0}


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, (0, 0)),
        (1, (1, 1)),  # short tracklets: one window (frames repeated up to 8)
        (8, (1, 8)),
        (9, (2, 9)),  # starts 0, 1 (last start appended)
        (12, (2, 12)),  # starts 0, 4
        (13, (3, 13)),  # starts 0, 4, 5
        (16, (3, 16)),  # starts 0, 4, 8
        (60, (3, 16)),  # capped at max_frames
    ],
)
def test_protocol_windows(n: int, expected: tuple[int, int]) -> None:
    assert db.protocol_windows(n, 8, 4, 16) == expected


def test_windowing_stats_full_length_and_dataset() -> None:
    full = db.windowing_stats(None, PROTO)
    assert full["source"] == "protocol_full_length"
    assert full["mean_windows_per_tracklet"] == 3.0
    assert full["mean_frames_per_tracklet"] == 16.0
    data = db.windowing_stats([4, 12, 60], PROTO)
    assert data["source"] == "dataset"
    assert data["mean_windows_per_tracklet"] == pytest.approx((1 + 2 + 3) / 3)
    assert data["mean_frames_per_tracklet"] == pytest.approx((4 + 12 + 16) / 3)


def test_windowing_follows_protocol_numbers() -> None:
    other = db.windowing_stats(None, {"window": 8, "stride": 8, "max_frames": 32})
    assert other["mean_windows_per_tracklet"] == 4.0


def test_storage_table() -> None:
    st = db.storage_table(512, 3.0)
    assert st["per_window"]["fp32"]["bytes_per_tracklet"] == 512 * 3 * 4
    assert st["per_window"]["fp16"]["bytes_per_tracklet"] == 512 * 3 * 2
    assert st["per_window"]["int8"]["bytes_per_tracklet"] == 512 * 3
    assert st["per_window"]["fp32"]["gb_per_1m_tracklets"] == pytest.approx(6.144)
    assert st["pooled"]["fp16"]["gb_per_1m_tracklets"] == pytest.approx(1.024)


def test_latency_stats_and_recall() -> None:
    st = db.latency_stats([1.0, 2.0, 3.0, 4.0, 10.0])
    assert st["median_ms"] == 3.0
    assert st["p90_ms"] == pytest.approx(7.6)
    assert db.latency_stats([]) == {"n": 0}
    exact = np.array([[0, 1, 2, 3], [4, 5, 6, 7]])
    approx = np.array([[0, 1, 9, 9], [7, 6, 5, 4]])
    assert db.recall_at_k(approx, exact, k=4) == pytest.approx((0.5 + 1.0) / 2)


def test_exact_topk_numpy_matches_argsort() -> None:
    g, c = db.clustered_embeddings(1000, 16, seed=1)
    q, _ = db.clustered_embeddings(5, 16, seed=2, centers=c)
    assert np.allclose(np.linalg.norm(g, axis=1), 1.0, atol=1e-5)
    got = db.exact_topk_numpy(g, q, 10, chunk=128)
    ref = np.argsort(-(q @ g.T), axis=1)[:, :10]
    assert (got == ref).all()


def test_gpu_slug() -> None:
    assert db.gpu_slug("NVIDIA GeForce RTX 5070 Laptop GPU") == "rtx-5070-laptop"
    assert db.gpu_slug("Tesla T4") == "tesla-t4"
    assert db.gpu_slug(None) == "cpu"


def _payload(model: str, dim: int) -> dict:
    lat = {"median_ms": 2.0, "p90_ms": 3.0}
    return {
        "schema": db.SCHEMA,
        "model": model,
        "gpu_slug": "tesla-t4",
        "settings": {"precision": "fp16", "frames_source": "synthetic"},
        "windowing": {"mean_windows_per_tracklet": 3.0, "sample_fps": 8.0},
        "model_info": {"embed_dim": dim, "load_s": 1.5},
        "visual": {
            "clip_latency_b1": {"median_ms": 20.0, "p90_ms": 25.0},
            "throughput": [
                {"batch": 1, "status": "ok", "clips_per_s": 50.0, "frames_per_s": 400.0, "tracklets_per_s": 16.7, "peak_vram_mb": 300.0},
                {"batch": 8, "status": "ok", "clips_per_s": 120.0, "frames_per_s": 720.0, "tracklets_per_s": 40.0, "peak_vram_mb": 900.0},
                {"batch": 64, "status": "oom"},
            ],
        },
        "text": {"latency_b1": lat, "throughput": [{"batch": 8, "status": "ok", "queries_per_s": 900.0}]},
        "storage": db.storage_table(dim, 3.0),
        "search": {
            "gallery_sizes": [
                {"n_vectors": 100_000, "status": "ok", "methods": {
                    "torch_exact": {"status": "ok", "latency": {"median_ms": 0.5}, "recall_at_10": 1.0},
                    "faiss_hnsw": {"status": "ok", "latency": {"median_ms": 0.2}, "recall_at_10": 0.97},
                }},
                {"n_vectors": 1_000_000, "status": "skipped_ram"},
            ]
        },
        "errors": [],
    }


def test_summary_tables() -> None:
    md = db.build_summary([_payload("pe_core_s16", 512), _payload("irra", 512)])
    assert "## Scenario A: indexed footage search" in md
    assert "## Scenario B: live ingestion" in md
    assert "### Storage per tracklet" in md
    # Scenario B row: best batch is 8 (highest clips/s); OOM batch listed; persons = 720 / 8 fps.
    row = next(line for line in md.splitlines() if line.startswith("| tesla-t4 | irra | fp16 | synthetic"))
    assert "| 8 | 120.0 | 720.0 | 40.0 | 90.0 | 900 | 64 |" in row
    # Scenario A: online total = text 2.0 + exact GPU 0.5.
    a_row = next(line for line in md.splitlines() if line.startswith("| tesla-t4 | pe_core_s16 | fp16 | 512 |"))
    assert a_row.rstrip().endswith("| 2.50 |")
    assert "0.200 (0.970)" in a_row
    # Search table appears once per (gpu, dim), with the skipped size marked.
    assert md.count("### Search latency vs gallery size (tesla-t4, dim 512") == 1
    assert "| 1,000,000 | skipped" in md
    assert db.online_query_ms(_payload("x", 512), 100_000, "faiss_hnsw") == pytest.approx(2.2)

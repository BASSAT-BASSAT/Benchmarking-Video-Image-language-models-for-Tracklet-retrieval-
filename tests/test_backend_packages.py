"""Contract tests for the backend packages. No checkpoint is loaded."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from ai.packages import detect_events, index_video, search
from ai.packages.vendor.manifest import EVENT_LABELS, package_manifest, sha256_file

FORBIDDEN = {"person_id", "personId", "pid", "identity", "identity_id", "identityId"}


class _IndexEncoder:
    def encode_videos(self, videos, batch_size=4):
        out = np.zeros((len(videos), 4), dtype=np.float32)
        out[:, 0] = 1.0
        return out

    def encode_texts(self, texts, batch_size=32):
        out = np.zeros((len(texts), 4), dtype=np.float32)
        for index, text in enumerate(texts):
            column = 0 if "red" in str(text).lower() else 1
            out[index, column] = 1.0
        return out


class _EventEncoder:
    def encode_videos(self, videos, batch_size=4):
        out = np.zeros((len(videos), 5), dtype=np.float32)
        out[:, 4] = 1.0
        return out

    def encode_texts(self, texts, batch_size=32):
        columns = {
            "fight": 0,
            "falling": 1,
            "crowd": 2,
            "fire": 3,
            "running": 4,
        }
        out = np.zeros((len(texts), 5), dtype=np.float32)
        for index, text in enumerate(texts):
            column = 0
            for needle, slot in columns.items():
                if needle in str(text):
                    column = slot
                    break
            out[index, column] = 1.0
        return out


def _walk(value):
    if isinstance(value, dict):
        assert FORBIDDEN.isdisjoint(value)
        if "identity_reference" in value:
            assert value["identity_reference"] is None
        for item in value.values():
            _walk(item)
    elif isinstance(value, list):
        for item in value:
            _walk(item)


def _touch(directory: Path, name: str) -> Path:
    path = directory / name
    path.write_bytes(b"x")
    return path


def test_package_card_lists_interfaces_and_five_labels():
    card = package_manifest()
    assert card["package_version"] == "1.0.0"
    assert card["identity_reference"] is None
    assert card["event_labels"] == list(EVENT_LABELS)
    assert card["event_labels"] == ["fight", "fall", "crowd_formation", "fire", "running"]
    assert card["label_version"] == "events-v1"
    assert card["config_sha256"].startswith("sha256:")
    assert card["interfaces"]["index"].endswith("index_video")
    assert card["interfaces"]["search"].endswith("search")
    assert card["interfaces"]["events"].endswith("detect_events")
    assert package_manifest()["config_sha256"] == card["config_sha256"]


def test_packages_do_not_import_a_vector_db():
    root = Path("ai/packages")
    for path in root.rglob("*.py"):
        for line in path.read_text(encoding="utf-8").lower().splitlines():
            code = line.split("#", 1)[0].strip()
            if code.startswith("import ") or code.startswith("from "):
                assert "qdrant" not in code
    events = Path("ai/packages/events.py").read_text(encoding="utf-8")
    runtime = Path("ai/packages/vendor/events_runtime.py").read_text(encoding="utf-8")
    assert "vendor.tracking" not in events
    assert "vendor.tracking" not in runtime
    assert "link_tracks" not in events
    assert "link_tracks" not in runtime
    encoder = Path("ai/packages/vendor/encoder.py").read_text(encoding="utf-8")
    before = encoder.split("def load_encoder", 1)[0]
    assert all(line.strip() != "import torch" for line in before.splitlines())


def test_index_and_search_hide_person_ids(tmp_path: Path):
    frames = [_touch(tmp_path, "a.jpg"), _touch(tmp_path, "b.jpg")]
    boxes = [
        [
            {"xyxy": [0, 0, 10, 10], "person_id": "secret-person"},
            {"xyxy": [50, 50, 80, 80], "person_id": "other-person"},
        ],
        [
            {"xyxy": [1, 1, 11, 11], "person_id": "secret-person"},
            {"xyxy": [52, 52, 82, 82], "person_id": "other-person"},
        ],
    ]
    indexed = index_video(
        frames,
        camera_id="cam-3",
        index_dir=tmp_path / "index",
        boxes=boxes,
        vocabulary=["person in red", "a fire"],
        model_key="pe_core_b16",
        fps=2.0,
        encoder=_IndexEncoder(),
    )
    _walk(indexed)
    assert indexed["identity_reference"] is None
    assert len(indexed["tracks"]) == 2
    assert {track["track_id"] for track in indexed["tracks"]} == {"cam-3-t0000", "cam-3-t0001"}
    assert indexed["embedding_space"]["metric"] == "cosine"
    assert indexed["embedding_space"]["dim"] == 4
    assert indexed["embedding_space"]["normalized"] is True
    blob = json.dumps(indexed)
    assert "secret-person" not in blob
    assert "person_id" not in blob
    for track in indexed["tracks"]:
        assert track["identity_reference"] is None
        assert track["captions"][0]["label"] == "person in red"
        assert "fire" not in {row["label"] for row in track["captions"]}

    found = search("person in red", index_dir=tmp_path / "index", encoder=_IndexEncoder())
    missed = search("blue car", index_dir=tmp_path / "index", encoder=_IndexEncoder())
    _walk(found)
    assert found["identity_reference"] is None
    assert found["query_text"] == "person in red"
    assert found["hits"][0]["score"] == 1.0
    assert "track_id" in found["hits"][0]
    assert missed["hits"][0]["score"] == 0.0
    sidecar = (tmp_path / "index" / "manifest.sha256").read_text(encoding="utf-8").strip()
    assert sidecar == sha256_file(tmp_path / "index" / "manifest.json")
    assert indexed["artifacts"]["vectors"]["sha256"].startswith("sha256:")


def test_full_frame_index_is_one_track_when_no_boxes(tmp_path: Path):
    frames = [_touch(tmp_path, f"f{i}.jpg") for i in range(3)]
    indexed = index_video(
        frames,
        camera_id="cam-1",
        index_dir=tmp_path / "full",
        encoder=_IndexEncoder(),
    )
    assert len(indexed["tracks"]) == 1
    assert indexed["tracks"][0]["boxes"][0]["source"] == "full_frame"
    assert indexed["tracks"][0]["frame_indices"] == [0, 1, 2]


def test_detect_events_returns_every_frame_and_no_person(tmp_path: Path):
    frames = [_touch(tmp_path, "e0.jpg"), _touch(tmp_path, "e1.jpg")]
    result = detect_events(
        "cam-9",
        frames,
        threshold=0.2,
        encoder=_EventEncoder(),
        work_dir=tmp_path / "events",
    )
    _walk(result)
    assert result["cooldown_applied"] is False
    assert result["identity_reference"] is None
    assert result["labels"] == ["fight", "fall", "crowd_formation", "fire", "running"]
    assert result["label_version"] == "events-v1"
    running = [row for row in result["detections"] if row["label"] == "running"]
    assert [row["frame_index"] for row in running] == [0, 1]
    assert all(set(row) == {"label", "score", "frame_index"} for row in result["detections"])
    assert "track_id" not in json.dumps(result)
    quiet = detect_events(
        "cam-9",
        frames,
        threshold=1.1,
        encoder=_EventEncoder(),
        work_dir=tmp_path / "events-quiet",
    )
    assert quiet["detections"] == []
    assert {row["label"] for row in quiet["label_scores"]} == set(EVENT_LABELS)

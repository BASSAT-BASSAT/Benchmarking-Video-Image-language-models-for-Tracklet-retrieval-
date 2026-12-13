# Backend packages

The backend calls three functions. They live in this repo under `ai/packages/` and read and write a directory of numpy files. They do not open Qdrant, Docker, or any other service.

```text
ai/packages/index.py          index_video(...)
ai/packages/search.py         search(query_text, ...)
ai/packages/events.py         detect_events(camera_id, frames)
ai/packages/vendor/           weights resolution, prompts, tracking, store
```

Import:

```python
from ai.packages import detect_events, index_video, search
```

Print the version card, including the config hash:

```bash
python -m ai.packages
python -m ai.packages --hash-weights   # only if SHAWAF_PE_B16_FT points at a local file
```

Package version is `1.0.0`. The card's `config_sha256` covers the model ids, the five event prompts, and the embedding-space rules. It does not change when a weight file is hashed.

## Answers for the backend

**Ready packages.** `ai/packages/vendor/` is the pipeline: frame sampling, person regions, frame-to-frame tracks, track embeddings, vocabulary captions, query embedding, and the five event scores. The public functions are `index_video`, `search`, and `detect_events`. A call needs the Python process and the model weights. It does not need a vector-database client.

**Manifests.** Every index directory contains:

| File | What it is |
|---|---|
| `manifest.json` | Package version, model id, embedding space, tracks, artifact hashes |
| `manifest.sha256` | SHA-256 of `manifest.json`, written as `sha256:<hex>` |
| `tracks.json` | The same track list as the manifest |
| `vectors.npz` | Float32 matrix, one L2-normalized row per track, key `vectors` |

The package card (`python -m ai.packages`) is the deployment manifest: package version, model versions, `config_sha256`, label version `events-v1`, and the embedding-space description. Per-index `config_sha256` is copied onto `manifest.json` so a stored index can be matched to that card.

**Contract.** The three return values below are the shapes to store. `identity_reference` is `null` on every one of them.

### `index_video`

```python
index_video(
    video,                      # mp4 path, image directory, image paths, or HxWx3 arrays
    camera_id="cam-3",
    index_dir="indexes/cam-3",
    boxes=None,                 # optional SCRUM-39 boxes, one list per frame
    vocabulary=["person in a red jacket"],
    model_key="pe_core_b16_ft", # fine-tuned PE-B; or "pe_core_b16" for frozen
    num_frames=16,              # used only when video is an mp4
    fps=1.0,
)
```

A box is `{"xyxy": [x1, y1, x2, y2]}`. Optional `space` is `"pixels"` (the default) or `"normalized"`. Any `person_id` on a box is dropped and is not written.

```json
{
  "package": "shawaf-backend",
  "package_version": "1.0.0",
  "config_sha256": "sha256:...",
  "camera_id": "cam-3",
  "video_id": "clip",
  "model": {"key": "pe_core_b16_ft", "checkpoint": "local:SHAWAF_PE_B16_FT", "version": "run-a2"},
  "embedding_space": {
    "dim": 1024,
    "metric": "cosine",
    "normalized": true,
    "pooling": "mean",
    "space_id": "pe_core_b16_ft:1024"
  },
  "identity_reference": null,
  "tracks": [
    {
      "track_id": "cam-3-t0000",
      "camera_id": "cam-3",
      "video_id": "clip",
      "t_start": 0.0,
      "t_end": 1.5,
      "frame_indices": [0, 1],
      "boxes": [{"frame_index": 0, "xyxy": [0, 0, 10, 10], "space": "pixels", "source": "provided"}],
      "embedding_ref": "vectors.npz#cam-3-t0000",
      "captions": [{"label": "person in a red jacket", "score": 0.42}],
      "identity_reference": null
    }
  ],
  "artifacts": {
    "vectors": {"path": "vectors.npz", "sha256": "sha256:..."},
    "tracks": {"path": "tracks.json", "sha256": "sha256:..."}
  }
}
```

`dim` is the width of the vectors just written. Perception Encoder B/16 is 1024. `track_id` is the trajectory inside this index. It is not a person id.

### `search`

```python
search("person in a red jacket", index_dir="indexes/cam-3", top_k=5)
```

The string is embedded as given. This function does not caption anything; it reads captions that `index_video` stored.

```json
{
  "package": "shawaf-backend",
  "package_version": "1.0.0",
  "query_text": "person in a red jacket",
  "identity_reference": null,
  "embedding_space": {"dim": 1024, "metric": "cosine", "normalized": true, "pooling": "mean", "space_id": "pe_core_b16:1024"},
  "hits": [
    {
      "track_id": "cam-3-t0000",
      "camera_id": "cam-3",
      "video_id": "clip",
      "score": 0.42,
      "captions": [{"label": "person in a red jacket", "score": 0.42}],
      "t_start": 0.0,
      "t_end": 1.5
    }
  ]
}
```

A hit has no person id. The backend must not treat `track_id` as one.

### `detect_events`

```python
detect_events("cam-3", frames)
```

`frames` is a list of image paths, HxWx3 arrays, or one video path. Labels, in order: `fight`, `fall`, `crowd_formation`, `fire`, `running`. Label version: `events-v1`.

```json
{
  "package": "shawaf-backend",
  "package_version": "1.0.0",
  "camera_id": "cam-3",
  "label_version": "events-v1",
  "labels": ["fight", "fall", "crowd_formation", "fire", "running"],
  "cooldown_applied": false,
  "identity_reference": null,
  "label_scores": [
    {"label": "fight", "score": 0.05},
    {"label": "fall", "score": 0.02},
    {"label": "crowd_formation", "score": 0.01},
    {"label": "fire", "score": 0.00},
    {"label": "running", "score": 0.71}
  ],
  "detections": [
    {"label": "running", "score": 0.71, "frame_index": 3}
  ]
}
```

`label_scores` is the max score of each label across the frames just passed. `detections` lists every frame whose score is at least `threshold` (default `0.20`). The same label on two frames is two detections. Cooldown is not applied here.

## Where each subteam runs

**Detection, on `index`.** Person boxes are an input to `index_video` (`boxes`). That is the SCRUM-39 detector's output: one list of boxes per frame, in the same order as the frames. This repository does not contain that detector and does not claim its certification. If `boxes` is omitted, each frame becomes one full-frame region (`source: "full_frame"`) so the clip still gets an embedding. Vocabulary captions are written in this same call, from cosine similarity between the track embedding and each string in `vocabulary`.

**Tracking, on `index`.** Boxes are linked inside `index_video`. A box joins the previous frame's track when IoU is at least 0.3; otherwise it starts `camera_id-tNNNN`. The embedding for a track is the mean of its frames (the encoder mean-pools the clip). `detect_events` does not link boxes and does not return `track_id`.

**NLP, on `search`.** `search` embeds `query_text` and ranks it against the stored track matrix with cosine similarity. Captions on a hit are the ones stored at index time. Captioning does not run again during search.

**Re-identification, across `index` and `search` (SCRUM-47).** The index writes the track vector. Search scores that vector against the query. In Phase 1 `identity_reference` is `null` on the index, on every track, on the search response, and on every event response. Person-id fields are stripped if a caller attaches them. Event detections and search hits do not carry a person id.

**Event detection, on `events`.** `detect_events(camera_id, frames)` scores the five labels. The score is cosine similarity in the same embedding space as search, against the `events-v1` prompts (`a fight`, `a person falling`, `a crowd forming`, `a fire`, `a person running`). This is not a separate classifier and it does not look at tracks. Cooldown stays downstream: `cooldown_applied` is always `false`.

## Models

| `model_key` | Checkpoint | When to use it |
|---|---|---|
| `pe_core_b16_ft` | `results/finetune/pe_b16_run_a2/best.pt` (or `SHAWAF_PE_B16_FT`) | **Default / fine-tuned PE-B.** 224 px, native fit. |
| `pe_core_b16` | `timm/PE-Core-B-16` | Frozen public PE-B. Same width; do not mix indexes. |

Both are L2-normalized cosine embeddings, mean-pooled over the frames of a track. Search refuses a query whose width does not match `embedding_space.dim` on that index. Do not mix a `pe_core_b16` index with a `pe_core_b16_ft` query; build a new index when the checkpoint changes.

Real weights load on the first call that does not receive an encoder, through the existing registry in `shawaf_vlm.models`. Install the model extra (`pip install -e ".[all]"`) in the GPU environment. The research demo's Qdrant path (`shawaf_vlm.retrieval`, `docker-compose.yml`) is not used by these three functions.

## Phase 1 rules the backend can rely on

- `identity_reference` is `null`.
- Search hits have `track_id`, `camera_id`, `video_id`, `score`, `captions`, `t_start`, `t_end`. They do not have a person id.
- `detect_events` returns label, score, and frame index. It does not return a track id or a person id.
- `cooldown_applied` is `false`. Repeating a label across frames does not drop a detection.
- The index directory is the whole store. Nothing is upserted to a vector database.

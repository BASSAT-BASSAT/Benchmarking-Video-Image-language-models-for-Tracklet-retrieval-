# Deployment cost: indexed search vs live ingestion

A single ms/frame number does not support a real-time claim. This benchmark splits deployment cost into two scenarios and measures each one separately. Every number covers the **retrieval subsystem only**. It does not cover detection or tracking.

| Scenario | When the visual encoder runs | Online cost we measure |
|---|---|---|
| **A. Indexed footage search** | Offline, once per tracklet | Text encode (batch 1) + vector search over the gallery |
| **B. Live ingestion** | Continuously, as tracklets arrive | Visual encoding throughput: clips/s, frames/s, tracklets/s |

## What is measured

All of it is in `scripts/bench_deploy.py`, with the helpers in `shawaf_vlm/deploy_bench.py`. Each model writes one JSON file to `results_public/analysis/deploy/<gpu_slug>/<model>.json`.

1. **Visual (scenario B)**
   - The path is the one evaluation uses: `encoder.encode_videos` on protocol windows of pre-letterboxed frames. That covers file read, model preprocessing, the forward pass and window pooling. Letterbox padding is done once before timing, because the protocol pads frames on disk.
   - Batch-1 latency: one 8-frame clip per call, reported as median and p90 after warm-up.
   - Throughput at {1, 8, 32, 64} clips per call. Clips are taken in protocol order, so the overlapping windows of one tracklet share decoded frames, as in a real ingestion run. For frame encoders the GPU micro-batch is set to batch × 8 frames.
   - A batch that runs out of GPU memory is recorded as `oom`, and the larger batches are skipped.
   - The stage split (`load` / `forward` / `pool`, from `shawaf_vlm.profiling.StageTimer`) gives a rough idea of whether CPU decode or the GPU is the bottleneck. It is not a clean CPU/GPU split. For encoders with a prefetching loader (PE, MobileCLIP), `forward` includes waiting for the CPU preprocess of the next micro-batch, so it is not GPU-only time.
   - `tracklets/s = clips/s ÷ windows per tracklet`.
   - `Persons @ fps = frames/s ÷ protocol sample_fps` (8). This is an upper bound on how many tracked people one GPU can keep indexed. It is not a camera count, because detection and tracking also take time.
2. **Windows per tracklet** comes from `configs/protocol.json` (window 8, stride 4, max_frames 16), using the real `sliding_windows` code. It uses real Alexandria tracklet lengths when `datasets/alexandria` is prepared, and otherwise assumes every tracklet reaches max_frames. On Alexandria every tracklet is capped at 16 frames, so the value is 3 windows.
3. **Text (scenario A)**
   - Batch-1 query latency (median and p90).
   - Batched throughput at {1, 8, 64} queries per call.
   - Queries are synthetic templated person descriptions with no instruction prefix.
4. **Peak VRAM** (`torch.cuda.max_memory_allocated` / `reserved`), reset before each phase. Also recorded: model load time (`build_encoder` wall time with cached weights), weight size and embedding dimension.
5. **Storage**: bytes per tracklet = dim × windows per tracklet × bytes per value (fp32 = 4, fp16 = 2, int8 = 1), plus GB per 1M tracklets. The protocol pool (`query_max`) stores every window vector. The one-vector-per-tracklet (pooled) layout is listed for comparison. These are raw vectors only: the HNSW graph, ids and payload take extra space.
6. **Search vs gallery size (scenario A)**
   - Gallery: synthetic clustered, L2-normalised vectors of the model's dimension, at N ∈ {1e3, 1e4, 1e5, 1e6} stored vectors (window embeddings, so tracklets = N ÷ 3). Queries are drawn fresh from the same clusters.
   - Exact search, used as ground truth: numpy fp32 matmul + `argpartition`, and torch GPU matmul + `topk` in the run precision, including the device-to-host copy.
   - Approximate search: FAISS HNSW (M = 32, efConstruction = 100, efSearch = 64), flat and with 8-bit scalar quantization (SQ8). For each we report the median batch-1 latency, recall@10 against exact search, and build time.
   - **Qdrant**:
     - Real HNSW, with and without int8 scalar quantization (rescore, oversampling 2), needs a Qdrant **server**. Pass `--qdrant-url` or set `$QDRANT_URL`.
     - `qdrant_client` local `:memory:` mode is **exact brute force in Python**. It ignores HNSW and quantization settings, and the client warns about this. It is reported only up to N = 1e4 as "Qdrant local (exact)" and must not be cited as HNSW.
   - A size is skipped and recorded (`skipped_ram`) when free RAM is below 3× the gallery matrix.
   - Search cost depends only on the dimension, so the run measures it once per dimension and reuses it for other models.
7. **Recorded with every run**: hardware (GPU, VRAM, CPU, RAM, torch/CUDA, faiss/qdrant versions), precision and actual parameter dtype, warm-up and repetitions, frames source, git commit, protocol version, and the timing method. The timing method is `perf_counter` around each call, with `torch.cuda.synchronize()` before and after it, and warm-up calls discarded.

## What is not measured

- Person detection, multi-object tracking and video decode of full camera frames. Claims about cameras supported need those costs added.
- Network, database payload filters and multi-tenant load.
- fp32 is best effort. `--precision fp32` casts weights to float32, but encoders that wrap the forward in `torch.autocast(fp16)` still run their matmuls in fp16. The paper numbers use fp16, the encoders' CUDA default.
- Search recall on synthetic vectors is a property of the index, not of retrieval accuracy. Retrieval accuracy comes from the frozen protocol evaluation.

## How to read it

- **Scenario A** is real-time when text latency + search latency is far below interactive budgets (~100 ms). At 1e5 vectors on the laptop RTX 5070 it is about 5–7 ms.
- **Scenario B** is about capacity. Frames/s ÷ 8 fps tells how many people can be indexed concurrently, before detection and tracking costs.
- End-to-end frames/s includes CPU image decode. On weak CPUs (Kaggle has 4 vCPUs) the stage split often shows `load` dominating, not the GPU forward pass.

## Running

Local:

```bash
python scripts/bench_deploy.py --models pe_core_s16 mobileclip2_b irra --device cuda --precision fp16
python scripts/summarize_deploy.py   # -> results_public/analysis/deploy/summary.md
```

Useful flags:

- `--frames synthetic|alexandria|auto`
- `--batches 1,8,32,64`
- `--text-batches 1,8,64`
- `--search-sizes 1000,10000,100000,1000000`
- `--ann-max-n` (largest N to build HNSW for)
- `--reps` / `--warmup` (latency), `--tput-reps` / `--tput-warmup` (throughput)
- `--out` (path template with `{gpu}` and `{model}`)

A non-default precision appends `_fp32` to the file name.

### Kaggle T4

- Install the dependencies: `pip install -q faiss-cpu` (and `qdrant-client` if it is missing).
- Kaggle has no Alexandria data, so the run falls back to synthetic letterboxed frames and records that in `settings.frames_source`. The windowing then uses the protocol full-length case (3 windows per tracklet), which matches Alexandria.
- Use **one** GPU (`CUDA_VISIBLE_DEVICES=0`). Latency is a single-device property; throughput on 2×T4 is about 2× with one process per GPU.

```bash
CUDA_VISIBLE_DEVICES=0 python scripts/bench_deploy.py --models pe_core_t16 pe_core_s16 pe_core_b16 pe_core_l14 mobileclip2_s2 mobileclip2_b siglip2 internvideo2 irra --device cuda --precision fp16 --frames synthetic --ann-max-n 100000
```

Outputs go to `results_public/analysis/deploy/tesla-t4/<model>.json`. Kaggle has about 30 GB of RAM, so N = 1e6 exact search fits. HNSW builds above 1e5 take many minutes on 4 vCPUs, which is why the command uses `--ann-max-n 100000`. Raise it if time allows.

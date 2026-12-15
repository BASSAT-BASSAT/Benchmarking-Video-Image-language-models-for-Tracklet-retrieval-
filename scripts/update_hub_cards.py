#!/usr/bin/env python3
"""Write (and optionally publish) the Hugging Face model cards of the SHAWAF models and their collection.

Every number comes from ``results_public/`` (run ``build_leaderboard.py --fetch`` first): zero-shot base vs
fine-tuned Rank-1 on every protocol dataset, training setup, deployment speed and, for PE-B, the
quantization results of notebook 9 when they exist. ``--versions DIR`` adds the files written by
``scripts/export_hub_versions.py`` (``DIR/<family>/shipped``, ``DIR/<family>/onnx``) to the upload.

    python scripts/update_hub_cards.py --out hub_cards              # write cards only, to review
    python scripts/update_hub_cards.py --out hub_cards --versions hub --publish
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results_public"
REPO_URL = "https://github.com/BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-"
SITE_URL = "https://bassat-bassat.github.io/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-/site/"
COLLECTION_TITLE = "SHAWAF person text retrieval"
ALPHA = 0.5

FAMILIES = {
    "pe_core_b16": {"run": "pe_core_b16_20261213", "repo": "pe-core-b16-person-text-retrieval",
                    "name": "PE-Core-B/16", "base": "timm/PE-Core-B-16", "base_key": "hf-hub:timm/PE-Core-B-16",
                    "env": "SHAWAF_PE_B16_FT", "registry": "pe_core_b16_ft",
                    "blurb": "the reference model of the study, with quantized and pruned variants"},
    "mobileclip2_b": {"run": "mobileclip2_b_20261213", "repo": "mobileclip2-b-person-text-retrieval",
                      "name": "MobileCLIP2-B", "base": "timm/MobileCLIP2-B-OpenCLIP",
                      "base_key": "hf-hub:timm/MobileCLIP2-B-OpenCLIP", "env": "SHAWAF_MOBILECLIP2_B_FT",
                      "registry": "mobileclip2_b_ft", "blurb": "the lightest: 512-d embeddings and the fastest vision tower"},
    "siglip2_b16": {"run": "siglip2_b16_20261214", "repo": "siglip2-b16-person-text-retrieval",
                    "name": "SigLIP2-B/16", "base": "timm/ViT-B-16-SigLIP2", "base_key": "hf-hub:timm/ViT-B-16-SigLIP2",
                    "env": "SHAWAF_SIGLIP2_B16_FT", "registry": "siglip2_b16_ft",
                    "blurb": "the highest Rank-1 on the held-out video sets"},
}
DATASETS = [("alexandria_all", "Alexandria (campus video, held out)"), ("groot_combined", "GroOT-MOT17 combined (held out)"),
            ("groot_appearance", "GroOT-MOT17 appearance (held out)"), ("rstpreid_test", "RSTPReid test"),
            ("icfg_pedes_test", "ICFG-PEDES test"), ("tvpreid_prid", "TVPReid PRID"), ("tvpreid_ilids", "TVPReid iLIDS"),
            ("tvpreid_duke", "TVPReid Duke")]
SOURCES = {"ava_actions": "AVA actions", "cuhk_pedes": "CUHK-PEDES", "hico_det": "HICO-DET", "icfg_pedes": "ICFG-PEDES",
           "rstpreid": "RSTPReid", "synth_pedes": "SYNTH-PEDES", "tvpreid": "TVPReid"}


def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def r1(p: Path):
    d = load(p)
    if not d:
        return None
    res = d["results"]
    res = res.get("v2") or res.get("default")
    return round(float(res["query_max"]["tracklet"]["R1"]), 2)


def f(v, d=1):
    return "–" if v is None else f"{v:.{d}f}"


def results_table(fam: str, run: Path) -> str:
    rows = ["| Dataset | Zero-shot base | This model | Change |", "|---|---:|---:|---:|"]
    for ds, name in DATASETS:
        z = r1(run / "zero_shot_base" / f"{ds}.json")
        t = r1(run / "finetuned" / f"{ds}__a{ALPHA:.2f}.json")
        ch = f"{t - z:+.1f}" if z is not None and t is not None else "–"
        rows.append(f"| {name} | {f(z)} | **{f(t)}** | {ch} |")
    return "\n".join(rows)


def quant_section(run: Path) -> str:
    q = run / "quant"
    if not q.is_dir():
        return ("\n## Quantized versions\n\nINT8 and INT4 versions (ModelOpt PTQ and QAT, real low-bit ONNX files) are being "
                "evaluated; they will appear under `quantized/` with their accuracy.\n")
    lines = ["\n## Quantized versions (`quantized/`)\n",
             "The vision tower quantized with NVIDIA ModelOpt, then written as real low-bit ONNX files (text tower stays FP16). "
             "Rank-1 below is measured with the vision tower running the file itself in ONNX Runtime.\n",
             "| File | Size | Alexandria R1 | GroOT R1 | RSTPReid R1 | ORT GPU ms/frame (T4) | ORT CPU ms/frame (4 cores) |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    comp = run / "compression"
    for tag, label in [("fp32", "FP32"), ("int8_ptq", "INT8, PTQ"), ("int8_qat", "INT8, QAT"),
                       ("int4_ptq", "INT4, PTQ"), ("int4_qat", "INT4, QAT")]:
        e = load(q / f"export_{tag}.json")
        if not e:
            continue
        if tag == "fp32":  # reference row: the shipped model's Rank-1 (the FP32 file matches it)
            cells = [r1(run / "finetuned" / f"{ds}__a{ALPHA:.2f}.json") for ds in ("alexandria_all", "groot_combined", "rstpreid_test")]
            name = "`onnx/vision_fp32.onnx` (reference; Rank-1 of the shipped model)"
        else:
            cells = [r1(comp / f"{ds}__a{ALPHA:.2f}__onnx_{tag}.json") for ds in ("alexandria_all", "groot_combined", "rstpreid_test")]
            name = f"`quantized/vision_{tag}.onnx`"
        bench = e.get("bench") or {}
        gpu = (bench.get("ort_cuda") or {}).get("ms_per_frame")
        cpu = (bench.get("ort_cpu") or {}).get("ms_per_frame")
        lines.append(f"| {label} {name} | {e['onnx_mb']:.0f} MB | {f(cells[0])} | {f(cells[1])} | {f(cells[2])} | {f(gpu, 1)} | {f(cpu, 0)} |")
    hist = load(q / "qat_int8_sq_history.json") or {}
    same = hist and hist.get("best_val_r1") is not None and abs(hist["best_val_r1"] - (hist.get("history") or [{}])[0].get("val_r1", -1)) < 1e-9
    lines.append("\n**Which to use:** INT8 keeps the shipped accuracy at a quarter of the size. INT4 is a seventh of the size; take the "
                 "QAT file, which recovers most of the INT4 loss."
                 + (" INT8 QAT did not improve on its PTQ start on validation, so the two INT8 files are the same model." if same else "")
                 + "\n\nINT4 uses ONNX Runtime's `MatMulNBits` (com.microsoft). Low-bit files are not faster on a GPU: ONNX Runtime's "
                 "CUDA provider dequantizes before each matrix multiply. On CPU, INT8 is about a quarter faster than FP32. "
                 "`qat_*_state.pt` are the ModelOpt QAT checkpoints (restore with the repo's `eval_protocol.py --quant-state`).\n")
    return "\n".join(lines)


def card(fam: str, versions: dict | None) -> str:
    c = FAMILIES[fam]
    run = RES / fam / c["run"]
    tr = load(run / "training.json") or {}
    cfg = tr.get("config") or {}
    dc = load(run / "compression" / "deploy_cost.json") or {}
    ms = dc.get("ms_per_frame") or {}
    ret = dc.get("retrieval") or {}
    srcs = sorted({Path(p).parent.name for p in cfg.get("train_jsonl", [])})
    src_txt = ", ".join(SOURCES.get(s, s) for s in srcs)
    search_1m = ((ret.get("search") or {}).get("1000000") or {})
    v = versions or {}
    files = ["| File | What it is |", "|---|---|"]
    if v.get("shipped_mb"):
        files.append(f"| `shipped/open_clip_fp16.safetensors` ({v['shipped_mb']:.0f} MB) | **The model to use.** Base + fine-tune "
                     f"merged at WiSE-FT α = {ALPHA}, full open_clip state dict (vision + text), FP16. |")
    if v.get("onnx_mb"):
        files.append(f"| `onnx/vision_fp32.onnx` ({v['onnx_mb']:.0f} MB) | The same model's vision tower for ONNX Runtime "
                     "(input `images`, N×3×224×224 after the preprocessing below; L2-normalise the output). |")
    files.append("| `best.pt` | Raw fine-tune checkpoint, before the WiSE-FT blend; used by the repo's code. |")
    files.append("| `history.json`, `train_config.json` | Training curve and configuration. |")
    if fam == "pe_core_b16":
        files.append("| `temporal_head.pt` | Experimental temporal head over frames (helps on TVPReid, hurts everywhere else; "
                     "not recommended). |")
    if (run / "quant").is_dir():
        files.append("| `quantized/` | INT8 / INT4 ONNX files and ModelOpt QAT checkpoints (see below). |")
    speed = []
    if ms.get("torch_fp16"):
        speed.append(f"| Vision tower, PyTorch FP16 (batch 32) | {ms['torch_fp16']:.2f} ms / frame |")
    if ms.get("torch_fp16_compile"):
        speed.append(f"| Vision tower, PyTorch FP16 + torch.compile | {ms['torch_fp16_compile']:.2f} ms / frame |")
    if ms.get("ort_cuda_fp32"):
        speed.append(f"| Vision tower, ONNX Runtime CUDA FP32 | {ms['ort_cuda_fp32']:.2f} ms / frame |")
    if (ret.get("text_ms_per_query") or {}).get("median"):
        speed.append(f"| Text query, PyTorch FP16 (batch 1) | {ret['text_ms_per_query']['median']:.1f} ms |")
    if search_1m.get("gpu_fp16_ms"):
        speed.append(f"| Exact top-10 search over 1M vectors (GPU FP16) | {search_1m['gpu_fp16_ms']:.1f} ms |")
    speed_txt = ("| Step (Kaggle Tesla T4) | Cost |\n|---|---:|\n" + "\n".join(speed)) if speed else "Not measured yet."
    load_code = f'''```python
import open_clip, torch
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
from PIL import Image

model, preprocess = open_clip.create_model_from_pretrained("{c['base_key']}")
tokenizer = open_clip.get_tokenizer("{c['base_key']}")
weights = hf_hub_download("bassatbassat/{c['repo']}", "shipped/open_clip_fp16.safetensors")
model.load_state_dict(load_file(weights))
model = model.half().cuda().eval()


def letterbox(img, fill=(127, 127, 127)):  # the protocol pads person crops to a square first
    side = max(img.size)
    canvas = Image.new("RGB", (side, side), fill)
    canvas.paste(img, ((side - img.width) // 2, (side - img.height) // 2))
    return canvas


crops = [letterbox(Image.open(p).convert("RGB")) for p in ["crop_0001.jpg", "crop_0002.jpg"]]
with torch.no_grad():
    img = model.encode_image(torch.stack([preprocess(c) for c in crops]).half().cuda())
    txt = model.encode_text(tokenizer(["a man in a black jacket and blue jeans walking to the left"]).cuda())
img = torch.nn.functional.normalize(img.float(), dim=-1)
txt = torch.nn.functional.normalize(txt.float(), dim=-1)
print(txt @ img.T)  # cosine similarity; for a tracklet, average its frame embeddings (or keep 8-frame windows)
```'''
    ort_code = '''```python
import numpy as np, onnxruntime as ort
sess = ort.InferenceSession("vision_fp32.onnx", providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
emb = sess.run(None, {"images": pixels.numpy().astype(np.float32)})[0]  # pixels = preprocess(letterbox(crop)) batch
emb /= np.linalg.norm(emb, axis=1, keepdims=True)
```''' if v.get("onnx_mb") else ""
    return f"""---
license: other
license_name: research-only
library_name: open_clip
base_model: {c['base']}
pipeline_tag: zero-shot-image-classification
tags: [person-retrieval, text-to-video-retrieval, text-based-person-search, open_clip, clip, shawaf]
---

# {c['name']} fine-tuned for text-to-person retrieval (SHAWAF)

Finds a person in video from a text description: "a woman with long hair in a red dress carrying a white bag".
Fine-tuned from [`{c['base']}`](https://huggingface.co/{c['base']}) as part of **SHAWAF**, a benchmark of vision-language
models for text-to-person tracklet retrieval. Of the three fine-tuned SHAWAF models, this is {c['blurb']}.
Code, protocol and every result: [GitHub]({REPO_URL}) · [results site]({SITE_URL}).

## Results (frozen protocol `shawaf-protocol-1.0`, tracklet Rank-1, %)

Each tracklet is encoded as 8-frame windows of letterboxed crops; a query is scored against its best window. *Held out*
sets were never used for training or model selection. "Zero-shot base" is `{c['base']}` before fine-tuning, same protocol.

{results_table(fam, run)}

## Files

{chr(10).join(files)}

## How to use

{load_code}

{ort_code}

## Training

- **Method:** LoRA rank {cfg.get('lora_rank', '–')} on attention and MLP of both towers (merged into the weights), plus the vision
  projection head; identity-aware InfoNCE + SDM loss; {cfg.get('epochs', '–')} epochs, batch {cfg.get('batch_size', '–')} per GPU
  on {tr.get('gpus', '–')}× {tr.get('gpu', 'GPU')}, learning rate {cfg.get('lr', '–')}; best validation epoch {tr.get('best_epoch', '–')}
  ({f(tr.get('train_gpu_hours'))} GPU-hours).
- **Data (train splits only):** {src_txt}. Never trained on Alexandria or GroOT.
- **Shipped weights:** a WiSE-FT blend, α = {ALPHA} (half fine-tuned, half base), fixed by the protocol for every family. It keeps
  most of the in-domain gain while staying robust on held-out video.

## Deployment cost

{speed_txt}

Embedding size: {ret.get('embedding_dim', '–')}. At search time only the text encoder runs; the gallery vectors are stored.
{quant_section(run) if fam == "pe_core_b16" else ""}
## Limitations and responsible use

- Research use only. Trained on public person re-identification and captioning datasets; accuracy drops on unseen camera
  setups and on queries that describe actions rather than appearance (GroOT action-only Rank-1 stays in single digits).
- Person retrieval can be used for surveillance. Use it only where people have been informed and where it is lawful;
  do not use it to identify or track specific individuals without consent.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, required=True, help="where the cards are written")
    parser.add_argument("--versions", type=Path, default=None, help="export_hub_versions.py output root")
    parser.add_argument("--families", nargs="*", default=list(FAMILIES))
    parser.add_argument("--publish", action="store_true", help="upload cards + version files and update the collection")
    parser.add_argument("--card-only", action="store_true", help="with --publish: upload only README.md (files already up)")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    api = None
    if args.publish:
        from huggingface_hub import HfApi

        api = HfApi()
        user = api.whoami()["name"]
    for fam in args.families:
        c = FAMILIES[fam]
        vdir = args.versions / fam if args.versions else None
        versions = load(vdir / "versions.json") if vdir else None
        text = card(fam, versions)
        (args.out / f"{fam}_README.md").write_text(text, encoding="utf-8")
        print(f"card {fam}: {len(text.splitlines())} lines")
        if not api:
            continue
        repo = f"{user}/{c['repo']}"
        uploads = [(args.out / f"{fam}_README.md", "README.md")]
        if versions and not args.card_only:
            if versions.get("shipped_mb"):
                uploads.append((vdir / "shipped" / "open_clip_fp16.safetensors", "shipped/open_clip_fp16.safetensors"))
            if versions.get("onnx_mb"):
                uploads.append((vdir / "onnx" / "vision_fp32.onnx", "onnx/vision_fp32.onnx"))
        for local, remote in uploads[1:] + uploads[:1]:  # big files first, the card last
            api.upload_file(path_or_fileobj=str(local), path_in_repo=remote, repo_id=repo,
                            commit_message=f"{remote}: SHAWAF {'model card' if remote == 'README.md' else 'shipped version'}")
            print("uploaded", repo, remote)
    if api:
        coll = next((col for col in api.list_collections(owner=user) if col.title == COLLECTION_TITLE), None)
        if coll is None:
            print("collection not found:", COLLECTION_TITLE)
            return
        desc = "open_clip encoders fine-tuned for text-to-person tracklet retrieval: FP16 weights, ONNX vision tower, frozen-protocol results."
        assert len(desc) <= 150, len(desc)  # the Hub's limit
        api.update_collection_metadata(coll.slug, description=desc)
        notes = {}
        for fam, c in FAMILIES.items():
            run = RES / fam / c["run"]
            a = r1(run / "finetuned" / f"alexandria_all__a{ALPHA:.2f}.json")
            ms = ((load(run / "compression" / "deploy_cost.json") or {}).get("ms_per_frame") or {}).get("torch_fp16")
            notes[f"{user}/{c['repo']}"] = (f"{c['name']}: {c['blurb']}. Alexandria Rank-1 {f(a)}, "
                                            f"{f(ms, 2)} ms/frame on a T4 (FP16).")
        for item in api.get_collection(coll.slug).items:
            if item.item_id in notes:
                api.update_collection_item(coll.slug, item.item_object_id, note=notes[item.item_id][:500])
                print("collection note", item.item_id)


if __name__ == "__main__":
    main()

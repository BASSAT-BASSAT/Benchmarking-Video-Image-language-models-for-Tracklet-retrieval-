#!/usr/bin/env python3
"""Write the ready-to-use versions of a fine-tuned family for its Hugging Face repo.

``best.pt`` on the Hub is the raw fine-tune: using it needs the base model, this repo's code and the
shipped WiSE-FT alpha. This script builds the exact model the protocol evaluates (base + fine-tune at the
shipped alpha) and writes:

- ``shipped/open_clip_fp16.safetensors``: the full open_clip state dict (vision + text) in FP16. Load it into
  ``open_clip.create_model_from_pretrained(<base>)`` with ``load_state_dict``: no repo code needed.
- ``onnx/vision_fp32.onnx``: the vision tower for ONNX Runtime (via ``scripts/export_quant_onnx.py``).

Before writing anything it reloads the safetensors file into a fresh open_clip model and checks image and
text embeddings against the evaluated model (cosine >= 0.9999). Report: ``<out>/versions.json``.

    python scripts/export_hub_versions.py --family mobileclip2_b --ckpt best.pt \\
        --calib finetune_data/rstpreid/val.jsonl --out hub/mobileclip2_b
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("SHAWAF_COMPILE", "0")

PROBE_TEXT = ["a man in a black jacket and blue jeans walking to the left",
              "a woman with long hair wearing a red dress and carrying a white bag"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--family", required=True, choices=("pe_core_b16", "mobileclip2_b", "siglip2_b16"))
    parser.add_argument("--ckpt", type=Path, required=True, help="the family's best.pt from the Hub")
    parser.add_argument("--calib", type=Path, required=True, help="val jsonl with person crops (checks only)")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--skip-onnx", action="store_true")
    args = parser.parse_args()

    from shawaf_vlm.finetune.families import family_info
    from shawaf_vlm.protocol import shipped_alpha

    info = family_info(args.family)
    alpha = shipped_alpha()
    os.environ[info.ft_env] = str(args.ckpt)
    os.environ["SHAWAF_FT_ALPHA"] = str(alpha)

    import open_clip
    import torch
    import torch.nn.functional as F
    from safetensors.torch import load_file, save_file

    from deploy_compress import calibration_batches
    from shawaf_vlm.models.registry import build_encoder

    device = "cuda" if torch.cuda.is_available() else "cpu"
    encoder = build_encoder(info.ft_registry_key, device=device)
    model = encoder.model.eval()
    pixels = torch.from_numpy(calibration_batches([args.calib], encoder.preprocess, 16, 16)[0])

    def embed(m):
        dtype = next(m.parameters()).dtype
        with torch.no_grad():
            img = m.encode_image(pixels.to(device, dtype))
            txt = m.encode_text(encoder.tokenizer(PROBE_TEXT).to(device))
        return F.normalize(img.float(), dim=-1), F.normalize(txt.float(), dim=-1)

    ref_img, ref_txt = embed(model)
    state = {k: v.detach().to(torch.float16).cpu().contiguous() for k, v in model.state_dict().items()
             if v.is_floating_point()}
    state.update({k: v.detach().cpu().contiguous() for k, v in model.state_dict().items() if not v.is_floating_point()})
    shipped = args.out / "shipped" / "open_clip_fp16.safetensors"
    shipped.parent.mkdir(parents=True, exist_ok=True)
    save_file(state, str(shipped), metadata={"base": info.base_checkpoint, "wise_alpha": str(alpha),
                                             "family": args.family, "format": "open_clip state_dict, fp16"})

    fresh, _ = open_clip.create_model_from_pretrained(info.base_checkpoint)
    missing, unexpected = fresh.load_state_dict(load_file(str(shipped)), strict=True), None
    fresh = fresh.to(device, torch.float16).eval()
    new_img, new_txt = embed(fresh)
    cos_img = float((new_img * ref_img).sum(-1).min())
    cos_txt = float((new_txt * ref_txt).sum(-1).min())
    report = {"family": args.family, "base": info.base_checkpoint, "wise_alpha": alpha, "ft_checkpoint": str(args.ckpt),
              "shipped_safetensors": str(shipped), "shipped_mb": round(shipped.stat().st_size / 2**20, 1),
              "reload_min_cosine_image": round(cos_img, 6), "reload_min_cosine_text": round(cos_txt, 6),
              "preprocess": str(encoder.preprocess)}
    print(json.dumps(report, indent=1), flush=True)
    if min(cos_img, cos_txt) < 0.9999:
        raise SystemExit("reloaded safetensors does not reproduce the evaluated model")

    if not args.skip_onnx:
        del fresh, model, encoder
        torch.cuda.empty_cache()
        rc = subprocess.call([sys.executable, str(ROOT / "scripts" / "export_quant_onnx.py"), "--model",
                              info.ft_registry_key, "--alpha", str(alpha), "--format", "fp32", "--calib", str(args.calib),
                              "--out-dir", str(args.out / "onnx"), "--tag", "fp32", "--calib-images", "32"],
                             env=dict(os.environ))
        if rc != 0:
            raise SystemExit(f"ONNX export failed ({rc})")
        exp = json.loads((args.out / "onnx" / "export_fp32.json").read_text(encoding="utf-8"))
        report.update(onnx=str(args.out / "onnx" / "vision_fp32.onnx"), onnx_mb=exp["onnx_mb"],
                      onnx_min_cosine_vs_torch=exp["min_cosine_vs_torch_cpu"])
    (args.out / "versions.json").write_text(json.dumps(report, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

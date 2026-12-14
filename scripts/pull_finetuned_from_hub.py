#!/usr/bin/env python3
"""Download a Hub fine-tune checkpoint into results/finetune/ (no Kaggle export).

Example::

    python scripts/pull_finetuned_from_hub.py \\
        --repo bassatbassat/pe-core-b16-person-text-retrieval \\
        --out results/finetune/pe_b16_run_a2

Then::

    set SHAWAF_PE_B16_FT=results/finetune/pe_b16_run_a2/best.pt
    python scripts/eval_finetuned.py --model pe_core_b16_ft --fit native --max-frames 16
"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="HF model repo id, e.g. bassatbassat/pe-core-b16-person-text-retrieval")
    parser.add_argument("--out", type=Path, default=Path("results/finetune/pe_b16_run_a2"))
    parser.add_argument("--file", default="best.pt")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    from huggingface_hub import hf_hub_download

    path = hf_hub_download(repo_id=args.repo, filename=args.file, local_dir=str(args.out))
    # Also pull sidecar metrics / card when present
    for name in ("README.md", "history.json", "train_gpu_metrics.json", "train_config.json", "config.json"):
        try:
            hf_hub_download(repo_id=args.repo, filename=name, local_dir=str(args.out))
        except Exception:
            pass
    print(path)
    print(f"set SHAWAF_PE_B16_FT={args.out / args.file}")


if __name__ == "__main__":
    main()

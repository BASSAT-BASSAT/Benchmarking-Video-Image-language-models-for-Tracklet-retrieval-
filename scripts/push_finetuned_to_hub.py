#!/usr/bin/env python3
"""Upload fine-tuned / pruned PE-B checkpoints to Hugging Face.

Examples::

    # Official FT (already public as pe-core-b16-person-text-retrieval-a2)
    python scripts/push_finetuned_to_hub.py --run a2

    # Text −6 prune trained from A2
    python scripts/push_finetuned_to_hub.py --run prune-t6

Requires ``HF_TOKEN`` / ``huggingface-cli login`` with write scope.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RUNS = {
    "a2": {
        "local": ROOT / "results" / "finetune" / "pe_b16_run_a2",
        "repo": "bassatbassat/pe-core-b16-person-text-retrieval-a2",
        "private": False,
        "title": "PE-B/16 person–text retrieval (SHAWAF fine-tuned)",
        "card_extra": (
            "Official fine-tuned PE-B for SHAWAF (LoRA + SDM on RSTPReid+TVPReid train). "
            "Never trained on Alexandria / GroOT. Load with registry key `pe_core_b16_ft` "
            "or `SHAWAF_PE_B16_FT=best.pt`."
        ),
    },
    "prune-t6": {
        "local": ROOT / "results" / "finetune" / "pe_b16_ft_prune_t6",
        "repo": "bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6",
        "private": False,
        "title": "PE-B/16 text −6 prune (SHAWAF)",
        "card_extra": (
            "Depth-pruned text tower (blocks 3,6,7,9,13,18 dropped) distilled from "
            "`pe-core-b16-person-text-retrieval-a2`. Vision frozen — galleries stay valid. "
            "Optional query-latency path; ship default remains the full fine-tune. "
            "Set `SHAWAF_PE_B16_FT=best.pt` and use `pe_core_b16_ft` (config stores prune lists)."
        ),
    },
}

UPLOAD_NAMES = (
    "best.pt",
    "config.json",
    "history.json",
    "train_gpu_metrics.json",
    "train_config.json",
)


def _model_card(run: dict, local: Path) -> str:
    cfg = {}
    cfg_path = local / "config.json"
    if cfg_path.is_file():
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    hist = []
    hist_path = local / "history.json"
    if hist_path.is_file():
        hist = json.loads(hist_path.read_text(encoding="utf-8"))
    best_r1 = max((h.get("val_r1") or 0) for h in hist) if hist else None
    lines = [
        "---",
        "library_name: shawaf_vlm",
        "tags:",
        "- person-retrieval",
        "- clip",
        "- perception-encoder",
        "---",
        "",
        f"# {run['title']}",
        "",
        run["card_extra"],
        "",
        "## Files",
        "",
        "- `best.pt` — training checkpoint (load via `shawaf_vlm.finetune` / registry)",
        "- `config.json` — train hyperparameters (+ prune block lists when present)",
        "- `history.json` — per-epoch val Rank-1 / loss",
        "",
        "## Quick load",
        "",
        "```bash",
        f"huggingface-cli download {run['repo']} best.pt --local-dir results/finetune/hub",
        "set SHAWAF_PE_B16_FT=results/finetune/hub/best.pt",
        "python scripts/eval_finetuned.py --model pe_core_b16_ft --fit native --max-frames 16",
        "```",
        "",
        f"Best val Rank-1 (train split): **{best_r1}**" if best_r1 is not None else "",
        "",
        "```json",
        json.dumps({k: cfg.get(k) for k in ("prune_text_blocks", "prune_vision_blocks", "fit", "init_checkpoint", "use_lora") if k in cfg}, indent=2),
        "```",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", choices=sorted(RUNS), required=True)
    parser.add_argument("--private", action="store_true", help="Force private repo")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    run = RUNS[args.run]
    local: Path = run["local"]
    if not (local / "best.pt").is_file():
        raise SystemExit(f"missing {local / 'best.pt'}")

    from huggingface_hub import HfApi, login
    import os

    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")
    if token:
        login(token=token, add_to_git_credential=False)
    api = HfApi()
    repo_id = run["repo"]
    private = bool(args.private or run["private"])
    print(f"repo={repo_id} private={private} local={local}")

    card = _model_card(run, local)
    (local / "README.md").write_text(card, encoding="utf-8")

    if args.dry_run:
        for name in (*UPLOAD_NAMES, "README.md"):
            path = local / name
            if path.is_file():
                print(f"would upload {name} ({path.stat().st_size / 2**20:.1f} MiB)")
        return

    api.create_repo(repo_id=repo_id, repo_type="model", private=private, exist_ok=True)
    for name in (*UPLOAD_NAMES, "README.md"):
        path = local / name
        if not path.is_file():
            print(f"skip missing {name}")
            continue
        print(f"uploading {name} ({path.stat().st_size / 2**20:.1f} MiB)...", flush=True)
        api.upload_file(
            path_or_fileobj=str(path),
            path_in_repo=name,
            repo_id=repo_id,
            repo_type="model",
        )
    print(f"https://huggingface.co/{repo_id}")


if __name__ == "__main__":
    main()

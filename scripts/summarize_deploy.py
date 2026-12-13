#!/usr/bin/env python3
"""Collect ``results_public/analysis/deploy/<gpu>/<model>.json`` into ``summary.md``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shawaf_vlm.deploy_bench import SCHEMA, build_summary  # noqa: E402


def load_payloads(root: Path) -> list[dict]:
    rows = []
    for path in sorted(root.glob("*/*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema") == SCHEMA:
            rows.append(data)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT / "results_public" / "analysis" / "deploy")
    parser.add_argument("--out", type=Path, default=None, help="Default: <root>/summary.md")
    args = parser.parse_args()
    payloads = load_payloads(args.root)
    if not payloads:
        sys.exit(f"No deploy JSONs under {args.root}")
    out = args.out or args.root / "summary.md"
    out.write_text(build_summary(payloads) + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(payloads)} runs)")


if __name__ == "__main__":
    main()

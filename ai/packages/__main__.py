"""Print the package card: ``python -m ai.packages``."""

from __future__ import annotations

import argparse
import json

from ai.packages.vendor.manifest import package_manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Print the backend package card.")
    parser.add_argument(
        "--hash-weights",
        action="store_true",
        help="SHA-256 a local checkpoint named by SHAWAF_PE_B16_FT, if that file exists.",
    )
    args = parser.parse_args()
    print(json.dumps(package_manifest(hash_weights=args.hash_weights), indent=2))


if __name__ == "__main__":
    main()

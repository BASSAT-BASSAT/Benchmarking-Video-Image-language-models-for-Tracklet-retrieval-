import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_numbered_notebooks_are_current_and_configured():
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_numbered_notebooks.py")], cwd=str(ROOT))
    expect = {"1_zero_shot.ipynb": None, "2_finetune_mobileclip2_b.ipynb": "mobileclip2_b",
              "3_finetune_internvideo2.ipynb": "internvideo2", "4_analysis.ipynb": None}
    import shawaf_vlm

    for name, family in expect.items():
        nb = json.loads((ROOT / "notebooks" / "run" / name).read_text(encoding="utf-8"))
        src = "\n".join("".join(c["source"]) for c in nb["cells"])
        assert f'EXPECTED_VERSION = "{shawaf_vlm.__version__}"' in src
        assert src.startswith(f"# Step {name[0]} of 4")
        if family:
            assert f'FAMILY = "{family}"' in src and 'FAMILY = "pe_core_b16"' not in src

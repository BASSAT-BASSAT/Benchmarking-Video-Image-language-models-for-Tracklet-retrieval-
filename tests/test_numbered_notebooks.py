import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_numbered_notebooks_are_current_and_configured():
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_numbered_notebooks.py")], cwd=str(ROOT))
    expect = {"1_zero_shot.ipynb": None, "2_finetune_mobileclip2_b.ipynb": "mobileclip2_b",
              "3_finetune_internvideo2.ipynb": "internvideo2", "4_analysis.ipynb": None,
              "5_finish_pe_core_b16.ipynb": "pe_core_b16", "6_finish_mobileclip2_b.ipynb": "mobileclip2_b",
              "7_finish_internvideo2.ipynb": "internvideo2"}
    finish = {"5_finish_pe_core_b16.ipynb": "pe_core_b16_20261213",
              "6_finish_mobileclip2_b.ipynb": "mobileclip2_b_20261213",
              "7_finish_internvideo2.ipynb": "internvideo2_run2"}
    import shawaf_vlm

    for name, family in expect.items():
        nb = json.loads((ROOT / "notebooks" / "run" / name).read_text(encoding="utf-8"))
        src = "\n".join("".join(c["source"]) for c in nb["cells"])
        assert f'EXPECTED_VERSION = "{shawaf_vlm.__version__}"' in src
        assert src.startswith(f"# Step {name[0]} of 7")
        if family:
            assert f'FAMILY = "{family}"' in src
            if family != "pe_core_b16":
                assert 'FAMILY = "pe_core_b16"' not in src
        if name in finish:
            assert f'RUN_ID = "{finish[name]}"' in src and "FINISH_FROM_HUB = True" in src
        elif family:
            assert "FINISH_FROM_HUB = False" in src
        if name.startswith("3_"):
            assert 'RUN_ID = "internvideo2_run2"' in src

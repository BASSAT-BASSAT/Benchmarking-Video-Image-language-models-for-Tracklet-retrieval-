import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_numbered_notebooks_are_current_and_configured():
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_numbered_notebooks.py")], cwd=str(ROOT))
    expect = {"1_zero_shot.ipynb": None, "2_finetune_mobileclip2_b.ipynb": "mobileclip2_b",
              "3_finetune_siglip2_b16.ipynb": "siglip2_b16", "4_analysis.ipynb": None,
              "5_finish_pe_core_b16.ipynb": "pe_core_b16", "6_finish_mobileclip2_b.ipynb": "mobileclip2_b",
              "7_temporal_head_pe_b16.ipynb": None, "8_deploy_cost.ipynb": None, "9_quant_pe_b16.ipynb": None}
    finish = {"5_finish_pe_core_b16.ipynb": "pe_core_b16_20261213",
              "6_finish_mobileclip2_b.ipynb": "mobileclip2_b_20261213"}
    import shawaf_vlm

    for name, family in expect.items():
        path = ROOT / "notebooks" / "run" / name
        if not path.is_file():
            path = ROOT / "notebooks" / "run" / "done" / name
        nb = json.loads(path.read_text(encoding="utf-8"))
        src = "\n".join("".join(c["source"]) for c in nb["cells"])
        assert f'EXPECTED_VERSION = "{shawaf_vlm.__version__}"' in src
        assert src.startswith(f"# Step {name[0]}:")
        if family:
            assert f'FAMILY = "{family}"' in src
            if family != "pe_core_b16":
                assert 'FAMILY = "pe_core_b16"' not in src
        if name in finish:
            assert f'RUN_ID = "{finish[name]}"' in src and "FINISH_FROM_HUB = True" in src
        elif family:
            assert "FINISH_FROM_HUB = False" in src


def test_internvideo2_finetune_not_in_run_list():
    names = {p.name for p in (ROOT / "notebooks" / "run").rglob("*.ipynb")}
    assert not any("internvideo2" in n for n in names)

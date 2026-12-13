#!/usr/bin/env python3
"""Write ready-to-upload, numbered Kaggle notebooks into notebooks/run/.

Each file is fully configured; the only thing to do on Kaggle is upload and Run All, in order:

    1_zero_shot.ipynb                 every zero-shot model (resumes; only missing models run)
    2_finetune_mobileclip2_b.ipynb    fine-tune MobileCLIP2-B, evaluate, push
    3_finetune_internvideo2.ipynb     fine-tune InternVideo2 CLIP-S, evaluate, push
    4_analysis.ipynb                  all analysis experiments; run again after 2 and 3 finish

They are built from the same generators as the notebooks in notebooks/, so they never drift:

    python scripts/gen_numbered_notebooks.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gen_analysis_notebook  # noqa: E402
import gen_finetune_families_notebook  # noqa: E402
import gen_zero_shot_all_notebook  # noqa: E402
from notebook_common import md, write_notebook  # noqa: E402

OUT_DIR = ROOT / "notebooks" / "run"
FAMILY_LINE = 'FAMILY = "pe_core_b16"'

SETTINGS = """
**Kaggle settings (once per notebook):** Accelerator **GPU T4 x2**, **Internet on**, secrets **HF_TOKEN** and
**GITHUB_TOKEN** switched on, the private **Alexandria** dataset attached.
Easiest: open a Kaggle notebook that already has these settings, then *File → Import Notebook* and pick this file;
the settings stay. Then **Run All**. Nothing in the notebook needs editing.
"""


def banner(step: int, title: str, text: str) -> dict:
    return md(f"# Step {step} of 4: {title}\n\n{text.strip()}\n{SETTINGS}")


def with_family(cells: list[dict], family: str) -> list[dict]:
    out, hits = [], 0
    for c in cells:
        src = "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        if c["cell_type"] == "code" and FAMILY_LINE in src:
            src = src.replace(FAMILY_LINE, f'FAMILY = "{family}"', 1)
            hits += 1
        out.append({**c, "source": src.splitlines(keepends=True)})
    if hits != 1:
        raise RuntimeError(f"expected exactly one {FAMILY_LINE!r} line in the fine-tune notebook, found {hits}")
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    plan = [
        ("1_zero_shot.ipynb", gen_zero_shot_all_notebook.build(),
         banner(1, "zero-shot sweep", "Evaluates every zero-shot model on every dataset. Results already on "
                "`kaggle-results` are skipped, so only the missing models run. If Kaggle stops the session, "
                "upload nothing new: just Run All again.")),
        ("2_finetune_mobileclip2_b.ipynb", with_family(gen_finetune_families_notebook.build(), "mobileclip2_b"),
         banner(2, "fine-tune MobileCLIP2-B", "Trains MobileCLIP2-B, evaluates it under the frozen protocol, "
                "uploads the model to Hugging Face and pushes the results. Can run at the same time as step 1.")),
        ("3_finetune_internvideo2.ipynb", with_family(gen_finetune_families_notebook.build(), "internvideo2"),
         banner(3, "fine-tune InternVideo2 CLIP-S", "Same as step 2 for InternVideo2 CLIP-S (8-frame clips).")),
        ("4_analysis.ipynb", gen_analysis_notebook.build(),
         banner(4, "analysis experiments", "Specificity, temporal, frame budget, frame picking, native, "
                "deployment cost and paired statistics. Run it once now (fine-tuned models without a "
                "checkpoint are skipped) and **Run All again after steps 2 and 3 finish** to add them. "
                "It is long; if Kaggle stops it, Run All again and it continues.")),
    ]
    for name, cells, head in plan:
        write_notebook(OUT_DIR / name, [head, *cells])


if __name__ == "__main__":
    main()

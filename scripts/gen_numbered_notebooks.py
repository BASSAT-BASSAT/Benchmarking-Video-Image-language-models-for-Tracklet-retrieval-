#!/usr/bin/env python3
"""Write ready-to-upload, numbered Kaggle notebooks into notebooks/run/.

Each file is fully configured; the only thing to do on Kaggle is upload and Run All, in order (5 and 6 any time):

    1_zero_shot.ipynb                 every zero-shot model (resumes; only missing models run)
    2_finetune_mobileclip2_b.ipynb    fine-tune MobileCLIP2-B, evaluate, push
    3_finetune_siglip2_b16.ipynb      fine-tune SigLIP2-B/16 (same recipe as PE-B / MobileCLIP2-B)
    4_analysis.ipynb                  all analysis experiments
    5_finish_pe_core_b16.ipynb        INT8 / ONNX / pruning for the finished PE-B run (model from the Hub)
    6_finish_mobileclip2_b.ipynb      INT8 / ONNX for the finished MobileCLIP2-B run (model from the Hub)
    7_temporal_head_pe_b16.ipynb      temporal head on frozen PE-B (TVPReid) vs mean pooling
    8_deploy_cost.ipynb               deploy speed (PyTorch, ONNX Runtime, TensorRT) of every fine-tuned model
    9_quant_pe_b16.ipynb              PE-B quantization: PTQ vs QAT, real INT8 / INT4 ONNX files

They are built from the same generators as the notebooks in notebooks/, so they never drift:

    python scripts/gen_numbered_notebooks.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gen_analysis_notebook  # noqa: E402
import gen_deploy_cost_notebook  # noqa: E402
import gen_finetune_families_notebook  # noqa: E402
import gen_quant_notebook  # noqa: E402
import gen_temporal_notebook  # noqa: E402
import gen_zero_shot_all_notebook  # noqa: E402
from notebook_common import md, write_notebook  # noqa: E402

OUT_DIR = ROOT / "notebooks" / "run"
# Finished on Kaggle: still generated (same source), but kept in run/done/ so run/ lists only what is left.
DONE = {"2_finetune_mobileclip2_b.ipynb", "3_finetune_siglip2_b16.ipynb",
        "5_finish_pe_core_b16.ipynb", "6_finish_mobileclip2_b.ipynb",
        "7_temporal_head_pe_b16.ipynb", "8_deploy_cost.ipynb"}
FAMILY_LINE = 'FAMILY = "pe_core_b16"'
RUN_ID_LINE = "RUN_ID = None "
FINISH_LINE = "FINISH_FROM_HUB = False "

SETTINGS = """
**Kaggle settings (once per notebook):** Accelerator **GPU T4 x2**, **Internet on**, secrets **HF_TOKEN** and
**GITHUB_TOKEN** switched on, the private **Alexandria** dataset attached.
Easiest: open a Kaggle notebook that already has these settings, then *File → Import Notebook* and pick this file;
the settings stay. Then **Run All**. Nothing in the notebook needs editing.
"""


def banner(step: int, title: str, text: str) -> dict:
    return md(f"# Step {step}: {title}\n\n{text.strip()}\n{SETTINGS}")


def with_lines(cells: list[dict], replacements: dict[str, str]) -> list[dict]:
    """Replace whole config lines (each must occur exactly once across the code cells)."""

    out, found = [], dict.fromkeys(replacements, 0)
    for c in cells:
        src = "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        if c["cell_type"] == "code":
            for old, new in replacements.items():
                found[old] += src.count(old)
                src = src.replace(old, new)
        out.append({**c, "source": src.splitlines(keepends=True)})
    bad = {k: v for k, v in found.items() if v != 1}
    if bad:
        raise RuntimeError(f"config lines not found exactly once: {bad}")
    return out


# Step 4 rerun: everything else is on kaggle-results; only the X-CLIP / LanguageBind temporal runs were missing
# (fixed-length video models crashed on the one-frame condition; fixed by padding in 1c3e049).
ANALYSIS_RERUN = {
    "MODELS = None               # None = configs/analysis.json models (zero_shot + finetuned); or a list of keys":
        'MODELS = ["xclip", "languagebind"]   # rerun of the missing temporal results; None = all analysis models',
    'EXPERIMENTS = ["specificity", "temporal", "frame_budget", "frame_select", "native"]   # run in this order':
        'EXPERIMENTS = ["temporal"]   # all, in order: specificity, temporal, frame_budget, frame_select, native',
    "RUN_DEPLOY = True           # scripts/bench_deploy.py on GPU 0 alone":
        "RUN_DEPLOY = False          # deploy cost is already on kaggle-results; True = scripts/bench_deploy.py",
}


def with_family(cells: list[dict], family: str, finish_run: str | None = None,
                run_id: str | None = None) -> list[dict]:
    out, hits = [], 0
    for c in cells:
        src = "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        if c["cell_type"] == "code" and FAMILY_LINE in src:
            src = src.replace(FAMILY_LINE, f'FAMILY = "{family}"', 1)
            if run_id:
                if RUN_ID_LINE not in src:
                    raise RuntimeError("RUN_ID line not found in the fine-tune config cell")
                src = src.replace(RUN_ID_LINE, f'RUN_ID = "{run_id}" ', 1)
            if finish_run:
                if RUN_ID_LINE not in src or FINISH_LINE not in src:
                    raise RuntimeError("RUN_ID / FINISH_FROM_HUB lines not found in the fine-tune config cell")
                src = src.replace(RUN_ID_LINE, f'RUN_ID = "{finish_run}" ', 1)
                src = src.replace(FINISH_LINE, "FINISH_FROM_HUB = True ", 1)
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
        ("3_finetune_siglip2_b16.ipynb", with_family(gen_finetune_families_notebook.build(), "siglip2_b16"),
         banner(3, "fine-tune SigLIP2-B/16", "Same recipe as steps 2 and PE-B (batch 256, lr 2e-4, 15 epochs, "
                "same data) for Google's SigLIP2-B/16, the third B-size family. Trains, evaluates, uploads the model "
                "and pushes results. If Kaggle stops it, Run All again: finished parts are skipped.")),
        ("4_analysis.ipynb", with_lines(gen_analysis_notebook.build(), ANALYSIS_RERUN),
         banner(4, "analysis experiments (rerun: X-CLIP and LanguageBind temporal)", "Every other analysis "
                "result is already on `kaggle-results`. This rerun computes only the temporal experiment for X-CLIP "
                "and LanguageBind (they crashed on the one-frame condition before the fix), then redoes the paired "
                "statistics so they include it. Deploy cost is off. To run everything, set `MODELS = None`, all "
                "five `EXPERIMENTS` and `RUN_DEPLOY = True`.")),
        ("5_finish_pe_core_b16.ipynb",
         with_family(gen_finetune_families_notebook.build(), "pe_core_b16", finish_run="pe_core_b16_20261213"),
         banner(5, "finish PE-B (INT8, ONNX, pruning)", "Downloads the finished PE-B model from Hugging Face "
                "(no training), skips every result already on `kaggle-results` and runs only the missing "
                "parts: INT8 accuracy, ONNX speed and depth pruning.")),
        ("6_finish_mobileclip2_b.ipynb",
         with_family(gen_finetune_families_notebook.build(), "mobileclip2_b", finish_run="mobileclip2_b_20261213"),
         banner(6, "finish MobileCLIP2-B (INT8, ONNX)", "Same as step 5 for MobileCLIP2-B: model from "
                "Hugging Face, no training, only INT8 accuracy and ONNX speed run.")),
        ("7_temporal_head_pe_b16.ipynb", gen_temporal_notebook.build(),
         banner(7, "temporal head on PE-B (does modelling time help?)", "Keeps the fine-tuned PE-B frozen and "
                "trains a small transformer over the frames of each window on TVPReid, then evaluates it on every "
                "dataset against the same PE-B with plain frame averaging. Needs only the PE-B model on Hugging "
                "Face (already there), so it can run any time. One session.")),
        ("8_deploy_cost.ipynb", gen_deploy_cost_notebook.build(),
         banner(8, "deployment cost of the fine-tuned models", "No training. Downloads PE-B, MobileCLIP2-B and "
                "SigLIP2-B/16 from Hugging Face, times ingestion (PyTorch, ONNX Runtime, TensorRT FP16/INT8) and "
                "retrieval (text encoder + top-k search over 1k to 1M vectors), then evaluates the TensorRT FP16 "
                "and INT8 engines on every dataset, so deployed speed and accuracy come from the same engine. "
                "About 1.5 h. If Kaggle stops it, Run All again: finished parts are skipped.")),
        ("9_quant_pe_b16.ipynb", gen_quant_notebook.build(),
         banner(9, "PE-B quantization: PTQ vs QAT, real INT8 / INT4 files", "No new fine-tune. Downloads the "
                "shipped PE-B from Hugging Face, scores ModelOpt PTQ (INT8, INT4, INT4 AWQ, W4A8) on every dataset, "
                "runs QAT (INT4 and INT8, one per GPU, about 30 min), exports real INT8 / INT4 ONNX files (size, "
                "ONNX Runtime GPU / CPU speed) and scores those files too. About 4 to 5 h; attach Alexandria. If "
                "Kaggle stops it, Run All again: finished parts are skipped.")),
    ]
    (OUT_DIR / "done").mkdir(parents=True, exist_ok=True)
    for name, cells, head in plan:
        dest = OUT_DIR / "done" / name if name in DONE else OUT_DIR / name
        (OUT_DIR / name if name in DONE else OUT_DIR / "done" / name).unlink(missing_ok=True)
        write_notebook(dest, [head, *cells])


if __name__ == "__main__":
    main()

# InternVideo2 fine-tuning was dropped on 2026-12-14 (one epoch of 8-frame clips > 13 h on 2x T4);
# InternVideo2 stays in the zero-shot comparison. The family is still supported by the generator.

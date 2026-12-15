#!/usr/bin/env python3
"""Copy the PE-B quantization numbers (notebook 9) into docs/site/data.json (tables.quant_*).

Source, in order: the Kaggle results of notebook 9 under ``results_public/pe_core_b16/<run>/`` (run
``build_leaderboard.py --fetch`` first), else the local smoke run in ``data/quant_smoke/pe_core_b16_local.json``
(laptop, Alexandria only, 60-step QAT: provisional). Only keys starting with ``quant_`` are written.

    python scripts/build_site_quant.py   (then python docs/site/build.py)
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "results_public" / "pe_core_b16" / "pe_core_b16_20261213"
LOCAL = ROOT / "data" / "quant_smoke" / "pe_core_b16_local.json"
SITE = ROOT / "docs" / "site" / "data.json"
ALPHA = 0.5
DATASETS = [("alexandria_all", "Alexandria"), ("groot_combined", "GroOT"), ("rstpreid_test", "RSTPReid"),
            ("icfg_pedes_test", "ICFG"), ("tvpreid_prid", "PRID"), ("tvpreid_ilids", "iLIDS"), ("tvpreid_duke", "Duke")]
# variant suffix -> (row label, how it runs)
VARIANTS = [
    ("", "FP16 (shipped)", "PyTorch"),
    ("ptq_int8_sq", "INT8 PTQ (SmoothQuant)", "fake-quant"),
    ("ptq_int4", "INT4 PTQ (weights)", "fake-quant"),
    ("ptq_int4_awq", "INT4 PTQ, AWQ", "fake-quant"),
    ("ptq_w4a8_awq", "W4A8 PTQ, AWQ (FP8 activations)", "fake-quant"),
    ("qat_int8_sq", "INT8 QAT", "fake-quant"),
    ("qat_int4", "INT4 QAT", "fake-quant"),
    ("onnx_fp32", "FP32 file", "ONNX Runtime"),
    ("onnx_int8_ptq", "INT8 PTQ file", "ONNX Runtime"),
    ("onnx_int4_ptq", "INT4 PTQ file", "ONNX Runtime"),
    ("onnx_int8_qat", "INT8 QAT file", "ONNX Runtime"),
    ("onnx_int4_qat", "INT4 QAT file", "ONNX Runtime"),
]
EXPORTS = [("fp32", "FP32 reference"), ("int8_ptq", "INT8 PTQ"), ("int8_qat", "INT8 QAT"),
           ("int4_ptq", "INT4 PTQ"), ("int4_qat", "INT4 QAT")]


def r1_of(path: Path):
    if not path.is_file():
        return None
    res = json.loads(path.read_text(encoding="utf-8"))["results"]
    res = res.get("v2") or res.get("default")
    return round(float(res["query_max"]["tracklet"]["R1"]), 2)


def from_kaggle():
    if not (RUN / "quant").is_dir() and not any((RUN / "compression").glob("*__ptq_*.json")):
        return None
    rank1 = {}
    for suffix, _, _ in VARIANTS:
        base = RUN / ("finetuned" if not suffix else "compression")
        rank1[suffix] = {ds: r1_of(base / f"{ds}__a{ALPHA:.2f}{'__' + suffix if suffix else ''}.json")
                         for ds, _ in DATASETS}
    exports = {}
    for tag, _ in EXPORTS:
        p = RUN / "quant" / f"export_{tag}.json"
        if p.is_file():
            exports[tag] = json.loads(p.read_text(encoding="utf-8"))
    qat = {}
    for fmt in ("int4", "int8_sq"):
        p = RUN / "quant" / f"qat_{fmt}_history.json"
        if p.is_file():
            qat[fmt] = json.loads(p.read_text(encoding="utf-8"))
    return {"source": "kaggle", "gpu": "Tesla T4", "rank1": rank1, "exports": exports, "qat": qat}


def main() -> None:
    data = from_kaggle()
    if data is None:
        data = json.loads(LOCAL.read_text(encoding="utf-8"))
    provisional = data["source"] != "kaggle"
    mixed = ""
    if provisional and (RUN / "finetuned").is_dir():  # every dataset is already on Kaggle for these two rows
        data["rank1"][""] = {ds: r1_of(RUN / "finetuned" / f"{ds}__a{ALPHA:.2f}.json") for ds, _ in DATASETS}
        int8fq = {ds: r1_of(RUN / "compression" / f"{ds}__a{ALPHA:.2f}__int8fq.json") for ds, _ in DATASETS}
        if any(v is not None for v in int8fq.values()):
            data["rank1"]["ptq_int8_sq"] = int8fq
            mixed = (" FP16 and INT8 PTQ rows: Kaggle T4, every dataset (INT8 PTQ = the earlier int8fq run, same "
                     "SmoothQuant config); the other rows: local smoke run")
    acc_rows = []
    fp = data["rank1"].get("", {})
    for suffix, label, how in VARIANTS:
        cells = data["rank1"].get(suffix, {})
        vals = [cells.get(ds) for ds, _ in DATASETS]
        deltas = [v - fp[ds] for (ds, _), v in zip(DATASETS, vals) if v is not None and fp.get(ds) is not None]
        mean_delta = round(sum(deltas) / len(deltas), 2) if deltas and suffix else None
        if all(v is None for v in vals):  # not run (e.g. the FP32 file before notebook 9 scored it)
            continue
        acc_rows.append([label, how, *vals, mean_delta])
    fp32_mb = (data["exports"].get("fp32") or {}).get("onnx_mb")
    file_rows = []
    for tag, label in EXPORTS:
        e = data["exports"].get(tag)
        if not e:
            continue
        b = e.get("bench") or {}
        file_rows.append([label, e.get("onnx_mb"),
                          round(fp32_mb / e["onnx_mb"], 1) if fp32_mb and e.get("onnx_mb") else None,
                          e.get("min_cosine_vs_torch_cpu"), (b.get("ort_cuda") or {}).get("ms_per_frame"),
                          (b.get("ort_cpu") or {}).get("ms_per_frame")])
    where = ("Kaggle T4, every dataset" if not provisional else
             "PROVISIONAL: local smoke run on the RTX 5070 laptop, Alexandria only, QAT cut to 60 steps; the Kaggle "
             "notebook 9 numbers replace these")
    site = json.loads(SITE.read_text(encoding="utf-8"))
    site["tables"]["quant_acc"] = {
        "columns": ["variant", "runs as", *[n for _, n in DATASETS], "mean change vs FP16"],
        "rows": acc_rows, "provisional": provisional,
        "note": f"Tracklet Rank-1, frozen protocol, vision tower quantized (text FP16). {where}.{mixed}"}
    site["tables"]["quant_files"] = {
        "columns": ["file", "MB", "x smaller than FP32", "min cosine vs PyTorch", "ORT GPU ms/frame", "ORT CPU ms/frame"],
        "rows": file_rows, "provisional": provisional,
        "note": (f"Vision tower ONNX files, batch 32, 224 px. {where}. "
                 + ("GPU = Tesla T4. " if not provisional else "GPU = RTX 5070 laptop (ONNX Runtime 1.23 CUDA 12). ")
                 + "CPU timings depend on the core count, so compare rows, not machines.")}
    qat = data.get("qat") or {}
    site["tables"]["quant_qat"] = {
        "rows": [[fmt, h["teacher_val"].get("val_r1"), h["history"][0].get("val_r1"), h.get("best_val_r1"),
                  round(h.get("seconds", 0) / 60, 1)] for fmt, h in qat.items()],
        "provisional": provisional,
        "note": "RSTPReid val Rank-1 (model selection set, not a test set): FP teacher, PTQ start, best QAT."}
    SITE.write_text(json.dumps(site, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote quant tables ({'local provisional' if provisional else 'Kaggle'}): "
          f"{len(acc_rows)} accuracy rows, {len(file_rows)} files")


if __name__ == "__main__":
    main()

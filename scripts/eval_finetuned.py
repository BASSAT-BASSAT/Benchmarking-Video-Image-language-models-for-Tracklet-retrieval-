#!/usr/bin/env python3
"""Evaluate a fine-tuned PE checkpoint: in-domain + OOD + deployment GPU metrics.

In-domain (trained on their train splits):
  - rstpreid:test
  - tvpreid:prid / ilids / duke (test)

OOD (never trained):
  - alexandria:all  (hard + meaning Rank-1 when actions.csv exists)
  - groot:combined

Also records deployment-style inference costs: ms/frame, s/person, peak GPU MB,
text query ms, and writes CSV/JSON under ``--out`` for GitHub.

Example::

    set SHAWAF_PE_B16_FT=results/finetune/pe_b16_run_a2/best.pt
    python scripts/eval_finetuned.py --model pe_core_b16_ft --fit native --max-frames 16
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ID_DATASETS = (
    ("in_domain", "rstpreid:test"),
    ("in_domain", "tvpreid:prid"),
    ("in_domain", "tvpreid:ilids"),
    ("in_domain", "tvpreid:duke"),
)
OOD_DATASETS = (
    ("ood", "alexandria:all"),
    ("ood", "groot:combined"),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--model",
        default="pe_core_b16_ft",
        choices=(
            "pe_core_b16_ft", "pe_core_l14_ft", "pe_core_b16", "pe_core_l14",
            "mobileclip2_b_ft", "mobileclip2_b", "siglip2_b16_ft", "siglip2_b16", "internvideo2_ft", "internvideo2",
        ),
    )
    parser.add_argument("--captions", nargs="+", choices=("v1", "v2"), default=["v2"],
                        help="Alexandria caption sets (default v2 audited; v1 only for debugging)")
    parser.add_argument("--captions-file", default=None, help="captions.csv path or URL")
    parser.add_argument("--fit", default="native", help="native=stretch (Run A FT default); letterbox for padded")
    parser.add_argument("--max-frames", type=int, default=16)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--skip-action-gap", action="store_true")
    parser.add_argument("--skip-failure", action="store_true")
    parser.add_argument("--skip-id", action="store_true", help="Skip RSTPReid/TVPReid in-domain test")
    parser.add_argument("--skip-ood", action="store_true", help="Skip Alexandria/GroOT")
    parser.add_argument("--skip-groot", action="store_true")
    parser.add_argument("--skip-bootstrap", action="store_true")
    parser.add_argument(
        "--check-load",
        action="store_true",
        help="Only build the fine-tuned encoder (verify SHAWAF_PE_*_FT) and exit",
    )
    parser.add_argument("--run-name", default=None, help="Subfolder under --out (default: model_fit_nN)")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "finetune" / "eval")
    args = parser.parse_args()

    run = args.run_name or f"{args.model}_{args.fit}_n{args.max_frames}"
    out = args.out / run
    out.mkdir(parents=True, exist_ok=True)

    if args.check_load:
        from shawaf_vlm.models.registry import build_encoder

        encoder = build_encoder(args.model, device=args.device, fit=args.fit)
        path = getattr(encoder, "ft_checkpoint", None)
        print(json.dumps({"ok": True, "model": args.model, "ft_checkpoint": path}))
        return

    py = sys.executable
    rows: list[dict] = []
    steps: list[dict] = []

    # --- OOD Alexandria via rescore (hard + semantic + timing) ---
    actions = ROOT / "datasets" / "alexandria" / "actions.csv"
    alexandria_ready = (ROOT / "datasets" / "alexandria").exists()
    if not args.skip_ood and alexandria_ready:
        for index, version in enumerate(args.captions):
            cmd = [
                py, str(ROOT / "scripts" / "rescore.py"),
                "--model", args.model, "--fit", args.fit,
                "--max-frames", str(args.max_frames), "--device", args.device,
                "--captions", version,
            ]
            if index > 0:
                cmd.append("--from-gallery")  # same gallery, only the queries change
            if args.captions_file:
                cmd += ["--captions-file", args.captions_file]
            code = _run(cmd)
            steps.append({"name": f"rescore_alexandria_{version}", "cmd": cmd, "returncode": code})
            row = _read_rescore_row(args.model, args.fit, args.max_frames, captions=version)
            if row:
                row.update({"split": "ood", "dataset": f"alexandria:all#{version}"})
                rows.append(row)
                if version == "v2":
                    _maybe_bootstrap(py, row, out, steps, args.skip_bootstrap)

    # --- Sweep-style eval for remaining datasets ---
    datasets: list[tuple[str, str]] = []
    if not args.skip_id:
        datasets.extend(ID_DATASETS)
    if not args.skip_ood:
        for split, key in OOD_DATASETS:
            if key == "alexandria:all" and alexandria_ready:
                continue  # already covered by rescore
            if key.startswith("groot") and args.skip_groot:
                continue
            datasets.append((split, key))

    for split_label, dataset in datasets:
        csv_path = out / f"{dataset.replace(':', '_')}_sweep.csv"
        tag = f"{args.model}:{args.fit}/n{args.max_frames}"
        cmd = [
            py, str(ROOT / "scripts" / "ingestion_sweep.py"), tag,
            "--dataset", dataset,
            "--out", str(csv_path),
            "--rerun",
        ]
        code = _run(cmd)
        steps.append({"name": f"sweep_{dataset}", "cmd": cmd, "returncode": code})
        for parsed in _read_sweep_rows(csv_path, split_label, dataset):
            rows.append(parsed)

    if not args.skip_action_gap and actions.is_file() and not args.skip_ood:
        cmd = [
            py, str(ROOT / "scripts" / "action_gap.py"),
            "--model", args.model, "--fit", args.fit,
            "--max-frames", str(args.max_frames),
        ]
        steps.append({"name": "action_gap", "cmd": cmd, "returncode": _run(cmd)})

    if not args.skip_failure and actions.is_file() and not args.skip_ood:
        fail_out = out / f"failure_{args.model}"
        cmd = [
            py, str(ROOT / "scripts" / "failure_analysis.py"),
            "--model", args.model, "--fit", args.fit,
            "--max-frames", str(args.max_frames),
            "--out", str(fail_out),
        ]
        steps.append({"name": "failure_analysis", "cmd": cmd, "returncode": _run(cmd)})

    # Deployment micro-bench: one warm forward on a dummy crop batch if CUDA is up.
    deploy = _deploy_microbench(args.model, args.fit, args.device, args.max_frames)
    if deploy:
        (out / "deploy_microbench.json").write_text(json.dumps(deploy, indent=2), encoding="utf-8")

    summary = {
        "model": args.model,
        "fit": args.fit,
        "max_frames": args.max_frames,
        "run": run,
        "ft_checkpoint": next((os.environ[k] for k in (
            "SHAWAF_PE_B16_FT", "SHAWAF_PE_L14_FT", "SHAWAF_MOBILECLIP2_B_FT", "SHAWAF_INTERNVIDEO2_FT") if os.environ.get(k)), None),
        "wise_ft_alpha": os.environ.get("SHAWAF_FT_ALPHA") or None,
        "rows": rows,
        "deploy": deploy,
        "steps": steps,
    }
    (out / "id_ood_summary.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    _write_csv(out / "id_ood_summary.csv", rows)
    _write_markdown(out / "id_ood_summary.md", rows, deploy, args)

    # Copy text/csv artifacts into a flat results folder for easy git add.
    pub = ROOT / "results" / "finetune" / "published"
    pub.mkdir(parents=True, exist_ok=True)
    for name in ("id_ood_summary.csv", "id_ood_summary.md", "id_ood_summary.json"):
        src = out / name
        if src.is_file():
            (pub / f"{run}_{name}").write_bytes(src.read_bytes())
    if deploy:
        (pub / f"{run}_deploy_microbench.json").write_text(json.dumps(deploy, indent=2), encoding="utf-8")

    print(json.dumps({"out": str(out), "rows": len(rows), "deploy": deploy}, indent=2, default=str))
    failed = [s for s in steps if s["returncode"] not in (0, None)]
    if failed:
        raise SystemExit(f"{len(failed)} eval step(s) failed — see {out / 'id_ood_summary.json'}")


def _run(cmd: list[str]) -> int:
    print("+", " ".join(cmd), flush=True)
    completed = subprocess.run(cmd, cwd=str(ROOT))
    return int(completed.returncode)


def _read_rescore_row(model: str, fit: str, max_frames: int, captions: str = "v1") -> dict | None:
    # rescore writes results/rescore/<tag>.json; tag includes fit and n.
    rescore_dir = ROOT / "results" / "rescore"
    candidates = sorted(rescore_dir.glob(f"{model}*"), key=lambda p: p.stat().st_mtime, reverse=True)
    # Prefer exact-ish names containing fit and n{max_frames}
    needle = f"{fit}"
    ntag = f"n{max_frames}"
    for path in candidates:
        if path.suffix != ".json":
            continue
        name = path.name.lower()
        if (captions == "v1") != ("cap_v1" in name):
            continue
        if needle in name and ntag in name.replace("-", "_"):
            data = json.loads(path.read_text(encoding="utf-8"))
            scores = (data.get("scores") or {}).get("query_max") or {}
            timing = data.get("timing") or {}
            full = scores.get("full") or {}
            extra = {f"{lvl}_{m}": round(full[lvl][m], 2) for lvl in full for m in
                     ("R1", "R5", "R10", "R20", "mAP", "mINP", "MRR", "nDCG5", "nDCG10") if m in full[lvl]}
            return {
                **extra,
                "r1": scores.get("r1"),
                "r5": scores.get("r5"),
                "map": scores.get("map"),
                "sem_r1": scores.get("sem_r1"),
                "ms_per_frame": timing.get("ms_per_frame"),
                "s_per_person": timing.get("s_per_person"),
                "peak_mem_mb": timing.get("peak_mem_mb"),
                "encode_s": timing.get("encode_s"),
                "text_s": timing.get("text_s"),
                "frames": timing.get("frames"),
                "source_file": str(path),
            }
    return None


def _read_sweep_rows(csv_path: Path, split_label: str, dataset: str) -> list[dict]:
    if not csv_path.is_file():
        return []
    out: list[dict] = []
    with csv_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("status") not in (None, "", "ok") and not str(row.get("status", "")).startswith("ok"):
                # keep only ok rows when status column exists
                if row.get("status") and row["status"] != "ok":
                    continue
            out.append(
                {
                    "split": split_label,
                    "dataset": dataset,
                    # Prefer global_local (paper / results.html ID+OOD table); then query_max.
                    "r1": _float(
                        row.get("r1_global_local")
                        or row.get("r1_query_max")
                        or row.get("r1_mean")
                        or row.get("r1_gl")
                        or row.get("r1")
                        or row.get("rank1")
                    ),
                    "map": _float(
                        row.get("map_global_local")
                        or row.get("map_query_max")
                        or row.get("map_mean")
                        or row.get("map_gl")
                        or row.get("map")
                    ),
                    "sem_r1": _float(row.get("sem_r1")),
                    "ms_per_frame": _float(row.get("ms_per_frame")),
                    "s_per_person": _float(row.get("s_per_person") or row.get("ingest_s_per_person")),
                    "peak_mem_mb": _float(row.get("peak_mem_mb")),
                    "encode_s": _float(row.get("encode_s") or row.get("ingest_s")),
                    "source_file": str(csv_path),
                }
            )
    return out


def _float(value) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _maybe_bootstrap(py: str, row: dict, out: Path, steps: list, skip: bool) -> None:
    if skip or row.get("r1") is None:
        return
    # Prefer failure_analysis per-query ranks if present later; for now store point estimate note.
    ci_path = out / "alexandria_bootstrap_note.json"
    note = {
        "r1": row["r1"],
        "n_queries_approx": 129,
        "se_approx_points": 4.0,
        "note": "Run scripts/bootstrap_ci.py on failure_analysis per_query.csv for a 95% CI.",
    }
    ci_path.write_text(json.dumps(note, indent=2), encoding="utf-8")


def _deploy_microbench(model: str, fit: str, device: str, max_frames: int) -> dict | None:
    """Warm encode of random frames: ms/frame + peak VRAM (deployment proxy)."""

    try:
        import tempfile

        import numpy as np
        import torch
        from PIL import Image

        from shawaf_vlm.models.registry import build_encoder
    except Exception as exc:
        return {"error": f"import failed: {exc}"}

    if device.startswith("cuda") and not torch.cuda.is_available():
        device = "cpu"

    enc = build_encoder(model, device=device, fit=fit)
    with tempfile.TemporaryDirectory(prefix="shawaf_deploy_") as tmp:
        root = Path(tmp)
        paths = []
        for i in range(max_frames):
            path = root / f"frame_{i:03d}.jpg"
            Image.fromarray(np.random.randint(0, 255, (256, 128, 3), dtype=np.uint8)).save(path, quality=90)
            paths.append(path)
        clip = [paths]
        # Warmup
        for _ in range(2):
            enc.encode_videos(clip, batch_size=1)
        if torch.cuda.is_available() and str(device).startswith("cuda"):
            torch.cuda.reset_peak_memory_stats()
            torch.cuda.synchronize()
        t0 = time.perf_counter()
        reps = 10
        for _ in range(reps):
            enc.encode_videos(clip, batch_size=1)
        if torch.cuda.is_available() and str(device).startswith("cuda"):
            torch.cuda.synchronize()
        elapsed = time.perf_counter() - t0
        total_frames = reps * max_frames
        peak = None
        reserved = None
        if torch.cuda.is_available() and str(device).startswith("cuda"):
            peak = round(torch.cuda.max_memory_allocated() / 2**20, 1)
            reserved = round(torch.cuda.max_memory_reserved() / 2**20, 1)

        text_ms = None
        try:
            if torch.cuda.is_available() and str(device).startswith("cuda"):
                torch.cuda.synchronize()
            t1 = time.perf_counter()
            for _ in range(50):
                enc.encode_texts(["a person wearing a black jacket and walking"], batch_size=1)
            if torch.cuda.is_available() and str(device).startswith("cuda"):
                torch.cuda.synchronize()
            text_ms = round(1000 * (time.perf_counter() - t1) / 50, 3)
        except Exception:
            text_ms = None

    return {
        "model": model,
        "fit": fit,
        "device": device,
        "frames_per_clip": max_frames,
        "ms_per_frame": round(1000 * elapsed / total_frames, 3),
        "ms_per_tracklet": round(1000 * elapsed / reps, 3),
        "text_query_ms": text_ms,
        "peak_mem_mb": peak,
        "reserved_mem_mb": reserved,
        "reps": reps,
    }


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        path.write_text("split,dataset,r1,map,sem_r1,ms_per_frame,s_per_person,peak_mem_mb\n", encoding="utf-8")
        return
    fields = [
        "split", "dataset", "r1", "map", "sem_r1",
        "ms_per_frame", "s_per_person", "peak_mem_mb", "encode_s", "text_s", "frames",
    ]
    fields += [k for row in rows for k in row if k.startswith(("tracklet_", "person_")) and k not in fields]
    fields = list(dict.fromkeys(fields))
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def _write_markdown(path: Path, rows: list[dict], deploy: dict | None, args) -> None:
    lines = [
        f"# ID / OOD eval — `{args.model}` `{args.fit}` n={args.max_frames}",
        "",
        "| Split | Dataset | Rank-1 | mAP | sem R1 | ms/frame | s/person | peak MB |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            "| {split} | `{dataset}` | {r1} | {map} | {sem_r1} | {ms_per_frame} | {s_per_person} | {peak_mem_mb} |".format(
                split=row.get("split"),
                dataset=row.get("dataset"),
                r1=_fmt(row.get("r1")),
                map=_fmt(row.get("map")),
                sem_r1=_fmt(row.get("sem_r1")),
                ms_per_frame=_fmt(row.get("ms_per_frame")),
                s_per_person=_fmt(row.get("s_per_person")),
                peak_mem_mb=_fmt(row.get("peak_mem_mb")),
            )
        )
    lines.append("")
    if deploy and "error" not in deploy:
        lines.extend(
            [
                "## Deployment micro-bench",
                "",
                f"- ms/frame: **{deploy.get('ms_per_frame')}**",
                f"- ms/tracklet ({args.max_frames}f): **{deploy.get('ms_per_tracklet')}**",
                f"- text query ms: **{deploy.get('text_query_ms')}**",
                f"- peak GPU MB: **{deploy.get('peak_mem_mb')}** (reserved {deploy.get('reserved_mem_mb')})",
                "",
            ]
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _fmt(value) -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:.2f}"
    return str(value)


if __name__ == "__main__":
    main()

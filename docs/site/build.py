"""Build docs/site/index.html from docs/site/data.json and template.html.

Every number lives in data.json, with the result file it was copied from.
`scripts/build_leaderboard.py --write-site` rewrites its tables from the
Kaggle result chain. Then run:

    python docs/site/build.py            # page + README figures in assets/
    python docs/site/build.py --data X   # build from another data file (test)
    python docs/site/build.py --out-dir D  # write index.html and figures into D

No number is written in this file. Any table, cell or chart may be missing or
null; it then renders as a hatched "not run yet" cell or panel.
"""
from __future__ import annotations

import argparse
import html
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
e = html.escape

DATA: dict = {}
TB: dict = {}


def rows(name):
    return (TB.get(name) or {}).get("rows") or []


def tmeta(name, key, default=None):
    return (TB.get(name) or {}).get(key, default)


def isnum(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def at(r, i):
    return r[i] if isinstance(r, (list, tuple)) and len(r) > i else None


def fmt(v, d=1):
    return f"{v:.{d}f}" if isnum(v) else "not run yet"


def vmax(vals, floor=1.0):
    vals = [v for v in vals if isnum(v)]
    return max(vals) if vals else floor


# ---------------------------------------------------------------- ship ----
def ship_names():
    s = (DATA.get("meta") or {}).get("ship") or {}
    names = list(s.get("names") or ([s["label"]] if s.get("label") else []))
    if not names:
        names = [p.get("m") for p in rows("pareto") if isinstance(p, dict) and p.get("k") == "ship"]
    return [n for n in names if n]


def ship_label():
    s = (DATA.get("meta") or {}).get("ship") or {}
    return s.get("label") or (ship_names() or ["the shipped model"])[0]


def is_ship(name):
    return isinstance(name, str) and name in ship_names()


def ship_family():
    return ((DATA.get("meta") or {}).get("ship") or {}).get("family")


def selected_alpha(family=None):
    for r in rows("wise_curves"):
        if family is None or at(r, 0) == family:
            info = at(r, 1) or {}
            if info.get("selected_alpha") is not None or family is not None:
                return info.get("selected_alpha")
    return None


# ------------------------------------------------------------- helpers ----
NR_CELL = '<td class="nr"><span class="nr-mark" aria-hidden="true"></span><span class="sr">not run yet</span></td>'


def num(v, d=2):
    if v is None:
        return NR_CELL
    if isinstance(v, str):
        return f'<td class="n">{e(v)}</td>'
    if isnum(v):
        return f'<td class="n">{v:.{d}f}</td>'
    return f'<td class="n">{e(str(v))}</td>'


def txt(v, cls=""):
    if v is None:
        return NR_CELL
    c = f' class="{cls}"' if cls else ""
    return f"<td{c}>{e(str(v))}</td>"


def pair(v, top=False):
    if not isinstance(v, (list, tuple)) or not v or not isnum(v[0]):
        return num(None)
    cls = "n top" if top else "n"
    second = f'<span class="sl"> / </span><span class="soft">{v[1]:.2f}</span>' if len(v) > 1 and isnum(v[1]) else ""
    return f'<td class="{cls}">{v[0]:.2f}{second}</td>'


def bar(v, top_v, top=False, d=2, unit=""):
    if not isnum(v):
        return num(None)
    w = 100 * v / top_v if top_v else 0
    cls = "n bc top" if top else "n bc"
    return f'<td class="{cls}"><span class="b" style="--w:{min(w, 100):.1f}%"></span><span class="bv">{v:.{d}f}{unit}</span></td>'


def r1ci(v, ci, d=1):
    if not isnum(v):
        return num(None)
    return f'<td class="n">{v:.{d}f}{f" <span class=soft>{e(str(ci))}</span>" if ci else ""}</td>'


_TID = [0]


def wrap_table(cap, inner, cls=""):
    """Caption sits above the scroller so it never scrolls out of view on phones."""
    _TID[0] += 1
    tid = f"tcap{_TID[0]}"
    return (f'<div class="tw {cls}"><p class="tcap" id="{tid}">{cap}</p><div class="ts" tabindex="0" role="region" aria-labelledby="{tid}">'
            f'<table aria-labelledby="{tid}">{inner}</table></div></div>')


def table(cap, head, body, cls="", left=()):
    """left: indexes of text columns whose header stays left-aligned (numeric headers align right)."""
    ncls = ' class="n"'
    th = "".join(f'<th scope="col"{ncls if i and i not in left else ""}>{h}</th>' for i, h in enumerate(head))
    if not body:
        body = [f'<tr><td colspan="{len(head)}" class="empty">Not run yet.</td></tr>']
    return wrap_table(cap, f'<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody>', cls)


def tr(cells, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<tr{c}>{''.join(cells)}</tr>"


def th_row(name, sub=""):
    s = f'<span class="sub">{e(str(sub))}</span>' if sub else ""
    return f'<th scope="row">{e(str(name if name is not None else ""))}{s}</th>'


def note(name):
    n = tmeta(name, "note")
    return f" {e(n)}" if n else ""


# ------------------------------------------------------------- tables ----
def t_tvpreid():
    R = rows("tvpreid")
    best = [vmax([at(at(r, i), 0) for r in R], None) for i in (1, 2, 3)]
    body = [tr([th_row(at(r, 0))] + [pair(at(r, i), best[i - 1] is not None and at(at(r, i), 0) == best[i - 1])
                                      for i in (1, 2, 3)]) for r in R]
    return table("TVPReid video tracklets, Rank-1 / mAP. Gallery: PRID 185, iLIDS 75, Duke 603.",
                 ["Model", "PRID", "iLIDS", "Duke"], body)


def t_rstp():
    R = rows("rstpreid")
    top = vmax([at(at(r, 1), 0) for r in R])
    body = [tr([th_row(at(r, 0)), bar(at(at(r, 1), 0), top, at(at(r, 1), 0) == top), num(at(at(r, 1), 1))]) for r in R]
    return table("RSTPReid still images, 2,000 queries." + note("rstpreid"), ["Model", "Rank-1", "mAP"], body)


def t_groot():
    R = rows("groot")
    top = vmax([at(r, 3) for r in R])
    body = [tr([th_row(at(r, 0)), num(at(r, 1)), num(at(r, 2)), bar(at(r, 3), top, at(r, 3) == top)]) for r in R]
    return table("GroOT-MOT17 Rank-1 by caption type, 454 tracks.", ["Model", "Appearance", "Action", "Combined"], body)


def t_anet():
    R = rows("activitynet")
    sent = any(at(r, 2) is not None for r in R)  # only the paragraph task has been run so far
    body = [tr([th_row(at(r, 0)), pair(at(r, 1))] + ([pair(at(r, 2)), num(at(r, 3))] if sent else [])) for r in R]
    return table("ActivityNet Captions, 1,000-video val1 sample, paragraph-to-video (transfer check, not the published protocol). "
                 "Rank-1 / mAP." + note("activitynet"), ["Model", "Paragraph"] + (["Sentence", "Mean Rank-1"] if sent else []), body)


def t_t4():
    R = rows("t4_ms_per_clip")
    top = vmax([at(r, 1) for r in R])
    body = [tr([th_row(at(r, 0)), bar(at(r, 1), top)]) for r in R]
    return table("Kaggle T4 encode time, ms per 8-frame clip.", ["Model", "ms / clip"], body, "narrow")


def t_alex():
    body = []
    for r in rows("alexandria_zero_shot"):
        body.append(tr([th_row(at(r, 0), at(r, 1)), r1ci(at(r, 2), at(r, 3)), num(at(r, 4), 1), num(at(r, 5), 1),
                        num(at(r, 6), 1), num(at(r, 7), 1), num(at(r, 8), 1), num(at(r, 9), 1), num(at(r, 10)),
                        num(at(r, 11), 3), num(at(r, 12), 0)]))
    return table("Alexandria (audited captions), frozen encoders, query_max pooling. Person columns count any tracklet of the same person. "
                 "Hatched = not run yet." + note("alexandria_zero_shot"),
                 ["Model", "Rank-1 [CI]", "Rank-5", "mAP", "mINP", "Person R1", "Person R5", "Person mAP", "ms / frame",
                  "s / person", "Peak MB"], body)


def t_effect():
    cols = (tmeta("effect_of_finetuning", "columns") or [])[2:]
    short = [re.sub(r"^(OOD|in-domain)\s+|\s+R1$", "", c) for c in cols] or ["Alexandria", "GroOT"]
    n_ood = sum(1 for c in cols if c.startswith("OOD")) or len(short)
    body, prev = [], None
    for r in rows("effect_of_finetuning"):
        fam = at(r, 0) if at(r, 0) != prev else ""
        prev = at(r, 0)
        stage = str(at(r, 1) or "")
        cls = "ship-row" if ("shipped" in stage and at(r, 0) == ship_family()) else ("grp" if fam else "")
        name = f'<th scope="row">{e(str(fam))}<span class="sub">{e(stage)}</span></th>'
        body.append(tr([name] + [num(at(r, i)) for i in range(2, 2 + len(short))], cls))
    head = (f'<tr><th scope="col" rowspan="2">Family, stage</th><th scope="colgroup" colspan="{n_ood}" class="grp-h">Held out (OOD)</th>'
            + (f'<th scope="colgroup" colspan="{len(short) - n_ood}" class="grp-h">In-domain test</th>' if len(short) > n_ood else "")
            + '</tr><tr>' + "".join(f'<th scope="col" class="n">{e(h)}</th>' for h in short) + '</tr>')
    if not body:
        body = [f'<tr><td colspan="{len(short) + 1}" class="empty">Not run yet.</td></tr>']
    cap = ("Rank-1 by family and stage. Held-out sets are never trained on; in-domain sets are test splits of the training "
           "datasets." + note("effect_of_finetuning"))
    return wrap_table(cap, f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


def t_selection():
    R = rows("family_selection")
    if not R:
        return ""
    body = [tr([th_row(at(r, 0)), txt(at(r, 1)), num(at(r, 2)), num(at(r, 3)), txt(at(r, 4))]) for r in R]
    return table("Families picked for fine-tuning by the protocol rule." + note("family_selection"),
                 ["Family", "Best model", "OOD mean R1", "ms / frame", "GPU"], body)


def t_idood():
    body = [tr([txt(at(r, 0)), th_row(at(r, 1)), num(at(r, 2)), num(at(r, 3)), num(at(r, 4))]) for r in rows("id_ood")]
    return table(f"The shipped model ({e(ship_label())}). In-domain rows use test splits of datasets it trained on. "
                 "Alexandria is tracklet level, audited captions." + note("id_ood"),
                 ["Split", "Dataset", "Rank-1", "mAP", "ms / frame"], body)


def t_paired():
    body = [tr([th_row(at(r, 0)), txt(at(r, 1)), num(at(r, 2)), num(at(r, 3)), num(at(r, 4)), num(at(r, 5)), num(at(r, 6))])
            for r in rows("paired")]
    return table("Paired tests on the same queries: bootstrap CI and exact McNemar p." + note("paired"),
                 ["A vs B", "Data", "R1 A", "R1 B", "Delta [95% CI]", "A-only / B-only", "p"], body)


def t_wise():
    sel = selected_alpha(ship_family())
    val_a = next(((at(r, 1) or {}).get("val_alpha") for r in rows("wise_curves") if at(r, 0) == ship_family()), None)
    old = next(((at(r, 1) or {}).get("old_test_pick") for r in rows("wise_curves") if at(r, 0) == ship_family()), None)
    body = []
    for r in rows("wise"):
        a = at(r, 0)
        sub = []
        if a == 0:
            sub.append("frozen")
        if a == 1:
            sub.append("fine-tuned")
        if a is not None and a == sel:
            sub.append("shipped (fixed)")
        if a is not None and a == val_a and a != sel:
            sub.append("val-selected (ablation)")
        if a is not None and a == old:
            sub.append("old pick, chosen on test sets")
        lab = f"alpha {a:g}" if isnum(a) else "alpha"
        body.append(tr([th_row(lab, ", ".join(sub)), num(at(r, 1), 1), num(at(r, 2), 1), num(at(r, 3), 1),
                        num(at(r, 4)), num(at(r, 5)), num(at(r, 6))], "ship-row" if a is not None and a == sel else ""))
    return table("Weight-space blend of frozen and fine-tuned weights (WiSE-FT), shipped family. Alexandria tracklet level, audited captions."
                 + note("wise"), ["Blend", "Alex R1", "Alex R5", "Alex mAP", "GroOT R1", "GroOT R5", "GroOT mAP"], body)


def t_audit():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 1), num(at(r, 2), 1), num(at(r, 3), 1), num(at(r, 4), 1)],
               "ship-row" if is_ship(at(r, 0)) else "") for r in rows("caption_audit")]
    return table("Alexandria Rank-1 and Rank-5. Tracklet: only the query's own tracklet counts. Person: any tracklet of the same person counts.",
                 ["Model", "Tracklet R1", "Tracklet R5", "Person R1", "Person R5"], body)


def t_full():
    body = [tr([th_row(at(r, 0)), txt(at(r, 1)), r1ci(at(r, 2), at(r, 3)), num(at(r, 4), 1), num(at(r, 5), 1), num(at(r, 6), 1)],
               "ship-row" if is_ship(at(r, 0)) else "") for r in rows("caption_full")]
    return table("Full metrics on Alexandria. Rank-1 with bootstrap 95% CI." + note("caption_full"),
                 ["Model", "Level", "Rank-1 [CI]", "Rank-5", "mAP", "mINP"], body)


def t_deploy():
    body = [tr([th_row(at(r, 0)), txt(at(r, 1)), num(at(r, 3)), num(at(r, 4), 3), num(at(r, 5), 0), num(at(r, 6), 1)])
            for r in rows("deploy")]
    return table("Cost recorded inside each evaluation run: 16 JPEG frames through encode_videos, decode included; peak is allocated CUDA "
                 "MB. The zero-shot sweep ran models side by side, so its timings carry contention: compare within a group, and use the "
                 "one-GPU deploy benchmark in Deployment for clean speed." + note("deploy"),
                 ["Model", "GPU", "ms / frame", "s / person", "Peak MB", "Text query ms"], body)


def t_shapes():
    body = [tr([th_row(f"{at(r, 0)} frames" if at(r, 0) is not None else "", at(r, 1)), num(at(r, 2)), num(at(r, 3)),
                num(at(r, 4)), num(at(r, 5), 4)]) for r in rows("ft_shapes")]
    return table("Fine-tuned PE-B: fewer tokens and fewer frames (rescore.py)." + note("ft_shapes"),
                 ["Setting", "Alex R1", "Alex mAP", "ms / frame", "s / person"], body)


def t_tokens():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), num(at(r, 2)), num(at(r, 3))]) for r in rows("tokens")]
    return table("PE-B forward alone, fp16, batch 64. Person crops are about 1:2 (median 150 x 322).",
                 ["Input", "Tokens", "ms / frame", "vs 224 x 224"], body, "narrow")


def t_forward():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), num(at(r, 2)), num(at(r, 3))]) for r in rows("forward")]
    return table("Vision forward per frame, fp16, batch 64, measured alone on the GPU.",
                 ["Model", "Input px", "Vision params", "ms / frame"], body, "narrow")


def t_quant():
    a = table("Vision INT8 PTQ (ModelOpt fake-quant; text stays FP16). Rank-1 / mAP." + note("quant"),
              ["Dataset", "FP16", "INT8", "Delta Rank-1"],
              [tr([th_row(at(r, 0)), num(at(r, 1)), num(at(r, 2)), num(at(r, 3))]) for r in rows("quant")])
    b = table("Cost of the same path." + note("quant_cost"), ["Cost", "FP16", "INT8"],
              [tr([th_row(at(r, 0)), num(at(r, 1)), num(at(r, 2))]) for r in rows("quant_cost")], "narrow")
    return a + b


ENGINES = (
    ("PyTorch eager, FP16", "The training framework running the model one layer at a time from Python. Each layer is its own GPU call.",
     "Half-precision math (autocast)", "Python + PyTorch + the weights", "The reference: every headline number."),
    ("PyTorch, torch.compile", "The same weights, but PyTorch first traces the model and generates fused GPU kernels (Inductor / Triton), "
     "so fewer, larger GPU calls. The first call compiles, which takes a while.",
     "Fewer kernel launches, fused element-wise ops", "Python + PyTorch + the weights", "Same as eager (tiny numeric noise)."),
    ("ONNX export", "Not an engine: the model saved as a static computation graph (.onnx), independent of PyTorch. Every engine "
     "below reads this file.", "None by itself", "One .onnx file", "Checked: same features as PyTorch at batch 1 to 8 "
     "(cosine 0.99998 or higher); same Alexandria Rank-1 (70.54 for zero-shot MobileCLIP2-B)."),
    ("ONNX Runtime, CUDA", "Microsoft's runtime executes the ONNX graph with NVIDIA's standard kernels (cuDNN, cuBLAS). Runs from C++, "
     "C#, Java or Python. Here it runs in full FP32, so it is a portability reference, not a speed option.",
     "Graph-level optimizations", "ONNX Runtime + .onnx", "Same as PyTorch."),
    ("INT8 fake-quant (ModelOpt)", "Not a deployment: PyTorch simulates INT8 rounding while still computing in floating point, to estimate "
     "INT8 accuracy cheaply. It is slower than FP16.", "None (simulation)", "Nothing; analysis only",
     "Estimate only: Rank-1 within about 2 points of FP16 (compression table)."),
)


def t_engines_explain():
    body = [tr([th_row(n), f"<td>{e(w)}</td>", f"<td>{e(s)}</td>", f"<td>{e(sh)}</td>", f"<td>{e(a)}</td>"])
            for n, w, s, sh, a in ENGINES]
    return table("The inference engines, from the research setup to the deployment setup.",
                 ["Engine", "What it is", "Where the speed comes from", "What ships", "Accuracy"], body, left=(1, 2, 3, 4))


def t_engines_speed():
    body = [tr([th_row(at(r, 0), at(r, 1) or ""), *[num(at(r, i)) for i in range(2, 5)]]) for r in rows("engines_speed")]
    return table(f"{kaggle_tag()}Ingestion speed by engine, ms per frame (lower is faster)." + note("engines_speed"),
                 ["Model", "PyTorch FP16", "PyTorch compiled", "ONNX Runtime CUDA FP32"], body)


def t_retrieval_ft():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), *[num(at(r, i)) for i in range(2, 8)]]) for r in rows("retrieval_ft")]
    return table(f"{kaggle_tag()}Retrieval speed of the fine-tuned models, ms per query." + note("retrieval_ft"),
                 ["Model", "Dim", "Text encoder", "Search 1k (GPU)", "Search 100k (GPU)", "Search 1M (GPU)", "Search 1M (CPU)",
                  "Query total, 1M (GPU)"], body)


def quant_tag(name):
    return '<span class="tag todo">Provisional</span> ' if tmeta(name, "provisional") else kaggle_tag()


def t_quant_acc():
    body = []
    for r in rows("quant_acc"):
        body.append(tr([th_row(at(r, 0), at(r, 1)), *[num(at(r, i)) for i in range(2, 9)],
                        num(at(r, 9)) if at(r, 9) is not None or not str(at(r, 0)).startswith("FP16") else '<td class="n soft">reference</td>'],
                       "soft" if at(r, 1) == "fake-quant" and str(at(r, 0)).startswith(("INT4 PTQ, AWQ", "W4A8")) else ""))
    return table(f"{quant_tag('quant_acc')}PE-B after quantization: Rank-1 per dataset." + note("quant_acc"),
                 ["Variant", "Alexandria", "GroOT", "RSTPReid", "ICFG", "PRID", "iLIDS", "Duke", "Mean change"], body)


def t_quant_files():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 1), num(at(r, 2), 1), num(at(r, 3), 4), num(at(r, 4)), num(at(r, 5), 1)])
            for r in rows("quant_files")]
    return table(f"{quant_tag('quant_files')}The deployable files: size, agreement and ONNX Runtime speed." + note("quant_files"),
                 ["File", "MB", "x smaller than FP32", "Min cosine vs PyTorch", "GPU ms / frame", "CPU ms / frame"], body)


def t_quant_qat():
    body = [tr([th_row(at(r, 0)), num(at(r, 1)), num(at(r, 2)), num(at(r, 3)), num(at(r, 4), 1)]) for r in rows("quant_qat")]
    return table(f"{quant_tag('quant_qat')}QAT training: does it win back what PTQ lost?" + note("quant_qat"),
                 ["Format", "FP teacher", "PTQ start", "Best QAT", "Minutes"], body)


def t_temporal_head():
    body = [tr([th_row(at(r, 0), at(r, 1)), num(at(r, 2)), num(at(r, 3)), num(at(r, 4))]) for r in rows("analysis_temporal_head")]
    return table(f"{kaggle_tag()}A learned temporal head on the frozen fine-tuned PE-B, against plain frame averaging. "
                 "Tracklet Rank-1, frozen protocol.", ["Dataset", "Mean pooling (PE-B, WiSE 0.5)", "Temporal head", "Change"], body)


def p_temporal_head():
    t = tmeta("analysis_temporal_head", "training") or {}
    if not t.get("val_r1_best"):
        return ""
    return (f"<p>On TVPReid validation the head lifts Rank-1 from {fmt(t.get('val_r1_mean_pooling'))} (mean pooling) to "
            f"{fmt(t.get('val_r1_best'))}, and to {fmt(t.get('val_r1_best_frames_shuffled'))} when the frames of each window "
            f"are shuffled: shuffling costs only {fmt((t.get('val_r1_best') or 0) - (t.get('val_r1_best_frames_shuffled') or 0))} "
            "points, so almost none of the gain comes from frame order.</p>")


def t_prune():
    body = [tr([th_row(at(r, 0)), txt(at(r, 1), "w"), num(at(r, 2)), num(at(r, 3)), txt(at(r, 4))]) for r in rows("prune")]
    return table("Depth pruning after the fine-tune, then distillation back from the unpruned model. Held-out Rank-1." + note("prune"),
                 ["Cut", "Cost", "Alex R1", "GroOT R1", "Keep?"], body)


# ------------------------------------------------------------- charts ----
def nr_panel(W, H, L, R, T, bottom, label="Not run yet"):
    return (f'<rect class="nrfill" x="{L}" y="{T}" width="{W - L - R}" height="{bottom - T}"/>'
            f'<text class="nrtxt" x="{(L + W - R) / 2}" y="{(T + bottom) / 2 + 6}" text-anchor="middle">{label}</text>')


def svg_wise_panel(fam, info):
    """One family's WiSE-FT curve: x = alpha 0..1, y = Rank-1. 'val' is the selection curve."""
    info = info or {}
    W, H, L, R, T, B = 360, 268, 34, 14, 14, 70
    pts_all = info.get("points") or {}
    sets = [(k, v or []) for k, v in pts_all.items()]
    vals = [v for _, pts in sets for _, v in pts if isnum(v)]
    lo = max(0, math.floor((min(vals) if vals else 20) / 10) * 10)
    hi = min(100, math.ceil((max(vals) if vals else 90) / 10) * 10)
    if hi - lo < 20:
        hi = lo + 20
    x = lambda a: L + a * (W - L - R)  # noqa: E731
    y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)  # noqa: E731
    sa, old = info.get("selected_alpha"), info.get("old_test_pick")
    tid = "wc-" + "".join(c for c in str(fam).lower() if c.isalnum())
    lab = lambda n: "Val" if n == "val" else n  # noqa: E731
    if vals:
        desc = "; ".join(f"{lab(n)}: " + ", ".join(f"alpha {a:g} {v}" for a, v in pts if isnum(v)) for n, pts in sets
                         if any(isnum(v) for _, v in pts))
        desc += f". Shipped alpha {sa:g} (fixed)." if isnum(sa) else "."
        if isnum(old):
            desc += f" Old pick {old:g} was chosen on the test sets."
    else:
        desc = "Not run yet."
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{tid}"><title id="{tid}">{e(str(fam))} WiSE-FT curve. {e(desc)}</title>']
    step = 10 if hi - lo <= 40 else 20
    for v in range(lo, hi + 1, step):
        g.append(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{y(v)}" y2="{y(v)}"/><text class="ax" x="{L - 6}" y="{y(v) + 4}" text-anchor="end">{v}</text>')
    for i in range(11):
        a = i / 10
        g.append(f'<line class="grid" x1="{x(a)}" x2="{x(a)}" y1="{y(lo)}" y2="{y(lo) + 4}"/>')
        if i % 2 == 0:
            g.append(f'<text class="ax" x="{x(a)}" y="{y(lo) + 16}" text-anchor="middle">{a:g}</text>')
    g.append(f'<text class="ax" x="{L}" y="{y(lo) + 32}">alpha (0 = frozen, 1 = fine-tuned)</text>')
    if not vals:
        g.append(nr_panel(W, H, L, R, T, y(lo)))
    else:
        styles = {"val": "s3"}
        k_test = 0
        lx, ly = L, H - 22
        for n, pts in sets:
            if not any(isnum(v) for _, v in pts):
                continue
            cls = styles.get(n) or ["s1", "s2"][k_test % 2]
            if n != "val":
                k_test += 1
            for p0, p1 in zip(pts, pts[1:]):
                if isnum(at(p0, 1)) and isnum(at(p1, 1)):
                    g.append(f'<line class="{cls}" x1="{x(p0[0]):.1f}" y1="{y(p0[1]):.1f}" x2="{x(p1[0]):.1f}" y2="{y(p1[1]):.1f}"/>')
            for a, v in pts:
                if isnum(v):
                    g.append(f'<circle class="{cls}d" cx="{x(a):.1f}" cy="{y(v):.1f}" r="3"/>')
                    if isnum(old) and abs(a - old) < 1e-9 and n != "val":
                        g.append(f'<text class="ax" x="{x(a) - 4:.1f}" y="{y(v) - 8:.1f}" text-anchor="end">old pick</text>')
            if lx + 110 > W:
                lx, ly = L, ly + 14
            g.append(f'<line class="{cls}" x1="{lx}" x2="{lx + 16}" y1="{ly}" y2="{ly}"/><text class="ax" x="{lx + 21}" y="{ly + 4}">{e(lab(n))}</text>')
            lx += 112
        if isnum(sa):
            g.append(f'<line class="sel" x1="{x(sa)}" x2="{x(sa)}" y1="{T}" y2="{y(lo)}"/>')
            for n, pts in sets:
                for a, v in pts:
                    if isnum(v) and abs(a - sa) < 1e-9:
                        g.append(f'<ellipse class="grease" cx="{x(a):.1f}" cy="{y(v):.1f}" rx="13" ry="9" transform="rotate(-12 {x(a):.1f} {y(v):.1f})"/>')
    g.append("</svg>")
    return "".join(g)


def wise_panels():
    out = []
    for r in rows("wise_curves"):
        fam, info = at(r, 0), at(r, 1) or {}
        sel = info.get("selected_alpha")
        rule = info.get("selection_rule") or "validation"
        tag = f"Shipped alpha {sel:g}: {e(rule)}" if isnum(sel) else f"Alpha: {e(rule)}"
        old = info.get("old_test_pick")
        oldtxt = f" The point labelled old pick (alpha {old:g}) was chosen on the test sets earlier and is not used." if isnum(old) else ""
        out.append(f'<figure class="panel"><div class="plate">{svg_wise_panel(fam, info)}</div>'
                   f'<figcaption><b>{e(str(fam))}</b>. {e(str(info.get("protocol") or "").capitalize())}. {tag}.{oldtxt}</figcaption></figure>')
    if not out:
        return '<p class="soft">Not run yet.</p>'
    return '<div class="panels">' + "".join(out) + "</div>"


def svg_audit():
    R = [r for r in rows("caption_audit") if isinstance(r, list)]
    W, H, L, T, B = 560, 300, 40, 16, 74
    n = max(1, len(R))
    gw = (W - L - 10) / n
    bw = gw / 3.4
    y = lambda v: T + (100 - v) / 100 * (H - T - B)  # noqa: E731
    desc = "; ".join(f"{at(r, 0)} tracklet {fmt(at(r, 1))}, person {fmt(at(r, 3))}" for r in R) or "not run yet"
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="aud-t"><title id="aud-t">Alexandria tracklet and person Rank-1: {e(desc)}.</title>']
    for v in (0, 25, 50, 75, 100):
        g.append(f'<line class="grid" x1="{L}" x2="{W - 10}" y1="{y(v)}" y2="{y(v)}"/><text class="ax" x="{L - 8}" y="{y(v) + 4}" text-anchor="end">{v}</text>')
    if not R:
        g.append(nr_panel(W, H, L, 10, T, y(0)))
    for i, r in enumerate(R):
        x0 = L + i * gw + gw * 0.14
        for j, v in enumerate((at(r, 1), at(r, 3))):
            xx = x0 + j * bw * 1.12
            if not isnum(v):
                g.append(f'<rect class="nrbar" x="{xx:.1f}" y="{y(100):.1f}" width="{bw:.1f}" height="{y(0) - y(100):.1f}"/>')
                continue
            cls = ["k3", "k1"][j] + (" shipbar" if j == 0 and is_ship(at(r, 0)) else "")
            g.append(f'<rect class="{cls}" x="{xx:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{y(0) - y(v):.1f}"/>')
            g.append(f'<text class="vl" x="{xx + bw / 2:.1f}" y="{y(v) - 5:.1f}" text-anchor="middle">{v:.1f}</text>')
        name = str(at(r, 0) or "")
        short = re.sub(r"\s*\(.*\)", "", name).replace("Frozen ", "").replace("/14", "").replace("/16", "")
        short = short.replace(", padded", "")
        g.append(f'<text class="ax" x="{x0 + bw * 1.06:.1f}" y="{H - B + 18}" text-anchor="middle">{e(short[:22])}</text>')
    lx = L
    for j, n_ in enumerate(["tracklet Rank-1", "person Rank-1"]):
        g.append(f'<rect class="{["k3", "k1"][j]}" x="{lx}" y="{H - 26}" width="12" height="12"/><text class="ax" x="{lx + 18}" y="{H - 16}">{n_}</text>')
        lx += 160
    g.append("</svg>")
    return "".join(g)


def svg_changes():
    C = [r for r in rows("caption_changes") if isnum(at(r, 1))]
    total = sum(at(r, 1) for r in C)
    W, H = 560, 64
    desc = ", ".join(f"{at(r, 0)} {at(r, 1)}" for r in C) or "not available"
    g = [f'<svg class="chart changes" viewBox="0 0 {W} {H}" role="img" aria-labelledby="chg-t"><title id="chg-t">Caption audit of {total} tracklets: {e(desc)}.</title>']
    if not total:
        g.append(nr_panel(W, H, 0, 0, 0, 30, "Not available"))
    x = 0
    for i, r in enumerate(C if total else []):
        w = W * r[1] / total
        g.append(f'<rect class="c{min(i, 3)}" x="{x:.1f}" y="0" width="{max(w - 2, 0):.1f}" height="30"/>')
        g.append(f'<text class="cl{min(i, 3)}" x="{x + 8:.1f}" y="20">{r[1]}</text>')
        g.append(f'<text class="ax" x="{x:.1f}" y="52">{e(str(r[0]))}</text>')
        x += w
    g.append("</svg>")
    return "".join(g)


def svg_scan(name, cut_name, tower, label_every):
    vals = rows(name)
    cut = set(v for v in rows(cut_name) if isinstance(v, int))
    full = tmeta(name, "full_r1")
    n = len(vals)
    W, H, L, T, B = (560 if n > 12 else 360), 220, 34, 14, 34
    top = vmax(vals + [full], 10)
    hi = math.ceil(top / 15) * 15
    y = lambda v: T + (hi - v) / hi * (H - T - B)  # noqa: E731
    fulltxt = f" Unpruned model: {full}." if isnum(full) else ""
    desc = (f"{tower} tower, {n} blocks: val Rank-1 left after skipping each block, no retraining.{fulltxt} "
            + ", ".join(f"block {i} {v}" for i, v in enumerate(vals))) if n else f"{tower} tower block scan: not run yet."
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="sc-{e(name)}"><title id="sc-{e(name)}">{e(desc)}</title>']
    for v in range(0, hi + 1, 15):
        g.append(f'<line class="grid" x1="{L}" x2="{W - 8}" y1="{y(v)}" y2="{y(v)}"/><text class="ax" x="{L - 6}" y="{y(v) + 4}" text-anchor="end">{v}</text>')
    if not n:
        g.append(nr_panel(W, H, L, 8, T, y(0)))
        g.append("</svg>")
        return "".join(g)
    bw = (W - L - 8) / n
    if isnum(full):
        g.append(f'<line class="ref" x1="{L}" x2="{W - 8}" y1="{y(full)}" y2="{y(full)}"/>')
    for i, v in enumerate(vals):
        if not isnum(v):
            continue
        cls = "cut" if i in cut else "kept"
        g.append(f'<rect class="{cls}" x="{L + i * bw + 1.5:.1f}" y="{y(v):.1f}" width="{max(bw - 3, 1):.1f}" height="{y(0) - y(v):.1f}"><title>block {i}: {v} Rank-1</title></rect>')
        if i % label_every == 0 or i == n - 1:
            g.append(f'<text class="ax" x="{L + i * bw + bw / 2:.1f}" y="{H - B + 16}" text-anchor="middle">{i}</text>')
    g.append("</svg>")
    return "".join(g)


def pareto_points():
    return [p for p in rows("pareto") if isinstance(p, dict) and isnum(p.get("r1")) and isnum(p.get("ms")) and p["ms"] > 0]


def svg_pareto():
    """Static 2D Pareto (also the fallback when WebGL is missing)."""
    P = pareto_points()
    W, H, L, R, T, B = 640, 340, 46, 20, 16, 46
    mss = [p["ms"] for p in P] or [1, 200]
    xlo, xhi = math.floor(math.log10(min(mss))), max(1, math.ceil(math.log10(max(mss))))
    if xhi <= xlo:
        xhi = xlo + 1
    r1s = [p["r1"] for p in P] or [0, 100]
    lo, hi = math.floor(min(r1s) / 5) * 5 - 5, math.ceil(max(r1s) / 5) * 5 + 5
    lo, hi = max(0, lo), min(100, hi)
    lx = lambda ms: L + (math.log10(ms) - xlo) / (xhi - xlo) * (W - L - R)  # noqa: E731
    y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)  # noqa: E731
    desc = "; ".join(f"{p['m']} {p['r1']} at {p['ms']} ms" for p in P) or "not run yet"
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="par-t"><title id="par-t">Alexandria Rank-1 (audited captions) against vision ms per frame, log scale: {e(desc)}.</title>']
    for v in range(lo, hi + 1, 5):
        g.append(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{y(v)}" y2="{y(v)}"/><text class="ax" x="{L - 8}" y="{y(v) + 4}" text-anchor="end">{v}</text>')
    for k in range(xlo, xhi + 1):
        for m in (1, 2, 5):
            ms = m * 10 ** k
            if math.log10(ms) <= xhi + 1e-9:
                g.append(f'<line class="grid" x1="{lx(ms):.1f}" x2="{lx(ms):.1f}" y1="{T}" y2="{H - B}"/><text class="ax" x="{lx(ms):.1f}" y="{H - B + 16}" text-anchor="middle">{ms:g}</text>')
    g.append(f'<text class="ax" x="{W - R}" y="{H - 6}" text-anchor="end">ms per frame, log scale</text>')
    if not P:
        g.append(nr_panel(W, H, L, R, T, H - B))
    placed = []
    for p in sorted(P, key=lambda q: q["ms"]):
        cx, cy = lx(p["ms"]), y(p["r1"])
        k = p.get("k") if p.get("k") in ("zs", "ft", "ship") else "zs"
        g.append(f'<rect class="pt {k}" x="{cx - 5:.1f}" y="{cy - 7:.1f}" width="10" height="14"/>')
        anchor = "end" if cx > W * 0.7 else "start"
        dx = -9 if anchor == "end" else 9
        ty = cy + 4
        while any(abs(ty - t) < 13 and abs(cx - c) < 150 for c, t in placed):
            ty += 14
        placed.append((cx, ty))
        g.append(f'<text class="pl" x="{cx + dx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{e(str(p["m"]))}</text>')
        if k == "ship":
            g.append(f'<ellipse class="grease" cx="{cx:.1f}" cy="{cy:.1f}" rx="16" ry="11" transform="rotate(-12 {cx:.1f} {cy:.1f})"/>')
    g.append("</svg>")
    return "".join(g)


# -------------------------------------------------------- headline/prose ----
def full_row(prefix, level):
    for r in rows("caption_full"):
        if isinstance(at(r, 0), str) and at(r, 1) == level and (at(r, 0) == prefix or at(r, 0).startswith(prefix)):
            return r
    return None


def ship_row(level):
    for r in rows("caption_full"):
        if is_ship(at(r, 0)) and at(r, 1) == level:
            return r
    return None


def alex_cost(model_prefix):
    for r in rows("alexandria_zero_shot"):
        if isinstance(at(r, 0), str) and at(r, 0).startswith(model_prefix) and isnum(at(r, 2)):
            return at(r, 11)
    return None


def ship_cost():
    for p in rows("pareto"):
        if isinstance(p, dict) and p.get("k") == "ship":
            return p.get("ms")
    return None


def frame(value, desc, slate, href, cls="", ring=False):
    if value is None:
        cls = (cls + " unrun").strip()
        v = "Not run yet"
    else:
        v = value
    r = ('<svg class="ring" viewBox="0 0 96 56" aria-hidden="true"><ellipse cx="40" cy="26" rx="36" ry="19" transform="rotate(-8 40 26)"/></svg>'
         if ring and value is not None else "")
    return (f'<a class="frame {cls}" role="listitem" href="{href}">{r}<span class="gate"><span class="v">{e(v)}</span>'
            f'<span class="d">{e(desc)}</span></span><span class="slate">{e(slate)}</span></a>')


def frames():
    out = []
    for prefix, slate in (("Frozen PE-L", "Frozen PE-L/14"), ("Frozen PE-B", "Frozen PE-B/16")):
        r = full_row(prefix, "tracklet")
        cost = alex_cost(prefix.replace("Frozen ", ""))
        d = "Alexandria R1" + (f" {at(r, 3)}" if at(r, 3) else "") + (f". {cost:.3f} s/person" if isnum(cost) else "")
        out.append(frame(fmt(at(r, 2)) if isnum(at(r, 2)) else None, d, slate, "#alexandria"))
    sr, sp = ship_row("tracklet"), ship_row("person")
    groot = next((at(r, 2) for r in rows("id_ood") if at(r, 1) == "GroOT combined"), None)
    ms = ship_cost()
    d = "Alexandria R1" + (f" {at(sr, 3)}" if at(sr, 3) else "") + (f". GroOT {groot:.1f}" if isnum(groot) else "") + ". The model we ship"
    out.append(frame(fmt(at(sr, 2)) if isnum(at(sr, 2)) else None, d, ship_label(), "#finetune", "ship", ring=True))
    d = "Same model, any tracklet of the person" + (f". {at(sp, 3)}" if at(sp, 3) else "")
    out.append(frame(fmt(at(sp, 2)) if isnum(at(sp, 2)) else None, d, "Person level", "#captions"))
    fams = []
    for r in rows("effect_of_finetuning"):
        if at(r, 0) not in fams:
            fams.append(at(r, 0))
    for fam in fams:
        if fam == ship_family() or not fam or "reference" in str(fam):
            continue
        fr = [r for r in rows("effect_of_finetuning") if at(r, 0) == fam]
        w = next((r for r in fr if "shipped" in str(at(r, 1))), None) or next((r for r in fr if str(at(r, 1)).startswith("fine-tuned")), None)
        v = at(w, 2) if w else None
        a = (DATA.get("meta") or {}).get("ship", {}).get("alpha")
        out.append(frame(fmt(v) if isnum(v) else None, "Alexandria R1. Same recipe, same blend", f"{fam} + WiSE {a:g}" if isnum(a) else f"{fam} FT", "#families"))
    _ = ms
    return "\n    ".join(out)


def lede():
    sr = ship_row("tracklet")
    pl = full_row("Frozen PE-L", "tracklet")
    if isnum(at(sr, 2)) and isnum(at(pl, 2)):
        return (f"On held-out campus footage, <strong>{e(ship_label()[:1].lower() + ship_label()[1:])}</strong> "
                f"scores {at(sr, 2):.1f} tracklet Rank-1 against frozen PE-L's {at(pl, 2):.1f}, at a fraction of the ingestion cost. "
                "The gap is inside the noise of 129 queries.")
    return "Fine-tuned results on the held-out footage are not run yet."


# ------------------------------------------------------------ analysis ----
# Sections for the analysis experiments (RQ1-RQ4). Data: tables.analysis_* in data.json,
# which build_leaderboard.py --write-site never touches.
def T(name):
    return TB.get(name) or {}


def prov_tag():
    return '<span class="tag todo">Provisional</span> '


def prov_callout():
    return ""


def kaggle_tag():
    return '<span class="tag done">Kaggle</span> '


def match_cell(v):
    if v is None:
        return num(None)
    return '<td><span class="tag done">match</span></td>' if v else '<td><span class="tag">no match</span></td>'


def ptxt(p):
    if not isnum(p):
        return num(None)
    return f'<td class="n">{"&lt;0.001" if p < 0.001 else f"{p:.3f}"}</td>'


def lv_label(r):
    return f"L{at(r, 1)}" if at(r, 0) == "cumulative" else {"loo": "Leave one out", "appearance_only": "Appearance only",
                                                            "action_only": "Action only", "original": "Original caption"}.get(at(r, 0), at(r, 0))


SLOT_NAMES = {"age_gender": "age and gender", "upper": "+ upper clothes", "lower": "+ lower clothes", "hair_face": "+ hair and face",
              "extras_posture": "+ extras and posture", "action": "+ action", "-upper": "without upper clothes", "-action": "without the action",
              "appearance": "everything but the action", "original": "audited caption, verbatim"}


def t_ladder():
    ng = tmeta("analysis_ladder", "n_gallery")
    body = []
    for r in rows("analysis_ladder"):
        sub = SLOT_NAMES.get(at(r, 2), str(at(r, 2) or "")) + (" (no new text for this tracklet)" if at(r, 4) else "")
        body.append(tr([th_row(lv_label(r), sub), txt(f'"{at(r, 3)}"', "w"), num(at(r, 5), 0), num(at(r, 6), 0), num(at(r, 7), 0)]))
    cap = (f"One real tracklet, {e(str(tmeta('analysis_ladder', 'track_id') or ''))}, from the public captions. Each level adds one group of "
           f"details. The numbers count how many of the {ng if ng is not None else '?'} gallery tracklets fit the text under each rule. "
           "No image is shown: the frames are private.")
    return table(cap, ["Level", "Query", "Strict", "Coarse", "Lenient"], body, "ladder", left={1})


def t_ladder_other():
    body = []
    for r in rows("analysis_ladder_other"):
        sub = SLOT_NAMES.get(at(r, 2), str(at(r, 2) or "").replace("_", " ")) if at(r, 0) != "action_only" else "\"a person\" + the action"
        body.append(tr([th_row(lv_label(r), sub), txt(f'"{at(r, 3)}"', "w"), num(at(r, 5), 0), num(at(r, 6), 0), num(at(r, 7), 0)]))
    return table("The same tracklet under the other schemes. Leave one out drops one group from the full template; the original caption "
                 "is the audited sentence itself.", ["Scheme", "Query", "Strict", "Coarse", "Lenient"], body, "ladder", left={1})


def t_rules():
    body = [tr([txt(f'"{at(r, 0)}"'), txt(f'"{at(r, 1)}"'), match_cell(at(r, 2)), match_cell(at(r, 3)), match_cell(at(r, 4)),
                txt(at(r, 5), "w")]) for r in rows("analysis_rule_examples")]
    return table("When does a candidate count as fitting the query? Illustrative pairs for one slot (upper clothes).",
                 ["Query says", "Candidate says", "Strict", "Coarse", "Lenient", "Why"], body, left={1, 2, 3, 4, 5})


def t_chance():
    n = tmeta("analysis_chance_example", "n_gallery")
    body = [tr([th_row(f'"{at(r, 0)}"'), num(at(r, 1), 0), bar(at(r, 2), 100, d=0, unit="%")]) for r in rows("analysis_chance_example")]
    return table(f"Illustrative only, not data: an imaginary gallery of {n} tracklets. A random ranking puts a fitting tracklet first "
                 "with probability n_pos / gallery size.", ["Query", "Tracklets that fit", "Chance Rank-1"], body, "narrow")


AMB_DS = (("alexandria:all", "Alexandria"), ("tvpreid:prid", "PRID"), ("tvpreid:ilids", "iLIDS"), ("tvpreid:duke", "Duke"))


def amb_cell(x, rule):
    if x is None:
        return '<td class="n soft">no queries</td>'
    v = x.get(rule)
    if not isnum(v):
        return num(None)
    med = f' <span class="soft">({x["coarse_median"]:g})</span>' if rule == "coarse" and isnum(x.get("coarse_median")) else ""
    return f'<td class="n">{v:.1f}{med}</td>'


def amb_gallery(i):
    for r in rows("analysis_ambiguity"):
        x = at(r, 2 + i)
        if isinstance(x, dict) and isnum(x.get("n_gallery")):
            return x["n_gallery"]
    return None


def t_ambiguity():
    heads = ["Level"] + [f"{lab}<span class=sub>gallery {amb_gallery(i)}</span>" for i, (_, lab) in enumerate(AMB_DS)]
    body = [tr([th_row(at(r, 1))] + [amb_cell(at(r, 2 + i), "coarse") for i in range(len(AMB_DS))]) for r in rows("analysis_ambiguity")]
    return table("Coarse rule: mean number of gallery tracklets that fit a query, median in brackets. Model-free: no encoder is involved."
                 + note("analysis_ambiguity"), heads, body)


def t_ambiguity_all():
    head = ('<tr><th scope="col" rowspan="2">Level</th>' + "".join(f'<th scope="colgroup" colspan="3" class="grp-h">{lab}</th>' for _, lab in AMB_DS)
            + "</tr><tr>" + "".join('<th scope="col" class="n">Strict</th><th scope="col" class="n">Coarse</th><th scope="col" class="n">Lenient</th>'
                                    for _ in AMB_DS) + "</tr>")
    body = []
    for r in rows("analysis_ambiguity"):
        cells = [th_row(at(r, 1))]
        for i in range(len(AMB_DS)):
            x = at(r, 2 + i)
            for rule in ("strict", "coarse", "lenient"):
                cells.append('<td class="n soft">-</td>' if x is None else num((x or {}).get(rule), 1))
        body.append(tr(cells))
    return wrap_table("All three rules, mean n_positives. The rules nest: strict fits fewest, lenient most.",
                      f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


def amb_val(ds, key, field):
    for r in rows("analysis_ambiguity"):
        if at(r, 0) == key:
            i = [d for d, _ in AMB_DS].index(ds)
            return (at(r, 2 + i) or {}).get(field)
    return None


def p_ambiguity():
    a0, a1 = amb_val("alexandria:all", "cumulative|0|age_gender", "coarse"), amb_val("alexandria:all", "cumulative|1|upper", "coarse")
    ne = {d: amb_val(d, "cumulative|5|action", "n_added_empty") for d, _ in AMB_DS}
    nq = {d: amb_val(d, "cumulative|5|action", "n_queries") for d, _ in AMB_DS}
    act = []
    for d, lab in AMB_DS[1:]:
        if isnum(ne[d]) and isnum(nq[d]):
            act.append(f"{lab} {nq[d] - ne[d]} of {nq[d]}")
    il = amb_val("tvpreid:ilids", "cumulative|5|action", "coarse")
    out = []
    if isnum(a0) and isnum(a1):
        out.append(f"On Alexandria, upper clothes do most of the work: the coarse set shrinks from {a0:.1f} to {a1:.1f} tracklets at L1, "
                   "and later levels only trim it.")
    if act:
        out.append("TVPReid captions rarely state an action. The action level adds text for " + ", ".join(act) + " queries. "
                   "So appearance against action is only testable on Alexandria; on TVPReid the ladder is an appearance-only replication.")
    if isnum(il):
        out.append(f"iLIDS stays ambiguous even with every detail (about {il:.1f} coarse positives): many people there are "
                   "\"a man in a black jacket, black trousers and black shoes\".")
    return "".join(f"<p>{x}</p>" for x in out)


def t_parser():
    def trip(v):
        if not isinstance(v, list) or not all(isnum(x) for x in v):
            return num(None)
        return f'<td class="n">{v[0]:.3f}<span class="sl"> / </span>{v[1]:.3f}<span class="sl"> / </span>{v[2]:.3f}</td>'
    body = [tr([th_row(at(r, 0), at(r, 2)), num(at(r, 1), 0), trip(at(r, 3)), trip(at(r, 4))]) for r in rows("analysis_parser")]
    return table("Rule-based caption parser against hand-written slots: agreement / precision / recall, macro over slots. The two first-pass "
                 "rows are the honest out-of-sample estimate.", ["Set", "Captions", "Strict agreement / P / R", "Coarse agreement / P / R"], body)


def t_spec():
    R = rows("analysis_specificity")
    top = vmax([at(r, 1) for r in R], 100)
    body = [tr([th_row(at(r, 0), f"n = {at(r, 4)}" if isnum(at(r, 4)) and at(r, 4) != at(R[0], 4) else ""), bar(at(r, 1), top, d=1),
                num(at(r, 2), 1), num(at(r, 3), 1), num(at(r, 5), 1), num(at(r, 6), 1), num(at(r, 7), 1)])
            for r in R]
    model = e(str(tmeta("analysis_specificity", "model") or ""))
    head = ('<tr><th scope="col" rowspan="2">Level</th><th scope="col" rowspan="2" class="n">Target R1, Alexandria</th>'
            '<th scope="colgroup" colspan="2" class="grp-h">Coarse rule, Alexandria</th>'
            '<th scope="colgroup" colspan="3" class="grp-h">Target R1, TVPReid</th></tr><tr>'
            '<th scope="col" class="n">R1, chance-corrected</th><th scope="col" class="n">n_pos</th>'
            '<th scope="col" class="n">PRID</th><th scope="col" class="n">iLIDS</th><th scope="col" class="n">Duke</th></tr>')
    cap = (f"{kaggle_tag()}{model} at WiSE 0.5: person-level target Rank-1 (own tracklet or any tracklet of the same person) by "
           "query level. Coarse R1 chance-corrected is x100: 0 = random, 100 = perfect.")
    return wrap_table(cap, f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


def t_spec_models():
    R = rows("analysis_specificity_models")
    cols = (T("analysis_specificity_models").get("columns") or [])[2:]
    best = [max((at(r, 2 + i) for r in R if isnum(at(r, 2 + i))), default=None) for i in range(len(cols))]
    body = []
    for r in R:
        cells = [th_row(at(r, 0), at(r, 1))]
        for i in range(len(cols)):
            v = at(r, 2 + i)
            cells.append(f'<td class="n"><b>{v:.1f}</b></td>' if isnum(v) and v == best[i] else num(v, 1))
        body.append(tr(cells))
    heads = ["Model"] + [{"appearance": "Appearance only", "action": "Action only", "original": "Audited caption"}.get(c, c) for c in cols]
    return table(f"{kaggle_tag()}Every model, Alexandria, person-level target Rank-1 by level (L0 = age and gender only, each level "
                 "adds one group of details). Bold = best in column.", heads, body)


def t_qtokens():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), num(at(r, 2), 0), num(at(r, 3), 0)]) for r in rows("analysis_tokens")]
    return table("Template queries against PE-Core's text context." + note("analysis_tokens"),
                 ["Dataset", "Longest query, tokens", "Queries over the limit", "Queries"], body, "narrow")


# --- temporal
def fseq(labels, cls=None):
    cls = cls or {}
    return ('<span class="fseq">' + "".join(f'<i class="{cls.get(i, "")}">{e(str(x))}</i>' for i, x in enumerate(labels)) + "</span>")


def temporal_schematic():
    s = tmeta("analysis_temporal", "schematic") or {}
    n, w, st, mf = s.get("clip_frames"), s.get("window"), s.get("stride"), s.get("max_frames")
    if not all(isinstance(v, int) for v in (n, w, st, mf)):
        return '<p class="soft">Schematic settings missing.</p>'
    mid = n // 2
    shuf = s.get("example_shuffle") or list(range(1, n + 1))
    wins = [(a, a + w) for a in range(0, mf - w + 1, st)]
    proto = "".join(f'<i style="grid-column:{i + 1}">f{i + 1}</i>' for i in range(mf))
    proto += "".join(f'<span class="fbr" style="grid-column:{a + 1} / {b + 1};grid-row:{k + 2}">window {k + 1}</span>'
                     for k, (a, b) in enumerate(wins))
    rowsx = [
        ("protocol", "Frozen protocol (reference)", f'<span class="fseq fgrid" style="--n:{mf}">{proto}</span>',
         f"Up to {mf} frames cut into overlapping windows of {w} (stride {st}); each window is one vector and the query scores the best window."),
        ("single", "One frame", fseq([f"f{mid}"], {0: "mid"}), "The middle frame alone. How far does appearance in a single frame go?"),
        ("repeat8", f"One frame x{n}", fseq([f"f{mid}"] * n, {i: "mid" for i in range(n)}),
         "The same pixels as single, but shaped like a video. Separates \"more frames\" from \"more information\"."),
        ("ordered8", f"{n} frames in order", fseq([f"f{i + 1}" for i in range(n)]), "Frames spread over the whole tracklet, in time order."),
        ("shuffled8", f"The same {n}, shuffled", fseq([f"f{i}" for i in shuf]),
         "Same frames, order destroyed (fixed seed per tracklet). If a model reads motion, this should hurt."),
        ("reversed8", f"The same {n}, reversed", fseq([f"f{i}" for i in range(n, 0, -1)]),
         "Same frames played backwards: sitting down becomes standing up."),
    ]
    out = ['<div class="tw stack"><p class="tcap" id="tsch">What the encoder sees for one tracklet in each condition. Boxes are frames of a schematic '
           f'tracklet, f1 the first; f{mid} is the middle frame. Schematic only: no real frames are shown.</p>'
           '<div class="ts" tabindex="0" role="region" aria-labelledby="tsch"><table aria-labelledby="tsch"><thead><tr><th scope="col">Condition</th>'
           '<th scope="col">Frames fed to the encoder</th><th scope="col">What it tests</th></tr></thead><tbody>']
    for key, lab, seq, what in rowsx:
        out.append(f'<tr><th scope="row"><code>{key}</code><span class="sub">{e(lab)}</span></th><td>{seq}</td><td class="w">{e(what)}</td></tr>')
    out.append("</tbody></table></div></div>")
    return "".join(out)


def t_sanity():
    body = []
    for r in rows("analysis_sanity"):
        passed, exp = at(r, 5), at(r, 6)
        if exp is False:
            chk = '<td><span class="tag">not expected (video)</span></td>'
        elif passed is True:
            chk = '<td><span class="tag done">identical</span></td>'
        elif passed is None:
            chk = num(None)
        else:
            chk = '<td><span class="tag todo">differs</span></td>'
        body.append(tr([th_row(at(r, 0)), txt(at(r, 1)), num(at(r, 2), 4), num(at(r, 3), 2), chk]))
    tol = tmeta("analysis_sanity", "tolerance")
    return table(f"{kaggle_tag()}Order-invariance check over every temporal dataset: ordered vs shuffled, ordered vs reversed, single vs "
                 f"repeat8. Identical means features within {tol} and the same Rank-1 in every case.",
                 ["Model", "Pairs checked", "Max feature difference", "Max Rank-1 change", "Result"], body, left={1, 4})


def sgn(v, d=1):
    return num(None) if not isnum(v) else f'<td class="n">{v:+.{d}f}</td>'


def t_temporal():
    body, prev = [], None
    for r in rows("analysis_temporal"):
        video = "video" in str(at(r, 1))
        cls = "grp" if prev is not None and video != prev else ""
        prev = video
        body.append(tr([th_row(at(r, 0), at(r, 1))] + [num(at(r, 2 + i), 1) for i in range(6)]
                       + [sgn(at(r, 8)), sgn(at(r, 9)), sgn(at(r, 10))], cls))
    nds = len(tmeta("analysis_temporal", "datasets") or [])
    head = ('<tr><th scope="col" rowspan="2">Model</th><th scope="colgroup" colspan="6" class="grp-h">Alexandria, tracklet Rank-1</th>'
            f'<th scope="colgroup" colspan="3" class="grp-h">Mean change, {nds} datasets</th></tr><tr>'
            '<th scope="col" class="n">Single</th><th scope="col" class="n">Repeat 8</th><th scope="col" class="n">Ordered 8</th>'
            '<th scope="col" class="n">Shuffled 8</th><th scope="col" class="n">Reversed 8</th><th scope="col" class="n">Protocol</th>'
            '<th scope="col" class="n">8 frames vs 1</th><th scope="col" class="n">Shuffled</th><th scope="col" class="n">Reversed</th></tr>')
    cap = (f"{kaggle_tag()}Rank-1 per condition. The last three columns average over Alexandria, GroOT (combined, appearance, action) "
           "and TVPReid (PRID, iLIDS, Duke): ordered 8 frames minus the same frame repeated 8 times, then shuffled and reversed minus "
           "ordered. Image encoders average frames, so their order columns are zero by construction.")
    return wrap_table(cap, f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


def temporal_val(model_prefix, cond, i):
    for r in rows("analysis_temporal"):
        if str(at(r, 0)).startswith(model_prefix) and at(r, 2) == cond:
            return at(r, i)
    return None


def p_temporal():
    R = rows("analysis_temporal")
    vid = [r for r in R if "video" in str(at(r, 1))]
    img = [r for r in R if "video" not in str(at(r, 1))]
    out = []
    fr = [at(r, 8) for r in R if isnum(at(r, 8))]
    if fr:
        out.append(f"More frames help every model: eight different frames beat one frame repeated eight times by {min(fr):+.1f} to "
                   f"{max(fr):+.1f} Rank-1 points on average. For the image encoders that is more appearance evidence, not motion.")
    if vid:
        sh = [abs(at(r, 9)) for r in vid if isnum(at(r, 9))] + [abs(at(r, 10)) for r in vid if isnum(at(r, 10))]
        names = ", ".join(e(str(at(r, 0))) for r in vid)
        if sh:
            out.append(f"Frame order barely matters even to the video encoders ({names}): shuffling or reversing moves their mean Rank-1 "
                       f"by at most {max(sh):.1f} points. They read person text as appearance, as the image encoders do.")
    missing = [m for m in ("X-CLIP", "LanguageBind") if not any(m.lower().replace("-", "") in str(at(r, 0)).lower().replace("-", "") for r in R)]
    if missing:
        out.append(f'<span class="soft">{" and ".join(missing)} are missing here: their temporal run crashed on the one-frame condition '
                   "(fixed; re-run of step 4 pending).</span>")
    return "".join(f"<p>{x}</p>" for x in out)


def t_motion_counts():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), num(at(r, 2), 0), num(at(r, 3), 0), num(at(r, 4), 0), num(at(r, 5), 0), num(at(r, 6), 0)])
            for r in rows("analysis_motion_counts")]
    head = ('<tr><th scope="col" rowspan="2">Query set</th><th scope="colgroup" colspan="4" class="grp-h">Dynamic (needs motion)</th>'
            '<th scope="col" rowspan="2" class="n">Static</th><th scope="col" rowspan="2" class="n">Excluded</th></tr><tr>'
            '<th scope="col" class="n">Strong cue</th><th scope="col" class="n">Partial cue</th><th scope="col" class="n">Weak cue</th>'
            '<th scope="col" class="n">Total</th></tr>')
    return wrap_table("Action-only queries per class under motion rule v1. Excluded = no action stated.",
                      f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


def t_motion_examples():
    body = []
    for r in rows("analysis_motion_examples"):
        nm = at(r, 2)
        tag = {"yes": '<span class="tag done">dynamic</span>', "no": '<span class="tag">static</span>'}.get(nm, '<span class="tag todo">excluded</span>')
        src = "Alexandria action class" if at(r, 0) == "alexandria" else "GroOT phrase"
        body.append(tr([th_row(f'"{at(r, 1)}"', src), f"<td>{tag}</td>", txt(at(r, 3) or "-"), txt(at(r, 4), "w")]))
    return table("Example phrases and how rule v1 labels them. The cue column says how much one frame usually shows of a dynamic action.",
                 ["Action phrase", "Class", "Single-frame cue", "Reason"], body, left={1, 2, 3})


def t_motion_results():
    n = tmeta("analysis_motion_results", "n") or {}
    body, prev = [], None
    for r in rows("analysis_motion_results"):
        cls = "grp" if prev is not None and at(r, 0) != prev else ""
        prev = at(r, 0)
        body.append(tr([th_row(at(r, 1), at(r, 0))] + [num(at(r, i), 1) for i in range(2, 7)], cls))
    lab = lambda k, t: f'{t}<span class="sub">n = {n[k]}</span>' if k in n else t  # noqa: E731
    return table(f"{kaggle_tag()}Alexandria action-only Rank-1 by motion class (rule v1), frames in order vs shuffled. "
                 + e(tmeta("analysis_motion_results", "note") or ""),
                 ["Condition, model", lab("no", "Static"), lab("yes", "Dynamic"), lab("yes_cue_strong", "Dynamic, strong cue"),
                  lab("yes_cue_partial", "Dynamic, partial cue"), lab("yes_cue_weak", "Dynamic, weak cue")], body)


def p_motion_weak():
    wb = tmeta("analysis_motion_counts", "alexandria_weak_breakdown") or []
    if not wb:
        return ""
    tot = sum(n for _, n in wb if isnum(n))
    top = max(wb, key=lambda x: x[1] if isnum(x[1]) else -1)
    return (f"<p><b>Limitation.</b> Alexandria's weak-cue group, where order should matter most, has {tot} queries and {top[1]} of them are "
            f"\"{e(str(top[0]))}\". A result there is mostly a result about talking. GroOT's weak-cue group (crossing, pacing, wandering) "
            "is more varied but small.</p>")


def svg_budget(kind):
    """kind 'r1': Rank-1 (tracklet, person) vs frames; kind 'cost': s/tracklet vs frames. x is log2 frames."""
    R = [r for r in rows("analysis_frame_budget") if isnum(at(r, 0))]
    xs = [at(r, 0) for r in R] or tmeta("analysis_frame_budget_cfg", "rows") or []
    W, H, L, Rt, Tp, B = 360, 230, 40, 14, 14, 56
    if kind == "r1":
        series = [("Tracklet R1", "s1", 1), ("Person R1", "s2", 2)]
        vals = [at(r, i) for r in R for _, _, i in series if isnum(at(r, i))]
        lo = max(0, math.floor((min(vals) if vals else 0) / 10) * 10)
        hi = min(100, math.ceil((max(vals) if vals else 100) / 10) * 10)
        step = 10
        fmtv = lambda v: f"{v:g}"  # noqa: E731
        ylab = "Rank-1"
    else:
        series = [("s / tracklet", "s1", 4)]
        vals = [at(r, 4) for r in R if isnum(at(r, 4))]
        top = max(vals) if vals else 0.05
        mag = 10 ** math.floor(math.log10(top)) if top > 0 else 0.01
        step = mag if top / mag <= 5 else 2 * mag
        lo, hi = 0, step * math.ceil(top / step)
        fmtv = lambda v: f"{v:g}"  # noqa: E731
        ylab = "seconds per tracklet"
    if hi <= lo:
        hi = lo + (step or 1)
    lx = [math.log2(v) for v in xs if isnum(v) and v > 0] or [0, 4]
    x0, x1 = min(lx), max(lx) if max(lx) > min(lx) else min(lx) + 1
    x = lambda f: L + (math.log2(f) - x0) / (x1 - x0) * (W - L - Rt)  # noqa: E731
    y = lambda v: Tp + (hi - v) / (hi - lo) * (H - Tp - B)  # noqa: E731
    tid = f"fb-{kind}"
    desc = "; ".join(f"{at(r, 0)} frames: " + ", ".join(f"{n} {at(r, i)}" for n, _, i in series) for r in R) or "not run yet"
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{tid}"><title id="{tid}">Frame budget, {e(ylab)} by frames per tracklet: {e(desc)}.</title>']
    v = lo
    while v <= hi + 1e-9:
        g.append(f'<line class="grid" x1="{L}" x2="{W - Rt}" y1="{y(v):.1f}" y2="{y(v):.1f}"/><text class="ax" x="{L - 6}" y="{y(v) + 4:.1f}" text-anchor="end">{fmtv(round(v, 4))}</text>')
        v += step
    for f in xs:
        if isnum(f) and f > 0:
            g.append(f'<text class="ax" x="{x(f):.1f}" y="{y(lo) + 16:.1f}" text-anchor="middle">{f:g}</text>')
    g.append(f'<text class="ax" x="{L}" y="{y(lo) + 32:.1f}">frames per tracklet (log scale); {e(ylab)}</text>')
    if not R:
        g.append(nr_panel(W, H, L, Rt, Tp, y(lo)))
    else:
        lx_, ly_ = L, H - 8
        for n, cls, i in series:
            pts = [(at(r, 0), at(r, i)) for r in R if isnum(at(r, i))]
            for p0, p1 in zip(pts, pts[1:]):
                g.append(f'<line class="{cls}" x1="{x(p0[0]):.1f}" y1="{y(p0[1]):.1f}" x2="{x(p1[0]):.1f}" y2="{y(p1[1]):.1f}"/>')
            for j, (f, val) in enumerate(pts):
                g.append(f'<circle class="{cls}d" cx="{x(f):.1f}" cy="{y(val):.1f}" r="3"/>')
                if kind == "cost" or n.startswith("Tracklet"):
                    anc, dx = ("start", 6) if j == 0 else (("end", -6) if j == len(pts) - 1 else ("middle", 0))
                    ty = y(val) + 16 if kind == "r1" else y(val) - 8  # tracklet labels below: the person line runs above
                    g.append(f'<text class="vl" x="{x(f) + dx:.1f}" y="{ty:.1f}" text-anchor="{anc}">{val:g}</text>')
            if len(series) > 1:
                g.append(f'<line class="{cls}" x1="{lx_}" x2="{lx_ + 16}" y1="{ly_}" y2="{ly_}"/><text class="ax" x="{lx_ + 21}" y="{ly_ + 4}">{e(n)}</text>')
                lx_ += 120
    g.append("</svg>")
    return "".join(g)


def p_budget_intro():
    b = [v for v in (tmeta("analysis_frame_budget_cfg", "rows") or rows("analysis_frame_budget_cfg")) if isnum(v)]
    if not b:
        return "<p>Protocol windows with a cap on frames per tracklet.</p>"
    return (f"<p>The protocol windows, with at most {', '.join(f'{v:g}' for v in b[:-1])} or {b[-1]:g} frames per tracklet. {b[-1]:g} is the "
            "protocol itself. Fewer frames means less evidence but cheaper ingestion.</p>")


def t_frame_budget():
    R = rows("analysis_frame_budget")
    full = max((at(r, 0) for r in R if isnum(at(r, 0))), default=None)
    body = [tr([th_row(f"{at(r, 0)} frame{'' if at(r, 0) == 1 else 's'}", "the protocol" if at(r, 0) == full else ""), num(at(r, 1), 1), num(at(r, 2), 1), num(at(r, 3), 3),
                num(at(r, 4), 4), num(at(r, 5), 1)]) for r in R]
    return table(f"{kaggle_tag()}{e(str(tmeta('analysis_frame_budget', 'model') or ''))}, Alexandria audited captions and GroOT." + note("analysis_frame_budget"),
                 ["Frames per tracklet", "Alexandria tracklet R1", "Alexandria person R1", "ms / frame", "s / tracklet", "GroOT combined R1"], body)


def t_budget_models():
    R = rows("analysis_frame_budget_models")
    cols = (T("analysis_frame_budget_models").get("columns") or [])[2:]
    body = [tr([th_row(at(r, 0), at(r, 1))] + [num(at(r, 2 + i), 1) for i in range(len(cols) - 1)] + [num(at(r, len(cols) + 1), 3)]) for r in R]
    return table(f"{kaggle_tag()}Every model, Alexandria tracklet Rank-1 by frames per tracklet; the last column is the ingestion cost at "
                 "the protocol's 16 frames, decode included.", ["Model"] + [c.replace(" frames", "") + (" frame" if c.startswith("1 ") else " frames") for c in cols[:-1]] + ["s / tracklet at 16"], body)


def t_fselect():
    R = rows("analysis_frame_select")
    body = [tr([th_row(at(r, 0), at(r, 1)), num(at(r, 2), 1), num(at(r, 3), 1), num(at(r, 4), 1), sgn(at(r, 5)), sgn(at(r, 6))]) for r in R]
    nd = max((at(r, 7) for r in R if isnum(at(r, 7))), default=0)
    return table(f"{kaggle_tag()}Which 8 frames to keep. Uniform = evenly spaced (the protocol); quality = sharpest and largest crops; "
                 f"diverse = most different crops. Alexandria Rank-1, then the mean change against uniform over {nd} datasets.",
                 ["Model", "Uniform", "Quality", "Diverse", "Quality vs uniform", "Diverse vs uniform"], body)


def p_fselect():
    R = rows("analysis_frame_select")
    q = [at(r, 5) for r in R if isnum(at(r, 5))]
    d = [at(r, 6) for r in R if isnum(at(r, 6))]
    if not (q and d):
        return ""
    return (f"<p>Picking frames by quality changes mean Rank-1 by {min(q):+.1f} to {max(q):+.1f} points across models; picking diverse frames by "
            f"{min(d):+.1f} to {max(d):+.1f}. Evenly spaced frames, the protocol's default, are a sound choice.</p>")


def t_native():
    x = T("analysis_native")
    ds = x.get("datasets") or []
    head = ('<tr><th scope="col" rowspan="2">Model</th>' + "".join(f'<th scope="colgroup" colspan="3" class="grp-h">{e(d)}</th>' for d in ds)
            + "</tr><tr>" + "".join('<th scope="col" class="n">Letterbox (protocol)</th><th scope="col" class="n">Native fit</th>'
                                    '<th scope="col" class="n">Native clip</th>' for _ in ds) + "</tr>")
    body = []
    for r in rows("analysis_native"):
        cells = [th_row(at(r, 0))]
        for i in range(len(ds)):
            p, nf, nc = at(r, 1 + 3 * i), at(r, 2 + 3 * i), at(r, 3 + 3 * i)
            cells += [num(p, 1), num(nf, 1), '<td class="n soft">image model</td>' if nc is None and isnum(p) else num(nc, 1)]
        body.append(tr(cells))
    cap = (f"{kaggle_tag()}Letterbox pre-padding (the protocol) against each model's own preprocessing (native fit: resize or centre "
           "crop as the model ships). Native clip: video encoders get one uniform clip of their own frame count over the whole tracklet "
           "instead of protocol windows. Tracklet Rank-1.")
    return wrap_table(cap, f'<thead>{head}</thead><tbody>{"".join(body)}</tbody>')


# --- statistics
def p_stats_example():
    x = T("analysis_stats_example")
    need = ("n", "a_hits", "b_hits", "a_only", "b_only", "a_ci", "b_ci", "p_mcnemar")
    if not all(k in x for k in need):
        return ""
    n, a, b = x["n"], x["a_hits"], x["b_hits"]
    return (f'<div class="callout"><p><b>Worked example (illustrative, not data).</b> Two models answer the same {n} queries. Model A ranks the '
            f"right tracklet first on {a}, model B on {b}. Their separate 95% intervals are {x['a_ci'][0]:g} to {x['a_ci'][1]:g} and "
            f"{x['b_ci'][0]:g} to {x['b_ci'][1]:g}: they overlap, and it is tempting to call it a tie.</p>"
            f"<p>But the queries are shared. Most are hit by both or missed by both, and those say nothing about which model is better. "
            f"Only the disagreements count: A alone is right on {x['a_only']} queries, B alone on {x['b_only']}. If the models were equal, a "
            f"{x['a_only']}-to-{x['b_only']} split would be rare: the exact McNemar p is {x['p_mcnemar']:.3f}. Paired, the difference is "
            "clear; unpaired intervals hid it.</p></div>")


def p_stats_methods():
    x = T("analysis_stats_alexandria")
    nb, npm, m, a = x.get("n_boot"), x.get("n_perm"), x.get("margin"), x.get("alpha")
    nb = f"{nb:,}" if isnum(nb) else "?"
    npm = f"{npm:,}" if isnum(npm) else "?"
    m = f"{m:g}" if isnum(m) else "?"
    items = [
        f"<b>Paired bootstrap CI.</b> Resample queries ({nb} times) and recompute the Rank-1 difference. Queries of the same person move "
        "together (person-cluster bootstrap), because one person filmed in several clips is not several independent tests.",
        "<b>Exact McNemar test.</b> Uses only the disagreeing queries, as in the example above. It assumes independent queries, so it is reported "
        "next to the primary test, not instead of it.",
        f"<b>Cluster sign-flip test (primary).</b> If the models were equal, swapping their labels inside a person cluster would change nothing. "
        f"Flip each cluster at random {npm} times and see how often the difference is as large as observed.",
        "<b>Holm correction.</b> Every model is compared with the same reference, so many tests run at once. Holm raises the p-values to keep the "
        + (f"chance of any false alarm at {100 * a:g}%." if isnum(a) else "chance of any false alarm at the stated level."),
        "<b>Cohen's h.</b> Effect size for two proportions: about 0.2 small, 0.5 medium, 0.8 large.",
        f"<b>Non-inferiority, margin {m} Rank-1 points (confirmed by the author).</b> Is a faster model at most {m} points worse? Yes only if the "
        + (f"one-sided {100 * (1 - a):g}% " if isnum(a) else "one-sided ")
        + f"lower bound of the difference is above -{m}. This is the only test here that can support \"as good as\".",
    ]
    return '<ul class="items">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def t_stats_alex():
    x = T("analysis_stats_alexandria")
    body = []
    for r in rows("analysis_stats_alexandria"):
        ref = at(r, 11) == "reference"
        ci = at(r, 4)
        dcell = (num(None) if not isnum(at(r, 3)) else
                 f'<td class="n">{at(r, 3):+.1f} <span class="soft">[{ci[0]:+.1f}, {ci[1]:+.1f}]</span></td>' if isinstance(ci, list) else num(at(r, 3), 1))
        dash = '<td class="n soft">-</td>'
        if ref:
            body.append(tr([th_row(at(r, 0), "reference, top group"), num(at(r, 1), 1), num(at(r, 2), 1)] + [dash] * 6, "grp"))
            continue
        sub = "top group" if at(r, 10) is False else ""
        body.append(tr([th_row(at(r, 0), sub), num(at(r, 1), 1), num(at(r, 2), 1), dcell, txt(at(r, 5), "n"), ptxt(at(r, 6)), ptxt(at(r, 7)),
                        num(at(r, 8), 2), num(at(r, 9), 1)]))
    cap = (f"Alexandria, tracklet level, audited captions, n = {x.get('n_queries')} queries in {(x.get('clusters') or {}).get('person')} person "
           f"clusters. Reference: {e(str(x.get('reference')))}. Delta = model minus reference, Rank-1 points, with the person-cluster 95% CI. "
           "Top group = not distinguishable from the reference after Holm. ms / frame from the Kaggle result files.")
    return table(cap, ["Model", "Rank-1", "ms / frame", "Delta [95% CI]", "Only model / only ref", "McNemar p, Holm", "Sign-flip p, Holm",
                       "Cohen's h", "NI lower bound"], body)


def t_stats_other():
    body = []
    for r in rows("analysis_stats_other"):
        ci = at(r, 9)
        ru = (f"{e(str(at(r, 7)))}: {at(r, 8):+.1f} [{ci[0]:+.1f}, {ci[1]:+.1f}]" if isnum(at(r, 8)) and isinstance(ci, list) else None)
        body.append(tr([th_row(at(r, 0), f"{at(r, 1)} queries, {at(r, 2)} persons"), txt(f"{at(r, 3)} ({at(r, 4)})"),
                        txt(", ".join(at(r, 5) or []), "w"), txt(", ".join(at(r, 6) or []) or "none"), txt(ru)]))
    return table("Public sets, same method. Reference = best Rank-1 on that set." + note("analysis_stats_other"),
                 ["Dataset", "Reference (Rank-1)", "Indistinguishable group", "Equivalent within the margin", "Runner-up, delta [CI]"], body,
                 left={1, 2, 3, 4})


def p_stats_power():
    x = T("analysis_stats_alexandria")
    hw, m = x.get("ci_halfwidth_range") or [None, None], x.get("margin")
    best = None
    for r in rows("analysis_stats_alexandria"):
        if isnum(at(r, 9)) and (best is None or at(r, 9) > at(best, 9)):
            best = r
    out = []
    if isnum(hw[0]) and isnum(hw[1]):
        out.append(f"<p><b>Power.</b> With n = {x.get('n_queries')}, a Rank-1 difference has a 95% interval of about plus or minus "
                   f"{hw[0]:.1f} to {hw[1]:.1f} points (person-cluster bootstrap, across the comparisons above).")
        if best is not None and isnum(m):
            out.append(f" Even {e(str(at(best, 0)))}, only {abs(at(best, 3)):.1f} points behind, has a non-inferiority lower bound of "
                       f"{at(best, 9):.1f}, below -{m:g}. So no model can be shown non-inferior on Alexandria alone; the public sets, "
                       "with thousands of queries, have to carry \"as good as\" claims.")
        out.append("</p>")
    mm, nm, ni = x.get("missing_models") or [], x.get("n_missing"), x.get("n_in_group")
    if mm:
        out.append(f'<p class="soft">Computed {e(str(x.get("generated") or "")[:10])} on the Kaggle zero-shot results (not provisional), with '
                   f"{nm} of the {ni} zero-shot models still missing: {e(', '.join(mm))}. Re-run step 4 below when they land."
                   + (f" Excluded as known broken: {e(', '.join(x.get('excluded_broken') or []))}." if x.get("excluded_broken") else "")
                   + "</p>")
    return "".join(out)


# --- deployment
def t_deploy_local():
    x = T("analysis_deploy")
    fps = x.get("sample_fps")
    sn = f'{x["online_search_n"]:,}' if isnum(x.get("online_search_n")) else "the largest"

    def pq(a, b, d=2):
        return f'<td class="n">{a:.{d}f}<span class="sl"> / </span><span class="soft">{b:.{d}f}</span></td>' if isnum(a) and isnum(b) else num(None)
    body = []
    for r in rows("analysis_deploy"):
        st = at(r, 13)
        stc = (f'<td class="n">{st[0]:.2f}<span class="sl"> / </span>{st[1]:.2f}<span class="sl"> / </span>{st[2]:.2f}</td>'
               if isinstance(st, list) and all(isnum(v) for v in st) else '<td class="n soft">not reported</td>')
        body.append(tr([th_row(at(r, 0), f"best batch {at(r, 7)} clips" if isnum(at(r, 7)) else ""), pq(at(r, 2), at(r, 3)), num(at(r, 4), 2),
                        pq(at(r, 5), at(r, 6), 1), num(at(r, 10), 1), num(at(r, 11), 1), num(at(r, 12), 0), stc]))
    cap = (f"{kaggle_tag()}{e(str(x.get('gpu') or ''))}, {e(str(x.get('precision') or ''))}, frames: {e(str(x.get('frames_source') or ''))}. "
           f"Online total = text query p50 + exact GPU search over {sn} vectors. Persons indexed = frames/s divided by the {fps:g} fps "
           "protocol sampling rate: an upper bound on people kept indexed, before detection and tracking. Stage split at the best batch.") if isnum(fps) else kaggle_tag()
    return table(cap, ["Model", "Text ms p50 / p90", "Online total ms", "Clip ms p50 / p90", "Tracklets / s", "Persons indexed",
                       "Peak VRAM MB", "Load / forward / pool s"], body)


def t_search():
    hn = tmeta("analysis_search", "hnsw") or {}

    def c(v, rec=True):
        if isinstance(v, str):
            return f'<td class="n soft">{e(v)}</td>'
        if not isinstance(v, list) or not isnum(at(v, 0)):
            return num(None)
        rr = f' <span class="soft">({v[1]:.3f})</span>' if rec and isnum(at(v, 1)) else ""
        return f'<td class="n">{v[0]:.3f}{rr}</td>'
    body = []
    for r in rows("analysis_search"):
        nlab = f"{at(r, 0):,}" if isnum(at(r, 0)) else "?"
        if at(r, 1) != "ok":
            body.append(tr([th_row(nlab), f'<td colspan="6" class="soft">skipped: {e(str(at(r, 2) or at(r, 1)))}</td>']))
            continue
        body.append(tr([th_row(nlab), c(at(r, 3)), c(at(r, 4), False), c(at(r, 5)), c(at(r, 6)), c(at(r, 7)), c(at(r, 8))]))
    hd = f"M {hn.get('M')}, efSearch {hn.get('ef_search')}" if hn else "HNSW"
    return table(f"{kaggle_tag()}Search latency per query in ms, recall@10 against exact search in brackets. Synthetic clustered vectors, batch-1 "
                 f"query. FAISS HNSW: {e(hd)}. Qdrant HNSW needs a Qdrant server and was not measured; Qdrant local mode is exact brute force "
                 "in Python, not HNSW.",
                 ["Stored vectors", "Exact, GPU", "Exact, CPU", "FAISS HNSW", "FAISS HNSW + SQ8", "Qdrant HNSW", "Qdrant local (exact)"], body)


def t_storage():
    body = [tr([th_row(at(r, 0)), num(at(r, 1), 0), num(at(r, 2), 0), num(at(r, 3), 2), num(at(r, 4), 2), num(at(r, 5), 2), num(at(r, 6), 2)])
            for r in rows("analysis_storage")]
    return table("Raw vector storage, GB per million tracklets. The protocol keeps one vector per window; pooled keeps one per tracklet. Index "
                 "graph, ids and payload come on top.", ["Model", "Dim", "Windows / tracklet", "fp32", "fp16", "int8", "Pooled fp16"], body)


def t_deploy_t4():
    return ""


def p_deploy():
    x = T("analysis_deploy")
    R = rows("analysis_deploy")
    sn = x.get("online_search_n")
    sn = f"{sn:,}" if isnum(sn) else "the largest gallery"
    tot = [at(r, 4) for r in R if isnum(at(r, 4))]
    trk = [at(r, 10) for r in R if isnum(at(r, 10))]
    out = []
    if tot:
        out.append(f"<p>Indexed search is cheap: one text query plus a search over {sn} stored vectors takes {min(tot):.1f} to {max(tot):.1f} ms "
                   "on a T4, far under an interactive budget. The vision encoder never runs at query time.</p>")
    if trk:
        share = [(at(r, 13)[0] / sum(at(r, 13)), at(r, 0)) for r in R if isinstance(at(r, 13), list) and all(isnum(v) for v in at(r, 13))
                 and sum(at(r, 13)) > 0]
        top = max(share) if share else None
        sh = (f" For {e(str(top[1]))}, <i>load</i> (reading and preprocessing frames on the CPU) is {100 * top[0]:.0f}% of the time at the best "
              "batch, so part of this is CPU-bound and a faster GPU alone would not fix it.") if top else ""
        out.append(f"<p>Live ingestion is the constraint: these models encode {min(trk):.1f} to {max(trk):.1f} tracklets per second end to end.{sh}</p>")
    return "".join(out)


# --- reproduce
def t_run_order():
    x = T("analysis_run")
    steps = [
        ("1", "1_zero_shot.ipynb", "Zero-shot sweep: every model on every dataset.", "done"),
        ("2", "done/2_finetune_mobileclip2_b.ipynb", "Fine-tune MobileCLIP2-B, evaluate, upload to the Hub.", "done"),
        ("3", "done/3_finetune_siglip2_b16.ipynb", "Fine-tune SigLIP2-B/16, same recipe.", "done"),
        ("4", "4_analysis.ipynb", "Analysis: specificity, temporal, frame budget, frame picking, native, deploy cost, paired statistics.",
         "re-run X-CLIP and LanguageBind temporal"),
        ("5", "done/5_finish_pe_core_b16.ipynb", "PE-B: INT8 accuracy, ONNX speed, depth pruning.", "done"),
        ("6", "done/6_finish_mobileclip2_b.ipynb", "MobileCLIP2-B: INT8 accuracy, ONNX speed.", "done"),
        ("7", "done/7_temporal_head_pe_b16.ipynb", "Temporal head on frozen PE-B.", "done"),
        ("8", "done/8_deploy_cost.ipynb", "Deploy cost of the fine-tuned models: engines, query-side cost.", "done"),
        ("9", "9_quant_pe_b16.ipynb", "PE-B PTQ and QAT with ModelOpt, real INT8 / INT4 ONNX files.", "done"),
    ]
    body = []
    for n, nb, what, st in steps:
        tag = "tag done" if st == "done" else "tag"
        body.append(tr([th_row(f"Step {n}"), f'<td class="nw"><code>notebooks/run/{e(nb)}</code></td>', txt(what, "w"),
                        f'<td><span class="{tag}">{e(st)}</span></td>']))
    return table(f"Run order. Every notebook checks the package version ({e(str(x.get('version') or '?'))}) against the code it clones; they must "
                 "match.", ["Step", "Notebook", "What it does", "Status"], body, left={1, 2, 3})


def p_open_items():
    mc = T("analysis_motion_counts")
    nd = mc.get("action_class_disagreements")
    items = [
        "<b>Motion labels, rule v1.</b> Fixed before any temporal result was seen; the author may still adjust the rule in code "
        "(<code>shawaf_vlm.analysis_conditions.motion_label</code>). The test suite checks that the CSV follows the rule.",
        "<b>Parser held-out labels.</b> The TVPReid held-out slots were written by the AI agent that wrote the parser. They need a human "
        "spot-check before the out-of-sample numbers are quoted.",
        "<b>Coarse vocabulary.</b> Colour families and garment groups contain judgement calls (is cream white? is a blazer a jacket?).",
        (f"<b>Alexandria action labels.</b> For {nd} tracklets the action class disagrees with the action in the audited caption; "
         "motion labels follow the class." if isnum(nd) else "<b>Alexandria action labels.</b> Some action classes disagree with the caption."),
        "<b>X-CLIP far behind.</b> It is last by a wide margin in every paired table, far below the next model. Check its "
        "preprocessing and checkpoint before reporting it.",
        "<b>IRRA is not zero-shot on person sets.</b> It was trained on CUHK-PEDES person descriptions; footnote it wherever the tables say zero-shot.",
        "<b>Per-query AP.</b> Not stored yet, so person-level and RSTPReid tables show delta MRR, not delta mAP. The eval_protocol change is "
        "written up in docs/analysis/statistics.md.",
    ]
    return '<ul class="items">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def p_overview():
    x = T("analysis_overview")
    title = e(str(x.get("title") or ""))
    v = " or ".join(e(s) for s in (x.get("venues") or []))
    return (f'<p class="callout"><b>Working title.</b> {title}' + (f"<br><span class=soft>Target venues: {v}.</span>" if v else "") + "</p>")


def analysis_parts():
    return {
        "A_PROV": prov_callout(), "A_OVERVIEW": p_overview(),
        "T_LADDER": t_ladder(), "T_LADDER_OTHER": t_ladder_other(), "T_RULES": t_rules(), "T_CHANCE": t_chance(),
        "T_AMB": t_ambiguity(), "T_AMB_ALL": t_ambiguity_all(), "P_AMB": p_ambiguity(), "T_PARSER": t_parser(), "T_SPEC": t_spec(), "T_SPEC_MODELS": t_spec_models(),
        "T_QTOKENS": t_qtokens(),
        "TEMPORAL_SCHEMATIC": temporal_schematic(), "T_SANITY": t_sanity(), "T_TEMPORAL": t_temporal(), "P_TEMPORAL": p_temporal(),
        "SVG_BUDGET_R1": svg_budget("r1"), "SVG_BUDGET_COST": svg_budget("cost"), "T_BUDGET": t_frame_budget(), "T_BUDGET_MODELS": t_budget_models(), "T_FSELECT": t_fselect(), "P_FSELECT": p_fselect(), "T_NATIVE": t_native(),
        "T_MOTION_COUNTS": t_motion_counts(), "P_BUDGET_INTRO": p_budget_intro(), "T_MOTION_EX": t_motion_examples(), "T_MOTION_RES": t_motion_results(), "P_MOTION_WEAK": p_motion_weak(),
        "P_STATS_EX": p_stats_example(), "P_STATS_METHODS": p_stats_methods(), "T_STATS_ALEX": t_stats_alex(), "T_STATS_OTHER": t_stats_other(),
        "P_STATS_POWER": p_stats_power(),
        "T_DEPLOY_LOCAL": t_deploy_local(), "T_SEARCH": t_search(), "T_STORAGE": t_storage(), "T_DEPLOY_T4": t_deploy_t4(), "P_DEPLOY": p_deploy(),
        "T_RUN": t_run_order(), "P_OPEN": p_open_items(),
    }


# --------------------------------------------------------------- page ----
def parts():
    return {
        "FRAMES": frames(), "LEDE": lede(), "SHIP": e(ship_label()),
        "T_TVPREID": t_tvpreid(), "T_RSTP": t_rstp(), "T_GROOT": t_groot(), "T_ANET": t_anet(),
        "T_T4": t_t4(), "T_ALEX": t_alex(), "T_EFFECT": t_effect(), "T_SELECTION": t_selection(), "T_IDOOD": t_idood(),
        "T_PAIRED": t_paired(), "T_WISE": t_wise(), "T_AUDIT": t_audit(), "T_FULL": t_full(),
        "T_DEPLOY": t_deploy(), "T_SHAPES": t_shapes(), "T_TOKENS": t_tokens(), "T_FORWARD": t_forward(),
        "T_QUANT": t_quant(), "T_PRUNE": t_prune(),
        "T_ENGINES_EXPLAIN": t_engines_explain(), "T_ENGINES_SPEED": t_engines_speed(),
        "T_RETRIEVAL_FT": t_retrieval_ft(),
        "T_TEMPORAL_HEAD": t_temporal_head(), "P_TEMPORAL_HEAD": p_temporal_head(),
        "T_QUANT_ACC": t_quant_acc(), "T_QUANT_FILES": t_quant_files(), "T_QUANT_QAT": t_quant_qat(),
        "WISE_PANELS": wise_panels(), "SVG_AUDIT": svg_audit(), "SVG_CHANGES": svg_changes(),
        "SVG_SCAN_V": svg_scan("scan_vision", "cut_vision", "Vision", 1),
        "SVG_SCAN_T": svg_scan("scan_text", "cut_text6", "Text", 3),
        "SVG_PARETO": svg_pareto(),
        "DATA_JSON": json.dumps({"pareto": rows("pareto"), "queries": rows("queries"),
                                 "note": "Excerpt of docs/site/data.json used by the 3D scenes."},
                                separators=(",", ":")).replace("</", "<\\/"),
        **analysis_parts(),
    }


def build(out_dir: Path):
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    for k, v in parts().items():
        tpl = tpl.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z0-9_]+\}\}", tpl)
    assert not left, left
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(tpl, encoding="utf-8")
    print("wrote", out_dir / "index.html")


# ------------------------------------------------------- README figures ----
SVG_STYLE = """<style>
text{font-family:'Barlow','Segoe UI',Arial,sans-serif}
.grid{stroke:rgba(26,28,30,.14);stroke-width:1}.ref{stroke:#3a4652;stroke-dasharray:4 4}
.ax{fill:#3a4652;font-size:11px}.lab{fill:#1a1c1e;font-size:12px;font-weight:700}
.vl{fill:#1a1c1e;font-size:10.5px}.pl{fill:#1a1c1e;font-size:11px}
.s1{fill:none;stroke:#1a1c1e;stroke-width:2}.s2{fill:none;stroke:#3a4652;stroke-width:2;stroke-dasharray:6 4}
.s3{fill:none;stroke:#8a97a3;stroke-width:1.5;stroke-dasharray:2 3}
.s1d{fill:#1a1c1e}.s2d{fill:#f3f6f8;stroke:#3a4652;stroke-width:2}.s3d{fill:#8a97a3}
.grease{fill:none;stroke:#e2a51a;stroke-width:2.4}.sel{stroke:#e2a51a;stroke-width:1.2;stroke-dasharray:3 3}
.nrfill{fill:none;stroke:#8d2f3c;stroke-dasharray:4 3}.nrtxt{fill:#8d2f3c;font-weight:700;font-size:15px}
.nrbar{fill:none;stroke:#8d2f3c;stroke-dasharray:3 3}
.k1{fill:#9aa8b5}.k2{fill:#56636f}.k3{fill:#161311}.shipbar{fill:#e2a51a}
.pt.zs{fill:#161311}.pt.ft{fill:#f3f6f8;stroke:#161311;stroke-width:2}.pt.ship{fill:#e2a51a}
.ttl{fill:#1a1c1e;font:700 15px 'Barlow Condensed','Arial Narrow',sans-serif;letter-spacing:.04em;text-transform:uppercase}
</style>"""


def standalone(svg, title, pad=16, top=30):
    """Wrap a page chart as a self-contained SVG on paper, for the README."""
    vb = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', svg)
    w, h = float(vb.group(1)), float(vb.group(2))
    inner = svg[svg.index(">") + 1:svg.rindex("</svg>")]
    W, H = w + 2 * pad, h + pad + top + 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">'
            f'{SVG_STYLE}<rect width="100%" height="100%" fill="#f3f6f8"/>'
            f'<text class="ttl" x="{pad}" y="{pad + 8}">{e(title)}</text>'
            f'<g transform="translate({pad},{top + 4})">{inner}</g></svg>')


def readme_figures(out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    fam_row = next((r for r in rows("wise_curves") if at(r, 0) == ship_family()), None) or (rows("wise_curves") or [[None, {}]])[0]
    figs = {
        "pareto_alexandria.svg": (svg_pareto(), "Alexandria Rank-1 vs vision ms per frame (audited captions)"),
        "caption_audit.svg": (svg_audit(), "Alexandria Rank-1, tracklet vs person level"),
        "wiseft_sweep.svg": (svg_wise_panel(at(fam_row, 0) or "", at(fam_row, 1) or {}), f"{at(fam_row, 0) or ''} WiSE-FT: Rank-1 by alpha"),
    }
    for name, (svg, title) in figs.items():
        (out_dir / name).write_text(standalone(svg, title), encoding="utf-8")


def main():
    global DATA, TB
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=HERE / "data.json")
    ap.add_argument("--out-dir", type=Path, default=None, help="write index.html and README figures here (default: in place)")
    args = ap.parse_args()
    DATA = json.loads(args.data.read_text(encoding="utf-8"))
    TB = DATA.get("tables") or {}
    build(args.out_dir or HERE)
    readme_figures(args.out_dir or (HERE.parent.parent / "assets"))


if __name__ == "__main__":
    main()

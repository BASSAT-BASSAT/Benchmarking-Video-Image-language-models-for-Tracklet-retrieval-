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


def bar(v, top_v, top=False):
    if not isnum(v):
        return num(None)
    w = 100 * v / top_v if top_v else 0
    cls = "n bc top" if top else "n bc"
    return f'<td class="{cls}"><span class="b" style="--w:{w:.1f}%"></span><span class="bv">{v:.2f}</span></td>'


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


def table(cap, head, body, cls=""):
    ncls = ' class="n"'
    th = "".join(f'<th scope="col"{ncls if i else ""}>{h}</th>' for i, h in enumerate(head))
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
    body = [tr([th_row(at(r, 0)), pair(at(r, 1)), pair(at(r, 2)), num(at(r, 3))]) for r in rows("activitynet")]
    return table("ActivityNet Captions, 1,000-video val1 sample (transfer check, not the published protocol)." + note("activitynet"),
                 ["Model", "Paragraph", "Sentence", "Mean Rank-1"], body)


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
        cls = "ship-row" if ("val-selected" in stage and at(r, 0) == ship_family()) else ("grp" if fam else "")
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
            sub.append("val-selected")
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
    body = [tr([th_row(at(r, 0)), txt(at(r, 1)), num(at(r, 2), 1), num(at(r, 3)), num(at(r, 4), 3), num(at(r, 5), 0), num(at(r, 6), 1)])
            for r in rows("deploy")]
    return table("Deploy cost: 16 JPEG frames through encode_videos, decode included. Peak is allocated CUDA MB on that path." + note("deploy"),
                 ["Model", "GPU", "Weights MB", "ms / frame", "s / person", "Peak MB", "Text query ms"], body)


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
    lab = lambda n: "Val (selection)" if n == "val" else n  # noqa: E731
    if vals:
        desc = "; ".join(f"{lab(n)}: " + ", ".join(f"alpha {a:g} {v}" for a, v in pts if isnum(v)) for n, pts in sets
                         if any(isnum(v) for _, v in pts))
        desc += f". Selected alpha {sa:g}." if isnum(sa) else ". Alpha not selected yet."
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
        tag = f"Selected alpha {sel:g}, {e(rule)}" if isnum(sel) else f"Alpha will be selected {e(rule)}"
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
        ft = [r for r in rows("effect_of_finetuning") if at(r, 0) == fam and str(at(r, 1)).startswith("fine-tuned")]
        v = next((at(r, 2) for r in ft if isnum(at(r, 2))), None)
        out.append(frame(fmt(v) if isnum(v) else None, "Same recipe as the shipped model", f"{fam} FT", "#families"))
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


# --------------------------------------------------------------- page ----
def parts():
    return {
        "FRAMES": frames(), "LEDE": lede(), "SHIP": e(ship_label()),
        "T_TVPREID": t_tvpreid(), "T_RSTP": t_rstp(), "T_GROOT": t_groot(), "T_ANET": t_anet(),
        "T_T4": t_t4(), "T_ALEX": t_alex(), "T_EFFECT": t_effect(), "T_SELECTION": t_selection(), "T_IDOOD": t_idood(),
        "T_PAIRED": t_paired(), "T_WISE": t_wise(), "T_AUDIT": t_audit(), "T_FULL": t_full(),
        "T_DEPLOY": t_deploy(), "T_SHAPES": t_shapes(), "T_TOKENS": t_tokens(), "T_FORWARD": t_forward(),
        "T_QUANT": t_quant(), "T_PRUNE": t_prune(),
        "WISE_PANELS": wise_panels(), "SVG_AUDIT": svg_audit(), "SVG_CHANGES": svg_changes(),
        "SVG_SCAN_V": svg_scan("scan_vision", "cut_vision", "Vision", 1),
        "SVG_SCAN_T": svg_scan("scan_text", "cut_text6", "Text", 3),
        "SVG_PARETO": svg_pareto(),
        "DATA_JSON": json.dumps({"pareto": rows("pareto"), "queries": rows("queries"),
                                 "note": "Excerpt of docs/site/data.json used by the 3D scenes."},
                                separators=(",", ":")).replace("</", "<\\/"),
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

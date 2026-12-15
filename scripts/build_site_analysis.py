"""Copy analysis numbers from their source files into docs/site/data.json (tables.analysis_*).

Run:  python scripts/build_site_analysis.py   (then python docs/site/build.py)
Only keys starting with 'analysis_' are written; build_leaderboard.py never touches them.
"""
import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from shawaf_vlm.deploy_bench import best_throughput  # noqa: E402
from shawaf_vlm.models.groups import KNOWN_BROKEN, MODEL_GROUPS  # noqa: E402

A = ROOT / "results_public" / "analysis"
SITE = ROOT / "docs" / "site" / "data.json"

def r(v, d=2):
    return None if v is None else round(float(v), d)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


T = {}

# ------------------------------------------------------------------ overview
T["analysis_overview"] = {
    "protocol": "text only",
    "source": "docs/analysis/README.md (RQ table), configs/analysis.json, task brief from the author (title, venues)",
    "title": "How Much Detail Is Enough? Query Specificity, Temporal Evidence, and Efficiency in Text-to-Video Person Retrieval",
    "venues": ["Image and Vision Computing (IVC)", "Engineering Applications of Artificial Intelligence (EAAI)"],
    "analysis_version": load(ROOT / "configs/analysis.json")["version"],
    "rows": [],
}

# ------------------------------------------------------------------ specificity ladder
SQ = list(csv.DictReader(open(ROOT / "data/alexandria/specificity_queries.csv", encoding="utf-8")))
SP = list(csv.DictReader(open(ROOT / "data/alexandria/specificity_positives.csv", encoding="utf-8")))
TRACK = "day1_1/person_1"
npos = {}
for p in SP:
    if p["track_id"] == TRACK:
        npos.setdefault(p["uid"], {})[p["rule"]] = int(p["n_positives"])


def ladder_rows(schemes):
    out = []
    for q in SQ:
        if q["track_id"] != TRACK or (q["scheme"], q["level_name"]) not in schemes:
            continue
        n = npos.get(q["uid"], {})
        out.append([q["scheme"], int(q["level"]), q["level_name"], q["query"], q["added_slot_empty"] == "1",
                    n.get("strict"), n.get("coarse"), n.get("lenient")])
    return out


cum = {("cumulative", x) for x in ("age_gender", "upper", "lower", "hair_face", "extras_posture", "action")}
T["analysis_ladder"] = {
    "protocol": "model-free (no encoder involved)",
    "source": "data/alexandria/specificity_queries.csv + data/alexandria/specificity_positives.csv (track day1_1/person_1)",
    "track_id": TRACK,
    "n_gallery": 129,
    "columns": ["scheme", "level", "level_name", "query", "added_slot_empty", "n_pos strict", "n_pos coarse", "n_pos lenient"],
    "rows": ladder_rows(cum),
}
T["analysis_ladder_other"] = {
    "protocol": "model-free (no encoder involved)",
    "source": "data/alexandria/specificity_queries.csv + data/alexandria/specificity_positives.csv (track day1_1/person_1)",
    "columns": T["analysis_ladder"]["columns"],
    "rows": ladder_rows({("loo", "-upper"), ("loo", "-action"), ("appearance_only", "appearance"),
                         ("action_only", "action"), ("original", "original")}),
}
# n_gallery from the ambiguity summary
AMB = load(ROOT / "data/specificity/ambiguity_summary.json")
T["analysis_ladder"]["n_gallery"] = AMB["alexandria:all"]["cumulative|0|age_gender"]["n_gallery"]

T["analysis_rule_examples"] = {
    "protocol": "illustrative (rule definitions)",
    "source": "docs/specificity_ablation.md (Positive rules) and shawaf_vlm/attribute_slots.py",
    "columns": ["query says", "candidate's caption says", "strict", "coarse", "lenient", "why"],
    "rows": [
        ["black t-shirt", "black graphic t-shirt", False, True, True,
         "different words, same colour family and the same coarse garment (graphic t-shirt is a t-shirt)"],
        ["dark grey t-shirt", "grey t-shirt", False, True, True, "dark grey is in the grey colour family"],
        ["black t-shirt", "black t-shirt", True, True, True, "same normalised string"],
        ["black t-shirt", "a t-shirt, colour not stated", False, False, True,
         "lenient treats an unstated feature as compatible; strict and coarse need it stated"],
        ["black t-shirt", "white t-shirt", False, False, False, "colour stated and different"],
    ],
}

T["analysis_chance_example"] = {
    "protocol": "illustrative (made-up 100-tracklet gallery, not data)",
    "source": "illustration requested by the author; formula from docs/specificity_ablation.md (chance R1 = n_pos / n_gallery)",
    "n_gallery": 100,
    "columns": ["query", "tracklets that fit (n_pos)", "chance R1 %"],
    "rows": [["a man", 70, 70.0], ["a man in black", 20, 20.0], ["a man in black, drinking", 3, 3.0],
             ["a man in black, drinking from a red bottle", 1, 1.0]],
}

# ------------------------------------------------------------------ ambiguity
LEVELS = [("cumulative|0|age_gender", "L0 age and gender"), ("cumulative|1|upper", "L1 + upper clothes"),
          ("cumulative|2|lower", "L2 + lower clothes"), ("cumulative|3|hair_face", "L3 + hair and face"),
          ("cumulative|4|extras_posture", "L4 + extras and posture"), ("cumulative|5|action", "L5 + action"),
          ("appearance_only|0|appearance", "appearance only"), ("action_only|0|action", "action only")]
DS = ["alexandria:all", "tvpreid:prid", "tvpreid:ilids", "tvpreid:duke"]
amb_rows = []
for key, lab in LEVELS:
    row = [key, lab]
    for ds in DS:
        x = AMB[ds].get(key)
        row.append(None if x is None else {
            "n_queries": x["n_queries"], "n_added_empty": x.get("n_added_empty"), "n_gallery": x["n_gallery"],
            "strict": r(x["strict_npos_mean"], 1), "coarse": r(x["coarse_npos_mean"], 1),
            "coarse_median": x["coarse_npos_median"], "lenient": r(x["lenient_npos_mean"], 1),
            "coarse_chance_R1": r(x["coarse_chance_R1"], 3)})
    amb_rows.append(row)
T["analysis_ambiguity"] = {
    "protocol": "model-free (no encoder involved)",
    "source": "data/specificity/ambiguity_summary.json",
    "columns": ["key", "level"] + DS,
    "rows": amb_rows,
    "note": "Lenient action_only on TVPReid is close to the whole gallery because almost no "
            "gallery caption states an action; do not use it.",
}

# ------------------------------------------------------------------ parser validation
PV = load(A / "parser_validation.json")


def macro(s):
    ps = PV["sets"][s]["per_slot"]
    sl = [x for x in ps.values() if x.get("n_reference_stated", 0) or x.get("n_parser_stated", 0)]
    return {c: [r(sum(x[c][m] for x in sl) / len(sl), 3) for m in ("agreement", "precision", "recall")]
            for c in ("strict", "coarse")}


def n_of(s):
    return next(iter(PV["sets"][s]["per_slot"].values()))["n"]


ad, h1, h2 = macro("alexandria_dev"), PV["sets"]["tvpreid_heldout"]["first_pass_macro"], PV["sets"]["tvpreid_heldout2"]["first_pass_macro"]
fp = lambda m: {c: [r(m[c][k], 3) for k in ("agreement", "precision", "recall")] for c in ("strict", "coarse")}  # noqa: E731
h1now, h2now = macro("tvpreid_heldout"), macro("tvpreid_heldout2")
T["analysis_parser"] = {
    "protocol": "model-free (no encoder involved)",
    "source": "results_public/analysis/parser_validation.json (first_pass_macro as stored; other rows = macro over per_slot "
              "for slots either side states)",
    "columns": ["set", "n", "what it measures", "strict [agreement, precision, recall]", "coarse [agreement, precision, recall]"],
    "rows": [
        ["Alexandria caption_v2 vs hand slots", n_of("alexandria_dev"), "in-sample: the vocabularies were written while reading these captions",
         ad["strict"], ad["coarse"]],
        ["TVPReid held-out #1, first pass", n_of("tvpreid_heldout"), "out of sample: labelled before the parser ran on them", fp(h1)["strict"], fp(h1)["coarse"]],
        ["TVPReid held-out #2, first pass", n_of("tvpreid_heldout2"), "out of sample, fresh sample, after the fixes prompted by #1", fp(h2)["strict"], fp(h2)["coarse"]],
        ["TVPReid held-out #1, now", n_of("tvpreid_heldout"), "optimistic: its misses were fixed", h1now["strict"], h1now["coarse"]],
        ["TVPReid held-out #2, now", n_of("tvpreid_heldout2"), "optimistic: its misses were fixed", h2now["strict"], h2now["coarse"]],
    ],
}

# ------------------------------------------------------------------ Kaggle analysis results (step 4)
KAGGLE = "Kaggle T4, frozen protocol, analysis notebook (step 4); labelled ablations, not headline numbers"
ACFG = load(ROOT / "configs/analysis.json")
ORDER = ["pe_core_b16_ft", "siglip2_b16_ft", "mobileclip2_b_ft", "pe_core_l14", "pe_core_b16", "pe_core_s16", "siglip2",
         "siglip2_b16", "mobileclip2_b", "irra", "internvideo2", "languagebind", "xclip"]
MODELS = [m for m in ORDER if m in ACFG["models"]["zero_shot"] + ACFG["models"]["finetuned"]]
TDS = [("alexandria_all", "Alexandria"), ("groot_combined", "GroOT combined"), ("groot_appearance", "GroOT appearance"),
       ("groot_action", "GroOT action"), ("tvpreid_prid", "PRID"), ("tvpreid_ilids", "iLIDS"), ("tvpreid_duke", "Duke")]


def res(exp, model, ds):
    """One analysis result file (fine-tuned models carry the WiSE alpha in the name), or None."""
    d = A / exp / model
    for f in (d / f"{ds}.json", *sorted(d.glob(f"{ds}__a*.json"))):
        if f.is_file() and not f.name.endswith(".ranks.json"):
            return load(f)
    return None


def qset(block):
    """The headline query set: v2 on Alexandria, default elsewhere."""
    return block.get("v2") or block.get("default") or next(iter(block.values()))


def r1q(block, level="tracklet", pool="query_max"):
    return r(qset(block)[pool][level]["R1"], 1) if block else None


def label_of(model):
    for exp in ("temporal", "frame_budget", "specificity", "native", "frame_select"):
        for ds, _ in TDS:
            d = res(exp, model, ds)
            if d:
                return d["label"], bool(d.get("video_model"))
    return model, False


LABEL = {m: label_of(m) for m in MODELS}
FT = set(ACFG["models"]["finetuned"])


def kind(m):
    return ("fine-tuned" if m in FT else "zero-shot") + (", video" if LABEL[m][1] else "")


def mean(xs):
    xs = [x for x in xs if x is not None]
    return r(sum(xs) / len(xs), 2) if xs else None


# ------------------------------------------------------------------ specificity
SPEC_MODEL = "pe_core_b16_ft"
SPEC = res("specificity", SPEC_MODEL, "alexandria_all")
TM, SM = SPEC["target_metrics"]["protocol"], SPEC["specificity_metrics"]["protocol"]
SPEC_TV = {ds: res("specificity", SPEC_MODEL, ds) for ds in ("tvpreid_prid", "tvpreid_ilids", "tvpreid_duke")}
spec_rows = []
for key, lab in LEVELS:
    scheme, lvl, _ = key.split("|")
    k = f"{scheme}:{lvl}"
    sm = SM.get(f"{scheme}|{lvl}", {})
    tv = [(r(d["target_metrics"]["protocol"][k]["target_person"]["R1"], 1) if k in d["target_metrics"]["protocol"] else "no queries")
          if d else None for d in SPEC_TV.values()]
    spec_rows.append([lab, r(TM[k]["target_person"]["R1"], 1) if k in TM else None,
                      r(100 * sm["coarse_R1_cc"], 1) if sm.get("coarse_R1_cc") is not None else None,
                      r(sm.get("coarse_npos_mean"), 1), TM[k]["target_person"]["num_queries"] if k in TM else None, *tv])
T["analysis_specificity"] = {
    "protocol": KAGGLE,
    "source": f"results_public/analysis/specificity/{SPEC_MODEL}/<dataset>__a0.50.json (target_metrics.protocol[scheme:level]"
              ".target_person.R1; specificity_metrics.protocol coarse_R1_cc, coarse_npos_mean)",
    "model": SPEC["label"], "gpu": SPEC["gpu"],
    "columns": ["level", "Alexandria target-person R1", "Alexandria coarse R1_cc x100", "Alexandria coarse n_pos", "n queries",
                "PRID target R1", "iLIDS target R1", "Duke target R1"],
    "rows": spec_rows,
}
SPEC_KEYS = [("cumulative:0", "L0"), ("cumulative:1", "L1"), ("cumulative:2", "L2"), ("cumulative:3", "L3"),
             ("cumulative:4", "L4"), ("cumulative:5", "L5"), ("appearance_only:0", "appearance"), ("action_only:0", "action"),
             ("original:0", "original")]
smod = []
for m in MODELS:
    d = res("specificity", m, "alexandria_all")
    if not d:
        continue
    tm = d["target_metrics"]["protocol"]
    smod.append([LABEL[m][0], kind(m)] + [r(tm[k]["target_person"]["R1"], 1) if k in tm else None for k, _ in SPEC_KEYS])
T["analysis_specificity_models"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/specificity/<model>/alexandria_all*.json (target_metrics.protocol[key].target_person.R1)",
    "columns": ["model", "kind"] + [lab for _, lab in SPEC_KEYS], "rows": smod,
}

T["analysis_tokens"] = {
    "protocol": "model-free (CLIP BPE tokenizer, start and end tokens included)",
    "source": "docs/specificity_ablation.md (Token lengths)",
    "columns": ["dataset", "longest query (tokens)", "queries over 32 tokens", "queries"],
    "rows": [["Alexandria", 29, 0, 1923], ["TVPReid PRID", 34, 30, 3992], ["TVPReid iLIDS", 25, 0, 2100], ["TVPReid Duke", 39, 134, 16961]],
    "note": "PE-Core's text context is 32 tokens; truncation cuts the tail (accessories, held items, posture, action).",
}

# ------------------------------------------------------------------ temporal
COND = ["single", "repeat8", "ordered8", "shuffled8", "reversed8", "protocol"]
temp_rows, sanity_rows, motion_rows = [], [], []
tol = None
for m in MODELS:
    alex = res("temporal", m, "alexandria_all")
    if not alex:
        continue
    per_ds = [res("temporal", m, ds) for ds, _ in TDS]
    per_ds = [d for d in per_ds if d]
    d_shuf = [r1q(d["results"]["shuffled8"]) - r1q(d["results"]["ordered8"]) for d in per_ds]
    d_rev = [r1q(d["results"]["reversed8"]) - r1q(d["results"]["ordered8"]) for d in per_ds]
    d_frames = [r1q(d["results"]["ordered8"]) - r1q(d["results"]["repeat8"]) for d in per_ds]
    temp_rows.append([LABEL[m][0], kind(m)] + [r1q(alex["results"][c]) for c in COND]
                     + [mean(d_frames), mean(d_shuf), mean(d_rev), len(per_ds)])
    # sanity, over every dataset and pair
    diffs, r1d, equal = [], [], True
    for d in per_ds:
        sa = d["sanity"]
        tol = sa.get("tolerance", tol)
        for v in sa["pairs"].values():
            diffs.append(v["max_abs_feature_diff"])
            r1d += [abs(x) for x in (v.get("r1_delta") or {}).values()]
            equal = equal and v["equal"]
    expected = alex["sanity"]["order_invariant_expected"]
    sanity_rows.append([LABEL[m][0], f"3 pairs x {len(per_ds)} datasets", r(max(diffs), 4) if diffs else None,
                        r(max(r1d), 2) if r1d else None, equal, equal if expected else None, expected])
    for c in ("ordered8", "shuffled8"):
        ms = ((alex.get("motion_split") or {}).get(c) or {}).get("v2_action") or {}
        cell = lambda k: r(ms[k]["query_max"]["tracklet"]["R1"], 1) if isinstance(ms.get(k), dict) else None  # noqa: E731
        motion_rows.append([LABEL[m][0], c, cell("no"), cell("yes"), cell("yes_cue_strong"), cell("yes_cue_partial"), cell("yes_cue_weak")])
_ms0 = (res("temporal", "pe_core_b16", "alexandria_all")["motion_split"]["ordered8"]["v2_action"])
T["analysis_temporal"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/temporal/<model>/<dataset>*.json (results.<condition>.<query set>.query_max.tracklet.R1); "
              "mean changes over every temporal dataset the model has",
    "columns": ["model", "kind"] + [f"Alexandria {c}" for c in COND]
               + ["mean ordered8 - repeat8", "mean shuffled8 - ordered8", "mean reversed8 - ordered8", "datasets"],
    "rows": temp_rows,
    "datasets": [lab for _, lab in TDS],
}
_proto = load(ROOT / "configs/protocol.json")["gallery"]
_tcfg = ACFG["temporal"]
T["analysis_temporal"]["schematic"] = {
    "source": "configs/protocol.json (gallery) and configs/analysis.json (temporal); shuffled order is one illustrative permutation",
    "window": _proto["window"], "stride": _proto["stride"], "max_frames": _proto["max_frames"], "sample_fps": _proto["sample_fps"],
    "clip_frames": _tcfg["clip_frames"], "example_shuffle": [3, 7, 1, 8, 2, 5, 4, 6],
}
T["analysis_frame_budget_cfg"] = {"protocol": "settings", "source": "configs/analysis.json (frame_budget.max_frames)",
                                  "rows": ACFG["frame_budget"]["max_frames"]}
T["analysis_sanity"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/temporal/<model>/<dataset>*.json (sanity), maximum over datasets and pairs",
    "tolerance": tol,
    "columns": ["model", "pairs", "max abs feature diff", "max |R1 change|", "equal", "passed", "order-invariant expected"],
    "rows": sanity_rows,
}
T["analysis_motion_results"] = {
    "protocol": KAGGLE + "; motion rule v1 labels",
    "source": "results_public/analysis/temporal/<model>/alexandria_all*.json (motion_split.<condition>.v2_action.<class>.query_max.tracklet.R1)",
    "n": {k: _ms0[k]["n"] for k in ("no", "yes", "yes_cue_strong", "yes_cue_partial", "yes_cue_weak") if isinstance(_ms0.get(k), dict)},
    "columns": ["model", "condition", "static R1", "dynamic R1", "dynamic, strong cue R1", "dynamic, partial cue R1", "dynamic, weak cue R1"],
    "rows": motion_rows,
    "note": "Alexandria action-only queries. Groups are small, so single-query swings move a cell by several points.",
}

# ------------------------------------------------------------------ frame budget
FB_MODEL = "pe_core_b16_ft"
FB = res("frame_budget", FB_MODEL, "alexandria_all")
FBG = res("frame_budget", FB_MODEL, "groot_combined")
T["analysis_frame_budget"] = {
    "protocol": KAGGLE,
    "source": f"results_public/analysis/frame_budget/{FB_MODEL}/{{alexandria_all,groot_combined}}__a0.50.json "
              "(results.<frames>.<query set>.query_max.<level>.R1; budgets.<frames>.s_per_tracklet, ms_per_frame)",
    "model": FB["label"], "gpu": FB["gpu"],
    "columns": ["max frames per tracklet", "Alex tracklet R1", "Alex person R1", "ms / frame", "s / tracklet", "GroOT combined R1"],
    "rows": [[int(k), r1q(FB["results"][k]), r1q(FB["results"][k], "person"), r(FB["budgets"][k]["ms_per_frame"], 3),
              r(FB["budgets"][k]["s_per_tracklet"], 4), r1q(FBG["results"][k]) if FBG and k in FBG["results"] else None]
             for k in sorted(FB["results"], key=int)],
    "note": "16 frames is the frozen protocol. Timing includes frame decode on the Kaggle T4.",
}
fbm = []
for m in MODELS:
    d = res("frame_budget", m, "alexandria_all")
    if not d:
        continue
    ks = sorted(d["results"], key=int)
    fbm.append([LABEL[m][0], kind(m)] + [r1q(d["results"][k]) for k in ks] + [r(d["budgets"][ks[-1]]["s_per_tracklet"], 4)])
T["analysis_frame_budget_models"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/frame_budget/<model>/alexandria_all*.json",
    "columns": ["model", "kind"] + [f"{k} frames" for k in ACFG["frame_budget"]["max_frames"]] + ["s / tracklet at 16"],
    "rows": fbm,
}

# ------------------------------------------------------------------ frame selection
fsr = []
for m in MODELS:
    d = res("frame_select", m, "alexandria_all")
    if not d:
        continue
    per_ds = [x for x in (res("frame_select", m, ds) for ds, _ in TDS) if x]
    dq = [r1q(x["results"]["quality_8"]) - r1q(x["results"]["uniform_8"]) for x in per_ds]
    dd = [r1q(x["results"]["diverse_8"]) - r1q(x["results"]["uniform_8"]) for x in per_ds]
    fsr.append([LABEL[m][0], kind(m)] + [r1q(d["results"][c]) for c in ("uniform_8", "quality_8", "diverse_8")]
               + [mean(dq), mean(dd), len(per_ds)])
T["analysis_frame_select"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/frame_select/<model>/<dataset>*.json (results.<strategy>_<k>)",
    "columns": ["model", "kind", "Alexandria uniform 8", "Alexandria quality 8", "Alexandria diverse 8",
                "mean quality - uniform", "mean diverse - uniform", "datasets"],
    "rows": fsr,
}

# ------------------------------------------------------------------ native preprocessing
NDS = [("alexandria_all", "Alexandria"), ("groot_combined", "GroOT combined"), ("tvpreid_prid", "PRID")]
nat = []
for m in ACFG["native"]["models"]:
    row, any_ = [LABEL.get(m, (m,))[0]], False
    for ds, _ in NDS:
        d = res("native", m, ds)
        if d:
            any_ = True
            rr = d["results"]
            row += [r1q(rr["protocol"]), r1q(rr["native_fit"]), r1q(rr["native_clip"]) if "native_clip" in rr else None]
        else:
            row += [None, None, None]
    if any_:
        nat.append(row)
T["analysis_native"] = {
    "protocol": KAGGLE,
    "source": "results_public/analysis/native/<model>/<dataset>.json (results.{protocol,native_fit,native_clip})",
    "datasets": [lab for _, lab in NDS],
    "columns": ["model"] + [f"{lab} {c}" for _, lab in NDS for c in ("protocol (letterbox)", "native fit", "native clip")],
    "rows": nat,
}

# ------------------------------------------------------------------ motion rule
ML = list(csv.DictReader(open(ROOT / "data/analysis/action_motion_labels.csv", encoding="utf-8")))
cnt = {}
for x in ML:
    key = (x["dataset"], x["needs_motion"], x["single_frame_cue"])
    cnt[key] = cnt.get(key, 0) + int(x["n_queries"] or 0)


def cc(ds, nm, cue=None):
    return sum(v for (d, n, c), v in cnt.items() if d == ds and n == nm and (cue is None or c == cue))


T["analysis_motion_counts"] = {
    "protocol": "model-free (motion rule v1)",
    "source": "data/analysis/action_motion_labels.csv (n_queries summed by dataset, needs_motion, single_frame_cue)",
    "columns": ["set", "dynamic strong cue", "dynamic partial cue", "dynamic weak cue", "dynamic total", "static", "excluded (unclear)"],
    "rows": [[lab, cc(ds, "yes", "strong"), cc(ds, "yes", "partial"), cc(ds, "yes", "weak"), cc(ds, "yes"), cc(ds, "no"), cc(ds, "unclear")]
             for ds, lab in (("alexandria", "Alexandria v2_action (by action_class)"), ("groot", "GroOT groot:action"))],
    "alexandria_weak_breakdown": [[x["action"], int(x["n_queries"])] for x in ML
                                  if x["dataset"] == "alexandria" and x["needs_motion"] == "yes" and x["single_frame_cue"] == "weak"],
}
WANT = [("alexandria", "walking"), ("groot", "man crossing street"), ("groot", "person pacing on pavement"), ("alexandria", "talking"),
        ("alexandria", "fighting"), ("alexandria", "falling"), ("groot", "a person standing on the street"), ("groot", "a person sitting on a bench"),
        ("alexandria", "phone"), ("alexandria", "drinking"), ("alexandria", "watching fight"), ("groot", "man talking to his cell phone"),
        ("groot", "woman walking on sidewalk while talking on cell phone"), ("groot", "a person on the street")]
idx = {(x["dataset"], x["action"]): x for x in ML}
T["analysis_motion_examples"] = {
    "protocol": "model-free (motion rule v1)",
    "source": "data/analysis/action_motion_labels.csv",
    "columns": ["set", "action phrase", "needs_motion", "single_frame_cue", "reason", "n queries"],
    "rows": [[ds, a, idx[(ds, a)]["needs_motion"], idx[(ds, a)]["single_frame_cue"] or None, idx[(ds, a)]["reason"], int(idx[(ds, a)]["n_queries"])]
             for ds, a in WANT if (ds, a) in idx],
}
_disagree = [x for x in csv.DictReader(open(ROOT / "data/alexandria/caption_slots.csv", encoding="utf-8")) if "action_class" in (x.get("notes") or "")]
T["analysis_motion_counts"]["action_class_disagreements"] = len(_disagree)
T["analysis_motion_counts"]["action_class_disagreements_source"] = "data/alexandria/caption_slots.csv (notes mentioning action_class)"

# ------------------------------------------------------------------ statistics
PS = load(A / "paired_stats/alexandria_all.json")
tab = next(t for t in PS["tables"] if t["level"] == "tracklet")
ptab = next(t for t in PS["tables"] if t["level"] == "person")
def lab(t, k):
    return t["reference_label"] if k == t["reference"] else next((x["label"] for x in t["rows"] if x["model"] == k), k)


srows = [[tab["reference_label"], r(tab["reference_R1"], 2), r(tab["reference_ms_per_frame"], 3), None, None, None, None, None, None, None, None, "reference"]]
for x in tab["rows"]:
    ci = x["ci"]["person"]["R1"]
    srows.append([x["label"], r(x["R1"], 2), r(x["ms_per_frame"], 3), r(x["delta"]["R1"], 1), [r(ci[0], 1), r(ci[1], 1)],
                  f'{x["a_only"]} / {x["ref_only"]}', r(x["p_mcnemar_holm"], 4), r(x["p_signflip_person_holm"], 4),
                  r(x["cohens_h"], 2), r(x["noninferiority"]["lower_one_sided"], 1), x["distinguishable"],
                  "equivalent" if x["noninferiority"]["equivalent"] else ("non-inferior" if x["noninferiority"]["noninferior"] else "not shown")])
half = [(x["ci"]["person"]["R1"][1] - x["ci"]["person"]["R1"][0]) / 2 for x in tab["rows"]]
present = {x["model"] for x in tab["rows"]} | {tab["reference"]}
group = [m for m in MODEL_GROUPS["paper_zero_shot"] if m not in KNOWN_BROKEN]
missing = [m for m in group if m not in present]
T["analysis_stats_alexandria"] = {
    "protocol": "Kaggle zero-shot results under the frozen protocol (origin/kaggle-results); not provisional",
    "source": "results_public/analysis/paired_stats/alexandria_all.json (tables[level=tracklet]); missing models = "
              "shawaf_vlm/models/groups.py MODEL_GROUPS['paper_zero_shot'] minus KNOWN_BROKEN minus the models in that table",
    "generated": PS["generated"],
    "n_queries": tab["n_queries"], "n_models": tab["n_models"],
    "clusters": {k: v.get("n") if isinstance(v, dict) else v for k, v in tab["clusters"].items()},
    "clusters_raw": tab["clusters"],
    "reference": tab["reference_label"], "reference_R1": r(tab["reference_R1"], 2),
    "top_group": [lab(tab, k) for k in tab["top_group"]],
    "top_group_person_level": [lab(ptab, k) for k in ptab["top_group"]],
    "margin": PS["stats_config"]["noninferiority_margin_r1"], "alpha": PS["stats_config"]["alpha"],
    "n_boot": PS["stats_config"]["n_boot"], "n_perm": PS["stats_config"]["n_perm"],
    "ci_halfwidth_range": [r(min(half), 1), r(max(half), 1)],
    "missing_models": missing, "n_missing": len(missing), "n_in_group": len(group), "excluded_broken": sorted(KNOWN_BROKEN),
    "columns": ["model", "R1", "ms/frame (Kaggle)", "dR1 vs reference", "95% CI (person bootstrap)", "model-only / ref-only",
                "McNemar p (Holm)", "sign-flip person p (Holm)", "Cohen's h", "NI lower bound (d=5)", "distinguishable", "NI verdict"],
    "rows": srows,
}
other = []
for f in ("tvpreid_prid", "tvpreid_ilids", "tvpreid_duke", "rstpreid_test"):
    if not (A / f"paired_stats/{f}.json").is_file():
        continue
    d = load(A / f"paired_stats/{f}.json")
    t = d["tables"][0]
    eq = [x["label"] for x in t["rows"] if x["noninferiority"]["equivalent"]]
    best_other = t["rows"][0]
    other.append([t["dataset"], t["n_queries"], (t["clusters"].get("person") or {}).get("n") if isinstance(t["clusters"].get("person"), dict) else None,
                  t["reference_label"], r(t["reference_R1"], 2), [lab(t, k) for k in t["top_group"]], eq,
                  best_other["label"], r(best_other["delta"]["R1"], 1), [r(v, 1) for v in best_other["ci"]["person"]["R1"]]])
T["analysis_stats_other"] = {
    "protocol": "Kaggle zero-shot results under the frozen protocol (origin/kaggle-results); not provisional",
    "source": "results_public/analysis/paired_stats/{tvpreid_prid,tvpreid_ilids,tvpreid_duke,rstpreid_test}.json",
    "columns": ["dataset", "n queries", "person clusters", "reference", "reference R1", "indistinguishable group", "equivalent within d (TOST)",
                "runner-up", "runner-up dR1", "runner-up CI"],
    "rows": other,
}


def wilson(k, n, z=1.959964):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (c - h), 1), round(100 * (c + h), 1)]


def mcnemar(b, c):
    n, k = b + c, min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


T["analysis_stats_example"] = {
    "protocol": "illustrative (made-up 100-query example, not data)",
    "source": "computed in the extraction script: Wilson 95% intervals and exact McNemar p",
    "n": 100, "a_hits": 70, "b_hits": 62, "a_only": 10, "b_only": 2, "both": 60, "neither": 28,
    "a_ci": wilson(70, 100), "b_ci": wilson(62, 100), "p_mcnemar": round(mcnemar(10, 2), 4),
    "rows": [],
}

# ------------------------------------------------------------------ deployment (Kaggle T4, one GPU alone)
DEP = A / "deploy" / "tesla-t4"
DEP_ORDER = ["pe_core_t16", "pe_core_s16", "pe_core_b16", "pe_core_l14", "mobileclip2_b", "siglip2_b16", "siglip2", "irra",
             "internvideo2", "languagebind", "xclip"]
dep_rows, store_rows, search_rows = [], [], []
search_src = None
for m in [m for m in DEP_ORDER if (DEP / f"{m}.json").is_file()]:
    p = DEP / f"{m}.json"
    d = load(p)
    if not d.get("visual", {}).get("throughput"):
        continue
    vis, txt = d["visual"], d["text"]
    best = best_throughput(vis) or {}
    peaks = [x.get("peak_vram_mb") for x in vis.get("throughput", []) if x.get("peak_vram_mb")]
    g5 = next((g for g in d["search"]["gallery_sizes"] if g["n_vectors"] == 100000), None)
    exact = (g5 or {}).get("methods", {}).get("torch_exact", {}).get("latency", {}).get("median_ms")
    tl = txt["latency_b1"]["median_ms"]
    stages = best.get("stages_s") or {}
    dep_rows.append([d["label"], d["model"], r(tl, 2), r(txt["latency_b1"]["p90_ms"], 2), r(tl + exact, 2) if exact else None,
                     r(vis["clip_latency_b1"]["median_ms"], 1), r(vis["clip_latency_b1"]["p90_ms"], 1), best.get("batch"),
                     r(best.get("clips_per_s"), 1), r(best.get("frames_per_s"), 1), r(best.get("tracklets_per_s"), 1),
                     r(best.get("frames_per_s") / d["windowing"]["sample_fps"], 1) if best.get("frames_per_s") else None,
                     r(max(peaks), 0) if peaks else None,
                     [r(stages.get("load"), 3), r(stages.get("forward"), 3), r(stages.get("pool"), 3)] if stages else None])
    st = d["storage"]
    store_rows.append([d["label"], st["dim"], st["windows_per_tracklet"], st["per_window"]["fp32"]["gb_per_1m_tracklets"],
                       st["per_window"]["fp16"]["gb_per_1m_tracklets"], st["per_window"]["int8"]["gb_per_1m_tracklets"],
                       st["pooled"]["fp16"]["gb_per_1m_tracklets"]])
    if search_src is None and m == "pe_core_b16":
        search_src = str(p.relative_to(ROOT)).replace("\\", "/")
        for g in d["search"]["gallery_sizes"]:
            M = g.get("methods", {})

            def cell(k, rec=True):
                x = M.get(k)
                if not x or x.get("status") != "ok":
                    return None
                return [r(x["latency"]["median_ms"], 3), r(x.get("recall_at_10"), 3) if rec else None]
            search_rows.append([g["n_vectors"], g.get("status"), g.get("reason"), cell("torch_exact"), cell("numpy_exact", False),
                                cell("faiss_hnsw"), cell("faiss_hnsw_sq8"), "needs a server",
                                cell("qdrant_local_memory") or "stops at 10,000 by design"])
d0 = load(DEP / "pe_core_b16.json")
T["analysis_deploy"] = {
    "protocol": "Kaggle T4, one GPU alone, fp16",
    "source": "results_public/analysis/deploy/tesla-t4/<model>.json (summarised as in results_public/analysis/deploy/summary.md; "
              "best batch = shawaf_vlm.deploy_bench.best_throughput)",
    "gpu": d0["hardware"]["gpu"], "precision": d0["settings"]["precision"], "frames_source": d0["settings"]["frames_source"],
    "sample_fps": d0["windowing"]["sample_fps"], "windows_per_tracklet": d0["windowing"]["mean_windows_per_tracklet"],
    "cpu_logical": d0["hardware"]["cpu_count_logical"], "online_search_n": 100000,
    "columns": ["model", "key", "text b1 p50 ms", "text b1 p90 ms", "online total @1e5 ms (text p50 + exact GPU search)", "clip b1 p50 ms",
                "clip b1 p90 ms", "best batch (clips)", "clips/s", "frames/s", "tracklets/s", "persons @ 8 fps", "peak VRAM MB",
                "stage split at best batch [load, forward, pool] s"],
    "rows": dep_rows,
}
T["analysis_search"] = {
    "protocol": "Kaggle T4; synthetic clustered vectors at PE-B's dimension, batch-1 query",
    "source": search_src + " (search.gallery_sizes; search cost depends only on dim, measured once)",
    "hnsw": d0["search"]["hnsw"],
    "columns": ["N vectors", "status", "reason", "exact GPU [ms, recall@10]", "exact CPU [ms]", "FAISS HNSW [ms, recall@10]",
                "FAISS HNSW+SQ8 [ms, recall@10]", "Qdrant HNSW (server; not measured)", "Qdrant local, exact brute force [ms, recall@10]"],
    "rows": search_rows,
}
T["analysis_storage"] = {
    "protocol": "arithmetic from the embedding dimension (raw vectors, no index overhead)",
    "source": "results_public/analysis/deploy/tesla-t4/<model>.json (storage)",
    "columns": ["model", "dim", "windows / tracklet", "GB / 1M tracklets fp32", "fp16", "int8", "pooled (1 vector) fp16"],
    "rows": store_rows,
}

# ------------------------------------------------------------------ temporal head (notebook 7)
TH = ROOT / "results_public" / "pe_core_b16_temporal" / "pe_core_b16_temporal_run1"
FTB = ROOT / "results_public" / "pe_core_b16" / "pe_core_b16_20261213" / "finetuned"


def _th_r1(path):
    if not path.is_file():
        return None
    res = load(path)["results"]
    res = res.get("v2") or res.get("default")
    t = res["query_max"]["tracklet"]
    return round(float(t["R1"]), 2)


th_rows = []
for ds, name, kind in [("tvpreid_prid", "PRID", "video, trained domain"), ("tvpreid_ilids", "iLIDS", "video, trained domain"),
                       ("tvpreid_duke", "Duke", "video, trained domain"), ("alexandria_all", "Alexandria", "video, held out"),
                       ("groot_combined", "GroOT combined", "video, held out"), ("rstpreid_test", "RSTPReid", "still images"),
                       ("icfg_pedes_test", "ICFG-PEDES", "still images")]:
    a, b = _th_r1(FTB / f"{ds}__a0.50.json"), _th_r1(TH / "temporal" / f"{ds}__a0.50.json")
    th_rows.append([name, kind, a, b, round(b - a, 2) if a is not None and b is not None else None])
_tt = load(TH / "temporal_training.json") if (TH / "temporal_training.json").is_file() else {}
T["analysis_temporal_head"] = {
    "protocol": "Kaggle T4, frozen protocol, tracklet Rank-1",
    "source": "results_public/pe_core_b16_temporal/pe_core_b16_temporal_run1/ (notebook 7) vs pe_core_b16_20261213/finetuned",
    "columns": ["dataset", "kind", "mean pooling (shipped)", "temporal head", "change"],
    "rows": th_rows,
    "training": {k: _tt.get(k) for k in ("train_windows", "val_r1_mean_pooling", "val_r1_best",
                                         "val_r1_best_frames_shuffled", "best_epoch", "gate")},
    "config": {k: (_tt.get("config") or {}).get(k) for k in ("layers", "heads", "epochs", "lr", "batch")},
}

# ------------------------------------------------------------------ run guide
nb = load(ROOT / "notebooks/analysis_kaggle.ipynb")
ver = next(ln.split('"')[1] for c in nb["cells"] for ln in c["source"] if ln.startswith("EXPECTED_VERSION"))
T["analysis_run"] = {
    "protocol": "run guide",
    "source": "notebooks/README.md, notebooks/analysis_kaggle.ipynb (EXPECTED_VERSION), docs/analysis/README.md; run-time estimates are the author's plan, not measured",
    "version": ver,
    "analysis_time": "about 5 to 8 h, plus about 1 h",
    "rows": [],
}

site = load(SITE)
for k in [k for k in site["tables"] if k.startswith("analysis")]:
    del site["tables"][k]
site["tables"].update(T)
SITE.write_text(json.dumps(site, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", len(T), "analysis tables; missing models:", missing)
print("temporal models:", len(temp_rows), "| frame_select:", len(fsr), "| native:", len(nat), "| deploy:", len(dep_rows))
print("CI half-width range", T["analysis_stats_alexandria"]["ci_halfwidth_range"])
print("stats example", T["analysis_stats_example"])

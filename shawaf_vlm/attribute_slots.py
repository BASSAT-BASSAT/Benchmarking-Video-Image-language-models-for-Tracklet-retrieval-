"""Rule-based person-attribute slots: schema, caption parser and slot matching.

The slot schema is the one hand-extracted for Alexandria in
``data/alexandria/caption_slots.csv``. Every slot value is a short normalised
string; an empty string means the caption does not state it. List columns
(``accessories``, ``held``, ``action``) hold ``;``-separated items.

``parse_caption(text)`` maps a free-text person caption to these slots with
fixed vocabularies and regular expressions only: no model, no network, no
randomness. It is validated against the hand slots by
``scripts/validate_attribute_parser.py``.

Matching (``slot_matches``) has three rules:

- ``strict``: the candidate states the same normalised string (list columns:
  every query item appears verbatim in the candidate's list).
- ``coarse``: each slot is reduced to features (colour family, coarse garment
  type, hair length/style/colour, accessory type, action family, ...). Every
  feature the query states must be stated by the candidate with an overlapping
  value. ``dark grey t-shirt`` matches ``grey graphic t-shirt``.
- ``lenient``: as coarse, but a feature (or a whole slot) the candidate does
  not state counts as compatible.
"""

from __future__ import annotations

import re
from functools import lru_cache
from typing import Iterable

SLOT_COLUMNS: tuple[str, ...] = (
    "age_gender",
    "upper_color", "upper_type", "upper_under",
    "lower_color", "lower_type", "footwear",
    "hair", "face", "build",
    "accessories", "held", "posture",
    "action",
)
LIST_COLUMNS = frozenset({"accessories", "held", "action"})
RULES: tuple[str, ...] = ("strict", "coarse", "lenient")

# --------------------------------------------------------------------------------------
# Vocabularies
# --------------------------------------------------------------------------------------

# colour word -> colour families it is compatible with (coarse rule)
COLOUR_FAMILY: dict[str, frozenset[str]] = {k: frozenset(v) for k, v in {
    "black": {"black"}, "white": {"white"}, "grey": {"grey"}, "silver": {"grey"},
    "charcoal": {"grey", "black"},
    "blue": {"blue"}, "navy": {"blue"}, "turquoise": {"blue", "green"},
    "teal": {"blue", "green"}, "cyan": {"blue"},
    "red": {"red"}, "maroon": {"red"}, "burgundy": {"red"}, "wine": {"red"}, "crimson": {"red"},
    "pink": {"pink"}, "rose": {"pink"}, "mauve": {"pink", "purple"},
    "purple": {"purple"}, "violet": {"purple"}, "lilac": {"purple"},
    "green": {"green"}, "olive": {"green"}, "mint": {"green"}, "lime": {"green", "yellow"},
    "yellow": {"yellow"}, "gold": {"yellow"}, "golden": {"yellow"}, "mustard": {"yellow"},
    "orange": {"orange"},
    "brown": {"brown"}, "tan": {"brown", "beige"}, "camel": {"brown", "beige"},
    "khaki": {"beige", "brown"}, "beige": {"beige"}, "cream": {"beige", "white"},
    "blonde": {"blonde"}, "blond": {"blonde"}, "ginger": {"red"},
    # bare "dark": black, navy or charcoal in practice
    "dark": {"black", "blue", "grey"},
    "light": {"white", "grey", "blue"},
}.items()}
COLOUR_PREFIX = {"light", "dark", "pale", "bright", "deep"}
COLOUR_WORDS = set(COLOUR_FAMILY) | COLOUR_PREFIX
# two-word colours whose first word is not a prefix
COLOUR_COMPOUND = {("navy", "blue"): "navy", ("mint", "green"): "mint green",
                   ("lime", "yellow"): "lime yellow", ("dark", "navy"): "dark navy",
                   ("olive", "green"): "olive"}
HAIR_COLOUR_FAMILY = {"dark": {"black", "brown"}, "black": {"black"}, "brown": {"brown"},
                      "grey": {"grey", "white"}, "white": {"white", "grey"}, "blonde": {"blonde", "yellow"},
                      "blond": {"blonde", "yellow"}, "yellow": {"blonde", "yellow"}, "red": {"red"},
                      "ginger": {"red"}, "light": {"blonde", "brown"}}

# garment head noun (possibly multi-word, after normalisation) -> (part, coarse type)
GARMENTS: dict[str, tuple[str, str]] = {
    "t-shirt": ("upper", "t-shirt"), "jersey": ("upper", "t-shirt"),
    "shirt": ("upper", "shirt"), "shirt-jacket": ("upper", "jacket"), "overshirt": ("upper", "shirt"),
    "blouse": ("upper", "blouse"),
    "top": ("upper", "top"), "tank top": ("upper", "top"), "vest": ("upper", "vest"), "waistcoat": ("upper", "vest"), "gilet": ("upper", "vest"), "camisole": ("upper", "top"),
    "hoodie": ("upper", "hoodie"),
    "sweater": ("upper", "sweater"), "sweatshirt": ("upper", "sweater"), "pullover": ("upper", "sweater"),
    "jumper": ("upper", "sweater"), "cardigan": ("upper", "sweater"),
    "jacket": ("upper", "jacket"), "blazer": ("upper", "jacket"), "windbreaker": ("upper", "jacket"),
    "coat": ("upper", "coat"), "overcoat": ("upper", "coat"), "parka": ("upper", "coat"),
    "raincoat": ("upper", "coat"), "trench coat": ("upper", "coat"),
    "overalls": ("upper", "overalls"), "dungarees": ("upper", "overalls"),
    "dress": ("upper", "dress"), "gown": ("upper", "dress"), "abaya": ("upper", "abaya"),
    "suit": ("upper", "suit"), "uniform": ("upper", "uniform"), "outfit": ("upper", "outfit"),
    "trousers": ("lower", "trousers"), "pants": ("lower", "trousers"), "slacks": ("lower", "trousers"),
    "chinos": ("lower", "trousers"), "jeans": ("lower", "jeans"), "shorts": ("lower", "shorts"),
    "skirt": ("lower", "skirt"), "sweatpants": ("lower", "sweatpants"), "joggers": ("lower", "sweatpants"),
    "leggings": ("lower", "leggings"),
    "shoes": ("foot", "shoes"), "sneakers": ("foot", "sneakers"), "trainers": ("foot", "sneakers"),
    "boots": ("foot", "boots"), "sandals": ("foot", "sandals"), "slippers": ("foot", "sandals"),
    "heels": ("foot", "heels"), "loafers": ("foot", "shoes"),
}
# coarse types not in GARMENTS keys but reachable via modifiers
TYPE_OVERRIDE = {("track", "pants"): "sweatpants", ("sweat", "pants"): "sweatpants",
                 ("sweat", "trousers"): "sweatpants", ("track", "trousers"): "sweatpants"}
FOOTWEAR_TYPES = frozenset({"shoes", "sneakers", "boots", "sandals", "heels"})
# outer-layer rank when two upper garments are listed without over/under
LAYER_RANK = {"coat": 5, "jacket": 4, "hoodie": 3, "sweater": 3, "vest": 3, "shirt": 2, "blouse": 2,
              "dress": 1, "abaya": 6, "suit": 4, "outfit": 0, "uniform": 0, "t-shirt": 1, "top": 1}

TYPE_MODIFIERS = {
    "printed", "graphic", "striped", "floral", "plaid", "flannel", "tie-dye", "leopard-print", "patterned",
    "checked", "denim", "knit", "zip", "button-up", "polo", "cargo", "long-sleeve", "short-sleeve",
    "sleeveless", "long", "short", "wide", "fitted", "oversized", "open", "leather", "sports", "hooded",
    "puffer", "tight", "skinny", "loose", "baggy", "ripped", "mini", "maxi", "suede", "canvas",
    "high-top", "track", "sweat", "running", "formal", "casual", "plain", "light-weight", "thick",
}
MODIFIER_ALIAS = {"stripe": "striped", "stripes": "striped", "knitted": "knit", "zip-up": "zip", "zipped": "zip", "button-down": "button-up",
                  "buttoned": "button-up", "long-sleeved": "long-sleeve", "short-sleeved": "short-sleeve",
                  "checkered": "checked", "wide-leg": "wide", "tight-fitting": "fitted"}

HEADWEAR = {"hijab": "hijab", "headscarf": "hijab", "head scarf": "hijab", "cap": "cap",
            "hat": "hat", "beanie": "hat", "turban": "hijab", "niqab": "hijab"}
BAGS = {"backpack": "backpack", "rucksack": "backpack", "shoulder bag": "bag", "handbag": "bag",
        "hand bag": "bag", "tote bag": "bag", "tote": "bag", "bag": "bag", "purse": "bag",
        "satchel": "bag", "crossbody bag": "bag", "suitcase": "suitcase", "luggage": "suitcase"}
WORN_ACCESSORIES = {"smartwatch": "watch", "watch": "watch", "wristwatch": "watch",
                    "headphones": "headphones", "scarf": "scarf", "necklace": "jewellery",
                    "lanyard": "lanyard"}
HELD_TYPES = {"bottle": "bottle", "cup": "cup", "mug": "cup", "glass": "cup",
              "bowl": "bowl", "plate": "bowl", "laptop": "laptop", "paper": "paper", "papers": "paper",
              "book": "book", "notebook": "book", "folder": "paper", "umbrella": "umbrella",
              "food": "food", "bag of food": "food", "box": "box", "bicycle": "bicycle", "bike": "bicycle",
              "stroller": "stroller", "tablet": "laptop"}

AGE_NORMAL = {"young": "young", "middle-aged": "middle-aged", "middle aged": "middle-aged",
              "older": "older", "old": "older", "elderly": "older"}
GENDER_NOUN = {"man": "man", "woman": "woman", "lady": "woman", "gentleman": "man", "guy": "man",
               "male": "man", "female": "woman", "boy": "young man", "girl": "young woman"}
MALE = {"man", "young man", "middle-aged man", "older man", "boy"}
FEMALE = {"woman", "young woman", "middle-aged woman", "older woman", "girl"}

POSTURES: tuple[tuple[str, str], ...] = (
    (r"standing with (?:her|his|their) hands clasped", "standing with hands clasped"),
    (r"leaning (?:on|against) (?:the|a) wall", "leaning on the wall"),
    (r"(?:arms crossed|crossed arms|arms folded|folded arms)", "arms crossed"),
    (r"\b(?:seated|sitting|sits|sat)\b", "seated"),
    (r"\b(?:running|runs|ran|jogging|jogs)\b", "running"),
    (r"\b(?:walking|walks|walked|walk|strolling|strolls)\b", "walking"),
    (r"\b(?:standing|stands)\b", "standing"),
)
POSTURE_FAMILY = {"seated": "seated", "standing": "standing", "standing with hands clasped": "standing",
                  "leaning on the wall": "standing", "arms crossed": "standing",
                  "walking": "walking", "running": "walking"}

# (regex, normalised action); longer / more specific patterns first, matched spans are masked
ACTIONS: tuple[tuple[str, str], ...] = (
    (r"talking on (?:his|her|their|the|a) (?:mobile |cell )?phone", "talking on the phone"),
    (r"(?:on|making) a (?:phone )?call|\bcalling\b|\bon the phone\b", "talking on the phone"),
    (r"looking at (?:his|her|their|a|the|[a-z]+'s|the [a-z]+'s) (?:mobile |cell )?phone", "looking at a phone"),
    (r"(?:checking|reading|scrolling(?: on)?|staring at) (?:his|her|their|a|the) phone", "using a phone"),
    (r"playing (?:on|with) (?:his|her|their|a|the) phone", "using a phone"),
    (r"\bon (?:his|her|their) (?:mobile |cell )?phone", "using a phone"),
    (r"using (?:his|her|their|a|the) (?:mobile |cell )?phone|\btexting\b", "using a phone"),
    (r"(?:typing|working) on (?:his|her|their|a|the) laptop|using (?:his|her|their|a|the) laptop",
     "using a laptop"),
    (r"reading (?:a sheet of paper|sheets of paper|papers|a paper|the paper|documents|a document|notes)",
     "reading papers"),
    (r"reading (?:a|the|his|her) book", "reading a book"),
    (r"watching (?:the|a) fight", "watching a fight"),
    (r"presenting at (?:the|a) (?:white)?board", "presenting at a whiteboard"),
    (r"teaching at (?:the|a) (?:white)?board", "teaching at a board"),
    (r"looking at (?:herself|himself|themselves) in (?:the|a) mirror|looking in (?:the|a) mirror",
     "looking in the mirror"),
    (r"looking at (?:the|a) painting", "looking at a painting"),
    (r"decorating the wall", "decorating the wall"),
    (r"looking around", "looking around"),
    (r"shaking hands", "shaking hands"),
    (r"eating chips", "eating chips"),
    (r"\b(?:drinking|sipping)\b", "drinking"),
    (r"\beating\b", "eating"),
    (r"\breading\b", "reading"),
    (r"\b(?:fighting|punching|hitting|pushing each other)\b", "fighting"),
    (r"\bgesturing\b", "gesturing"),
    (r"\bdancing\b", "dancing"),
    (r"\b(?:falling|falls|fell)\b", "falling"),
    (r"\bplaying\b", "playing"),
    (r"\blistening\b", "listening"),
    (r"\bpresenting\b", "presenting"),
    (r"\bteaching\b", "teaching"),
    (r"\b(?:talking|chatting|speaking|conversing)\b", "talking"),
    (r"\b(?:riding a (?:bike|bicycle)|cycling)\b", "riding a bike"),
    (r"\bpushing (?:a|an|the|his|her) (?:trolley|cart|stroller|pram|buggy)\b", "pushing a trolley"),
)
ACTION_FAMILY = {
    "talking on the phone": "phone", "looking at a phone": "phone", "using a phone": "phone",
    "using a laptop": "laptop/reading", "reading papers": "laptop/reading", "reading a book": "laptop/reading",
    "reading": "laptop/reading",
    "drinking": "drinking", "eating": "eating", "eating chips": "eating",
    "talking": "talking", "shaking hands": "talking", "gesturing": "talking",
    "fighting": "fighting", "watching a fight": "watching",
    "presenting at a whiteboard": "presenting", "teaching at a board": "presenting",
    "presenting": "presenting", "teaching": "presenting",
    "looking around": "looking", "looking in the mirror": "looking", "looking at a painting": "looking",
}

FACE_WORDS = ((r"\b(?:glasses|spectacles|eyeglasses|sunglasses)\b", "glasses"),
              (r"\b(?:beard|bearded|moustache|mustache|goatee)\b", "beard"),
              (r"\b(?:face mask|mask)\b", "mask"))
BUILD_WORDS = ((r"\b(?:heavy-set|heavyset|heavy set|overweight|chubby|stocky|plump|fat)\b", "heavy-set"),
               (r"\b(?:slim|thin)\s+(?:young\s+|old\s+|older\s+)?(?:man|woman)\b", "slim"))

HAIR_ADJ = {"short", "long", "medium-length", "shoulder-length", "curly", "wavy", "straight", "dark",
            "black", "brown", "blonde", "blond", "grey", "white", "red", "ginger", "yellow", "light",
            "silver", "thin", "thick", "messy", "neat", "spiky"}
HAIR_LENGTH = {"short": "short", "long": "long", "medium-length": "medium", "shoulder-length": "medium"}
HAIR_STYLE = {"curly": {"curly", "wavy"}, "wavy": {"wavy", "curly"}, "straight": {"straight"},
              "ponytail": {"ponytail", "tied"}, "braid": {"braid", "tied"}, "bun": {"bun", "tied"},
              "tied": {"tied", "ponytail", "bun", "braid"}, "clip": {"clip"}, "bald": {"bald"}}

ARTICLES = {"a", "an", "the", "his", "her", "their", "some"}

# --------------------------------------------------------------------------------------
# Text normalisation and tokenising
# --------------------------------------------------------------------------------------

_REPLACE = (
    (r"\bgr[ae]y(ish)?\b", "grey"), (r"\bcolou?red\b", ""), (r"\bt[\s-]?shirts?\b", "t-shirt"),
    (r"\btees?\b", "t-shirt"), (r"\bnavy[\s-]blue\b", "navy"), (r"\bsneaker\b", "sneakers"),
    (r"\bhoody\b", "hoodie"), (r"\bhooded sweatshirt\b", "hoodie"), (r"\bzip[\s-]up\b", "zip"),
    (r"\bbutton[\s-]up\b", "button-up"), (r"\bbutton[\s-]down\b", "button-up"),
    (r"\blong[\s-]sleeved?\b", "long-sleeve"), (r"\bshort[\s-]sleeved?\b", "short-sleeve"),
    (r"\btie[\s-]dye\b", "tie-dye"), (r"\bheavy[\s-]set\b", "heavy-set"),
    (r"\bmiddle[\s-]aged\b", "middle-aged"), (r"\ball[\s-](\w+) outfit\b", r"all-\1 outfit"),
    (r"\bblack-and-white\b", "black and white"), (r"\bspectacles\b", "glasses"),
    (r"\btrouser\b", "trousers"), (r"\bjean\b", "jeans"), (r"\bboot\b", "boots"), (r"\bshoe\b", "shoes"),
    (r"\bsweat pants\b", "sweatpants"), (r"\btrack pants\b", "sweatpants"),
    (r"\bhand bag\b", "handbag"), (r"\bcross-?body bag\b", "shoulder bag"),
    (r"\bpony tail\b", "ponytail"), (r"\bshoulder[\s-]length\b", "shoulder-length"),
    (r"\bmedium[\s-]length\b", "medium-length"), (r"\bbraids\b", "braid"), (r"\bplaits?\b", "braid"),
    (r"\bmobile phone\b", "phone"), (r"\bcell ?phone\b", "phone"), (r"\bsmartphone\b", "phone"),
)


def normalise_text(text: str) -> str:
    """Lowercase, unify spellings (gray -> grey, tee -> t-shirt, ...) and spacing."""

    t = " " + (text or "").lower().replace("’", "'") + " "
    for pat, rep in _REPLACE:
        t = re.sub(pat, rep, t)
    return re.sub(r"\s+", " ", t).strip()


@lru_cache(maxsize=None)
def normalise_value(value: str) -> str:
    """Normalise one stored slot value the same way (used for strict matching)."""

    v = normalise_text(value)
    return ";".join(p.strip() for p in v.split(";") if p.strip()) if ";" in v else v


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+(?:[-'][a-z0-9]+)*|[.,;:!?]", text)


def items(value: str) -> list[str]:
    return [v.strip() for v in (value or "").split(";") if v.strip()]


# --------------------------------------------------------------------------------------
# Noun-phrase helpers
# --------------------------------------------------------------------------------------

def _match_heads(tokens: list[str], vocab: Iterable[str]) -> list[tuple[int, int, str]]:
    """All (start, end, head) occurrences of vocabulary phrases, longest match first, no overlaps."""

    phrases = sorted({tuple(v.split()) for v in vocab}, key=len, reverse=True)
    taken = [False] * len(tokens)
    found = []
    for ph in phrases:
        n = len(ph)
        for i in range(len(tokens) - n + 1):
            if tuple(tokens[i:i + n]) == ph and not any(taken[i:i + n]):
                found.append((i, i + n, " ".join(ph)))
                for k in range(i, i + n):
                    taken[k] = True
    return sorted(found)


def _left_modifiers(tokens: list[str], start: int, allow: set[str]) -> tuple[int, list[str]]:
    """Walk left from ``start`` over colour words / allowed modifiers.

    ``and`` and ``,`` are crossed only between two colour words ("black and white").
    Returns (first index of the phrase, modifiers in reading order).
    """

    i = start - 1
    mods: list[str] = []
    while i >= 0:
        tok = MODIFIER_ALIAS.get(tokens[i], tokens[i])
        if tok in COLOUR_WORDS or tok in allow:
            mods.append(tok)
            i -= 1
            continue
        if tok in {"and", ","} and mods and mods[-1] in COLOUR_WORDS and i > 0 \
                and tokens[i - 1] in COLOUR_WORDS:
            mods.append("and")
            i -= 1
            continue
        if tok == "matching":
            i -= 1
            continue
        break
    return i + 1, list(reversed(mods))


def _split_colour(mods: list[str]) -> tuple[str, list[str]]:
    """Separate colour words from type modifiers; returns (colour phrase, other modifiers)."""

    colour_parts: list[str] = []
    other: list[str] = []
    k = 0
    while k < len(mods):
        m = mods[k]
        if m in COLOUR_WORDS or (m == "and" and colour_parts):
            # merge two-word colours ("light blue", "navy blue", "mint green")
            if k + 1 < len(mods) and (m, mods[k + 1]) in COLOUR_COMPOUND:
                colour_parts.append(COLOUR_COMPOUND[(m, mods[k + 1])])
                k += 2
                continue
            if m in COLOUR_PREFIX and k + 1 < len(mods) and mods[k + 1] in COLOUR_FAMILY \
                    and mods[k + 1] not in COLOUR_PREFIX:
                colour_parts.append(f"{m} {mods[k + 1]}")
                k += 2
                continue
            colour_parts.append(m)
        else:
            other.append(m)
        k += 1
    while colour_parts and colour_parts[-1] == "and":
        colour_parts.pop()
    # "light" or "dark" left alone before a non-colour word stays a colour ("dark jeans")
    return " ".join(colour_parts), other


def _phrase(colour: str, mods: list[str], head: str) -> str:
    return " ".join(x for x in (colour, " ".join(mods), head) if x)


# --------------------------------------------------------------------------------------
# Parser
# --------------------------------------------------------------------------------------

_CARRY_VERBS = {"holding", "carrying", "holds", "carries", "held", "carried", "clutching"}
_CARRY_AFTER = re.compile(r"^(?:and (?:a|an|the|his|her) (?:[a-z-]+ ){0,2}?[a-z-]+ )?"
                          r"(?:in (?:his|her|their|one) (?:left |right )?hands?|hanging (?:from|over|on) (?:his|her|their) "
                          r"(?:arm|shoulder)|over (?:his|her|their) arm|on (?:his|her|their) arm)\b")


def _carried(tokens: list[str], start: int, end: int) -> bool:
    j = start - 1
    while j >= 0 and tokens[j] in ARTICLES | {"pair", "of"}:
        j -= 1
    if j >= 0 and tokens[j] in _CARRY_VERBS:
        return True
    if j >= 1 and tokens[j] == "and" and tokens[j - 1] in _CARRY_VERBS:
        return True
    after = " ".join(tokens[end:end + 10])
    return bool(_CARRY_AFTER.match(after))


def _age_gender(t: str) -> str:
    m = re.search(r"\b(?:(young|middle-aged|older|old|elderly)\s+)?(man|woman|lady|gentleman|guy|male|female|boy|girl)\b",
                  t)
    if m:
        noun = GENDER_NOUN[m.group(2)]
        if m.group(1) and " " not in noun:
            return f"{AGE_NORMAL[m.group(1)]} {noun}"
        return noun
    if re.search(r"\b(?:he|his|him)\b", t):
        return "man"
    if re.search(r"\b(?:she|her|hers)\b", t):
        return "woman"
    return ""


def _hair_order(adj: list[str]) -> str:
    """Canonical adjective order: length, texture, colour ('short and black' -> 'short black')."""

    def key(w: str) -> int:
        if w in HAIR_LENGTH:
            return 0
        if w in {"curly", "wavy", "straight", "thin", "thick", "messy", "neat", "spiky"}:
            return 1
        return 2

    seen: list[str] = []
    for w in adj:
        if w not in seen:
            seen.append(w)
    return " ".join(sorted(seen, key=key))


def _hair(t: str, tokens: list[str]) -> str:
    heads = [h for h in _match_heads(tokens, HEADWEAR)
             if not _carried(tokens, _left_modifiers(tokens, h[0], {"patterned", "printed", "floral", "striped",
                                                                    "baseball"})[0], h[1])
             and not (h[0] and tokens[h[0] - 1] == "of") and not (h[1] < len(tokens) and tokens[h[1]] == "of")]
    if heads:
        s, e, head = heads[0]
        _, mods = _left_modifiers(tokens, s, {"patterned", "printed", "floral", "striped", "baseball"})
        colour, other = _split_colour(mods)
        pattern = "patterned " if {"patterned", "printed", "floral"} & set(other) else ""
        noun = "hijab" if HEADWEAR[head] == "hijab" else head
        if head == "cap" and "baseball" in other:
            noun = "baseball cap"
        return f"{pattern}{colour + ' ' if colour else ''}{noun}"
    if re.search(r"\bbald\b|\bhas no hair\b|\bwithout hair\b", t):
        return "bald"
    base = ""
    # "his (short) hair is (also) black" -> short black hair
    m = re.search(r"\b((?:(?:%s) )*)hair (?:is|are) (?:also |quite |very )?((?:(?:%s)(?: and |, | )?)+)"
                  % ("|".join(sorted(HAIR_ADJ)), "|".join(sorted(HAIR_ADJ))), t)
    if m:
        words = re.findall(r"[a-z-]+", m.group(1) + " " + m.group(2))
        base = _hair_order([w for w in words if w in HAIR_ADJ]) + " hair"
    for i, tok in enumerate(tokens):
        if base:
            break
        if tok != "hair" or (i + 1 < len(tokens) and tokens[i + 1] in {"clip", "tied", "band"}):
            continue
        j = i - 1
        adj: list[str] = []
        while j >= 0 and (tokens[j] in HAIR_ADJ or tokens[j] in {"and", ","}):
            if tokens[j] in HAIR_ADJ:
                adj.append(tokens[j])
            j -= 1
        if adj:
            base = _hair_order(list(reversed(adj))) + " hair"
    style = ""
    m = re.search(r"\b(long |short )?(ponytail|braid|bun)\b", t)
    if m:
        style = (m.group(1) or "") + m.group(2)
    elif re.search(r"\bhair (?:is )?tied(?: back| up)?\b|\btied(?:-back| back| up)? hair\b", t):
        style = "hair tied back"
    elif re.search(r"\bhair ?clip\b", t):
        style = "hair clip"
    if base and style:
        return f"{base} in a {style}" if style in {"ponytail", "braid", "bun"} else f"{base} {style.replace('hair ', '')}"
    return base or style


def _face(t: str) -> str:
    found = []
    for pat, label in FACE_WORDS:
        if re.search(pat, t) and label not in found:
            found.append(label)
    return "+".join(found)


def _build(t: str) -> str:
    for pat, label in BUILD_WORDS:
        if re.search(pat, t):
            return label
    return ""


def _posture(t: str) -> str:
    for pat, label in POSTURES:
        if re.search(pat, t):
            return label
    return ""


def _actions(t: str) -> str:
    work = t
    hits: list[tuple[int, str]] = []
    for pat, label in ACTIONS:
        for m in re.finditer(pat, work):
            hits.append((m.start(), label))
            work = work[:m.start()] + "#" * (m.end() - m.start()) + work[m.end():]
    out: list[str] = []
    for _, label in sorted(hits):
        if label not in out:
            out.append(label)
    # "eating chips" implies eating; keep the specific one
    if "eating chips" in out and "eating" in out:
        out.remove("eating")
    return ";".join(out)


def _objects(t: str, tokens: list[str], garment_held: list[str]) -> tuple[str, str]:
    """Accessories (bags, watches, laptop 'with a laptop') and held objects."""

    acc: list[tuple[int, str]] = []
    held: list[tuple[int, str]] = []
    allow = {"leather", "small", "large", "big", "shoulder", "tote", "patterned", "sports", "plastic",
             "water", "paper", "coffee"}
    for s, e, head in _match_heads(tokens, list(BAGS) + list(WORN_ACCESSORIES)):
        if head == "bag" and e < len(tokens) and tokens[e] == "of":
            continue  # "a bag of food" -> held below
        _, mods = _left_modifiers(tokens, s, {"leather", "small", "large", "big", "sports", "patterned"})
        colour, other = _split_colour(mods)
        acc.append((s, _phrase(colour, [m for m in other if m in {"leather", "sports"}], head)))
    for s, e, head in _match_heads(tokens, HELD_TYPES):
        if head in {"glass"} and (e < len(tokens) and tokens[e] in {"wall", "door"}):
            continue
        prev = tokens[s - 1] if s else ""
        _, mods = _left_modifiers(tokens, s, allow - {"shoulder", "tote"})
        colour, other = _split_colour(mods)
        name = _phrase(colour, [m for m in other if m in {"water", "coffee", "plastic"} and head != "bottle"], head)
        lo = max(0, s - 10)
        for k in range(s - 1, lo - 1, -1):
            if tokens[k] in {".", ";", "!", "?"}:
                lo = k + 1
                break
        ctx_before = " ".join(tokens[lo:s])
        if head == "laptop":
            if re.search(r"\b(?:holding|carrying)\b(?:\s+(?:a|an|the|his|her))?\s*$", ctx_before):
                held.append((s, name))
            elif prev in {"a", "an"} and s >= 2 and tokens[s - 2] == "with":
                acc.append((s, name))
            continue
        if head in {"paper", "papers", "book", "notebook"} and re.search(r"\breading\b", ctx_before):
            continue
        if head == "bowl" or head == "plate":
            held.append((s, name))
            continue
        if head in {"bicycle", "bike"} and re.search(r"\briding\b", ctx_before):
            continue
        small_carry = head in {"bottle", "cup", "mug", "glass", "umbrella", "paper", "papers", "food", "box"}
        if re.search(r"\b(?:holding|carrying|holds|carries|from)\b", ctx_before) or _carried(tokens, s, e) \
                or (small_carry and prev in {"a", "an"} and s >= 2 and tokens[s - 2] == "with") \
                or (small_carry and s >= 3 and tokens[s - 3] == "with" and tokens[s - 2] in {"a", "an"}):
            held.append((s, name))
    for s, name in [(i, g) for i, g in enumerate(garment_held)]:
        held.append((10_000 + s, name))
    acc_items = []
    for _, a in sorted(acc):
        if a not in acc_items:
            acc_items.append(a)
    held_items = []
    for _, h in sorted(held):
        if h not in held_items:
            held_items.append(h)
    return ";".join(acc_items), ";".join(held_items)


def parse_caption(text: str) -> dict[str, str]:
    """Map a free-text person caption to the slot schema (all ``SLOT_COLUMNS``; '' = unstated)."""

    t = normalise_text(text)
    tokens = tokenize(t)
    slots = {c: "" for c in SLOT_COLUMNS}
    slots["age_gender"] = _age_gender(t)

    garment_heads = [h for h in _match_heads(tokens, GARMENTS)]
    worn: list[tuple[int, int, str, str, str]] = []  # (start, end, part, colour, type)
    held_garments: list[str] = []
    for s, e, head in garment_heads:
        if e < len(tokens) and tokens[e] in {"pocket", "pockets", "sleeve", "sleeves", "collar", "hood",
                                             "zipper", "button", "buttons"}:
            continue  # "hands in his coat pockets" is not a garment mention
        part, _ = GARMENTS[head]
        first, mods = _left_modifiers(tokens, s, TYPE_MODIFIERS)
        colour, other = _split_colour(mods)
        if head == "outfit":
            m = re.match(r"all-(\w+)", tokens[s - 1]) if s else None
            if m:
                colour = m.group(1)
            if not colour:
                continue  # "completes his outfit with ..." is not a garment
        type_str = _phrase("", other, head)
        if _carried(tokens, first, e):
            held_garments.append(_phrase(colour, [], head))
            continue
        # a later, uncoloured reference to a garment already listed ("the pockets of his coat",
        # "the hat of his jacket", "taking off his coat") is not a second garment
        prev_tok = tokens[first - 1] if first else ""
        if not colour and (prev_tok in {"his", "her", "their", "of"}
                           or any(w[4].split()[-1] == head for w in worn)):
            continue
        worn.append((first, e, part, colour, type_str))

    # predicate colours: "his trousers are blue", "shoes are brown"
    for m in re.finditer(r"\b(t-shirt|shirt|coat|jacket|trousers|pants|jeans|shoes|skirt|shorts|boots)\s+(?:is|are)\s+"
                         r"((?:(?:light|dark|pale|bright) )?[a-z]+)\b", t):
        head, col = m.group(1), m.group(2)
        if col.split()[-1] not in COLOUR_FAMILY:
            continue
        for k, w in enumerate(worn):
            if w[4].split()[-1] == head and not w[3]:
                worn[k] = (w[0], w[1], w[2], col, w[4])
                break
        else:
            worn.append((m.start(), m.start(), GARMENTS[head][0], col, head))

    uppers = [w for w in worn if w[2] == "upper"]
    if uppers:
        outer, under = uppers[0], None
        if len(uppers) > 1:
            a, b = uppers[0], uppers[1]
            between = tokens[a[1]:b[0]]
            if between[:1] == ["over"]:
                outer, under = a, b
            elif between[:1] == ["under"]:
                outer, under = b, a
            else:
                rank = lambda w: LAYER_RANK.get(GARMENTS[w[4].split()[-1]][1], 1)
                outer, under = (b, a) if rank(b) > rank(a) else (a, b)
        slots["upper_color"], slots["upper_type"] = outer[3], outer[4]
        if under is not None:
            slots["upper_under"] = _phrase(under[3], [], under[4])
    lowers = [w for w in worn if w[2] == "lower"]
    if lowers:
        slots["lower_color"], slots["lower_type"] = lowers[0][3], lowers[0][4]
        # "a sleek black coat and trousers" -> the colour is shared (coat/jacket/suit + trousers
        # only: "a yellow blouse and jeans" does not mean yellow jeans)
        if not slots["lower_color"] and GARMENTS[lowers[0][4].split()[-1]][1] == "trousers":
            lo = lowers[0][0]
            for w in uppers:
                if w[3] and lo >= 2 and w[1] == lo - 1 and tokens[lo - 1] == "and" \
                        and GARMENTS[w[4].split()[-1]][1] in {"coat", "jacket", "suit"}:
                    slots["lower_color"] = w[3]
                    break
        # "a black jacket and matching pants" -> black pants
        if not slots["lower_color"] and slots["upper_color"] and \
                re.search(r"\bmatching (?:%s)\b" % lowers[0][4].split()[-1], t):
            slots["lower_color"] = slots["upper_color"]
    feet = [w for w in worn if w[2] == "foot"]
    if feet:
        slots["footwear"] = _phrase(feet[0][3], [], feet[0][4])

    slots["hair"] = _hair(t, tokens)
    slots["face"] = _face(t)
    slots["build"] = _build(t)
    slots["accessories"], slots["held"] = _objects(t, tokens, held_garments)
    slots["posture"] = _posture(t)
    slots["action"] = _actions(t)
    return slots


def merge_slots(records: list[dict[str, str]]) -> dict[str, list[str]]:
    """Merge several captions of one gallery item: per column, the distinct non-empty values.

    Scalar columns keep each caption's value as an alternative (a query slot matches if it
    matches any alternative); list columns are the union of the items.
    """

    out: dict[str, list[str]] = {}
    for col in SLOT_COLUMNS:
        vals: list[str] = []
        for r in records:
            v = (r.get(col) or "").strip()
            if not v:
                continue
            parts = items(v) if col in LIST_COLUMNS else [v]
            for p in parts:
                if p not in vals:
                    vals.append(p)
        out[col] = vals
    return out


# --------------------------------------------------------------------------------------
# Coarse features and matching
# --------------------------------------------------------------------------------------

Features = dict[str, frozenset[str]]


def colour_families(colour: str) -> frozenset[str]:
    """'dark grey' -> {grey}; 'black and white' -> {black, white}; 'dark' -> {black, blue, grey}."""

    fams: set[str] = set()
    for part in re.split(r"\s+and\s+|\s*,\s*|/", normalise_text(colour)):
        words = part.split()
        if not words:
            continue
        if part in COLOUR_FAMILY:
            fams |= COLOUR_FAMILY[part]
            continue
        core = [w for w in words if w in COLOUR_FAMILY and w not in COLOUR_PREFIX]
        if core:
            fams |= COLOUR_FAMILY[core[-1]]
        elif words[-1] in COLOUR_FAMILY:
            fams |= COLOUR_FAMILY[words[-1]]
    return frozenset(fams)


def coarse_garment_type(type_str: str) -> str:
    """'graphic t-shirt' -> 't-shirt'; 'wide trousers' -> 'trousers'; 'cargo pants' -> 'trousers'."""

    words = normalise_text(type_str).split()
    if not words:
        return ""
    for n in (2, 1):
        if len(words) >= n:
            tail = " ".join(words[-n:])
            if tuple(words[-n:]) in TYPE_OVERRIDE:
                return TYPE_OVERRIDE[tuple(words[-n:])]
            if tail in GARMENTS:
                return GARMENTS[tail][1]
    # "t-shirt with a red logo": first garment word
    for w in words:
        if w in GARMENTS:
            return GARMENTS[w][1]
    return words[-1]


def _split_garment_phrase(value: str) -> tuple[str, str]:
    """'black long-sleeve shirt' -> ('black', 'long-sleeve shirt')."""

    toks = tokenize(normalise_text(value))
    for i, tok in enumerate(toks):
        if tok in GARMENTS or " ".join(toks[i:i + 2]) in GARMENTS:
            _, mods = _left_modifiers(toks, i, TYPE_MODIFIERS)
            colour, _ = _split_colour(mods)
            return colour, " ".join(t for t in toks if t not in colour.split())
    colour, other = _split_colour(toks)
    return colour, " ".join(other)


def _object_features(item: str, kind: dict[str, str]) -> Features:
    toks = tokenize(normalise_text(item))
    heads = _match_heads(toks, kind)
    f: Features = {}
    if heads:
        s, _, head = heads[-1]
        f["type"] = frozenset({kind[head]})
        _, mods = _left_modifiers(toks, s, {"leather", "small", "large", "big", "sports", "patterned",
                                            "shoulder", "tote", "water", "coffee", "plastic"})
        colour, _ = _split_colour(mods)
    else:
        colour, other = _split_colour(toks)
        if other:
            f["type"] = frozenset({other[-1]})
    fams = colour_families(colour) if colour else frozenset()
    if fams:
        f["colour"] = fams
    return f


def _hair_features(value: str) -> Features:
    v = normalise_text(value)
    toks = tokenize(v)
    f: dict[str, set[str]] = {}
    heads = _match_heads(toks, HEADWEAR)
    if heads:
        s, _, head = heads[0]
        f["headwear"] = {HEADWEAR[head]}
        colour, _ = _split_colour([t for t in toks[:s] if t in COLOUR_WORDS])
        if colour:
            f["headwear_colour"] = set(colour_families(colour))
        return {k: frozenset(x) for k, x in f.items()}
    for tok in toks:
        if tok in HAIR_LENGTH:
            f.setdefault("length", set()).add(HAIR_LENGTH[tok])
        if tok in HAIR_COLOUR_FAMILY:
            f.setdefault("hair_colour", set()).update(HAIR_COLOUR_FAMILY[tok])
        if tok in HAIR_STYLE:
            f.setdefault("style", set()).update(HAIR_STYLE[tok])
        if tok == "tied":
            f.setdefault("style", set()).update(HAIR_STYLE["tied"])
    if "ponytail" in toks and "long" in toks:
        f.pop("length", None)  # "long ponytail" says little about hair length vs "long hair"
    return {k: frozenset(x) for k, x in f.items()}


@lru_cache(maxsize=None)
def coarse_features(col: str, value: str) -> Features | list[Features]:
    """Coarse feature dict of one slot value (a list of feature dicts for list columns)."""

    value = (value or "").strip()
    if col in LIST_COLUMNS:
        return [coarse_features_item(col, it) for it in items(value)]
    if not value:
        return {}
    if col == "age_gender":
        v = normalise_text(value)
        f: Features = {}
        if v in MALE or v.endswith(" man"):
            f["gender"] = frozenset({"m"})
        elif v in FEMALE or v.endswith(" woman"):
            f["gender"] = frozenset({"f"})
        age = v.split()[0] if len(v.split()) > 1 else ""
        if v in {"boy", "girl"}:
            age = "young"
        if age:
            f["age"] = frozenset({AGE_NORMAL.get(age, age)})
        return f
    if col in {"upper_color", "lower_color"}:
        fams = colour_families(value)
        return {"colour": fams} if fams else {}
    if col in {"upper_type", "lower_type"}:
        return {"type": frozenset({coarse_garment_type(value)})}
    if col in {"upper_under", "footwear"}:
        colour, type_str = _split_garment_phrase(value)
        f = {}
        ct = coarse_garment_type(type_str)
        if ct:
            f["type"] = FOOTWEAR_TYPES if (col == "footwear" and ct == "shoes") else frozenset({ct})
        fams = colour_families(colour) if colour else frozenset()
        if fams:
            f["colour"] = fams
        return f
    if col == "hair":
        return _hair_features(value)
    if col == "face":
        return {p: frozenset({"yes"}) for p in value.split("+") if p}
    if col == "build":
        return {"build": frozenset({value})}
    if col == "posture":
        return {"posture": frozenset({POSTURE_FAMILY.get(value, value)})}
    raise KeyError(col)


@lru_cache(maxsize=None)
def coarse_features_item(col: str, item: str) -> Features:
    if col == "action":
        return {"type": frozenset({ACTION_FAMILY.get(item, item)})}
    if col == "accessories":
        return _object_features(item, {**BAGS, **WORN_ACCESSORIES, "laptop": "laptop"})
    return _object_features(item, {**HELD_TYPES, **{k: GARMENTS[k][1] for k in GARMENTS}})


OPTIONAL_FEATURES = frozenset({"age"})  # unstated age is compatible with any age even under 'coarse'


def features_match(q: Features, c: Features, lenient: bool) -> bool:
    for name, qv in q.items():
        cv = c.get(name)
        if cv is None:
            if lenient or name in OPTIONAL_FEATURES:
                continue
            return False
        if not (qv & cv):
            return False
    return True


def slot_matches(col: str, query_value: str, cand_values: list[str], rule: str) -> bool:
    """Is a candidate compatible with the query on one column?

    ``cand_values`` are the candidate's non-empty alternatives for this column (one for a
    hand-annotated tracklet, one per caption for a merged gallery item; for list columns the
    union of items). An empty query value is always compatible.
    """

    if rule not in RULES:
        raise ValueError(f"unknown rule {rule!r}")
    q = (query_value or "").strip()
    if not q:
        return True
    cands = [c for c in cand_values if c and c.strip()]
    if col in LIST_COLUMNS:
        cand_items = [i for c in cands for i in items(c)]
        if not cand_items:
            return rule == "lenient"
        if rule == "strict":
            norm = {normalise_value(i) for i in cand_items}
            return all(normalise_value(i) in norm for i in items(q))
        cf = [coarse_features_item(col, i) for i in cand_items]
        return all(any(features_match(coarse_features_item(col, qi), c, rule == "lenient") for c in cf)
                   for qi in items(q))
    if not cands:
        if rule == "lenient":
            return True
        if rule == "coarse" and col == "age_gender":
            return False
        return False
    if rule == "strict":
        nq = normalise_value(q)
        return any(normalise_value(c) == nq for c in cands)
    qf = coarse_features(col, q)
    return any(features_match(qf, coarse_features(col, c), rule == "lenient") for c in cands)


def coarse_equal(col: str, a: str, b: str) -> bool:
    """Mutual coarse match (used to score parser agreement); both empty counts as equal."""

    a, b = (a or "").strip(), (b or "").strip()
    if not a or not b:
        return not a and not b
    return slot_matches(col, a, [b], "coarse") and slot_matches(col, b, [a], "coarse")

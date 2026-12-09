"""Turn action labels (AVA, HICO-DET) into short person-search captions.

The appearance datasets (RSTPReid, CUHK-PEDES, ...) almost never describe what
a person is doing, while the target queries are mostly "<appearance> is
<action>" ("a boy in a green jacket is drinking"). These helpers give action
crops captions in that style, plus a ``signature`` used as the positive group:
two crops with the same signature are described by the same caption, so the
loss must treat them as positives, not in-batch negatives.
"""

from __future__ import annotations

import random

# ---------------------------------------------------------------- AVA (80 atomic actions)
# Pose labels are mutually exclusive in AVA; one per box.
AVA_POSE = {
    "stand": "standing",
    "sit": "sitting",
    "walk": "walking",
    "run/jog": "running",
    "lie/sleep": "lying down",
    "bend/bow (at the waist)": "bending over",
    "crouch/kneel": "crouching",
    "dance": "dancing",
    "get up": "getting up",
    "fall down": "falling down",
    "jump/leap": "jumping",
    "martial art": "doing martial arts",
    "climb (e.g., a mountain)": "climbing",
    "crawl": "crawling",
    "swim": "swimming",
}
AVA_ACTION = {
    "talk to (e.g., self, a person, a group)": "talking to someone",
    "listen to (a person)": "listening to someone",
    "watch (a person)": "watching someone",
    "answer phone": "talking on the phone",
    "text on/look at a cellphone": "looking at a phone",
    "drink": "drinking",
    "eat": "eating",
    "read": "reading",
    "write": "writing",
    "work on a computer": "using a laptop",
    "smoke": "smoking",
    "fight/hit (a person)": "fighting",
    "kick (a person)": "kicking someone",
    "push (another person)": "pushing someone",
    "grab (a person)": "grabbing someone",
    "hug (a person)": "hugging someone",
    "kiss (a person)": "kissing someone",
    "hand shake": "shaking hands",
    "hand clap": "clapping",
    "hand wave": "waving",
    "sing to (e.g., self, a person, a group)": "singing",
    "play musical instrument": "playing an instrument",
    "watch (e.g., TV)": "watching TV",
    "listen (e.g., to music)": "listening to music",
    "carry/hold (an object)": "holding something",
    "give/serve (an object) to (a person)": "handing something to someone",
    "take (an object) from (a person)": "taking something from someone",
    "point to (an object)": "pointing",
    "take a photo": "taking a photo",
    "ride (e.g., a bike, a car, a horse)": "riding",
    "drive (e.g., a car, a truck)": "driving",
    "open (e.g., a window, a car door)": "opening something",
    "close (e.g., a door, a box)": "closing something",
    "throw": "throwing something",
    "dress/put on clothing": "putting on clothes",
    "play with kids": "playing with kids",
    "play with pets": "playing with a pet",
    "cook": "cooking",
    "play board game": "playing a board game",
}
# Labels the retrieval targets care about most (Alexandria classes and neighbours).
AVA_TARGET = {
    "talk to (e.g., self, a person, a group)", "listen to (a person)", "answer phone",
    "text on/look at a cellphone", "drink", "eat", "read", "write", "work on a computer", "smoke",
    "fight/hit (a person)", "kick (a person)", "push (another person)", "grab (a person)", "martial art",
    "hug (a person)", "hand shake", "hand clap", "hand wave", "dance", "fall down", "run/jog",
    "sing to (e.g., self, a person, a group)", "play musical instrument", "watch (e.g., TV)", "kiss (a person)",
}
# Too vague to say alone; mentioned only next to something more specific.
AVA_WEAK = {"watch (a person)", "carry/hold (an object)", "touch (an object)"}


def _join(parts: list[str]) -> str:
    if len(parts) <= 1:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def ava_phrases(labels: list[str]) -> tuple[str | None, list[str]]:
    pose = next((AVA_POSE[x] for x in labels if x in AVA_POSE), None)
    acts = [AVA_ACTION[x] for x in labels if x in AVA_ACTION]
    strong = [AVA_ACTION[x] for x in labels if x in AVA_ACTION and x not in AVA_WEAK]
    if strong:
        acts = strong + [a for a in acts if a not in strong][:1]
    return pose, acts[:3]


def ava_signature(labels: list[str]) -> str:
    pose, acts = ava_phrases(labels)
    return "|".join(([pose] if pose else []) + sorted(acts))


def ava_captions(labels: list[str], rng: random.Random, n: int = 3) -> list[str]:
    """``["sit", "talk to ..."]`` -> ``["a person sitting and talking to someone", ...]``."""

    pose, acts = ava_phrases(labels)
    return _compose(pose, acts, rng, n)


def _compose(pose: str | None, acts: list[str], rng: random.Random, n: int) -> list[str]:
    """Three phrasings: "a person sitting, talking to someone and drinking", ..."""

    subject = ["a person", "someone", "the person"]
    parts = ([pose] if pose else []) + acts
    if not parts:
        return []
    templates = [
        lambda s: f"{s} {_join(parts)}",
        lambda s: f"{s} who is {_join(parts)}",
    ]
    if pose and acts:
        templates.insert(1, lambda s: f"{s} is {_join(acts)} while {pose}")
    else:
        templates.insert(1, lambda s: f"{s} is {_join(parts)}")
    return [t(rng.choice(subject)) for t in templates[:n]]


# ---------------------------------------------------------------- HICO-DET (verb + object)
HICO_VERB = {
    "drinking with": "drinking from",
    "talking on": "talking on",
    "texting on": "texting on",
    "typing on": "typing on",
    "operating": "using",
    "eating at": "eating at",
    "sitting at": "sitting at",
    "controling": "using",
    "spining": "spinning",
}
HICO_OBJECT = {
    "cell_phone": "phone",
    "dining_table": "table",
    "sports_ball": "ball",
    "wine_glass": "wine glass",
    "hair_drier": "hair dryer",
    "tv": "TV",
    "potted_plant": "plant",
    "teddy_bear": "teddy bear",
    "baseball_bat": "baseball bat",
    "baseball_glove": "baseball glove",
    "tennis_racket": "tennis racket",
    "traffic_light": "traffic light",
    "fire_hydrant": "fire hydrant",
    "stop_sign": "stop sign",
    "parking_meter": "parking meter",
    "hot_dog": "hot dog",
}
# Verb+object pairs close to the target queries; packed first.
HICO_TARGET_VERBS = {
    "talking on", "texting on", "drinking with", "sipping", "eating", "eating at", "reading", "typing on",
    "operating", "sitting at", "sitting on", "hugging", "kissing", "waving", "pointing", "teaching",
    "toasting", "lying on", "smelling", "licking", "holding", "carrying", "watching",
}
# Verbs with no object word ("a person eating" reads better than "eating a eat").
_INTRANSITIVE_OBJECTS = {"person"}


def _article(noun: str) -> str:
    return ("an " if noun[:1].lower() in "aeiou" else "a ") + noun


def hico_phrase(verb: str, obj: str) -> str:
    v = HICO_VERB.get(verb, verb)
    o = HICO_OBJECT.get(obj, obj.replace("_", " "))
    if obj in _INTRANSITIVE_OBJECTS:
        return f"{v} someone" if not v.endswith(" with") else f"{v} someone"
    if verb == "eating" and obj in {"pizza", "sandwich", "hot_dog", "cake", "donut", "apple", "banana", "orange", "broccoli", "carrot"}:
        return f"eating {_article(o)}"
    return f"{v} {_article(o)}"


# HICO labels every applicable verb ("sitting on" + "lying on" + "holding" a chair).
# Keep one verb per object: the most specific one by this order, generic verbs last.
_VERB_RANK = [
    "talking on", "texting on", "drinking with", "sipping", "eating", "eating at", "reading", "typing on",
    "operating", "hugging", "kissing", "teaching", "toasting", "riding", "driving", "kicking", "throwing",
    "catching", "hitting", "swinging", "sitting at", "sitting on", "lying on", "standing on", "walking",
    "pushing", "pulling", "feeding", "petting", "washing", "cutting with", "cutting",
]
_GENERIC_VERBS = {"holding", "carrying", "wearing", "watching", "inspecting", "checking", "adjusting",
                  "moving", "picking", "picking up", "straddling", "lifting", "standing under"}


def _verb_rank(verb: str) -> int:
    if verb in _VERB_RANK:
        return _VERB_RANK.index(verb)
    return len(_VERB_RANK) + (50 if verb in _GENERIC_VERBS else 0)


def hico_phrases(pairs: list[tuple[str, str]], limit: int = 2) -> list[str]:
    best: dict[str, str] = {}
    for verb, obj in pairs:
        if obj not in best or (_verb_rank(verb), verb) < (_verb_rank(best[obj]), best[obj]):
            best[obj] = verb
    ordered = sorted(best.items(), key=lambda kv: (_verb_rank(kv[1]), kv[1], kv[0]))
    return [hico_phrase(v, o) for o, v in ordered[:limit]]


def hico_signature(pairs: list[tuple[str, str]]) -> str:
    return "|".join(sorted(hico_phrases(pairs)))


def hico_captions(pairs: list[tuple[str, str]], rng: random.Random, n: int = 3) -> list[str]:
    return _compose(None, hico_phrases(pairs), rng, n)

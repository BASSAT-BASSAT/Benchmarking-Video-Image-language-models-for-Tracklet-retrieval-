# Query specificity analysis

How does retrieval change as a query goes from "a young man" to a full description? A falling or rising score can mean two different things:

1. **The query becomes less ambiguous.** "a young man" fits half the gallery. Even a perfect model cannot put the intended person first, because the text does not single them out.
2. **The model uses the extra detail.** Once the text does single someone out, a model either ranks the matching people first or it does not.

To separate the two, every query is scored three ways: target retrieval, semantic retrieval and ambiguity (see [Three measurements](#three-measurements)). Chance-correcting the semantic score removes the part that comes from the shrinking candidate set alone.

Every query comes from one template, so only the amount of detail changes, not the wording style.

## Code and files

| Item | What it is |
|---|---|
| `shawaf_vlm/attribute_slots.py` | Slot schema, rule-based caption parser (`parse_caption`), colour and garment vocabularies, and the `strict` / `coarse` / `lenient` slot matching. |
| `shawaf_vlm/specificity.py` | Levels, template, positives and metrics. This is the API the analysis runner imports (see [API](#api)). |
| `scripts/specificity_levels.py` | Writes the files below from the library. It holds no logic of its own. |
| `scripts/validate_attribute_parser.py` | Parser validation. Writes `results_public/analysis/parser_validation.json`. |
| `data/alexandria/caption_slots.csv` | One row per tracklet (129). Slots hand-extracted from `caption_v2` (caption_v1 is not used). An empty cell means the caption does not state it. `notes` records normalisations and ambiguities. `AMBIGUOUS:` marks a caption that disagrees with `action_class`. |
| `data/alexandria/specificity_queries.csv` | `uid, track_id, source_id, scheme, level, level_name, slots_used, added_slot_empty, query` |
| `data/alexandria/specificity_positives.csv` | `uid, track_id, scheme, level, level_name, rule, n_positives, positives`. `rule` is `target`, `strict`, `coarse` or `lenient`; positives are `;`-separated track ids. |
| `data/alexandria/caption_slots_review.html` | Review page: caption_v2, the hand slots, the parser's reading where it differs, the L0–L5 queries, and the appearance-only and action-only queries, with n_positives per rule. It links one crop per tracklet when the private crops are under `datasets/alexandria/` (relative links only). |
| `data/specificity/tvpreid_<subset>_slots.csv` | Parsed slots for every TVPReid test caption (`kind=caption`) and the merged slots for every gallery video (`kind=gallery_merged`, alternatives joined by ` \| `). |
| `data/specificity/tvpreid_<subset>_queries.csv` | TVPReid queries, in the same columns as Alexandria. Positives are not written to disk (Duke's would be about 10 MB); `build_specificity` regenerates them deterministically. |
| `data/specificity/ambiguity_summary.json` | Model-free n_positives and chance R1 per (dataset, scheme, level, rule). |

Regenerate after editing `caption_slots.csv` or the parser:

```bash
python scripts/specificity_levels.py            # Alexandria + every TVPReid subset found locally
python scripts/validate_attribute_parser.py
```

Everything is deterministic: no model, no network, no randomness.

## Slots

| Group (level) | Columns | Example values |
|---|---|---|
| `age_gender` (L0) | age_gender | young man, young woman, man, woman, middle-aged man, older man |
| `upper` (L1) | upper_color, upper_type, upper_under | `black` + `denim jacket` + `white t-shirt` (inner layer). An all-black outfit is stored as `black` + `outfit`; a dress is stored here. |
| `lower` (L2) | lower_color, lower_type, footwear | `grey` + `wide jeans`; `white sneakers` |
| `hair_face` (L3) | hair, face, build | Hair includes headwear (`black hijab`, `green cap`). face is glasses / beard / glasses+beard. build is heavy-set. |
| `extras_posture` (L4) | accessories, held, posture | `;`-lists of worn or carried items (`black backpack`, `smartwatch`) and held items (`black bottle`, `laptop`). Posture is seated / standing / walking / running / leaning on the wall / arms crossed. |
| `action` (L5) | action | A `;`-list: `using a phone`, `talking on the phone`, `looking at a phone`, `drinking`, `talking`, `fighting`, ... |

The earlier separate `extras` and `posture` levels were merged into L4 because both were mostly empty.

## Schemes and levels

All queries except `original` are rendered by `specificity.render`. An example of the full template: "a young man with short curly hair wearing a black t-shirt, with a smartwatch, holding a black bottle, drinking".

| Scheme | Levels | Query |
|---|---|---|
| `cumulative` | L0 `age_gender`, L1 `upper`, L2 `lower`, L3 `hair_face`, L4 `extras_posture`, L5 `action` | Groups L0..Lk. Every source has all six levels. If the added group is empty for that tracklet, the level is still emitted with the same text as the level before, and `added_empty=True`. |
| `loo` | 0..5, named `-<group>` | Full template minus one group. |
| `full_template` | 0, named `full` | All groups. Same text as cumulative L5. |
| `appearance_only` | 0, named `appearance` | Full template minus `action`. Posture stays in, as part of L4. |
| `action_only` | 0, named `action` | "a person <action>". Emitted only when the action slot is non-empty. |
| `original` | 0, named `original` | The source caption verbatim: caption_v2 for Alexandria, the caption itself for TVPReid. Positives are the same as `full_template`'s. Use it to check that the template does not change scores on its own. |

Query `uid` is `<source_id>|<scheme>|<level_name>`. For Alexandria, `source_id` is the track id. For TVPReid it is `<video_id>#<caption index>`, because each video has two captions and each caption is its own query source.

## Positive rules

A candidate gallery item is compared on every slot the query specifies (non-empty in the query). An unspecified slot never restricts.

- **`strict`**: the candidate has the same normalised string (gray→grey, tee→t-shirt, navy blue→navy, ...). For list slots, every query item must appear verbatim in the candidate's list. This is close to "the caption author would have written the same words".
- **`coarse`** (the headline rule): each slot is reduced to features, and every feature the query states must be stated by the candidate with an overlapping value.
  - **Colour family.** black, white, grey (dark grey, light grey, charcoal), blue (navy, dark navy, light blue), red (maroon, burgundy), pink (light pink; mauve also counts as purple), green (olive, mint green; lime also counts as yellow), yellow (lime yellow), orange, brown (dark brown, tan, khaki), beige (cream, which also counts as white), purple. A bare `dark` counts as black, blue or grey. Multi-colour values (`black and white`) take the union.
  - **Coarse garment type.**
    - Upper: t-shirt (graphic / printed / fitted t-shirt), shirt (button-up, polo, striped, ...), blouse, top (tank, sleeveless, long-sleeve top), hoodie (zip hoodie), sweater (sweatshirt, pullover, jumper, cardigan, knit sweater), jacket (denim jacket, blazer, shirt-jacket), coat (overcoat, parka), vest, dress, abaya, outfit, overalls.
    - Lower: trousers (pants, wide trousers, cargo pants, chinos), jeans, shorts, skirt, sweatpants (joggers, track pants), leggings.
    - Footwear: shoes, sneakers, boots, sandals, heels. A generic "shoes" matches any footwear type.
  - **Hair.** Features are length (short / long / medium), style (curly≈wavy; ponytail, bun and braid all count as tied back) and hair colour (dark = black or brown). Headwear is matched on its type (hijab, cap, hat) and colour family.
  - **Face** (glasses, beard) and **build**: each item must be present.
  - **Accessories and held items**: matched on object type (bag, backpack, watch, laptop, bottle≈cup, ...) and colour family.
  - **Posture family**: seated; standing (also covers hands clasped, leaning on the wall and arms crossed); walking (also covers running).
  - **Action family**: phone (using / talking on / looking at a phone), laptop/reading, drinking, eating, talking (shaking hands, gesturing), fighting, watching, presenting/teaching, looking, and so on.
  - **Age** unstated on either side is compatible with any age; gender is always required.

  Example: "black t-shirt" matches "black graphic t-shirt", and "dark grey t-shirt" matches "grey t-shirt".
- **`lenient`**: as `coarse`, but a feature or slot the candidate does not state counts as compatible. For list slots, a candidate with an empty list is compatible, but a candidate with items must contain a matching item type. Lenient is the upper bound on ambiguity.
- **Under every rule**, the query's own tracklet and every tracklet of the same person are positives. Alexandria takes persons from `person_groups.csv`; for TVPReid each test video is its own person. The rules nest: strict ⊆ coarse ⊆ lenient (checked in `tests/test_specificity.py`).

**TVPReid gallery slots.** A gallery video has two captions. Its slots are the per-column merge (`attribute_slots.merge_slots`). For a scalar slot, each caption's value is kept as an alternative, and a query value matches if it matches either caption's value. For a list slot, the items are the union. The merge is per column, so a query can match the colour from one caption and the garment type from the other. This is deliberately generous: the two captions of one video often disagree (for example "black jacket" in one and "black coat" in the other), and neither is ground truth.

## Three measurements

For each model, under the frozen protocol, score every query and call `specificity_metrics` once per dataset. Each (scheme, level) gets three measurements.

1. **Target retrieval.** The positives are only the intended person: the own tracklet plus same-person tracklets. Reported as `target_R1`, `target_R5` and `target_mAP`. This is the standard number. At low levels it is capped by ambiguity.
2. **Semantic retrieval.** The positives are every gallery item compatible with the query, per rule. Reported as `{rule}_R1` and `{rule}_mAP`. This asks whether the model ranks someone who fits the stated description first. Coarse is the headline rule.
3. **Ambiguity.** Model-free: `{rule}_npos_mean` and `{rule}_npos_median`, the size of the semantic positive set.

**Chance correction.** A random ranking gets semantic R1 = n_pos / n_gallery in expectation, so `{rule}_chance_R1` is the mean of n_pos / n_gallery over the level's queries. The chance-corrected score is `{rule}_R1_cc = (R1 − chance) / (1 − chance)`: 0 is random and 1 is perfect. At L0, semantic R1 is high mostly by chance (about 0.5 of the gallery fits "a young man"); R1_cc removes that. `target_R1_cc` is the same correction applied to the target set.

**How to read the curves.** Plot the following per cumulative level:

- target R1 (rises as ambiguity falls);
- coarse semantic R1_cc (does the model use the detail?);
- coarse n_pos (the ambiguity).

A model that gains target R1 only because n_pos shrinks shows a flat R1_cc. A model that exploits the detail shows a rising R1_cc. Compare L2 with L4 or L5 to see whether accessories, posture and action add anything beyond clothing. `appearance_only` against `action_only` asks the same question directly. `loo` shows which group each model relies on most. `n_added_empty` says how many queries in a level gained no new text; report the levels with and without them if they differ.

### Ambiguity (model-free)

Mean n_positives (median in brackets). `target` is the mean size of the intended-person set; the chance column is for the coarse rule.

**Alexandria** (gallery 129 tracklets, 28 multi-tracklet persons):

| Level | n | empty added | target | strict | coarse | lenient | coarse chance R1 |
|---|---|---|---|---|---|---|---|
| L0 age_gender | 129 | 0 | 1.84 | 57.1 (68) | 63.2 (69) | 63.2 (69) | 0.490 |
| L1 +upper | 129 | 0 | 1.84 | 3.1 (2) | 5.0 (3) | 5.2 (3) | 0.039 |
| L2 +lower | 129 | 28 | 1.84 | 2.4 (2) | 3.1 (2) | 3.9 (3) | 0.024 |
| L3 +hair_face | 129 | 30 | 1.84 | 2.0 (2) | 2.2 (2) | 3.9 (3) | 0.017 |
| L4 +extras_posture | 129 | 70 | 1.84 | 1.9 (2) | 1.9 (2) | 3.6 (3) | 0.015 |
| L5 +action | 129 | 12 | 1.84 | 1.8 (2) | 1.8 (2) | 2.2 (2) | 0.014 |
| appearance_only | 129 | – | 1.84 | 1.9 (2) | 1.9 (2) | 3.6 (3) | 0.015 |
| action_only | 117 | – | 1.85 | 19.9 (15) | 24.8 (27) | 36.8 (39) | 0.193 |

**TVPReid** (parsed slots; the queries are the 2 captions per test video):

| Level | PRID (142 videos), coarse | iLIDS (75), coarse | Duke (603), coarse |
|---|---|---|---|
| L0 age_gender | 71.5 (73) | 44.8 (54) | 302.7 (317) |
| L1 +upper | 9.0 (4) | 13.8 (8) | 46.7 (35) |
| L2 +lower | 3.1 (1) | 5.8 (2) | 5.8 (2) |
| L3 +hair_face | 1.9 (1) | 5.0 (1) | 3.3 (1) |
| L4 +extras_posture | 1.4 (1) | 4.9 (1) | 2.0 (1) |
| L5 +action | 1.4 (1) | 4.9 (1) | 2.0 (1) |
| action_only (n queries) | 4.1 (5), n=16 | none | 13.5 (22), n=77 |

Strict and lenient values for TVPReid are in `data/specificity/ambiguity_summary.json`.

Three observations:

- On Alexandria, upper clothing (L1) removes almost all ambiguity: 63 → 5 coarse positives. Later levels refine the set only slightly.
- TVPReid captions rarely state an action. L5 adds text for only 16 of 284 PRID queries, none of 150 iLIDS queries and 77 of 1206 Duke queries. So the appearance-versus-action comparison is meaningful on Alexandria only. On TVPReid it is an appearance-only replication.
- iLIDS stays ambiguous even at the full template (about 5 coarse positives, chance R1 0.065): many people are "a man in a black jacket, black trousers and black shoes with short black hair".

The `lenient` action_only set on TVPReid is close to the whole gallery, because almost no gallery caption states an action. Do not use lenient for action_only on TVPReid.

## Parser validation

`scripts/validate_attribute_parser.py` compares `parse_caption` with reference slots and writes `results_public/analysis/parser_validation.json`. For each slot it reports agreement (both empty counts as agreement), precision and recall, under strict (string) and coarse (mutual coarse match) criteria. List slots are scored per item. The macro average is taken over the slots that either side states.

| Set | n | What it measures | Strict agreement / P / R | Coarse agreement / P / R |
|---|---|---|---|---|
| Alexandria caption_v2 vs hand slots | 129 | **In-sample**: the vocabularies were written while reading these captions. | 0.999 / 0.999 / 0.999 | 1.000 / 1.000 / 1.000 |
| TVPReid held-out #1, first pass | 30 | Out-of-sample. Labelled before the parser was run on them. | 0.972 / 0.917 / 0.926 | 0.975 / 0.919 / 0.929 |
| TVPReid held-out #2, first pass | 28 | Out-of-sample, fresh sample, after the fixes prompted by #1. | 0.973 / 0.908 / 0.891 | 0.978 / 0.917 / 0.900 |
| TVPReid #1 / #2 now | 30 / 28 | Optimistic: their misses were fixed. | 0.997 / 0.994 | 1.000 / 1.000 |

**The honest out-of-sample estimate is the first-pass row: about 0.97 agreement, 0.9 recall.** Recall misses concentrate in rare phrasings: "runs" / "walked", "calling", "overalls", "his hair is also black", "black coat and trousers" (shared colour). Precision misses came from garment references read as a second garment ("the pockets of his coat"), which produced spurious under-layers. These were all fixed afterwards, and the fixes were checked for regressions on the Alexandria set.

The two held-out samples were labelled by the agent that wrote the parser, following the Alexandria conventions. They are not an independent human annotation.

Remaining known limits:

- Values the parser cannot read stay empty. Lenient then treats them as compatible, and strict and coarse treat them as non-matching.
- "with a laptop" is an accessory and "holding a laptop" is a held item, as in the hand slots.
- "t-shirt with a red logo" loses the logo (strict differs, coarse is equal).

## TVPReid replication

TVPReid has no hand slots, so query sources and gallery slots are both parsed from the captions. Each test caption is a query source. Its target is its own video, since every test video is a distinct person under the loader's person_id. Gallery videos get merged slots, as described in [Positive rules](#positive-rules).

- **Locally**, only the metadata jsonl is needed (`datasets/metadata/{prid,ilids,duke}-test.jsonl`, or `$SHAWAF_TVPREID_ROOT/metadata/`); videos are not. `build_specificity("tvpreid:duke")` without splits uses every row in the jsonl.
- **On Kaggle**, pass the loaded splits so that the gallery is exactly the scored one. `rows_to_splits` drops rows whose mp4 is missing, and track ids are the video ids:

  ```python
  from shawaf_vlm.retrieval.datasets import load_splits
  from shawaf_vlm.specificity import build_specificity_set, specificity_metrics
  splits = load_splits("tvpreid:duke", download=True)   # needs Internet for the mp4s
  spec = build_specificity_set("tvpreid:duke", splits)
  # encode [q.text for q in spec.queries]; gallery order = spec.gallery_track_ids
  # (== [g.track_id for g in splits.gallery], deduplicated in order)
  metrics = specificity_metrics(scores, spec.queries, spec.positives,
                                spec.gallery_track_ids, spec.target_positives)
  ```

## API

```python
@dataclass(frozen=True)
class SpecQuery:
    uid: str; dataset: str; target_track: str; scheme: str; level: int; level_name: str; text: str
    source_id: str = ""; added_empty: bool = False; slots_used: str = ""   # extras, with defaults

def build_specificity(dataset: str, splits=None) -> tuple[list[SpecQuery], dict[str, dict[str, list[str]]]]
    # positives[rule][uid] -> gallery track ids (rule in strict / coarse / lenient); always includes
    # the target's own tracklet and same-person tracklets
def build_target_positives(dataset: str, queries, splits=None) -> dict[str, list[str]]
def build_specificity_set(dataset: str, splits=None) -> SpecificitySet
    # .queries .positives .target_positives .gallery_track_ids .query_slots .gallery_slots .sources
def specificity_metrics(scores, queries, positives, gallery_track_ids, target_positives) -> dict[str, dict]
    # keys "<scheme>|<level>"; values: scheme, level, level_name, n_queries, n_skipped, n_gallery,
    # n_added_empty, target_R1/R5/mAP/chance_R1/R1_cc, and per rule {rule}_R1, {rule}_mAP,
    # {rule}_npos_mean, {rule}_npos_median, {rule}_chance_R1, {rule}_R1_cc (all fractions in [0, 1])
def ambiguity_table(spec: SpecificitySet) -> dict   # model-free n_positives per (scheme, level)
```

For Alexandria, track ids match `load_splits("alexandria:all").gallery[i].track_id` exactly; this was checked locally. Passing the splits only restricts the gallery to the tracklets present in them.

## Token lengths

Measured with the CLIP BPE tokenizer (open_clip `SimpleTokenizer`, including start and end tokens), over the template schemes (all except `original`):

| Dataset | Longest query | Queries over 32 tokens |
|---|---|---|
| Alexandria | 29 | 0 of 1923 |
| PRID | 34 | 30 of 3992 |
| iLIDS | 25 | 0 of 2100 |
| Duke | 39 | 134 of 16961 |

Alexandria fits PE-Core's 32-token context, CLIP's 77 and SigLIP2's 64, so no Alexandria level is truncated. On PRID and Duke, PE-Core truncates the tail of the longest L4/L5 and full-template queries. The tail holds accessories, held items, posture and action. Report the count of truncated queries next to PE-Core's TVPReid L4/L5 numbers, or drop those queries for PE-Core.

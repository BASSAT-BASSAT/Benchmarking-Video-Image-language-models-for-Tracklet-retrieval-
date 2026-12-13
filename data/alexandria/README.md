# Alexandria captions (public text only)

Text annotations for the Alexandria test set. The video and person crops are
private and are **not** in this repo (Kaggle notebooks attach them from a
private dataset).

| File | Contents |
|---|---|
| `captions.csv` | One row per tracklet: `caption_v1` (original human caption, typos fixed), `caption_v2` (audited caption: corrections + more detail, checked by the authors), `change` (ok / wording / fix / enrich), `issue`, `crop_flag`, `action_class`, and `person_id` |
| `person_groups.csv` | Tracklets that show the same real person across clips, with confidence (high / medium) |

- **Tracklet-level** metrics: the query's own tracklet is the only correct answer.
- **Person-level** metrics: any tracklet with the same `person_id` counts.

`caption_v2` was drafted by an AI model from three crops per tracklet (no
retrieval scores used) and approved by the authors. Report it as the
"audited captions" condition next to `caption_v1`.

Source of truth: `datasets/alexandria/captions_v2_draft.py` (local, private paths).

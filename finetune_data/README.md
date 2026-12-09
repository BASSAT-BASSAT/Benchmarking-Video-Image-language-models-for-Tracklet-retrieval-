# Fine-tune data packages

**Recommended start:** RSTPReid + TVPReid **train/val** (downloaded on Kaggle).

```bash
# On Kaggle (Internet on) or locally:
python scripts/prepare_finetune_kaggle.py --out finetune_data

# Or one source at a time:
python scripts/build_finetune_dataset.py --source rstpreid
python scripts/build_finetune_dataset.py --source tvpreid
```

Notebooks: [`finetune_pe_kaggle.ipynb`](../notebooks/finetune_pe_kaggle.ipynb) (Run A) and [`finetune_pe_v2_kaggle.ipynb`](../notebooks/finetune_pe_v2_kaggle.ipynb) (all five sources, 256×128, 2 × T4).

| Source | Downloaded from | Split used | Notes |
|---|---|---|---|
| RSTPReid | Hub `cjc/RSTPReid` (fallback: authors' Google Drive) | official train + val | Still images; test held out |
| TVPReid | Hub `bassatbassat/TVPReid` | official train + val (PRID/iLIDS/Duke) | Videos → 8 fps dense (max 64) + sliding window 8/4 stills; test held out |
| CUHK-PEDES | Hub `MaulikMadhavi/CUHK-PEDES-processed` | official train (34k images) | Identity = caption list (mirror lost folder names); 5% of ids → val |
| ICFG-PEDES | Hub `cjc/ICFG-PEDES` | official train (34.7k images, 3,102 ids) | Reads `ICFG-PEDES.json` + JPEGs only, never the `.pkl` files |
| SYNTH-PEDES | Hub `tuandunghcmut/SYNTH-PEDES` | slice of shard 0+ | Synthetic captions; each image is its own identity (noisy ids) |
| HICO-DET | Hub `maelic/HICO-DET-coco-format` | train | **Action** crops: person box + verb/object → "a person talking on a phone"; one verb per object; same action = positives (`group`) |
| AVA actions | Hub `TornadoLabs/ava-actions` | ~40 of 151 videos, rare actions first | **Action** crops from 1 fps frames: pose + actions → "someone sitting and talking to someone"; needs ffmpeg (`imageio-ffmpeg`) |

Appearance sources teach clothing and looks; HICO/AVA teach actions (the queries Alexandria needs). Action captions have no identity, so rows with the same action signature share a `group` and count as positives in ITC/SDM. HICO, AVA, CUHK, ICFG and MSMT17-derived sets are research use only.

```bash
python scripts/prepare_finetune_kaggle.py --out finetune_data --cuhk --icfg --synth-images 20000
```

ICFG and RSTPReid both draw on MSMT17: once ICFG is in training, RSTPReid test
is no longer fully held-out. Alexandria and GroOT stay clean.

**Never train on:** Alexandria, GroOT, any `test` split.

Each package:

```
finetune_data/<source>/images/
finetune_data/<source>/train.jsonl
finetune_data/<source>/val.jsonl
```

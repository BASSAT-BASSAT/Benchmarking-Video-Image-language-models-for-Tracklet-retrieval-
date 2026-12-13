# Notebooks: run guide

Every number in the report and on the site comes from two Kaggle notebooks run under the frozen protocol
([`docs/protocol.md`](../docs/protocol.md)), plus one local script that derives everything else.

| Order | Notebook | Runs |
|---|---|---|
| 1 | [`zero_shot_all_kaggle.ipynb`](zero_shot_all_kaggle.ipynb) | Once. Covers every zero-shot model (`MODEL_GROUPS["paper_zero_shot"]`) on every protocol dataset. ActivityNet is included as an optional "general video" set. |
| 2 | [`finetune_families_kaggle.ipynb`](finetune_families_kaggle.ipynb) | Once per `FAMILY`: `pe_core_b16`, `internvideo2`, `mobileclip2_b`. |

Both notebooks resume. A notebook skips any result already on the `kaggle-results` branch, so you can re-run it
after a session time-out.

## Kaggle settings

1. Set **Accelerator** to **GPU T4 x2**. Turn **Internet** on.
2. Add these **Secrets**:
   - `HF_TOKEN`: a Hugging Face token with write access. The fine-tune notebook uploads `best.pt` to one Hub repo per
     family.
   - `GITHUB_TOKEN`: a fine-grained PAT with *Contents: read and write* on this repository only. It is never
     printed. If it is missing, the push is skipped and the files stay in `/kaggle/working`.
3. **Attach the private Alexandria dataset** (`shawaf-alexandria-dataset`). If it is not attached, the notebooks skip
   Alexandria.

All other data comes from the Hugging Face Hub, never from Kaggle datasets. The notebooks clone this repository at
`main` and check `EXPECTED_VERSION`, so push your changes before you start a session.

## What each notebook produces

**Zero-shot:** `results_public/zero_shot/<model>/<dataset>.json` and a `.ranks.json` next to it. Each result file
contains:

- metrics: Rank-1/5/10/20, mAP, mINP, MRR and nDCG@5/10, with a bootstrap 95% CI for Rank-1;
- per-query ranks, for paired tests;
- cost: ms/frame, s/tracklet, text ms/query, peak VRAM and model load time;
- the GPU name and the protocol version.

**Fine-tune:** `results_public/<family>/<run_id>/` contains:

- `training.json`: the val curve, train GPU-hours and peak VRAM;
- `wise_select.json`: the alpha selected on validation (RSTPReid val + TVPReid val);
- `zero_shot_base/`, `finetuned/<dataset>__a<alpha>.json`: the full alpha grid. The action gap is part of the
  Alexandria and GroOT files.
- `compression/`: the deploy cost (`deploy_cost.json`) and the INT8 fake-quant accuracy;
- `prune/` (PE only): the val scan and the evaluation of the pruned model.

Both notebooks write to the `kaggle-results` branch only, never to `main`.

## After the runs

```bash
python scripts/build_leaderboard.py --fetch --write-site   # docs/leaderboard.md + docs/site/data.json
python docs/site/build.py                                  # regenerate the site and the README charts
```

`build_leaderboard.py` refuses to mix protocol versions. It computes everything derived from the results:

- leaderboards;
- fine-tuning deltas;
- alpha curves;
- paired bootstrap CIs and exact McNemar tests;
- Pareto data;
- the top-3 family rule.

To regenerate the notebooks after a code change:

```bash
python scripts/gen_zero_shot_all_notebook.py
python scripts/gen_finetune_families_notebook.py
```

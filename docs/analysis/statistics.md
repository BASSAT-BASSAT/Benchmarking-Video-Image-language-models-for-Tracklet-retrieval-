# Statistical comparison of models

Code: `shawaf_vlm/paired_stats.py` (pure numpy functions), `scripts/paired_stats.py` (CLI),
`tests/test_paired_stats.py`. Settings: `configs/analysis.json` → `stats`. Outputs:
`results_public/analysis/paired_stats/<dataset>.{json,md}`.

```bash
python scripts/paired_stats.py --from-branch kaggle-results \
    --datasets alexandria:all tvpreid:duke rstpreid:test
```

## Why paired tests

Overlapping 95% confidence intervals of two models do not show that the models are tied.
All models are scored on the same queries against the same gallery, so their per-query
outcomes are correlated. A test of the difference that keeps this pairing is much more
powerful than a comparison of two separate (marginal) intervals. Every comparison below
works on the per-query paired outcomes.

## Data

Each evaluation (`scripts/eval_protocol.py`) writes `<dataset>.ranks.json` beside its result.
The file holds, per caption set and per level (tracklet, person), the 1-based rank of the
first correct gallery item for each query, together with query ids `"<i>:<track_id>"`. The
query order is the same for all models. The script stops if the query ids differ between
models, or if the ranks do not reproduce the reported R1. From the first rank $r_i$ of query
$i$ we get Rank-k hits $\mathbb 1[r_i \le k]$ and the reciprocal rank $1/r_i$.

**mAP.** When a query has exactly one positive (Alexandria at tracklet level, TVPReid),
$\mathrm{AP}_i = 1/r_i$, so the paired ΔmAP equals ΔMRR. The script checks this against the
reported mAP. With several positives (Alexandria at person level, RSTPReid with 5 images
per person), AP needs the ranks of all positives, and the ranks file does not store them.
For these cases the tables show ΔMRR and give no ΔmAP. To enable ΔmAP everywhere,
`eval_protocol.py` must also store the per-query AP (see the last section). The CLI reads
that AP automatically once it is present.

**Level and caption set.** Alexandria uses the audited `v2` captions. Results are reported
at tracklet level (only the query's own tracklet is correct) and at person level (any
tracklet of the same `person_id` is correct). Other datasets use their single `default`
query set at tracklet level.

## Resampling units (clusters)

Queries are not independent when one identity contributes several queries. We therefore
resample and permute *clusters* of queries:

| dataset | primary cluster | definition | n queries / clusters |
|---|---|---|---|
| Alexandria (all) | person | `person_id` of the query's track in `data/alexandria/captions.csv` (the same person can appear in several clips) | 129 / 91 |
| Alexandria (sensitivity) | clip | `track_id` prefix before `/` (one video clip) | 129 / 45 |
| TVPReid Duke | person | query track id (`person4324`); the set has 2 captions per person video | 1206 / 603 |
| RSTPReid test | person | image-id prefix before `_` (`3901_c14_0007` → 3901); 2 captions × 5 images per person | 2000 / 200 |

All tables also report the query-level results, which treat the queries as independent.

## Procedures

Notation: the candidate is A, the reference is B, and the difference is
$\Delta = \bar m_A - \bar m_B$ in points (×100). A negative value means A is worse than B. By
default the reference is the model with the best R1 on that dataset and level. Ties are
broken by MRR. Other references can be chosen with `--reference`.

1. **Paired bootstrap CI.** Query level: we draw $n$ per-query differences
   $d_i = m_{A,i} - m_{B,i}$ with replacement. Cluster level: we draw $C$ clusters with
   replacement and use the ratio estimator $\sum_{c \in \text{draw}} \sum_{i\in c} d_i \,/\,
   \sum_{c\in\text{draw}} |c|$. We use 10,000 resamples (`numpy.random.default_rng(0)`) and
   percentile 95% intervals. R1, R5, R10 and MRR (and AP, when available) share the same
   resamples. These intervals are **per comparison**, without a multiplicity adjustment.
2. **Exact McNemar test.** This test uses the discordant Rank-1 pairs:
   $b$ = queries only A ranks first and $c$ = queries only B ranks first. It computes
   $p = \min\{1, 2\,P(X\le\min(b,c))\}$ with $X\sim\mathrm{Bin}(b+c, \tfrac12)$, in exact
   integer arithmetic (the same as `scipy.stats.binomtest`). The test assumes that the
   queries are independent.
3. **Cluster sign-flip (randomisation) test.** This test is the **primary test**. Under
   $H_0$ the two model labels are exchangeable inside each cluster. We flip the sign of each
   cluster's summed Rank-1 difference at random (10,000 draws) and compute
   $p = (1 + \#\{|T^*| \ge |T|\})/(1 + 10{,}000)$. Unlike McNemar, this test keeps the
   correlation inside a cluster. With singleton clusters it is a Monte-Carlo version of
   McNemar. The smallest p it can return is ≈1e-4.
4. **Multiplicity (Holm).** In each table (dataset × level × caption set × reference), the
   family is all candidate-versus-reference comparisons. For TVPReid Duke these are 13
   comparisons for 14 models. We apply the Holm step-down adjustment separately to the
   McNemar p-values and to each sign-flip p-value. The pairwise table among the top-k models
   (k = 5 by R1) is a second, separate Holm family.
5. **Effect sizes.** We report ΔR1 in points; Cohen's
   $h = 2\arcsin\sqrt{p_A} - 2\arcsin\sqrt{p_B}$ (0.2 / 0.5 / 0.8 = small / medium / large);
   and the conditional (discordant-pair) odds ratio $b/c$ with an exact Clopper–Pearson 95%
   interval, mapped from the binomial proportion $b/(b+c)$. When $b$ or $c$ is 0, the point
   estimate uses a Haldane +0.5 correction.
6. **Non-inferiority and equivalence (deployment question).** Here the question is: is a
   faster model A within δ R1 points of reference B? $H_0: \Delta \le -\delta$. A is
   *non-inferior* when the one-sided 95% lower bound (the 5th percentile of the
   primary-cluster bootstrap distribution of ΔR1) is above $-\delta$. A is *equivalent*
   (TOST) when the 90% two-sided interval lies inside $(-\delta, +\delta)$. δ comes from
   `configs/analysis.json: stats.noninferiority_margin_r1`. The default is **5.0 R1 points,
   and the authors must confirm it before reporting**. The ms/frame column comes from the
   same result file (same GPU), so it shows which candidates are faster.
7. **"Statistically indistinguishable top group".** This group is the reference plus every
   model whose Holm-adjusted primary-test p is at least 0.05. This is a statement of
   *failing to reject* a difference. It does not show that the models are equivalent. Only
   item 6 supports an equivalence claim.

## How to report in the paper

- Report ΔR1 against the reference with the cluster-bootstrap 95% CI and the Holm-adjusted
  cluster sign-flip p. Give the McNemar p next to it, because reviewers expect it.
- For Alexandria, give the clip-level CI as a sensitivity check. The clip-level and
  person-level conclusions agree in the current results.
- Say plainly when a CI excludes 0 but the Holm-adjusted p is above 0.05. The CIs are not
  adjusted for multiplicity.
- Write "not distinguishable at n = 129" and not "tied". On Alexandria the bootstrap 95% CI
  of ΔR1 is about ±6–7 points at tracklet level, so with δ = 5 even a model with Δ ≈ 0 cannot
  be shown to be non-inferior. Showing it needs more queries or a larger δ that is stated in
  advance.

## Methods paragraph (draft)

> All models are evaluated on identical queries, so we compare them with paired tests on the
> per-query outcomes. For each dataset we take the model with the highest Rank-1 as the
> reference and compare every other model with it. The 95% confidence interval of the
> Rank-1 (and MRR / mAP) difference comes from a paired bootstrap with 10,000 resamples.
> Several queries can describe the same identity, so we resample whole identity clusters,
> not single queries: person identities on Alexandria (91 clusters for 129 queries; video
> clips as a sensitivity analysis), TVPReid and RSTPReid. Significance is tested with a
> cluster-level paired sign-flip randomisation test (10,000 permutations). We also report the
> exact McNemar test on the discordant Rank-1 pairs. p-values are adjusted with Holm's
> procedure across all comparisons against the reference in a table. Effect sizes are the
> Rank-1 difference in points, Cohen's h, and the discordant-pair odds ratio with an exact
> confidence interval. For deployment we test whether a faster model is non-inferior to the
> reference with a margin of δ = [5] Rank-1 points. The test is one-sided at α = 0.05 and uses
> the lower bound of the cluster bootstrap. All random procedures use fixed seeds.

## Change needed in `eval_protocol.py` for per-query AP (not made)

`shawaf_vlm/metrics.py:per_query_stats` already computes per-query AP (`stats["ap"]`), but
`chunked_multi_positive_metrics(..., return_first=True)` returns only `stats["first"]`. To add
AP:

1. `shawaf_vlm/metrics.py`, `chunked_multi_positive_metrics`: add `return_ap: bool = False`.
   When it is set, return `(summary, stats["first"].astype(np.int64), stats["ap"])`, or return
   a dict `{"first": ..., "ap": ...}`.
2. `scripts/eval_protocol.py`, in `evaluate_dataset` in the `pool == proto["pool"]` branch:
   call it with `return_ap=True`, then add
   `ranks[name].setdefault("ap", {})[level] = [round(float(x), 6) for x in ap]`
   next to the existing `ranks.setdefault(name, {"query_ids": qids})[level] = first.tolist()`.
   The resulting `.ranks.json` layout is
   `first_rank[caption] = {"query_ids", "tracklet", "person", "ap": {"tracklet": [...], "person": [...]}}`.

The new key only adds data and leaves every reported metric unchanged. Existing ranks files
stay readable, but ΔmAP for multi-positive sets needs a re-run of the evaluations (the full
similarity matrices are not saved). `scripts/paired_stats.py` already reads `ap[level]` when
every model has it, and checks that its mean matches the reported mAP.

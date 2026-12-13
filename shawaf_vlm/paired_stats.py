"""Paired statistics for comparing retrieval models on the same queries.

Pure numpy (scipy optional, never required). Every random procedure takes an explicit
``seed`` and uses ``numpy.random.default_rng(seed)``, so results are reproducible.

Conventions: ``a`` is the candidate model, ``b`` the reference; differences are
``a - b`` (negative = candidate worse than the reference). Per-query arrays must be
aligned (same query order in both models). ``clusters`` (optional) gives one label per
query; the cluster bootstrap and the cluster sign-flip test then resample/flip whole
clusters (e.g. all queries of one person) instead of single queries.

Unpaired percentile CIs for a single model live in :mod:`shawaf_vlm.bootstrap`.
"""

from __future__ import annotations

import math
from typing import Sequence

import numpy as np


# ---------------------------------------------------------------- helpers ----
def cluster_index(clusters: Sequence | None, n: int) -> np.ndarray:
    """Map cluster labels to 0..C-1 integer codes (identity codes when ``clusters`` is None)."""

    if clusters is None:
        return np.arange(n, dtype=np.int64)
    labels = list(clusters)
    if len(labels) != n:
        raise ValueError(f"clusters has {len(labels)} labels for {n} queries")
    seen: dict[str, int] = {}  # codes in order of first appearance (stable, query order)
    return np.asarray([seen.setdefault(str(x), len(seen)) for x in labels], dtype=np.int64)


def _as_2d(x) -> tuple[np.ndarray, bool]:
    arr = np.asarray(x, dtype=np.float64)
    if arr.ndim == 1:
        return arr[:, None], True
    if arr.ndim == 2:
        return arr, False
    raise ValueError("per-query values must be 1-D or 2-D (queries x metrics)")


def per_query_metrics(first_rank, ks: Sequence[int] = (1, 5, 10)) -> dict[str, np.ndarray]:
    """Per-query R@k hits (0/1) and reciprocal rank from 1-indexed first-positive ranks.

    With exactly one positive per query, reciprocal rank equals average precision, so
    mean(``RR``) is both MRR and mAP. With more positives AP is not recoverable from
    the first rank alone.
    """

    ranks = np.asarray(first_rank, dtype=np.float64)
    if ranks.size and ranks.min() < 1:
        raise ValueError("ranks must be 1-indexed")
    out = {f"R{k}": (ranks <= k).astype(np.float64) for k in ks}
    out["RR"] = 1.0 / ranks
    return out


# ------------------------------------------------------- paired bootstrap ----
def paired_bootstrap_diff(
    a,
    b,
    *,
    clusters: Sequence | None = None,
    n_boot: int = 10000,
    seed: int = 0,
    alpha: float = 0.05,
    scale: float = 1.0,
    return_samples: bool = False,
    chunk: int = 500,
) -> dict:
    """Paired (optionally cluster) bootstrap of ``mean(a) - mean(b)``.

    ``a``/``b``: per-query values, shape (n,) or (n, k) for k metrics bootstrapped jointly
    with the same resamples. Query level: resample the n per-query differences. Cluster
    level: resample C clusters with replacement and take the ratio estimator
    ``sum(diff over drawn clusters) / number of drawn queries``. Percentile CI at level
    ``1 - alpha``. ``scale`` multiplies everything (100 for percentage points).
    """

    a2, flat = _as_2d(a)
    b2, _ = _as_2d(b)
    if a2.shape != b2.shape:
        raise ValueError(f"a {a2.shape} and b {b2.shape} must have the same shape (paired)")
    n, k = a2.shape
    if n == 0:
        raise ValueError("no queries")
    diff = (a2 - b2) * scale
    codes = cluster_index(clusters, n)
    n_clusters = int(codes.max()) + 1
    sums = np.zeros((n_clusters, k))
    np.add.at(sums, codes, diff)
    counts = np.bincount(codes, minlength=n_clusters).astype(np.float64)

    rng = np.random.default_rng(seed)
    samples = np.empty((n_boot, k))
    for start in range(0, n_boot, chunk):
        m = min(chunk, n_boot - start)
        idx = rng.integers(0, n_clusters, size=(m, n_clusters))
        samples[start:start + m] = sums[idx].sum(axis=1) / counts[idx].sum(axis=1)[:, None]

    observed = diff.mean(axis=0)
    low = np.quantile(samples, alpha / 2, axis=0)
    high = np.quantile(samples, 1 - alpha / 2, axis=0)
    se = samples.std(axis=0, ddof=1)
    pick = (lambda v: float(v[0])) if flat else (lambda v: [float(x) for x in v])
    out = {
        "delta": pick(observed),
        "low": pick(low),
        "high": pick(high),
        "se": pick(se),
        "n": int(n),
        "n_clusters": n_clusters,
        "n_boot": int(n_boot),
        "seed": int(seed),
        "alpha": float(alpha),
        "level": "query" if clusters is None else "cluster",
    }
    if return_samples:
        out["samples"] = samples[:, 0] if flat else samples
    return out


def bootstrap_p_two_sided(samples: np.ndarray, null: float = 0.0) -> float:
    """Two-sided percentile-bootstrap p-value for H0: delta = ``null`` (CI-inversion)."""

    s = np.asarray(samples, dtype=np.float64)
    lo = (np.sum(s <= null) + 1) / (s.size + 1)
    hi = (np.sum(s >= null) + 1) / (s.size + 1)
    return float(min(1.0, 2 * min(lo, hi)))


# ----------------------------------------------------- sign-flip (permutation) ----
def paired_signflip_test(
    a,
    b,
    *,
    clusters: Sequence | None = None,
    n_perm: int = 10000,
    seed: int = 0,
) -> dict:
    """Two-sided paired randomisation test of mean(a - b) = 0.

    Under H0 the model labels are exchangeable within each query, or within each
    cluster when ``clusters`` is given (all queries of a cluster flip together). This
    keeps the within-cluster correlation that McNemar ignores. p = (1 + #|T*| >= |T|) / (1 + n_perm).
    """

    diff = np.asarray(a, dtype=np.float64) - np.asarray(b, dtype=np.float64)
    if diff.ndim != 1:
        raise ValueError("sign-flip test takes 1-D per-query values")
    n = diff.size
    codes = cluster_index(clusters, n)
    c = int(codes.max()) + 1
    sums = np.bincount(codes, weights=diff, minlength=c)
    observed = abs(sums.sum())
    rng = np.random.default_rng(seed)
    hits = 0
    tol = 1e-9 * max(1.0, observed)
    for start in range(0, n_perm, 1000):
        m = min(1000, n_perm - start)
        signs = rng.integers(0, 2, size=(m, c)) * 2 - 1
        hits += int(np.sum(np.abs(signs @ sums) >= observed - tol))
    return {"p": (hits + 1) / (n_perm + 1), "n_perm": int(n_perm), "n_clusters": c, "seed": int(seed)}


# ------------------------------------------------------------------ McNemar ----
def mcnemar_exact(b: int, c: int) -> float:
    """Exact two-sided McNemar p-value from the discordant counts.

    ``b`` = pairs where only the first model is correct, ``c`` = only the second.
    Under H0, b ~ Binomial(b + c, 1/2); p = min(1, 2 * P(X <= min(b, c))). Exact
    integer arithmetic, identical to ``scipy.stats.binomtest(min(b,c), b+c, 0.5)``.
    """

    b, c = int(b), int(c)
    if b < 0 or c < 0:
        raise ValueError("counts must be non-negative")
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    if 2 * k == n:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(k + 1))
    return min(1.0, 2 * tail / 2**n)


def discordant_counts(hits_a, hits_b) -> tuple[int, int]:
    """(a-only, b-only) correct counts for paired 0/1 hits."""

    ha = np.asarray(hits_a).astype(bool)
    hb = np.asarray(hits_b).astype(bool)
    if ha.shape != hb.shape:
        raise ValueError("hits must be paired")
    return int(np.sum(ha & ~hb)), int(np.sum(~ha & hb))


# ---------------------------------------------------------- multiplicity ----
def holm(pvalues: Sequence[float]) -> list[float]:
    """Holm (1979) step-down adjusted p-values (FWER), same order as the input.

    NaN/None entries are ignored (left as NaN) and do not count toward the family size.
    """

    p = np.array([np.nan if v is None else float(v) for v in pvalues], dtype=np.float64)
    out = np.full(p.shape, np.nan)
    ok = np.flatnonzero(~np.isnan(p))
    m = ok.size
    if m == 0:
        return out.tolist()
    order = ok[np.argsort(p[ok], kind="mergesort")]
    running = 0.0
    for i, j in enumerate(order):
        running = max(running, (m - i) * p[j])
        out[j] = min(1.0, running)
    return out.tolist()


# ------------------------------------------------------------ effect size ----
def cohens_h(p1: float, p2: float) -> float:
    """Cohen's h = 2 asin(sqrt p1) - 2 asin(sqrt p2) for two proportions in [0, 1]."""

    for v in (p1, p2):
        if not 0.0 <= v <= 1.0:
            raise ValueError("proportions must be in [0, 1]")
    return float(2 * math.asin(math.sqrt(p1)) - 2 * math.asin(math.sqrt(p2)))


def discordant_odds_ratio(b: int, c: int) -> dict:
    """Conditional (McNemar) odds ratio b/c with an exact Clopper-Pearson 95% CI.

    The CI transforms the exact binomial CI of b/(b+c). When b or c is 0 the point
    estimate uses the Haldane +0.5 correction. CI is omitted without scipy.
    """

    b, c = int(b), int(c)
    est = (b + 0.5) / (c + 0.5) if (b == 0 or c == 0) else b / c
    out = {"or": float(est), "low": None, "high": None}
    n = b + c
    if n == 0:
        return out
    try:
        from scipy.stats import beta
    except Exception:  # pragma: no cover - scipy is optional
        return out
    lo = 0.0 if b == 0 else float(beta.ppf(0.025, b, c + 1))
    hi = 1.0 if c == 0 else float(beta.ppf(0.975, b + 1, c))
    out["low"] = lo / (1 - lo) if lo < 1 else math.inf
    out["high"] = hi / (1 - hi) if hi < 1 else math.inf
    return out


# -------------------------------------------------------- non-inferiority ----
def noninferiority(samples, margin: float, *, alpha: float = 0.05, observed: float | None = None) -> dict:
    """One-sided non-inferiority (and TOST equivalence) from bootstrap differences.

    ``samples``: bootstrap draws of delta = candidate - reference (same units as
    ``margin``, e.g. Rank-1 points). H0: delta <= -margin. Non-inferior at level
    ``alpha`` iff the one-sided (1 - alpha) lower bound (the alpha-quantile) > -margin.
    Equivalent (TOST) iff the (1 - 2 alpha) two-sided CI lies inside (-margin, +margin).
    """

    s = np.asarray(samples, dtype=np.float64).reshape(-1)
    if margin <= 0:
        raise ValueError("margin must be > 0")
    lower = float(np.quantile(s, alpha))
    upper = float(np.quantile(s, 1 - alpha))
    p_ni = float((np.sum(s <= -margin) + 1) / (s.size + 1))
    return {
        "margin": float(margin),
        "alpha": float(alpha),
        "observed": None if observed is None else float(observed),
        "lower_one_sided": lower,
        "upper_one_sided": upper,
        "noninferior": bool(lower > -margin),
        "equivalent": bool(lower > -margin and upper < margin),
        "p_noninferiority": p_ni,
    }

"""Agentic & task evaluation — success over multiple stochastic attempts.

An agent is stochastic: run the same task twice and it may pass once and fail once.
So "did it work?" becomes "how often, over how many tries?" — and the headline
metric is **pass@k**: the chance that *at least one* of k samples succeeds. Its honest
companion is **pass@1**, what a user gets on a single try.

A "task" here is summarized by ``(n_samples, n_correct)``: you ran it ``n`` times and
``c`` succeeded. ``pass_at_k`` is the unbiased estimator (Chen et al., 2021), which
avoids the optimistic bias of just checking whether any of your first k happened to
pass. Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

from math import comb


def pass_at_k(n: int, c: int, k: int) -> float:
    """Unbiased pass@k for one task: the probability that k samples drawn (without
    replacement) from the n you ran contain at least one of the c correct ones.

    pass@k = 1 − C(n−c, k) / C(n, k). With k=1 this is just c/n (pass@1)."""
    if k <= 0 or c <= 0:
        return 0.0
    if n - c < k:  # fewer than k failures exist, so any k samples must include a pass
        return 1.0
    return 1.0 - comb(n - c, k) / comb(n, k)


def pass_hat_k(n: int, c: int, k: int) -> float:
    """Unbiased pass^k ("pass hat k") for one task: the probability that k samples drawn
    without replacement from the n you ran are *all* among the c correct ones.

    pass^k = C(c, k) / C(n, k). Where pass@k asks "did any of k tries work?", pass^k asks
    "would all k have worked?" -- the reliability question for an agent that acts on
    someone's behalf. When the n trials are independent, each succeeding with probability p,
    its expectation is p**k (tau-bench, arXiv 2406.12045, introduced the metric); trials that
    fail together, such as retries that share a cause of failure, make it larger.

    Parameters
    ----------
    n : int
        Trials run on the task (n >= 1).
    c : int
        Trials that succeeded (0 <= c <= n).
    k : int
        Trials the metric asks about (1 <= k <= n).

    Returns
    -------
    float
        The estimate, in [0, 1].

    Examples
    --------
    >>> pass_hat_k(10, 3, 1)           # k = 1 is pass@1, c / n
    0.3
    >>> round(pass_hat_k(10, 8, 5), 4)  # C(8,5) / C(10,5) = 56 / 252
    0.2222
    >>> pass_hat_k(10, 4, 5)           # fewer successes than k: never all k
    0.0
    """
    for name, value in (("n", n), ("c", c), ("k", k)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an int, got {value!r}")
    if not 0 <= c <= n or not 1 <= k <= n:
        raise ValueError(f"need 1 <= k <= n and 0 <= c <= n, got n={n}, c={c}, k={k}")
    if c < k:  # fewer successes than k: known without the binomials
        return 0.0
    if c == n:
        return 1.0
    return comb(c, k) / comb(n, k)


def mean_pass_hat_k(tasks: list[tuple[int, int]], k: int) -> float:
    """Average pass^k across a suite; each task is ``(n_samples, n_correct)``.

    Parameters
    ----------
    tasks : list of (int, int)
        One ``(n, c)`` pair per task: samples run, samples correct.
    k : int
        Trials that must all succeed; at most every task's ``n``.

    Returns
    -------
    float
        The unweighted mean of :func:`pass_hat_k` over the tasks.

    Raises
    ------
    ValueError
        ``tasks`` is empty, or a task fails :func:`pass_hat_k`'s checks.

    Examples
    --------
    >>> mean_pass_hat_k([(4, 4), (4, 2)], 2)   # (1 + 1/6) / 2
    0.5833333333333334
    """
    if not tasks:
        raise ValueError("tasks is empty")
    return sum(pass_hat_k(n, c, k) for n, c in tasks) / len(tasks)


def mean_pass_at_k(tasks: list[tuple[int, int]], k: int) -> float:
    """Average pass@k across a suite of tasks; each task is ``(n_samples, n_correct)``.
    This is how a benchmark like HumanEval or SWE-bench reports a single pass@k."""
    if not tasks:
        return 0.0
    return sum(pass_at_k(n, c, k) for n, c in tasks) / len(tasks)

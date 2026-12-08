"""Trials: run a stochastic agent many times, and grade both where it ended and how it got there.

One run of an agent is one draw. ``run_trials`` runs a **seeded stochastic scripted policy** over
a suite of tasks, ``n_trials`` times each, every trial in a fresh world, so the whole table is
reproducible. Each trial gets two grades:

- ``grade_outcome``: is the world's **end state** the one the task expects?
- ``grade_trajectory``: did the run make the **required steps, in order**, and **no forbidden
  step**? Steps are tool names; this grader does not look at arguments, so a call with a wrong
  argument still counts as the right step. That limit is deliberate and visible: it is how a
  correct-looking path can end in the wrong state.

``reliability_table`` turns the outcome counts into pass@k and pass^k for k = 1..K with the
estimators in ``mini_eval.agent`` (no reimplementation here). pass@k asks whether at least one of
k tries succeeds; pass^k whether all k do. Two agents can share a pass@1 and differ completely in
pass^k: one that fails the same tasks every time, and one that fails at random.

``disagreements`` lists the runs where the two grades disagree:

- ``right_state_wrong_path``: the end state is right but the path is not (a required check was
  skipped, or the agent did nothing on a task whose right end state is "nothing changed");
- ``right_path_wrong_state``: the graded path is right but the end state is wrong.

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Protocol

from mini_agent.loop import Policy, run_agent
from mini_eval.agent import mean_pass_at_k, mean_pass_hat_k

from .compaction import _strings
from .tools import ToolSpec

# _trial_seed(seed, i, j) = seed * SEED_STRIDE + i * TASK_STRIDE + j stays distinct, within a
# run and across consecutive base seeds, only while j < TASK_STRIDE and i <= MAX_TASKS - 1.
SEED_STRIDE = 1_000_003
TASK_STRIDE = 1_009
MAX_TRIALS = TASK_STRIDE  # trials per task
MAX_TASKS = (SEED_STRIDE - TASK_STRIDE) // TASK_STRIDE + 1  # 991 tasks

DISAGREEMENT_KINDS: dict[str, str] = {
    "right_state_wrong_path": "the end state is right, but the path skipped a required step or "
    "took a forbidden one",
    "right_path_wrong_state": "the graded path is right (required steps in order, none "
    "forbidden), but the end state is wrong",
}


@dataclass(frozen=True)
class Task:
    """One task in a suite: the goal, the end state it should leave, and the path rules.

    Parameters
    ----------
    id : str
        Unique within the suite.
    goal : str
        What the agent is asked.
    expected_state : object
        The world's ``state()`` a correct run leaves; compared with ``==``.
    required : tuple of str, optional
        Tool names that must appear in this order (other calls may come between them). A
        sequence of names, never a bare string.
    forbidden : tuple of str, optional
        Tool names that must not appear at all. A sequence of names, never a bare string.

    Raises
    ------
    ValueError
        An empty ``id`` or a blank ``goal``, or a tool both required and forbidden.
    TypeError
        ``required`` or ``forbidden`` is a bare string or holds a non-string.

    Examples
    --------
    >>> Task("T1", "refund 18342", frozenset({"18342"}), ("order_status", "start_refund")).id
    'T1'
    >>> Task("T1", "refund 18342", None, required="order_status")
    Traceback (most recent call last):
    TypeError: required must be a sequence of str, not a single str: 'order_status'
    """

    id: str
    goal: str
    expected_state: object
    required: tuple[str, ...] = ()
    forbidden: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.id, str) or not self.id:
            raise ValueError(f"id must be a non-empty str, got {self.id!r}")
        if not isinstance(self.goal, str) or not self.goal.strip():
            raise ValueError(f"goal of task {self.id!r} must be a non-empty str, got {self.goal!r}")
        object.__setattr__(self, "required", _strings(self.required, "required"))
        object.__setattr__(self, "forbidden", _strings(self.forbidden, "forbidden"))
        both = sorted(set(self.required) & set(self.forbidden))
        if both:
            raise ValueError(f"task {self.id!r} both requires and forbids {both}")


@dataclass(frozen=True)
class Grade:
    """A pass or fail, and why.

    Examples
    --------
    >>> Grade(True, "end state matches").passed
    True
    """

    passed: bool
    reason: str


def grade_outcome(task: Task, end_state: object) -> Grade:
    """Grade the end state against the task's expected state.

    Parameters
    ----------
    task : Task
    end_state : object
        The world's state after the run.

    Returns
    -------
    Grade

    Examples
    --------
    >>> t = Task("T1", "refund 18342", frozenset({"18342"}))
    >>> grade_outcome(t, frozenset({"18342"})).passed
    True
    >>> grade_outcome(t, frozenset()).reason
    'expected end state {18342}, found {}'
    >>> grade_outcome(Task("T9", "count", 3), 4).reason
    'expected end state 3, found 4'
    """
    if not isinstance(task, Task):
        raise TypeError(f"task must be a Task, got {type(task).__name__}: {task!r}")
    if end_state == task.expected_state:
        return Grade(True, "end state matches")
    return Grade(
        False, f"expected end state {_show(task.expected_state)}, found {_show(end_state)}"
    )


def _show(state: object) -> str:
    """A readable form of an end state: a set as ``{a, b}`` in sorted order, else its repr.

    Examples
    --------
    >>> _show(frozenset({"b", "a"})), _show(frozenset()), _show({"k": 1})
    ('{a, b}', '{}', "{'k': 1}")
    """
    if isinstance(state, (set, frozenset)):
        return "{" + ", ".join(sorted(map(str, state))) + "}"
    return repr(state)


def grade_trajectory(task: Task, tools_called: Sequence[str]) -> Grade:
    """Grade the path: required tools in order, and no forbidden tool.

    Parameters
    ----------
    task : Task
    tools_called : sequence of str
        Tool names in call order (``AgentTrace.tools_called``).

    Returns
    -------
    Grade
        Fails naming the first required step missing or out of order, and every forbidden step
        taken.

    Examples
    --------
    >>> t = Task("T1", "g", None, required=("order_status", "policy_lookup", "start_refund"))
    >>> grade_trajectory(t, ["order_status", "policy_lookup", "start_refund"]).passed
    True
    >>> grade_trajectory(t, ["order_status", "start_refund"]).reason
    'required step missing or out of order: policy_lookup (order_status -> policy_lookup -> \
start_refund)'
    >>> no_refund = Task("T2", "g", None, forbidden=("start_refund",))
    >>> grade_trajectory(no_refund, ["start_refund"]).reason
    'forbidden step taken: start_refund'
    """
    if not isinstance(task, Task):
        raise TypeError(f"task must be a Task, got {type(task).__name__}: {task!r}")
    called = list(tools_called)
    problems = []
    position = 0
    for step in task.required:
        if step in called[position:]:
            position = called.index(step, position) + 1
        else:
            order = " -> ".join(task.required)
            problems.append(f"required step missing or out of order: {step} ({order})")
            break
    taken = [name for name in task.forbidden if name in called]
    if taken:
        problems.append(f"forbidden step taken: {', '.join(taken)}")
    if problems:
        return Grade(False, "; ".join(problems))
    return Grade(True, "required steps in order; no forbidden step")


class World(Protocol):
    """A fresh environment for one trial: its tools, and its end state for grading."""

    def tools(self) -> Sequence[ToolSpec]:
        """The tools the agent may call, bound to this world."""
        ...

    def state(self) -> object:
        """The end state, compared with a task's ``expected_state``."""
        ...


@dataclass(frozen=True)
class TrialRecord:
    """One trial of one task, with both grades.

    Examples
    --------
    >>> r = TrialRecord("a", "T1", 0, "complete", ("order_status",), "ok",
    ...                 Grade(True, ""), Grade(False, ""))
    >>> r.outcome.passed and not r.trajectory.passed
    True
    """

    agent: str
    task_id: str
    trial: int
    status: str
    tools_called: tuple[str, ...]
    answer: str
    outcome: Grade
    trajectory: Grade


@dataclass
class TrialReport:
    """Every trial of one agent over a suite.

    Examples
    --------
    >>> rep = TrialReport("a", 2, ["T1"], [])
    >>> rep.agent, rep.n_trials
    ('a', 2)
    """

    agent: str
    n_trials: int
    task_ids: list[str]
    records: list[TrialRecord] = field(default_factory=list)

    def counts(self) -> list[tuple[int, int]]:
        """``(n, c)`` per task, in suite order: trials run, and trials whose outcome passed.

        Examples
        --------
        >>> g, b = Grade(True, ""), Grade(False, "")
        >>> recs = [TrialRecord("a", "T1", i, "complete", (), "", outcome, g)
        ...         for i, outcome in enumerate([g, b])]
        >>> TrialReport("a", 2, ["T1"], recs).counts()
        [(2, 1)]
        """
        out = []
        for task_id in self.task_ids:
            rows = [r for r in self.records if r.task_id == task_id]
            out.append((len(rows), sum(r.outcome.passed for r in rows)))
        return out


def _trial_seed(seed: int, task_index: int, trial: int) -> int:
    """A reproducible integer seed per (task, trial), distinct within the documented limits.

    The seeds are distinct for up to ``MAX_TRIALS`` (1,009) trials per task and ``MAX_TASKS``
    (991) tasks; past either, two trials would share a seed (``_trial_seed(5, 0, 1009) ==
    _trial_seed(5, 1, 0)``), so the function refuses them. The formula is kept as it is because
    the guide's reliability demo was computed with it.

    Raises
    ------
    ValueError
        ``trial`` is not in ``0..MAX_TRIALS - 1`` or ``task_index`` not in ``0..MAX_TASKS - 1``.

    Examples
    --------
    >>> _trial_seed(2026, 0, 0), _trial_seed(2026, 1, 0)
    (2026006078, 2026007087)
    >>> _trial_seed(5, 0, 1009)
    Traceback (most recent call last):
    ValueError: trial must be in 0..1008 so the seeds stay distinct, got 1009
    """
    if not 0 <= trial < MAX_TRIALS:
        raise ValueError(
            f"trial must be in 0..{MAX_TRIALS - 1} so the seeds stay distinct, got {trial}"
        )
    if not 0 <= task_index < MAX_TASKS:
        raise ValueError(
            f"task_index must be in 0..{MAX_TASKS - 1} so the seeds stay distinct, got {task_index}"
        )
    return seed * SEED_STRIDE + task_index * TASK_STRIDE + trial


def run_trials(
    make_policy: Callable[[random.Random], Policy],
    suite: Sequence[Task],
    make_world: Callable[[], World],
    *,
    n_trials: int,
    seed: int,
    agent: str = "agent",
    max_steps: int = 8,
) -> TrialReport:
    """Run a seeded stochastic policy ``n_trials`` times on every task, each in a fresh world.

    Parameters
    ----------
    make_policy : callable
        ``make_policy(rng) -> Policy``; the policy draws all its randomness from ``rng``.
    suite : sequence of Task
        At least one task and at most ``MAX_TASKS`` (991); ids unique.
    make_world : callable
        Returns a fresh ``World`` (``tools()`` and ``state()``) for each trial.
    n_trials : int
        Trials per task, from 1 to ``MAX_TRIALS`` (1,009).
    seed : int
        Base seed; trial ``j`` of task ``i`` uses ``seed * 1_000_003 + i * 1_009 + j``, which is
        distinct for every trial within those limits.
    agent : str, optional
        A label for the report.
    max_steps : int, optional
        ``run_agent``'s step budget, ``>= 1``.

    Returns
    -------
    TrialReport

    Raises
    ------
    ValueError
        An empty suite or one longer than ``MAX_TASKS``, repeated task ids, ``n_trials`` outside
        ``1..MAX_TRIALS``, a non-int seed, or ``max_steps`` < 1.

    Examples
    --------
    >>> from mini_agent import Action, Finish
    >>> class Counter:
    ...     def __init__(self): self.n = 0
    ...     def tools(self):
    ...         return [ToolSpec("bump", "Add one.", fn=self.bump)]
    ...     def bump(self):
    ...         self.n += 1
    ...         return "ok"
    ...     def state(self): return self.n
    >>> def make_policy(rng):
    ...     def pol(goal, steps):
    ...         if not steps and rng.random() < 0.5:
    ...             return ("bump", Action("bump", {}))
    ...         return ("stop", Finish("done"))
    ...     return pol
    >>> rep = run_trials(make_policy, [Task("T1", "bump once", 1, ("bump",))], Counter,
    ...                  n_trials=20, seed=7)
    >>> rep.counts() == run_trials(make_policy, [Task("T1", "bump once", 1, ("bump",))], Counter,
    ...                            n_trials=20, seed=7).counts()
    True
    """
    if not suite:
        raise ValueError("suite is empty; there is nothing to run")
    if len(suite) > MAX_TASKS:
        raise ValueError(
            f"suite has {len(suite)} tasks; at most {MAX_TASKS} keep the per-trial seeds distinct"
        )
    ids = [t.id for t in suite]
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise ValueError(f"task ids must be unique; repeated: {repeated}")
    if (
        isinstance(n_trials, bool)
        or not isinstance(n_trials, int)
        or not 1 <= n_trials <= MAX_TRIALS
    ):
        raise ValueError(
            f"n_trials must be an int in 1..{MAX_TRIALS} (beyond that two trials would share a "
            f"seed), got {n_trials!r}"
        )
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError(f"seed must be an int, got {seed!r}")
    if isinstance(max_steps, bool) or not isinstance(max_steps, int) or max_steps < 1:
        raise ValueError(f"max_steps must be an int >= 1, got {max_steps!r}")
    report = TrialReport(agent=agent, n_trials=n_trials, task_ids=ids)
    for i, task in enumerate(suite):
        for j in range(n_trials):
            world = make_world()
            policy = make_policy(random.Random(_trial_seed(seed, i, j)))
            tools = [spec.as_tool() for spec in world.tools()]
            trace = run_agent(task.goal, tools, policy, max_steps=max_steps)
            called = tuple(trace.tools_called)
            report.records.append(
                TrialRecord(
                    agent=agent,
                    task_id=task.id,
                    trial=j,
                    status=trace.status,
                    tools_called=called,
                    answer=trace.answer,
                    outcome=grade_outcome(task, world.state()),
                    trajectory=grade_trajectory(task, called),
                )
            )
    return report


def reliability_table(counts: Sequence[tuple[int, int]], k_max: int | None = None) -> list[dict]:
    """pass@k and pass^k for k = 1..k_max, averaged over tasks with ``mini_eval.agent``.

    Parameters
    ----------
    counts : sequence of (int, int)
        ``(n, c)`` per task, as ``TrialReport.counts()`` returns.
    k_max : int, optional
        The largest k; at most the smallest ``n``. Defaults to the smallest ``n``.

    Returns
    -------
    list of dict
        ``{"k": k, "pass_at_k": float, "pass_hat_k": float}`` per k, unrounded.

    Raises
    ------
    ValueError
        ``counts`` is empty, or ``k_max`` is not an int in ``1..min(n)``.

    Examples
    --------
    >>> rows = reliability_table([(4, 4), (4, 2)], k_max=2)
    >>> [(r["k"], round(r["pass_at_k"], 4), round(r["pass_hat_k"], 4)) for r in rows]
    [(1, 0.75, 0.75), (2, 0.9167, 0.5833)]
    """
    counts = list(counts)
    if not counts:
        raise ValueError("counts is empty")
    smallest = min(n for n, _ in counts)
    k_max = smallest if k_max is None else k_max
    if isinstance(k_max, bool) or not isinstance(k_max, int) or not 1 <= k_max <= smallest:
        raise ValueError(f"k_max must be an int in 1..{smallest} (the smallest n), got {k_max!r}")
    return [
        {"k": k, "pass_at_k": mean_pass_at_k(counts, k), "pass_hat_k": mean_pass_hat_k(counts, k)}
        for k in range(1, k_max + 1)
    ]


@dataclass(frozen=True)
class Disagreement:
    """A trial whose outcome grade and trajectory grade disagree.

    Examples
    --------
    >>> g, b = Grade(True, ""), Grade(False, "skipped a check")
    >>> d = Disagreement("right_state_wrong_path", TrialRecord("a", "T1", 0, "complete", (), "",
    ...                                                        g, b))
    >>> d.kind
    'right_state_wrong_path'
    """

    kind: str
    record: TrialRecord


def disagreements(report: TrialReport) -> list[Disagreement]:
    """The trials where the two grades disagree, in run order, labelled by direction.

    Examples
    --------
    >>> g, b = Grade(True, ""), Grade(False, "")
    >>> recs = [TrialRecord("a", "T1", 0, "complete", (), "", g, b),
    ...         TrialRecord("a", "T1", 1, "complete", (), "", b, g),
    ...         TrialRecord("a", "T1", 2, "complete", (), "", g, g)]
    >>> [d.kind for d in disagreements(TrialReport("a", 3, ["T1"], recs))]
    ['right_state_wrong_path', 'right_path_wrong_state']
    """
    if not isinstance(report, TrialReport):
        raise TypeError(f"report must be a TrialReport, got {type(report).__name__}: {report!r}")
    out = []
    for r in report.records:
        if r.outcome.passed and not r.trajectory.passed:
            out.append(Disagreement("right_state_wrong_path", r))
        elif r.trajectory.passed and not r.outcome.passed:
            out.append(Disagreement("right_path_wrong_state", r))
    return out

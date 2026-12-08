"""The harness: the agent loop plus everything around the model that keeps it on budget and safe.

``mini_agent.run_agent`` is the loop and its guards. A harness adds the accounting a real run
needs, and ``run_harness`` makes each piece explicit:

- **Context accounting per step.** Before each call it builds the context the model would read
  (instructions, tool definitions, the goal, then every earlier step) and records its size.
- **A trigger for clearing or compaction.** When that context passes
  ``compact_at x context_budget``, it first applies the configured edit: clearing, which replaces
  older tool results with placeholders (``compaction="clear"``), or compaction, which folds older
  steps into one summary (``"compact"``). The two are different operations with different losses
  (``mini_harness.compaction``); ``compact_at`` triggers whichever is configured.
- **The permission gate**, with the taint rule, from ``mini_harness.permissions``.
- **Stop conditions**, each with its own status: ``complete`` (the policy finished),
  ``max_steps`` (the step budget), ``token_budget`` (the next call's input, its context, would
  take the run's spend past ``token_budget``; the output cannot be known in advance, so the final
  spend, a finishing call included, can pass the cap by one call's output), ``loop_detected``
  (the same tool and arguments twice in the recent window, with exactly ``mini_agent``'s
  semantics), and ``context_overflow`` (even after clearing or compaction the context exceeds its
  budget, so no call could be made).

Tool errors become actionable observations (``tools.error_observation``); unknown tools get
``run_agent``'s observation, word for word.

Simplification, stated: the scripted policy is handed the full step list (the run's log), not
the compacted window, because scripted policies read earlier observations by position. A model
would read only the window, so whatever compaction dropped it could no longer use;
``compaction.simulate_session`` measures that loss directly.

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from mini_agent.loop import Action, AgentTrace, Finish, Policy, Step
from mini_agent.loop import _signature as loop_signature  # shared, so loop detection is identical

from .compaction import (
    Edit,
    Summarizer,
    _plural,
    clear_tool_results,
    compact,
    extractive_summary,
)
from .context import Context, Segment, agent_prefix, render_action, step_segments
from .permissions import Approver, Gate, GateEvent, PermissionPolicy, deny_all
from .tokens import count_tokens
from .tools import ToolSpec, _check_loop_limits, error_observation

STOP_REASONS: tuple[str, ...] = (
    "complete",
    "max_steps",
    "token_budget",
    "loop_detected",
    "context_overflow",
)
COMPACTIONS: tuple[str, ...] = ("clear", "compact")


@dataclass(frozen=True)
class HarnessStep:
    """One call of the loop, with its accounting.

    Attributes
    ----------
    n : int
        1-based step number.
    step : mini_agent Step
        Thought, action and observation, as ``run_agent`` would record them.
    context_tokens : int
        The context this call read, after any compaction before it.
    by_role : dict of str to int
        That context by role.
    spent_tokens : int
        The run's spend after this call: every call's input plus its output, cumulative.
    event : str
        The clearing or compaction done just before this call, or "".
    gate : GateEvent or None
        The gate's decision on this step's action, when there was one.

    Examples
    --------
    >>> HarnessStep(1, Step("t", None, "(finished)"), 120, {}, 130, "", None).spent_tokens
    130
    """

    n: int
    step: Step
    context_tokens: int
    by_role: dict[str, int]
    spent_tokens: int
    event: str = ""
    gate: GateEvent | None = None


@dataclass
class HarnessTrace:
    """A ``run_harness`` run: the agent trace, the per-step accounting, and why it stopped.

    Attributes
    ----------
    trace : AgentTrace
        ``status`` is one of ``STOP_REASONS``.
    steps : list of HarnessStep
    spent : int
        Total input plus output tokens over the calls made. It can exceed ``token_budget`` by up
        to one call's output (see ``run_harness``).
    events : list of (int, str)
        Every clearing or compaction: the step it preceded, or would have preceded when the run
        stopped before that call, and what it did.
    unmatched_rules : list of str
        Permission rule patterns that matched none of the run's tools (often a typo); empty
        without a permission policy.

    Examples
    --------
    >>> HarnessTrace(AgentTrace(goal="g", status="max_steps")).stop_reason
    'max_steps'
    """

    trace: AgentTrace
    steps: list[HarnessStep] = field(default_factory=list)
    spent: int = 0
    events: list[tuple[int, str]] = field(default_factory=list)
    unmatched_rules: list[str] = field(default_factory=list)

    @property
    def stop_reason(self) -> str:
        """Why the run ended; the trace's status.

        Examples
        --------
        >>> HarnessTrace(AgentTrace(goal="g")).stop_reason
        'complete'
        """
        return self.trace.status


def _check_args(
    context_budget: int,
    token_budget: int,
    max_steps: int,
    compact_at: float,
    compaction: str,
    keep_last: int,
    permission: PermissionPolicy | None,
    *,
    summarize: Summarizer,
    approver: Approver,
    loop_window: int,
    max_obs_chars: int,
) -> None:
    """Check every ``run_harness`` setting up front, so a bad one fails before any call is made.

    Examples
    --------
    >>> _check_args(2000, 20000, 8, 0.8, "clear", 2, None, summarize=extractive_summary,
    ...             approver=deny_all, loop_window=1, max_obs_chars=4000)
    Traceback (most recent call last):
    ValueError: loop_window must be an int >= 2 (a smaller window can never see a repeat), got 1
    """
    for name, value, low in (
        ("context_budget", context_budget, 1),
        ("token_budget", token_budget, 1),
        ("keep_last", keep_last, 0),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < low:
            raise ValueError(f"{name} must be an int >= {low}, got {value!r}")
    _check_loop_limits(max_steps, loop_window, max_obs_chars)
    if isinstance(compact_at, bool) or not isinstance(compact_at, (int, float)):
        raise ValueError(f"compact_at must be a number in (0, 1], got {compact_at!r}")
    if not 0 < compact_at <= 1:
        raise ValueError(f"compact_at must be a number in (0, 1], got {compact_at!r}")
    if compaction not in COMPACTIONS:
        raise ValueError(f"compaction must be one of {COMPACTIONS}, got {compaction!r}")
    if permission is not None and not isinstance(permission, PermissionPolicy):
        raise TypeError(f"permission must be a PermissionPolicy or None, got {permission!r}")
    if not callable(summarize):
        raise TypeError(f"summarize must be callable, got {summarize!r}")
    if not callable(approver):
        raise TypeError(f"approver must be callable, got {approver!r}")


def _edit(history: list[Segment], compaction: str, keep_last: int, summarize: Summarizer) -> Edit:
    """Apply the configured compaction to the step history (never to the prefix or goal)."""
    if compaction == "clear":
        return clear_tool_results(history, keep_last)
    return compact(history, keep_last, summarize)


def _observe(
    decision: Action,
    spec: ToolSpec | None,
    registry: dict[str, ToolSpec],
    gate: Gate | None,
    n: int,
) -> str:
    """Run one action through the gate (if any); errors become actionable observations."""
    if spec is None:
        return (
            f"Tool error: no tool named '{decision.tool}'. "
            f"Available: {', '.join(sorted(registry))}."
        )
    try:
        if gate is not None:
            return gate.invoke(spec, decision.args, n)
        return str(spec.fn(**decision.args))  # type: ignore[misc]  # checked in run_harness
    except Exception as e:  # surfaced, not raised: the policy can read it, as in run_agent
        return error_observation(spec, e, decision.args)


def run_harness(
    goal: str,
    tools: Sequence[ToolSpec],
    policy: Policy,
    *,
    instructions: str,
    context_budget: int,
    token_budget: int,
    max_steps: int = 8,
    compact_at: float = 0.8,
    compaction: str = "clear",
    keep_last: int = 2,
    summarize: Summarizer = extractive_summary,
    permission: PermissionPolicy | None = None,
    approver: Approver = deny_all,
    loop_window: int = 4,
    max_obs_chars: int = 4000,
    strict_rules: bool = False,
) -> HarnessTrace:
    """Run the loop with context accounting, a clearing or compaction trigger, a gate and stops.

    Each step: build the context (instructions, tool definitions, goal, earlier steps); if it is
    past ``compact_at x context_budget``, clear or compact the step history, as ``compaction``
    says; stop with ``context_overflow`` if it is still over the budget, or with ``token_budget``
    if this call's input (its context) would take the spend past ``token_budget``; otherwise call
    the policy, add the call's input and output tokens to the spend, and act on its decision with
    ``run_agent``'s semantics (finish, loop detection, unknown tool, errors as observations,
    bounded observations).

    The output of a call cannot be known before it is made, so the check counts the input only:
    the final spend, a finishing call included, can pass ``token_budget`` by one call's output.

    Parameters
    ----------
    goal : str
    tools : sequence of ToolSpec
        Each needs an ``fn``; their definitions are in every call's context.
    policy : mini_agent Policy
    instructions : str
        The system instructions.
    context_budget : int
        The most tokens one call may read.
    token_budget : int
        The spend cap (input plus output, summed over calls). A call is not made when its input
        would pass the cap; the call's output can still carry the final spend past it.
    max_steps : int, optional
        The step budget. Default 8.
    compact_at : float, optional
        Fraction of ``context_budget`` at which the configured edit runs, clearing or compaction
        (``compaction`` chooses), in (0, 1]. Default 0.8.
    compaction : str, optional
        Which edit the trigger runs: ``"clear"`` (clearing: older tool results become
        placeholders) or ``"compact"`` (compaction: older steps become one summary). Default
        ``"clear"``.
    keep_last : int, optional
        Tool results (for ``clear``) or steps (for ``compact``) kept verbatim. Default 2.
    summarize : callable, optional
        The summarizer for ``compact``.
    permission : PermissionPolicy, optional
        The gate's policy; no gate when None.
    approver : callable, optional
        Asked when the gate says ``ask``; ``deny_all`` by default.
    loop_window, max_obs_chars : int, optional
        As in ``run_agent``; ``loop_window`` at least 2 (a smaller window never sees a repeat),
        ``max_obs_chars`` at least 1.
    strict_rules : bool, optional
        Refuse a permission rule that matches none of ``tools`` (see ``permissions.Gate``).
        Either way, such rules are listed in ``HarnessTrace.unmatched_rules``.

    Returns
    -------
    HarnessTrace

    Raises
    ------
    ValueError
        A budget, ``max_steps``, ``keep_last``, ``loop_window`` or ``max_obs_chars`` that is not
        an int in range; ``compact_at`` outside (0, 1]; an unknown ``compaction``; a tool without
        ``fn``; with ``strict_rules``, a rule that matches no tool.
    TypeError
        ``permission`` is not a ``PermissionPolicy``, or ``summarize`` or ``approver`` is not
        callable.

    Examples
    --------
    >>> from mini_agent import Action, Finish
    >>> page = ToolSpec("read_page", "Read one page.", fn=lambda n: "text " * 100)
    >>> def reader(goal, steps):
    ...     return ("next page", Action("read_page", {"n": len(steps) + 1}))
    >>> run = run_harness("Read everything", [page], reader, instructions="Read.",
    ...                   context_budget=5000, token_budget=1200, max_steps=20)
    >>> run.stop_reason, len(run.steps)
    ('token_budget', 4)
    """
    _check_args(
        context_budget,
        token_budget,
        max_steps,
        compact_at,
        compaction,
        keep_last,
        permission,
        summarize=summarize,
        approver=approver,
        loop_window=loop_window,
        max_obs_chars=max_obs_chars,
    )
    for spec in tools:
        if not isinstance(spec, ToolSpec) or spec.fn is None:
            raise ValueError(f"tools must be ToolSpecs with an fn, got {spec!r}")
    registry = {spec.name: spec for spec in tools}
    gate = (
        Gate(tools, permission, approver, strict_rules=strict_rules)
        if permission is not None
        else None
    )
    prefix = (*agent_prefix(instructions, tools), Segment("user", goal))
    history: list[Segment] = []
    run = HarnessTrace(trace=AgentTrace(goal=goal))
    if gate is not None:
        run.unmatched_rules = list(gate.unmatched_rules)
    recent: list[str] = []

    for n in range(1, max_steps + 1):
        ctx = Context((*prefix, *history), context_budget)
        event = ""
        if ctx.total > compact_at * context_budget:
            edit = _edit(history, compaction, keep_last, summarize)
            if edit.removed:
                what = (
                    _plural(len(edit.removed), "older tool result")
                    if edit.kind == "clear"
                    else _plural(len(edit.removed), "older segment") + " into a summary"
                )
                event = (
                    f"{'cleared' if edit.kind == 'clear' else 'compacted'} {what} before step "
                    f"{n}: context {ctx.total:,} -> {ctx.total - edit.tokens_saved:,} tokens"
                )
                history = list(edit.history)
                ctx = Context((*prefix, *history), context_budget)
                run.events.append((n, event))
        if ctx.overflows:
            run.trace.status = "context_overflow"
            run.trace.answer = (
                f"Stopped: the context is {ctx.total} tokens after compaction, over its "
                f"{context_budget}-token budget; no call can be made."
            )
            return run
        if run.spent + ctx.total > token_budget:
            run.trace.status = "token_budget"
            run.trace.answer = (
                f"Stopped: the next call would read {ctx.total} tokens, taking the run to "
                f"{run.spent + ctx.total} of its {token_budget}-token budget."
            )
            return run

        thought, decision = policy(goal, run.trace.steps)
        if isinstance(decision, Finish):
            run.spent += ctx.total + count_tokens(thought) + count_tokens(decision.answer)
            step = Step(thought, None, "(finished)")
            run.trace.steps.append(step)
            run.steps.append(HarnessStep(n, step, ctx.total, ctx.by_role(), run.spent, event))
            run.trace.status, run.trace.answer = "complete", decision.answer
            return run
        run.spent += ctx.total + count_tokens(thought) + count_tokens(render_action(decision))

        sig = loop_signature(decision)
        if recent.count(sig) >= 2:
            step = Step(thought, decision, "(aborted: loop detected)")
            run.trace.steps.append(step)
            run.steps.append(HarnessStep(n, step, ctx.total, ctx.by_role(), run.spent, event))
            run.trace.status = "loop_detected"
            run.trace.answer = "Aborted: the agent repeated the same action without progress."
            return run
        recent.append(sig)
        if len(recent) > loop_window:
            recent.pop(0)

        events_before = len(gate.events) if gate else 0
        observation = _observe(decision, registry.get(decision.tool), registry, gate, n)
        if len(observation) > max_obs_chars:
            observation = observation[:max_obs_chars] + " …[truncated]"
        gate_event = gate.events[-1] if gate and len(gate.events) > events_before else None
        step = Step(thought, decision, observation)
        run.trace.steps.append(step)
        history.extend(step_segments(step, n))
        run.steps.append(
            HarnessStep(n, step, ctx.total, ctx.by_role(), run.spent, event, gate_event)
        )

    run.trace.status = "max_steps"
    run.trace.answer = "Stopped: step budget exhausted before the task completed."
    return run

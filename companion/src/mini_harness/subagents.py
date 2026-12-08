"""Sub-agents: do the work in a fresh context and hand back only the result.

A sub-agent is ``mini_agent.run_agent`` started in a **fresh context**: its own instructions, its
own tool definitions, a goal, and nothing of the parent's history. When it finishes, the parent
receives only a condensed result (its status and final answer), not the pages it read or the calls
it made. That keeps the parent's context small, which is the point.

It is not free, and ``compare_isolation`` puts both sides in one result:

- **The parent's context** with every step done inline (each tool result lands in the parent's
  context and stays there) against the parent's context when each piece of work is delegated
  (each delegation adds one call and one condensed result).
- **Tokens across all contexts**: the sum, over every context that existed, of its size at its
  last call. Isolation raises it, because each sub-agent pays again for its own instructions and
  tool definitions, and the parent pays for the delegation calls and the returned results.
- **Input tokens processed**: the sum, over every call, of the context that call read; what an
  uncached bill counts. It can move either way: delegation adds calls and repeated prefixes, but
  the parent stops re-reading every bulky tool result on every later call.

Assumption: the same work is done either way. The scripted policies make the same tool calls
inline and delegated; a real sub-agent may explore more or less than the parent would have, and
that changes every number here.

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from mini_agent.loop import AgentTrace, Policy, Step, run_agent

from .context import ROLES, Segment, agent_prefix, step_segments
from .tokens import count_tokens
from .tools import ToolSpec, _check_loop_limits, paginate

CUT_MARKER = " ...[cut to fit]"
CUT_MARKER_TOKENS = count_tokens(CUT_MARKER)  # reserved inside max_return_tokens


def _by_role(segments: Sequence[Segment]) -> dict[str, int]:
    totals = dict.fromkeys(ROLES, 0)
    for s in segments:
        totals[s.role] += s.tokens
    return totals


def _call_contexts(
    prefix: Sequence[Segment], goal: str, steps: Sequence[Step], turn_offset: int = 0
) -> list[tuple[Segment, ...]]:
    """The context each call of a run read: prefix, goal, then the steps before that call."""
    history: list[Segment] = [Segment("user", goal, turn=turn_offset)]
    contexts = []
    for i, step in enumerate(steps, start=1):
        contexts.append((*prefix, *history))
        history.extend(step_segments(step, turn_offset + i))
    return contexts


@dataclass(frozen=True)
class SubagentResult:
    """What one sub-agent did, and the little that went back to the parent.

    Attributes
    ----------
    name, goal, status : str
        The sub-agent, its goal, and ``run_agent``'s status.
    returned : str
        The condensed result the parent receives: ``[name: status] answer``.
    tokens_returned : int
        Proxy tokens of ``returned``.
    tokens_inside : int
        The sub-agent's context at its last call.
    tokens_processed : int
        Summed over its calls: every token its calls read.
    calls : tuple of int
        The context tokens of each of its calls, in order.
    trace : AgentTrace
        The full inner run, for debugging; the parent never reads it.

    Examples
    --------
    >>> r = SubagentResult("a", "g", "complete", "[a: complete] ok", 5, 120, 300, (80, 100, 120),
    ...                    AgentTrace(goal="g"))
    >>> r.tokens_inside > r.tokens_returned
    True
    """

    name: str
    goal: str
    status: str
    returned: str
    tokens_returned: int
    tokens_inside: int
    tokens_processed: int
    calls: tuple[int, ...]
    trace: AgentTrace = field(repr=False)


def run_subagent(
    goal: str,
    tools: Sequence[ToolSpec],
    policy: Policy,
    *,
    instructions: str,
    name: str = "subagent",
    max_steps: int = 8,
    loop_window: int = 4,
    max_obs_chars: int = 4000,
    max_return_tokens: int | None = None,
) -> SubagentResult:
    """Run ``mini_agent.run_agent`` in a fresh context and return only a condensed result.

    Parameters
    ----------
    goal : str
        The only thing the sub-agent is told about the task.
    tools : sequence of ToolSpec
        Its tools; each needs an ``fn``. Their definitions are part of its context.
    policy : mini_agent Policy
    instructions : str
        Its system instructions, paid for in its own context.
    name : str, optional
        A label for the result.
    max_steps, loop_window, max_obs_chars : int, optional
        Passed to ``run_agent``: ``max_steps`` and ``max_obs_chars`` at least 1, ``loop_window``
        at least 2 (a smaller window never sees a repeat).
    max_return_tokens : int, optional
        Cap on the condensed result, in proxy tokens, marker included: a longer result is cut
        and ends with ``CUT_MARKER`` (``" ...[cut to fit]"``, whose tokens count toward the
        cap), so the parent can see it was cut. More than ``CUT_MARKER_TOKENS``. No cap by
        default.

    Returns
    -------
    SubagentResult

    Raises
    ------
    ValueError
        ``max_return_tokens`` is neither None nor an int greater than ``CUT_MARKER_TOKENS``;
        ``instructions`` is empty; a guard setting is out of range.

    Examples
    --------
    >>> from mini_agent import Action, Finish
    >>> read = ToolSpec("read_doc", "Read a document.", fn=lambda doc_id: "word " * 300)
    >>> def pol(goal, steps):
    ...     if not steps:
    ...         return ("read it", Action("read_doc", {"doc_id": "d1"}))
    ...     return ("done", Finish("FACT: the doc is 300 words long."))
    >>> r = run_subagent("Measure d1", [read], pol, instructions="Answer briefly.", name="reader")
    >>> r.returned
    '[reader: complete] FACT: the doc is 300 words long.'
    >>> r.tokens_inside > 300 > r.tokens_returned
    True
    >>> cut = run_subagent("Measure d1", [read], pol, instructions="Answer.", max_return_tokens=10)
    >>> cut.returned, cut.tokens_returned
    ('[subagent: ...[cut to fit]', 10)
    """
    if max_return_tokens is not None and (
        isinstance(max_return_tokens, bool)
        or not isinstance(max_return_tokens, int)
        or max_return_tokens <= CUT_MARKER_TOKENS
    ):
        raise ValueError(
            f"max_return_tokens must be None or an int > {CUT_MARKER_TOKENS} (the cut marker's "
            f"tokens count toward the cap), got {max_return_tokens!r}"
        )
    _check_loop_limits(max_steps, loop_window, max_obs_chars)
    prefix = agent_prefix(instructions, tools)
    trace = run_agent(
        goal,
        [t.as_tool() for t in tools],
        policy,
        max_steps=max_steps,
        loop_window=loop_window,
        max_obs_chars=max_obs_chars,
    )
    calls = [sum(s.tokens for s in ctx) for ctx in _call_contexts(prefix, goal, trace.steps)]
    returned = f"[{name}: {trace.status}] {trace.answer}"
    if max_return_tokens is not None and count_tokens(returned) > max_return_tokens:
        room = max_return_tokens - CUT_MARKER_TOKENS  # the marker is paid for inside the cap
        returned = paginate(returned, room).text.rstrip() + CUT_MARKER
    return SubagentResult(
        name=name,
        goal=goal,
        status=trace.status,
        returned=returned,
        tokens_returned=count_tokens(returned),
        tokens_inside=calls[-1] if calls else 0,
        tokens_processed=sum(calls),
        calls=tuple(calls),
        trace=trace,
    )


@dataclass(frozen=True)
class Subtask:
    """One piece of delegable work: who does it, the goal, the policy, and its tools.

    Examples
    --------
    >>> Subtask("north", "Read North's terms", lambda g, s: None, ()).name
    'north'
    """

    name: str
    goal: str
    policy: Policy
    tools: Sequence[ToolSpec]


@dataclass(frozen=True)
class CallPoint:
    """One call in a run's timeline, with the parent's context at that moment.

    Attributes
    ----------
    who : str
        ``"parent"``, or the sub-agent making the call.
    parent : dict of str to int
        The parent's context by role, as it stands at this call.
    parent_total : int
        The parent's context in tokens.
    own_total : int
        The context this call read: the parent's, or the sub-agent's own.

    Examples
    --------
    >>> CallPoint("parent", {"user": 9}, 9, 9).who
    'parent'
    """

    who: str
    parent: dict[str, int]
    parent_total: int
    own_total: int


@dataclass
class IsolationReport:
    """Both sides of the isolation trade-off for one task.

    Attributes
    ----------
    inline, delegated : list of CallPoint
        Every call, in order, with the parent's context at that call.
    results : list of SubagentResult
        The delegated runs.
    inline_total : int
        Tokens across all contexts, inline: the one context's size at its last call.
    delegated_total : int
        Tokens across all contexts, delegated: the parent's last context plus each sub-agent's.
    inline_processed, delegated_processed : int
        Input tokens processed: every call's context, summed.

    Examples
    --------
    >>> rep = IsolationReport([CallPoint("parent", {}, 900, 900)],
    ...                       [CallPoint("parent", {}, 300, 300)], [], 900, 1100, 900, 700)
    >>> rep.inline_peak, rep.delegated_parent_peak
    (900, 300)
    """

    inline: list[CallPoint]
    delegated: list[CallPoint]
    results: list[SubagentResult]
    inline_total: int
    delegated_total: int
    inline_processed: int
    delegated_processed: int

    @property
    def inline_peak(self) -> int:
        """The parent's largest context when every step is inline.

        Examples
        --------
        >>> IsolationReport([CallPoint("parent", {}, 5, 5)], [], [], 5, 5, 5, 5).inline_peak
        5
        """
        return max((p.parent_total for p in self.inline), default=0)

    @property
    def delegated_parent_peak(self) -> int:
        """The parent's largest context when the work is delegated.

        Examples
        --------
        >>> IsolationReport([], [CallPoint("p", {}, 4, 4)], [], 0, 4, 0, 4).delegated_parent_peak
        4
        """
        return max((p.parent_total for p in self.delegated), default=0)


def delegate_tool() -> ToolSpec:
    """The parent's one tool when it delegates: hand a goal to a named sub-agent.

    Examples
    --------
    >>> delegate_tool().required
    ('agent', 'goal')
    """
    schema = {
        "type": "object",
        "properties": {
            "agent": {"type": "string", "description": "Which sub-agent does the work."},
            "goal": {"type": "string", "description": "Everything the sub-agent needs to know."},
        },
        "required": ["agent", "goal"],
    }
    return ToolSpec(
        "delegate",
        "Hand a self-contained piece of work to a sub-agent with a fresh context; you get back "
        "only its final answer.",
        schema,
    )


def _inline_run(
    goal: str,
    subtasks: Sequence[Subtask],
    parent_instructions: str,
    max_steps: int,
    max_obs_chars: int,
) -> tuple[list[CallPoint], int]:
    tools: dict[str, ToolSpec] = {}
    for sub in subtasks:
        for spec in sub.tools:
            tools.setdefault(spec.name, spec)
    prefix = agent_prefix(parent_instructions, list(tools.values()))
    history: list[Segment] = [Segment("user", goal)]
    points: list[CallPoint] = []
    turn = 0
    for sub in subtasks:
        trace = run_agent(
            sub.goal,
            [t.as_tool() for t in sub.tools],
            sub.policy,
            max_steps=max_steps,
            max_obs_chars=max_obs_chars,
        )
        for step in trace.steps:
            turn += 1
            ctx = (*prefix, *history)
            total = sum(s.tokens for s in ctx)
            points.append(CallPoint("parent", _by_role(ctx), total, total))
            history.extend(step_segments(step, turn))
        history.append(Segment("assistant", trace.answer, turn=turn))  # the parent's own finding
    ctx = (*prefix, *history)  # the final call, which writes the recommendation
    total = sum(s.tokens for s in ctx)
    points.append(CallPoint("parent", _by_role(ctx), total, total))
    return points, total


def _delegated_run(
    goal: str,
    subtasks: Sequence[Subtask],
    parent_instructions: str,
    subagent_instructions: str,
    max_steps: int,
    max_obs_chars: int,
) -> tuple[list[CallPoint], list[SubagentResult], int]:
    prefix = agent_prefix(parent_instructions, [delegate_tool()])
    history: list[Segment] = [Segment("user", goal)]
    points: list[CallPoint] = []
    results: list[SubagentResult] = []
    for turn, sub in enumerate(subtasks, start=1):
        ctx = (*prefix, *history)
        total = sum(s.tokens for s in ctx)
        parent_roles = _by_role(ctx)
        points.append(CallPoint("parent", parent_roles, total, total))  # the delegating call
        result = run_subagent(
            sub.goal,
            sub.tools,
            sub.policy,
            instructions=subagent_instructions,
            name=sub.name,
            max_steps=max_steps,
            max_obs_chars=max_obs_chars,
        )
        results.append(result)
        points.extend(CallPoint(sub.name, parent_roles, total, own) for own in result.calls)
        call = f"delegate(agent={sub.name!r}, goal={sub.goal!r})"
        history.append(Segment("assistant", f"Delegate the {sub.name} work.", turn=turn))
        history.append(Segment("tool_call", call, name="delegate", turn=turn))
        history.append(Segment("tool_result", result.returned, name="delegate", turn=turn))
    ctx = (*prefix, *history)
    total = sum(s.tokens for s in ctx)
    points.append(CallPoint("parent", _by_role(ctx), total, total))
    return points, results, total


def compare_isolation(
    goal: str,
    subtasks: Sequence[Subtask],
    *,
    parent_instructions: str,
    subagent_instructions: str,
    max_steps: int = 8,
    max_obs_chars: int = 4000,
) -> IsolationReport:
    """Measure the same work done inline in the parent and delegated to sub-agents.

    Inline, the parent loads every subtask's tool definitions, makes every call itself, writes
    each finding down, then makes one final call. Delegated, the parent loads only the
    ``delegate`` tool, makes one call per subtask (each returns a condensed result), then one
    final call; each sub-agent runs in its own context with ``subagent_instructions``.

    Parameters
    ----------
    goal : str
        The parent's task.
    subtasks : sequence of Subtask
        The pieces of work, in order; at least one.
    parent_instructions, subagent_instructions : str
        System instructions for the parent and for every sub-agent.
    max_steps, max_obs_chars : int, optional
        Passed to ``run_agent`` for each subtask.

    Returns
    -------
    IsolationReport

    Raises
    ------
    ValueError
        ``subtasks`` is empty, a subtask is not a ``Subtask``, or ``max_steps`` or
        ``max_obs_chars`` is not an int >= 1.

    Examples
    --------
    >>> from mini_agent import Action, Finish
    >>> read = ToolSpec("read_doc", "Read a document.", fn=lambda doc_id: "detail " * 200)
    >>> def pol(goal, steps):
    ...     if len(steps) < 2:
    ...         return ("read", Action("read_doc", {"doc_id": f"d{len(steps)}"}))
    ...     return ("done", Finish("FACT: short finding."))
    >>> subs = [Subtask(n, f"Research {n}", pol, [read]) for n in ("a", "b", "c")]
    >>> rep = compare_isolation("Compare a, b and c", subs, parent_instructions="Plan the work.",
    ...                         subagent_instructions="Research one thing; report briefly.")
    >>> rep.delegated_parent_peak < rep.inline_peak, rep.delegated_total > rep.inline_total
    (True, True)
    """
    _check_loop_limits(max_steps, 4, max_obs_chars)  # run_agent's default loop_window is used
    if not subtasks:
        raise ValueError("subtasks is empty; there is nothing to delegate")
    for sub in subtasks:
        if not isinstance(sub, Subtask):
            raise ValueError(f"subtasks must hold Subtask, got {type(sub).__name__}: {sub!r}")
    inline, inline_total = _inline_run(
        goal, subtasks, parent_instructions, max_steps, max_obs_chars
    )
    delegated, results, parent_last = _delegated_run(
        goal, subtasks, parent_instructions, subagent_instructions, max_steps, max_obs_chars
    )
    return IsolationReport(
        inline=inline,
        delegated=delegated,
        results=results,
        inline_total=inline_total,
        delegated_total=parent_last + sum(r.tokens_inside for r in results),
        inline_processed=sum(p.own_total for p in inline),
        delegated_processed=sum(p.own_total for p in delegated),
    )

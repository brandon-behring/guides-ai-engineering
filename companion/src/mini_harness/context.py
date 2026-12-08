"""The context window as data: segments, a budget, and a generic model of prefix caching.

Everything a model reads on one call is a **context**: an ordered list of segments (the system
instructions, the tool definitions, memory read back in, the user's messages, the assistant's own
replies, its tool calls and their results, and summaries that replaced older turns). Each segment
has a role, a text and its token count under the package's proxy (``mini_harness.tokens``). A
context also has a **budget**, the most tokens one call may read; the harness has to keep the
total under it.

Prefix caching is modelled generically: a cache serves the **longest run of identical leading
segments** shared with the previous call, and any change ends the match, even if everything after
it is the same. ``assemble`` builds a context in a stated slot order, so a demo can show that a
per-turn volatile segment (a timestamp, a retrieved snippet) placed ahead of the stable ones ends
the cached prefix on every turn, while the same segment placed last keeps it.

What the model leaves out: real caches match tokens rather than whole segments, need a minimum
prefix length, expire after a while, and are priced differently by each provider. The ordering
lesson survives all of these.

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from mini_agent.loop import Action, Step

from .tokens import count_tokens
from .tools import ToolSpec

ROLES: tuple[str, ...] = (
    "system",
    "tools",
    "memory",
    "user",
    "assistant",
    "tool_call",
    "tool_result",
    "summary",
)


@dataclass(frozen=True)
class Segment:
    """One piece of a context: a role, its text, and the text's proxy token count.

    Parameters
    ----------
    role : str
        One of ``ROLES``.
    text : str
        What the model reads.
    name : str, optional
        A label: the tool's name for a tool call or result, the key of a memory note, the slot a
        segment came from. Empty by default.
    turn : int, optional
        The turn (or step) that produced the segment, ``>= 0``; 0 for the fixed prefix.

    Attributes
    ----------
    tokens : int
        ``count_tokens(text)``, computed on construction so it can never disagree with the text.

    Examples
    --------
    >>> s = Segment("user", "Refund order 18342, please.", turn=1)
    >>> s.tokens
    7
    >>> Segment("narrator", "hi")
    Traceback (most recent call last):
    ValueError: role must be one of ('system', 'tools', 'memory', 'user', 'assistant', \
'tool_call', 'tool_result', 'summary'), got 'narrator'
    """

    role: str
    text: str
    name: str = ""
    turn: int = 0
    tokens: int = field(init=False)

    def __post_init__(self) -> None:
        if self.role not in ROLES:
            raise ValueError(f"role must be one of {ROLES}, got {self.role!r}")
        if not isinstance(self.text, str):
            raise TypeError(f"text must be a str, got {type(self.text).__name__}: {self.text!r}")
        if not isinstance(self.name, str):
            raise TypeError(f"name must be a str, got {type(self.name).__name__}: {self.name!r}")
        if isinstance(self.turn, bool) or not isinstance(self.turn, int) or self.turn < 0:
            raise ValueError(f"turn must be an int >= 0, got {self.turn!r}")
        object.__setattr__(self, "tokens", count_tokens(self.text))


def _check_budget(budget: int) -> None:
    if isinstance(budget, bool) or not isinstance(budget, int) or budget <= 0:
        raise ValueError(f"budget must be an int > 0, got {budget!r}")


def _as_segments(value: Sequence[Segment] | Context, argname: str) -> tuple[Segment, ...]:
    segments = value.segments if isinstance(value, Context) else tuple(value)
    for s in segments:
        if not isinstance(s, Segment):
            raise TypeError(f"{argname} must hold Segments, got {type(s).__name__}: {s!r}")
    return segments


@dataclass(frozen=True)
class Context:
    """What one call reads: ordered segments and the budget they must fit in.

    Parameters
    ----------
    segments : sequence of Segment
        In the order the model reads them. Stored as a tuple.
    budget : int
        The most tokens one call may read, ``> 0``.

    Examples
    --------
    >>> ctx = Context([Segment("system", "Be brief."), Segment("user", "Hi there")], budget=10)
    >>> ctx.total, ctx.headroom, ctx.overflows
    (5, 5, False)
    >>> {k: v for k, v in ctx.by_role().items() if v}
    {'system': 3, 'user': 2}
    """

    segments: tuple[Segment, ...]
    budget: int

    def __post_init__(self) -> None:
        object.__setattr__(self, "segments", _as_segments(self.segments, "segments"))
        _check_budget(self.budget)

    @property
    def total(self) -> int:
        """Tokens across every segment.

        Examples
        --------
        >>> Context([Segment("user", "one two three")], budget=5).total
        3
        """
        return sum(s.tokens for s in self.segments)

    def by_role(self) -> dict[str, int]:
        """Tokens per role, every role in ``ROLES`` order, zeros included.

        Examples
        --------
        >>> Context([Segment("tools", "a b")], budget=5).by_role()["tools"]
        2
        """
        totals = dict.fromkeys(ROLES, 0)
        for s in self.segments:
            totals[s.role] += s.tokens
        return totals

    @property
    def headroom(self) -> int:
        """``budget - total``; negative when the context is over budget.

        Examples
        --------
        >>> Context([Segment("user", "a b c")], budget=2).headroom
        -1
        """
        return self.budget - self.total

    @property
    def overflows(self) -> bool:
        """True when the total exceeds the budget, so no call could send this context.

        Examples
        --------
        >>> Context([Segment("user", "a b c")], budget=3).overflows
        False
        """
        return self.total > self.budget


def cached_prefix_tokens(
    previous: Sequence[Segment] | Context, current: Sequence[Segment] | Context
) -> int:
    """Tokens a prefix cache would serve: the longest run of identical leading segments.

    Two segments are identical when role, text, name and turn all match. The first difference
    ends the match, so a segment that changes every call, placed first, leaves nothing cached.
    A real prefix cache sees only the rendered tokens, never the ``name`` and ``turn`` labels;
    counting them as part of a segment's identity can only under-count a hit, never invent one.

    Parameters
    ----------
    previous, current : sequence of Segment, or Context
        The context sent on the previous call and the one about to be sent.

    Returns
    -------
    int
        Tokens in the shared leading run; 0 when the first segments differ.

    Examples
    --------
    >>> sys_, tools = Segment("system", "Be brief."), Segment("tools", "search(query)")
    >>> t1, t2 = Segment("system", "time 10:01"), Segment("system", "time 10:02")
    >>> cached_prefix_tokens([sys_, tools, t1], [sys_, tools, t2])   # volatile last
    7
    >>> cached_prefix_tokens([t1, sys_, tools], [t2, sys_, tools])   # volatile first
    0
    """
    prev = _as_segments(previous, "previous")
    curr = _as_segments(current, "current")
    cached = 0
    for a, b in zip(prev, curr, strict=False):  # the shorter one ends the run
        if a != b:
            break
        cached += a.tokens
    return cached


def assemble(slots: Mapping[str, Sequence[Segment]], order: Sequence[str], budget: int) -> Context:
    """Build a context from named slots in a stated order.

    Parameters
    ----------
    slots : mapping of str to sequence of Segment
        For example ``{"system": [...], "tools": [...], "history": [...], "volatile": [...]}``.
    order : sequence of str
        Every slot name exactly once, in the order the model should read them.
    budget : int
        The context's budget, ``> 0``.

    Returns
    -------
    Context
        The slots' segments concatenated in ``order``.

    Raises
    ------
    ValueError
        ``order`` repeats a slot, names a slot that ``slots`` lacks, or leaves one out.

    Examples
    --------
    >>> slots = {"stable": [Segment("system", "rules")], "volatile": [Segment("user", "now")]}
    >>> [s.text for s in assemble(slots, ["volatile", "stable"], 50).segments]
    ['now', 'rules']
    >>> assemble(slots, ["stable"], 50)
    Traceback (most recent call last):
    ValueError: order must name every slot exactly once; missing ['volatile'], unknown [], \
repeated []
    """
    order = list(order)
    repeated = sorted({name for name in order if order.count(name) > 1})
    missing = sorted(set(slots) - set(order))
    unknown = sorted(set(order) - set(slots))
    if repeated or missing or unknown:
        raise ValueError(
            f"order must name every slot exactly once; missing {missing}, unknown {unknown}, "
            f"repeated {repeated}"
        )
    segments: list[Segment] = []
    for name in order:
        segments.extend(_as_segments(slots[name], f"slots[{name!r}]"))
    return Context(tuple(segments), budget)


def render_action(action: Action) -> str:
    """Render a tool call the way the context stores it: ``tool(key='value', ...)``.

    Examples
    --------
    >>> render_action(Action("order_status", {"order_id": "18342"}))
    "order_status(order_id='18342')"
    """
    args = ", ".join(f"{k}={v!r}" for k, v in action.args.items())
    return f"{action.tool}({args})"


def step_segments(step: Step, turn: int) -> list[Segment]:
    """Render one ``mini_agent`` Step as the segments it adds to a context.

    The thought becomes an ``assistant`` segment; an action adds a ``tool_call`` and its
    observation a ``tool_result``, both named after the tool. A finishing step (no action) adds
    only its thought: the final answer goes to the user and is not read by a later call.

    Parameters
    ----------
    step : mini_agent.Step
        One recorded turn of the loop.
    turn : int
        The step number to stamp on the segments, ``>= 0``.

    Returns
    -------
    list of Segment

    Examples
    --------
    >>> st = Step("Check the order.", Action("order_status", {"order_id": "1"}), "Order 1: ok")
    >>> [(s.role, s.name) for s in step_segments(st, 1)]
    [('assistant', ''), ('tool_call', 'order_status'), ('tool_result', 'order_status')]
    """
    if not isinstance(step, Step):
        raise TypeError(f"step must be a mini_agent Step, got {type(step).__name__}: {step!r}")
    out = [Segment("assistant", step.thought, turn=turn)]
    if step.action is not None:
        name = step.action.tool
        out.append(Segment("tool_call", render_action(step.action), name=name, turn=turn))
        out.append(Segment("tool_result", step.observation, name=name, turn=turn))
    return out


def agent_prefix(instructions: str, tools: Sequence[ToolSpec]) -> list[Segment]:
    """The fixed start of an agent's context: its instructions, then one segment per tool.

    Parameters
    ----------
    instructions : str
        The system instructions.
    tools : sequence of ToolSpec
        The definitions loaded; each becomes a ``tools`` segment named after the tool.

    Returns
    -------
    list of Segment

    Examples
    --------
    >>> pre = agent_prefix("Be brief.", [ToolSpec("ping", "Check the service.")])
    >>> [(s.role, s.name, s.tokens) for s in pre]
    [('system', 'instructions', 3), ('tools', 'ping', 33)]
    """
    if not isinstance(instructions, str) or not instructions.strip():
        raise ValueError(f"instructions must be a non-empty str, got {instructions!r}")
    out = [Segment("system", instructions, name="instructions")]
    for spec in tools:
        if not isinstance(spec, ToolSpec):
            raise TypeError(f"tools must hold ToolSpec, got {type(spec).__name__}: {spec!r}")
        out.append(Segment("tools", spec.definition(), name=spec.name))
    return out

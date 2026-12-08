"""Keeping a long session under budget: clearing, compaction, memory, and what each one loses.

A session that only ever appends will exceed any context budget. Four responses, from cheapest to
most involved, each with a cost this module makes visible:

- **Clearing tool results** (``clear_tool_results``). Old tool results are usually the bulk of a
  context, and the agent has already used them. Each is replaced by a placeholder that names the
  tool and the tokens removed, and says the result can be fetched again. Nothing is summarized,
  so nothing is distorted; what was cleared costs a fresh tool call to see again.
- **Compaction** (``compact``). Older turns are replaced by one summary segment. It frees far more
  room, but whatever the summary leaves out is gone from the context.
- **Memory outside the window** (``MemoryStore``). The agent writes notes to a store the context
  does not hold, and reads one back, at its token cost, when it needs it. A note survives
  compaction; but only what the agent chose to write down is there.
- **A handoff note** (``HandoffNote``) for the next session: goal, what is done, what is in
  progress, next steps, open questions, and how to check the work.

``extractive_summary`` is the **scripted summarizer** that stands in for a model. It keeps every
line that starts with ``FACT:``, ``DECISION:`` or ``TODO:`` and drops everything else. That rule
is a teaching device, chosen so the loss is visible: an unmarked detail is always lost, a marked
one always kept. It is not a claim about any model's summaries. A model writes an abstractive
summary that keeps some unmarked details and can drop, merge or misstate marked ones; its losses
are less predictable, which is why the guide measures them instead of assuming them.

``simulate_session`` runs one scripted session under the policies ``none``, ``clear``,
``compact`` and ``compact+memory`` and reports, per turn, the tokens by role and the tokens a
prefix cache would serve; every clearing or compaction event; whether and when the context
overflowed; and where each planted fact can still be found at the end (in the context, in memory,
fetchable again, or lost). The simulation writes notes to memory but never reads one back, so a
fact found ``in memory`` is one a read *could* recover; ``SessionResult.recall_tokens`` gives
what that read would cost, which the per-turn totals do not include.

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field

from .context import Context, Segment, cached_prefix_tokens
from .tokens import count_tokens

PLACEHOLDER_PREFIX = "[cleared tool result"
MARKERS: tuple[str, ...] = ("FACT:", "DECISION:", "TODO:")
POLICIES: tuple[str, ...] = ("none", "clear", "compact", "compact+memory")
FACT_PLACES: tuple[str, ...] = ("context", "memory", "refetch", "lost")

Summarizer = Callable[[Sequence[Segment]], str]


def _check_count(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be an int >= 0, got {value!r}")


def _check_history(history: Sequence[Segment]) -> tuple[Segment, ...]:
    out = tuple(history)
    for s in out:
        if not isinstance(s, Segment):
            raise TypeError(f"history must hold Segments, got {type(s).__name__}: {s!r}")
    return out


def _tokens(segments: Sequence[Segment]) -> int:
    return sum(s.tokens for s in segments)


@dataclass(frozen=True)
class Edit:
    """One clearing or compaction: the new history and what was taken out of it.

    Attributes
    ----------
    kind : str
        ``"clear"`` or ``"compact"``.
    history : tuple of Segment
        The history after the edit.
    removed : tuple of Segment
        The segments taken out (replaced by placeholders, or folded into the summary). Empty when
        there was nothing to edit.
    tokens_before, tokens_after : int
        Tokens in the history before and after.

    Examples
    --------
    >>> e = Edit("clear", (), (), tokens_before=900, tokens_after=300)
    >>> e.tokens_saved
    600
    """

    kind: str
    history: tuple[Segment, ...]
    removed: tuple[Segment, ...]
    tokens_before: int
    tokens_after: int

    @property
    def tokens_saved(self) -> int:
        """``tokens_before - tokens_after``.

        Examples
        --------
        >>> Edit("compact", (), (), 50, 20).tokens_saved
        30
        """
        return self.tokens_before - self.tokens_after


def is_placeholder(segment: Segment) -> bool:
    """True for a tool result that ``clear_tool_results`` already replaced.

    Examples
    --------
    >>> is_placeholder(Segment("tool_result", "[cleared tool result: logs, 40 tokens removed.]"))
    True
    >>> is_placeholder(Segment("tool_result", "Order 18342: delivered"))
    False
    """
    return segment.role == "tool_result" and segment.text.startswith(PLACEHOLDER_PREFIX)


def _placeholder_text(name: str, tokens: int) -> str:
    tool = name or "the tool"
    return (
        f"{PLACEHOLDER_PREFIX}: {tool}, {tokens} tokens removed. "
        f"The result can be fetched again by calling {tool}.]"
    )


def clear_tool_results(history: Sequence[Segment], keep_last: int) -> Edit:
    """Replace all but the last ``keep_last`` tool results with placeholders.

    A placeholder names the tool and the tokens removed, and says the result can be fetched again.
    Results already cleared are left as they are and do not count toward ``keep_last``.

    Parameters
    ----------
    history : sequence of Segment
        The conversation so far (not the fixed system and tools prefix).
    keep_last : int
        How many of the most recent tool results stay verbatim, ``>= 0``.

    Returns
    -------
    Edit
        ``kind="clear"``; ``removed`` holds the original results that were replaced.

    Raises
    ------
    ValueError
        ``keep_last`` is negative or not an int.

    Examples
    --------
    >>> h = [Segment("tool_result", "row " * 30, name="logs", turn=t) for t in (1, 2, 3)]
    >>> e = clear_tool_results(h, keep_last=1)
    >>> [is_placeholder(s) for s in e.history], len(e.removed)
    ([True, True, False], 2)
    >>> print(e.history[0].text)
    [cleared tool result: logs, 30 tokens removed. The result can be fetched again by calling logs.]
    """
    _check_count(keep_last, "keep_last")
    history = _check_history(history)
    live = [i for i, s in enumerate(history) if s.role == "tool_result" and not is_placeholder(s)]
    to_clear = set(live[: max(0, len(live) - keep_last)])
    new: list[Segment] = []
    removed: list[Segment] = []
    for i, s in enumerate(history):
        if i in to_clear:
            removed.append(s)
            new.append(
                Segment(
                    "tool_result", _placeholder_text(s.name, s.tokens), name=s.name, turn=s.turn
                )
            )
        else:
            new.append(s)
    return Edit("clear", tuple(new), tuple(removed), _tokens(history), _tokens(new))


def extractive_summary(segments: Sequence[Segment]) -> str:
    """The scripted summarizer: keep lines marked ``FACT:``, ``DECISION:`` or ``TODO:``.

    A marker counts only at the start of a line (after leading spaces). Repeated lines are kept
    once, in first-seen order. Everything unmarked is dropped, so the loss is visible: this is a
    teaching device, not a model of any real summarizer (see the module docstring for what a model
    would do differently).

    Parameters
    ----------
    segments : sequence of Segment
        The turns being folded away, earlier summaries included.

    Returns
    -------
    str
        A header line, then the kept lines; or the header and "(no marked lines)".

    Examples
    --------
    >>> segs = [Segment("assistant", "Looked at the logs.\\nFACT: gateway code 402"),
    ...         Segment("user", "I'm away until the 14th.")]
    >>> print(extractive_summary(segs))
    Summary of earlier turns (marked lines only):
    FACT: gateway code 402
    """
    segments = _check_history(segments)
    kept: list[str] = []
    for s in segments:
        for line in s.text.splitlines():
            stripped = line.strip()
            if stripped.startswith(MARKERS) and stripped not in kept:
                kept.append(stripped)
    header = "Summary of earlier turns (marked lines only):"
    return "\n".join([header, *kept]) if kept else f"{header}\n(no marked lines)"


def compact(
    history: Sequence[Segment], keep_last_turns: int, summarize: Summarizer = extractive_summary
) -> Edit:
    """Replace every turn but the last ``keep_last_turns`` with one summary segment.

    Turns are told apart by ``Segment.turn``. The summary goes first, stamped with the newest
    turn it covers, followed by the kept turns verbatim. An earlier summary is older than the kept
    turns, so it is summarized again: what survives one compaction must survive the next.

    Parameters
    ----------
    history : sequence of Segment
        The conversation so far (not the fixed system and tools prefix).
    keep_last_turns : int
        Recent turns kept verbatim, ``>= 0``.
    summarize : callable, optional
        Maps the segments being folded away to the summary's text. Defaults to the scripted
        ``extractive_summary``.

    Returns
    -------
    Edit
        ``kind="compact"``. When every turn is recent enough to keep, ``removed`` is empty and the
        history is unchanged.

    Raises
    ------
    ValueError
        ``keep_last_turns`` is negative or not an int.
    TypeError
        ``summarize`` is not callable or does not return a string.

    Examples
    --------
    >>> h = [Segment("user", "FACT: card expired", turn=1), Segment("user", "noise", turn=1),
    ...      Segment("user", "latest question", turn=2)]
    >>> e = compact(h, keep_last_turns=1)
    >>> [s.role for s in e.history], len(e.removed)
    (['summary', 'user'], 2)
    >>> "FACT: card expired" in e.history[0].text, "noise" in e.history[0].text
    (True, False)
    """
    _check_count(keep_last_turns, "keep_last_turns")
    if not callable(summarize):
        raise TypeError(f"summarize must be callable, got {summarize!r}")
    history = _check_history(history)
    turns = sorted({s.turn for s in history})
    keep = set(turns[len(turns) - keep_last_turns :]) if keep_last_turns else set()
    older = [s for s in history if s.turn not in keep]
    if not older:
        total = _tokens(history)
        return Edit("compact", history, (), total, total)
    text = summarize(older)
    if not isinstance(text, str):
        raise TypeError(f"summarize must return a str, got {type(text).__name__}: {text!r}")
    summary = Segment("summary", text, name="summary", turn=max(s.turn for s in older))
    new = (summary, *(s for s in history if s.turn in keep))
    return Edit("compact", new, tuple(older), _tokens(history), _tokens(new))


class MemoryStore:
    """Notes kept outside the context window.

    Writing a note costs nothing here (the caller decides whether the write itself appears in the
    context as a tool call); reading one returns a ``memory`` segment, so a note costs its tokens
    only when it enters a context.

    Examples
    --------
    >>> m = MemoryStore()
    >>> m.write("contact", "No phone calls before the 14th.")
    >>> m.keys()
    ['contact']
    >>> m.read("contact").text
    '[note contact] No phone calls before the 14th.'
    >>> m.read("missing")
    Traceback (most recent call last):
    KeyError: "no note 'missing'; notes: ['contact']"
    """

    def __init__(self) -> None:
        self._notes: dict[str, str] = {}

    def write(self, key: str, text: str) -> None:
        """Store (or overwrite) the note ``key``.

        Raises
        ------
        ValueError
            ``key`` is empty or not a string.
        TypeError
            ``text`` is not a string.

        Examples
        --------
        >>> m = MemoryStore(); m.write("k", "v"); m.write("k", "v2"); m.items()
        [('k', 'v2')]
        """
        if not isinstance(key, str) or not key.strip():
            raise ValueError(f"key must be a non-empty str, got {key!r}")
        if not isinstance(text, str):
            raise TypeError(f"text must be a str, got {type(text).__name__}: {text!r}")
        self._notes[key] = text

    def read(self, key: str, turn: int = 0) -> Segment:
        """Return the note as a ``memory`` segment, ready to enter a context.

        Raises
        ------
        KeyError
            No note has that key; the message lists the keys there are.

        Examples
        --------
        >>> m = MemoryStore(); m.write("k", "v"); m.read("k", turn=3).turn
        3
        """
        if key not in self._notes:
            raise KeyError(f"no note {key!r}; notes: {self.keys()}")
        return Segment("memory", f"[note {key}] {self._notes[key]}", name=key, turn=turn)

    def keys(self) -> list[str]:
        """Note keys, in the order they were first written.

        Examples
        --------
        >>> m = MemoryStore(); m.write("b", "1"); m.write("a", "2"); m.keys()
        ['b', 'a']
        """
        return list(self._notes)

    def items(self) -> list[tuple[str, str]]:
        """``(key, text)`` pairs, in the order the keys were first written.

        Examples
        --------
        >>> m = MemoryStore(); m.write("k", "v"); m.items()
        [('k', 'v')]
        """
        return list(self._notes.items())

    @property
    def tokens(self) -> int:
        """What reading every note back would cost, in proxy tokens.

        Examples
        --------
        >>> m = MemoryStore(); m.write("k", "one two"); m.tokens   # "[note k] one two"
        6
        """
        return sum(self.read(k).tokens for k in self._notes)


def _strings(value: Sequence[str], name: str) -> tuple[str, ...]:
    if isinstance(value, str):
        raise TypeError(f"{name} must be a sequence of str, not a single str: {value!r}")
    out = tuple(value)
    for item in out:
        if not isinstance(item, str):
            raise TypeError(f"{name} must hold str, got {type(item).__name__}: {item!r}")
    return out


@dataclass(frozen=True)
class HandoffNote:
    """What the next session (or the next person) needs to pick the work up cold.

    Parameters
    ----------
    goal : str
        The task, in one line. Required.
    done, in_progress, next_steps, open_questions, verify : sequence of str
        Items for each section; ``verify`` says how to check the work is right.

    Examples
    --------
    >>> note = HandoffNote("Fix refund R-18342", done=["Found the expired card"],
    ...                    next_steps=["Retry to store credit"], verify=["Ledger shows the credit"])
    >>> print(note.render().splitlines()[0])
    # Handoff: Fix refund R-18342
    >>> note.tokens > 0
    True
    """

    goal: str
    done: Sequence[str] = ()
    in_progress: Sequence[str] = ()
    next_steps: Sequence[str] = ()
    open_questions: Sequence[str] = ()
    verify: Sequence[str] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.goal, str) or not self.goal.strip():
            raise ValueError(f"goal must be a non-empty str, got {self.goal!r}")
        for name in ("done", "in_progress", "next_steps", "open_questions", "verify"):
            object.__setattr__(self, name, _strings(getattr(self, name), name))

    def render(self) -> str:
        """The note as Markdown; an empty section says so rather than vanishing.

        Examples
        --------
        >>> "## Open questions\\n- (none)" in HandoffNote("g").render()
        True
        """
        sections = [
            ("Done", self.done),
            ("In progress", self.in_progress),
            ("Next steps", self.next_steps),
            ("Open questions", self.open_questions),
            ("How to verify", self.verify),
        ]
        lines = [f"# Handoff: {self.goal}"]
        for title, items in sections:
            lines.append(f"\n## {title}")
            if items:
                lines.extend(f"- {item}" for item in items)
            else:
                lines.append("- (none)")
        return "\n".join(lines)

    @property
    def tokens(self) -> int:
        """Proxy tokens of ``render()``: what the note costs when a new session reads it.

        Examples
        --------
        >>> HandoffNote("g").tokens == count_tokens(HandoffNote("g").render())
        True
        """
        return count_tokens(self.render())


# ---- the session simulator ---------------------------------------------------------------------


@dataclass(frozen=True)
class ToolExchange:
    """One scripted tool call in a session: the tool, its rendered arguments, and its result.

    Examples
    --------
    >>> ToolExchange("order_status", "order_id='18342'", "Order 18342: delivered").name
    'order_status'
    """

    name: str
    args: str
    result: str


@dataclass(frozen=True)
class Turn:
    """One scripted turn: the user's message, the agent's tool calls, its reply, and its notes.

    ``notes`` are ``(key, text)`` pairs the agent writes to memory during the turn. Only the
    ``compact+memory`` policy has a memory tool, so the other policies ignore them.

    Examples
    --------
    >>> Turn("Why did my refund fail?", assistant="Checking.").exchanges
    ()
    """

    user: str
    exchanges: tuple[ToolExchange, ...] = ()
    assistant: str = ""
    notes: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class SessionEvent:
    """A clearing or compaction during a session, with the context's tokens around it.

    Examples
    --------
    >>> SessionEvent(7, "clear", 3400, 1900, "cleared 3 tool results").kind
    'clear'
    """

    turn: int
    kind: str
    tokens_before: int
    tokens_after: int
    detail: str


@dataclass(frozen=True)
class TurnRecord:
    """The context as sent at the end of one turn.

    Attributes
    ----------
    turn : int
        1-based.
    by_role : dict of str to int
        Tokens per role, every role in ``ROLES`` order.
    total : int
        Tokens in the context.
    cached : int
        Tokens a prefix cache would serve, against the previous turn's context.

    Examples
    --------
    >>> TurnRecord(1, {"user": 5}, 5, 0).total
    5
    """

    turn: int
    by_role: dict[str, int]
    total: int
    cached: int


@dataclass
class SessionResult:
    """Everything one ``simulate_session`` run measured.

    Attributes
    ----------
    policy : str
        The policy run.
    budget : int
        The context budget.
    status : str
        ``"complete"``, or ``"overflow"`` when a turn's context exceeded the budget (the session
        stops there: no call could send that context).
    overflow_turn : int or None
        The turn that overflowed.
    records : list of TurnRecord
        One per turn run.
    events : list of SessionEvent
        Every clearing or compaction, in order.
    facts : dict of str to str
        Planted fact id to where it can be found at the end: ``context``, ``memory``,
        ``refetch`` (inside a cleared result whose placeholder is still in the context) or
        ``lost``.
    recall_tokens : dict of str to int
        For each fact found in ``memory``, what reading back its note would cost
        (``MemoryStore.read(key).tokens``). The simulation never makes that read, so the
        per-turn totals do not include it.
    memory_keys : list of str
        Notes in memory at the end.
    final : Context or None
        The last context sent.

    Examples
    --------
    >>> SessionResult("none", 100).overflowed
    False
    """

    policy: str
    budget: int
    status: str = "complete"
    overflow_turn: int | None = None
    records: list[TurnRecord] = field(default_factory=list)
    events: list[SessionEvent] = field(default_factory=list)
    facts: dict[str, str] = field(default_factory=dict)
    recall_tokens: dict[str, int] = field(default_factory=dict)
    memory_keys: list[str] = field(default_factory=list)
    final: Context | None = None

    @property
    def overflowed(self) -> bool:
        """True when the session stopped because a context exceeded the budget.

        Examples
        --------
        >>> SessionResult("none", 100, status="overflow", overflow_turn=3).overflowed
        True
        """
        return self.status == "overflow"

    @property
    def peak(self) -> int:
        """The largest context sent, in tokens (0 before any turn).

        Examples
        --------
        >>> SessionResult("none", 100, records=[TurnRecord(1, {}, 40, 0)]).peak
        40
        """
        return max((r.total for r in self.records), default=0)


def _turn_segments(turn: Turn, t: int, memory: MemoryStore | None) -> list[Segment]:
    """Render one scripted turn; when ``memory`` is given, also write the turn's notes."""
    if not isinstance(turn, Turn):
        raise TypeError(f"turns must hold Turn objects, got {type(turn).__name__}: {turn!r}")
    out = [Segment("user", turn.user, turn=t)]
    for ex in turn.exchanges:
        out.append(Segment("tool_call", f"{ex.name}({ex.args})", name=ex.name, turn=t))
        out.append(Segment("tool_result", ex.result, name=ex.name, turn=t))
    if memory is not None:
        for key, text in turn.notes:
            memory.write(key, text)
            call = f"memory_write(key={key!r}, text={text!r})"
            out.append(Segment("tool_call", call, name="memory_write", turn=t))
            out.append(Segment("tool_result", f"note saved: {key}", name="memory_write", turn=t))
    if turn.assistant:
        out.append(Segment("assistant", turn.assistant, turn=t))
    return out


def _plural(n: int, word: str) -> str:
    """``n`` and ``word``, with an ``s`` unless ``n`` is 1.

    Examples
    --------
    >>> _plural(1, "tool result"), _plural(3, "segment")
    ('1 tool result', '3 segments')
    """
    return f"{n} {word}{'' if n == 1 else 's'}"


def _edit_detail(edit: Edit) -> str:
    """One line describing a clearing or compaction, for ``SessionEvent.detail``.

    An earlier summary folded into a new one is reported apart from the turns, since it is
    neither a turn of its own nor one segment of the conversation.

    Examples
    --------
    >>> h = [Segment("summary", "FACT: card expired", turn=1),
    ...      Segment("user", "The log: " + "row " * 40, turn=2),
    ...      Segment("assistant", "Read it.", turn=2), Segment("user", "next", turn=3)]
    >>> _edit_detail(compact(h, keep_last_turns=1))
    're-summarized the earlier summary and compacted turn 2 (2 segments) into one summary \
(35 tokens freed)'
    """
    if edit.kind == "clear":
        names = sorted({s.name for s in edit.removed})
        return (
            f"cleared {_plural(len(edit.removed), 'older tool result')} "
            f"({edit.tokens_saved:,} tokens freed): " + ", ".join(names)
        )
    resummarized = any(s.role == "summary" for s in edit.removed)
    fresh = [s for s in edit.removed if s.role != "summary"]
    freed = f"({edit.tokens_saved:,} tokens freed)"
    if not fresh:
        return f"re-summarized the earlier summary, with no newer turns to fold in {freed}"
    turns = sorted({s.turn for s in fresh})
    span = f"turn {turns[0]}" if turns[0] == turns[-1] else f"turns {turns[0]}-{turns[-1]}"
    lead = "re-summarized the earlier summary and compacted" if resummarized else "compacted"
    return f"{lead} {span} ({_plural(len(fresh), 'segment')}) into one summary {freed}"


def _locate(
    needle: str, final: Sequence[Segment], memory: MemoryStore | None, cleared: Sequence[Segment]
) -> str:
    """Where a planted fact can still be found: context, memory, refetch, or lost.

    Examples
    --------
    >>> m = MemoryStore(); m.write("contact", "no calls before the 14th")
    >>> _locate("14th", [Segment("user", "hi")], m, []), _locate("refund", [], m, [])
    ('memory', 'lost')
    """
    if any(needle in s.text for s in final):
        return "context"
    if memory is not None and any(needle in text for _, text in memory.items()):
        return "memory"
    placeholders = {(s.name, s.turn) for s in final if is_placeholder(s)}
    if any(needle in s.text and (s.name, s.turn) in placeholders for s in cleared):
        return "refetch"
    return "lost"


def _recall_cost(needle: str, memory: MemoryStore) -> int:
    """Tokens of reading back the first note that holds ``needle``.

    Examples
    --------
    >>> m = MemoryStore(); m.write("contact", "no calls before the 14th")
    >>> _recall_cost("14th", m) == m.read("contact").tokens
    True
    """
    key = next(k for k, text in memory.items() if needle in text)
    return memory.read(key).tokens


def _check_session_args(
    turns: Sequence[Turn], budget: int, policy: str, trigger: float, facts: Mapping[str, str]
) -> None:
    if policy not in POLICIES:
        raise ValueError(f"policy must be one of {POLICIES}, got {policy!r}")
    if isinstance(budget, bool) or not isinstance(budget, int) or budget <= 0:
        raise ValueError(f"budget must be an int > 0, got {budget!r}")
    if isinstance(trigger, bool) or not isinstance(trigger, (int, float)) or not 0 < trigger <= 1:
        raise ValueError(f"trigger must be a number in (0, 1], got {trigger!r}")
    if not turns:
        raise ValueError("turns is empty; a session needs at least one turn")
    for fact_id, needle in facts.items():
        if not isinstance(needle, str) or not needle:
            raise ValueError(f"facts[{fact_id!r}] must be a non-empty str, got {needle!r}")


def simulate_session(
    turns: Sequence[Turn],
    budget: int,
    policy: str,
    *,
    prefix: Sequence[Segment] = (),
    facts: Mapping[str, str] | None = None,
    trigger: float = 0.8,
    keep_last_results: int = 2,
    keep_last_turns: int = 2,
    summarize: Summarizer = extractive_summary,
) -> SessionResult:
    """Run a scripted multi-turn session under one context policy.

    Each turn appends its segments (the user's message, tool calls and results, memory writes
    under ``compact+memory``, the reply). If the context then exceeds ``trigger x budget``, the
    policy acts once: ``clear`` clears older tool results, ``compact`` and ``compact+memory``
    compact older turns; ``none`` does nothing. The context is then recorded as sent. A context
    over the budget ends the session with status ``overflow``.

    Memory is written but never read back: no turn of the scripted session reads a note into its
    context. A fact placed ``memory`` is therefore recoverable by a read costing
    ``MemoryStore.read(key).tokens`` (reported in ``SessionResult.recall_tokens``), a cost the
    per-turn totals leave out. Under ``compact+memory`` those totals include each write's tool
    call and result, and no read.

    Parameters
    ----------
    turns : sequence of Turn
        The scripted session, at least one turn.
    budget : int
        The context budget, ``> 0``.
    policy : str
        One of ``POLICIES``.
    prefix : sequence of Segment, optional
        The fixed system and tools segments read on every turn; never edited.
    facts : mapping of str to str, optional
        Planted fact id to a substring that identifies it; each is located at the end.
    trigger : float, optional
        Fraction of the budget at which the policy acts, in (0, 1]. Default 0.8.
    keep_last_results : int, optional
        Tool results ``clear`` keeps verbatim. Default 2.
    keep_last_turns : int, optional
        Turns the compacting policies keep verbatim. Default 2.
    summarize : callable, optional
        The summarizer for compaction; the scripted ``extractive_summary`` by default.

    Returns
    -------
    SessionResult

    Raises
    ------
    ValueError
        An unknown policy, a budget that is not a positive int, a trigger outside (0, 1], an empty
        session, a negative keep count, or an empty fact string.

    Examples
    --------
    >>> big = "log line " * 40
    >>> turns = [Turn(f"step {i}", (ToolExchange("logs", "", big),)) for i in range(1, 6)]
    >>> simulate_session(turns, budget=300, policy="none").overflow_turn
    4
    >>> r = simulate_session(turns, budget=300, policy="clear", keep_last_results=1)
    >>> r.status, len(r.events) > 0
    ('complete', True)
    >>> noted = [Turn("no calls before the 14th", notes=(("contact", "no calls before 14th"),)),
    ...          *turns]
    >>> m = simulate_session(noted, 300, "compact+memory", facts={"calls": "14th"},
    ...                      keep_last_turns=1)
    >>> m.facts, m.recall_tokens
    ({'calls': 'memory'}, {'calls': 10})
    """
    facts = dict(facts or {})
    _check_session_args(turns, budget, policy, trigger, facts)
    _check_count(keep_last_results, "keep_last_results")
    _check_count(keep_last_turns, "keep_last_turns")
    prefix = _check_history(prefix)

    result = SessionResult(policy=policy, budget=budget)
    memory = MemoryStore() if policy == "compact+memory" else None
    history: list[Segment] = []
    cleared: list[Segment] = []
    previous: tuple[Segment, ...] = ()
    for t, turn in enumerate(turns, start=1):
        history.extend(_turn_segments(turn, t, memory))
        ctx = Context((*prefix, *history), budget)
        if policy != "none" and ctx.total > trigger * budget:
            if policy == "clear":
                edit = clear_tool_results(history, keep_last_results)
            else:
                edit = compact(history, keep_last_turns, summarize)
            if edit.removed:
                before = ctx.total
                history = list(edit.history)
                ctx = Context((*prefix, *history), budget)
                result.events.append(
                    SessionEvent(t, edit.kind, before, ctx.total, _edit_detail(edit))
                )
                if edit.kind == "clear":
                    cleared.extend(edit.removed)
        cached = cached_prefix_tokens(previous, ctx)
        result.records.append(TurnRecord(t, ctx.by_role(), ctx.total, cached))
        previous = ctx.segments
        result.final = ctx
        if ctx.overflows:
            result.status, result.overflow_turn = "overflow", t
            break

    final_segments = result.final.segments if result.final else ()
    result.facts = {fid: _locate(n, final_segments, memory, cleared) for fid, n in facts.items()}
    if memory is not None:
        result.recall_tokens = {
            fid: _recall_cost(facts[fid], memory)
            for fid, where in result.facts.items()
            if where == "memory"
        }
    result.memory_keys = memory.keys() if memory else []
    return result

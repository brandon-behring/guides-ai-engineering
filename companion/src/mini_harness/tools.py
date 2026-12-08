"""Tools as the model sees them: definitions that cost tokens, search, pages, and errors.

Every tool the model may call is described to it in the context: a name, a description and a JSON
schema for its arguments. Those definitions are paid for on every call, so a harness with many
tools faces a choice this module lets you measure:

- ``ToolSpec`` is one definition, with its token count under the package's proxy and the
  capability flags that ``permissions`` reads (does it write, read private data, take in
  untrusted content, or communicate externally?). ``as_tool`` turns it into a ``mini_agent``
  ``Tool`` so the existing loop can run it.
- ``ToolCatalog`` holds many definitions. ``search`` ranks them by a deterministic keyword score,
  so a demo can compare loading every definition up front with loading one small search tool and
  then only the definitions that match.
- ``paginate`` returns one page of a long result and an explicit note saying how to fetch the
  next, so one call cannot flood the context.
- ``error_observation`` turns an exception into a message the model can act on: what failed, why,
  and what to try. ``mini_agent.run_agent`` already surfaces errors as observations; this makes
  them actionable.

Stdlib-only, **for learning, not production**: real tool search may use embeddings, and real
schemas carry more than the fields checked here.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import cast
from dataclasses import dataclass, field

from mini_agent.loop import Tool

from .tokens import count_tokens

_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_WORD = re.compile(r"[a-z]+")
_POSSESSIVE = re.compile(r"['\u2019]s\b")
_STOPWORDS = frozenset(
    "a an and are as at be by can do for from has have how i in is it its me my of on or our "
    "the their this to was what when which who why will with you your".split()
)


def _default_schema() -> dict[str, object]:
    return {"type": "object", "properties": {}}


@dataclass(frozen=True)
class ToolSpec:
    """One tool definition: what the model reads, and what the permission gate checks.

    Parameters
    ----------
    name : str
        An identifier (letters, digits, underscores).
    description : str
        What the tool does and when to use it; the model reads this.
    schema : mapping, optional
        A JSON-schema object for the arguments. ``required`` names must be in ``properties``.
    fn : callable, optional
        The implementation, taking the arguments as keywords and returning a string. Needed only
        to run the tool (``as_tool``); a catalog entry can be a definition alone.
    writes : bool, optional
        The tool changes something outside the agent. A write that times out may or may not have
        taken effect, so ``error_observation`` tells the model to check before retrying it.
    private_data : bool, optional
        The tool reads private data (customer records, internal documents).
    untrusted_content : bool, optional
        The tool returns content an outsider may control (a web page, an inbound email).
    external_comms : bool, optional
        The tool can send data out of the system: an email, a message, or any network request
        whose address, query string, headers or body reach a server someone else may control (a
        page fetch included).

    Examples
    --------
    >>> spec = ToolSpec("order_status", "Look up an order by id.",
    ...                 {"type": "object", "properties": {"order_id": {"type": "string"}},
    ...                  "required": ["order_id"]})
    >>> spec.tokens, spec.required
    (57, ('order_id',))
    >>> ToolSpec("send email", "Send.")
    Traceback (most recent call last):
    ValueError: name must be an identifier (letters, digits, _), got 'send email'
    """

    name: str
    description: str
    schema: Mapping[str, object] = field(default_factory=_default_schema, hash=False)
    fn: Callable[..., str] | None = field(default=None, compare=False, hash=False, repr=False)
    writes: bool = False
    private_data: bool = False
    untrusted_content: bool = False
    external_comms: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not _NAME.match(self.name):
            raise ValueError(f"name must be an identifier (letters, digits, _), got {self.name!r}")
        if not isinstance(self.description, str) or not self.description.strip():
            raise ValueError(
                f"description of {self.name!r} must be a non-empty str, got {self.description!r}"
            )
        if not isinstance(self.schema, Mapping):
            raise TypeError(f"schema of {self.name!r} must be a mapping, got {self.schema!r}")
        props = self.schema.get("properties", {})
        if not isinstance(props, Mapping):
            raise TypeError(
                f"schema['properties'] of {self.name!r} must be a mapping, got {props!r}"
            )
        required = self.schema.get("required", ())
        if not isinstance(required, (list, tuple)) or not all(isinstance(r, str) for r in required):
            raise TypeError(
                f"schema['required'] of {self.name!r} must be a list of str, got {required!r}"
            )
        unknown = [r for r in required if r not in props]
        if unknown:
            raise ValueError(f"schema of {self.name!r} requires {unknown}, not in its properties")
        if self.fn is not None and not callable(self.fn):
            raise TypeError(f"fn of {self.name!r} must be callable, got {self.fn!r}")
        for flag in ("writes", "private_data", "untrusted_content", "external_comms"):
            value = getattr(self, flag)
            if not isinstance(value, bool):
                raise TypeError(f"{flag} of {self.name!r} must be a bool, got {value!r}")

    @property
    def required(self) -> tuple[str, ...]:
        """Required argument names, from the schema.

        Examples
        --------
        >>> ToolSpec("ping", "Check the service.").required
        ()
        """
        return tuple(cast(Sequence[str], self.schema.get("required", ())))

    def definition(self) -> str:
        """The definition as the model reads it: name, description and schema, as JSON.

        Examples
        --------
        >>> ToolSpec("ping", "Check the service.").definition()
        '{"description": "Check the service.", "name": "ping", "schema": {"properties": {}, \
"type": "object"}}'
        """
        body = {"name": self.name, "description": self.description, "schema": self.schema}
        return json.dumps(body, sort_keys=True)

    @property
    def tokens(self) -> int:
        """Proxy tokens of ``definition()``: what this tool costs on every call it is loaded for.

        Examples
        --------
        >>> ToolSpec("ping", "Check the service.").tokens
        33
        """
        return count_tokens(self.definition())

    def as_tool(self) -> Tool:
        """A ``mini_agent`` ``Tool`` for this spec, so ``run_agent`` can call it.

        Raises
        ------
        ValueError
            The spec has no ``fn``.

        Examples
        --------
        >>> ToolSpec("ping", "Check.", fn=lambda: "pong").as_tool().fn()
        'pong'
        """
        if self.fn is None:
            raise ValueError(f"tool {self.name!r} has no fn; a definition alone cannot be run")
        return Tool(self.name, self.description, self.fn, writes=self.writes)


def _stem(word: str) -> str:
    return word[:-1] if len(word) > 3 and word.endswith("s") else word


def _keywords(text: str) -> set[str]:
    """Distinct keywords: lowercase words, a possessive ``'s`` dropped, stopwords dropped, stemmed.

    Examples
    --------
    >>> sorted(_keywords("Look up an order's refund state."))
    ['look', 'order', 'refund', 'state', 'up']
    """
    text = _POSSESSIVE.sub("", text.lower())
    return {_stem(w) for w in _WORD.findall(text) if w not in _STOPWORDS}


class ToolCatalog:
    """Many tool definitions, and the choice between loading all of them or searching.

    Examples
    --------
    >>> cat = ToolCatalog([ToolSpec("order_status", "Look up an order."),
    ...                    ToolSpec("send_email", "Send an email to a customer.")])
    >>> [s.name for s in cat.search("email the customer", k=1)]
    ['send_email']
    >>> cat.definition_tokens(["send_email"]) < cat.definition_tokens()
    True
    """

    def __init__(self, specs: Sequence[ToolSpec]) -> None:
        specs = tuple(specs)
        for s in specs:
            if not isinstance(s, ToolSpec):
                raise TypeError(f"specs must hold ToolSpec, got {type(s).__name__}: {s!r}")
        names = [s.name for s in specs]
        repeated = sorted({n for n in names if names.count(n) > 1})
        if repeated:
            raise ValueError(f"tool names must be unique; repeated: {repeated}")
        self._specs = specs
        self._by_name = {s.name: s for s in specs}

    @property
    def specs(self) -> tuple[ToolSpec, ...]:
        """Every definition, in catalog order.

        Examples
        --------
        >>> len(ToolCatalog([ToolSpec("ping", "Check.")]).specs)
        1
        """
        return self._specs

    def names(self) -> list[str]:
        """Tool names, in catalog order.

        Examples
        --------
        >>> ToolCatalog([ToolSpec("b", "x"), ToolSpec("a", "y")]).names()
        ['b', 'a']
        """
        return [s.name for s in self._specs]

    def get(self, name: str) -> ToolSpec:
        """The definition named ``name``.

        Raises
        ------
        KeyError
            No such tool; the message lists the names there are.

        Examples
        --------
        >>> ToolCatalog([ToolSpec("ping", "Check.")]).get("ping").name
        'ping'
        """
        if name not in self._by_name:
            raise KeyError(f"no tool named {name!r}; catalog: {self.names()}")
        return self._by_name[name]

    def definition_tokens(self, names: Iterable[str] | None = None) -> int:
        """Tokens of the definitions loaded: all of them, or only ``names``.

        Raises
        ------
        KeyError
            A name is not in the catalog.

        Examples
        --------
        >>> cat = ToolCatalog([ToolSpec("ping", "Check the service.")])
        >>> cat.definition_tokens(), cat.definition_tokens([])
        (33, 0)
        """
        if names is None:
            return sum(s.tokens for s in self._specs)
        return sum(self.get(n).tokens for n in names)

    def search(self, query: str, k: int = 3) -> list[ToolSpec]:
        """The ``k`` best keyword matches for ``query``, best first.

        The score is deterministic: each distinct query keyword (lowercase, stopwords dropped, a
        plural ``s`` stripped) scores 2 if it is in the tool's name and 1 if only in its
        description. Ties keep catalog order. Tools scoring 0 are never returned.

        Raises
        ------
        ValueError
            ``query`` is empty or has no keywords once stopwords are dropped, or ``k`` is not an
            int >= 1.

        Examples
        --------
        >>> cat = ToolCatalog([ToolSpec("refund_order", "Start a refund."),
        ...                    ToolSpec("order_status", "Look up an order's refund state.")])
        >>> [s.name for s in cat.search("refund an order", k=2)]
        ['refund_order', 'order_status']
        """
        if not isinstance(query, str) or not query.strip():
            raise ValueError(f"query must be a non-empty str, got {query!r}")
        if isinstance(k, bool) or not isinstance(k, int) or k < 1:
            raise ValueError(f"k must be an int >= 1, got {k!r}")
        wanted = _keywords(query)
        if not wanted:
            raise ValueError(f"query has no keywords once stopwords are dropped: {query!r}")
        scored = []
        for spec in self._specs:
            in_name = _keywords(spec.name.replace("_", " "))
            in_desc = _keywords(spec.description)
            score = sum(2 if w in in_name else 1 if w in in_desc else 0 for w in wanted)
            if score > 0:
                scored.append((score, spec))
        scored.sort(key=lambda pair: -pair[0])  # stable: ties keep catalog order
        return [spec for _, spec in scored[:k]]

    def search_tool(self) -> ToolSpec:
        """The definition of a ``search_tools`` tool over this catalog.

        Loading this one definition, instead of every definition, is the other side of the
        trade-off; ``fn`` runs ``search`` and returns the matching definitions as text, which then
        enter the context as a tool result.

        Examples
        --------
        >>> cat = ToolCatalog([ToolSpec("ping", "Check the service.")])
        >>> cat.search_tool().fn(query="check service")
        '{"description": "Check the service.", "name": "ping", "schema": {"properties": {}, \
"type": "object"}}'
        """

        def run(query: str, k: int = 3) -> str:
            hits = self.search(query, k)
            return "\n".join(s.definition() for s in hits) if hits else "No matching tools."

        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "What you need a tool for."},
                "k": {"type": "integer", "description": "How many definitions to load."},
            },
            "required": ["query"],
        }
        return ToolSpec(
            "search_tools",
            "Find tools by keyword and load their definitions. Call this before using a tool "
            "whose definition you have not seen.",
            schema,
            fn=run,
        )


@dataclass(frozen=True)
class Page:
    """One page of a long result.

    Attributes
    ----------
    text : str
        This page's slice of the result; the pages' texts concatenate back to the whole.
    page, pages : int
        This page's number (1-based) and how many there are.
    note : str
        What the model reads after the page: how to fetch the next one, or that this is the end.

    Examples
    --------
    >>> Page("abc", 1, 1, "[page 1 of 1: end of the result.]").observation
    'abc\\n[page 1 of 1: end of the result.]'
    """

    text: str
    page: int
    pages: int
    note: str

    @property
    def observation(self) -> str:
        """The page as an observation: its text, then the note.

        Examples
        --------
        >>> Page("x", 1, 2, "[more]").observation
        'x\\n[more]'
        """
        return f"{self.text}\n{self.note}"


def _split_pages(text: str, max_tokens: int) -> list[str]:
    """Greedy split at whitespace, falling back to characters for an oversized word."""
    units: list[str] = []
    for unit in re.findall(r"\s+|\S+\s*", text):
        # an oversized word is split into characters; anything else stays whole
        units.extend(list(unit) if count_tokens(unit) > max_tokens else [unit])
    pages: list[str] = []
    current = ""
    for unit in units:
        if current and count_tokens(current + unit) > max_tokens:
            pages.append(current)
            current = unit
        else:
            current += unit
    pages.append(current)
    return pages


def paginate(text: str, max_tokens: int, page: int = 1) -> Page:
    """Return page ``page`` of ``text``, each page at most ``max_tokens`` proxy tokens.

    Pages break at whitespace; a single word longer than a page is split by characters. The
    pages' texts concatenate back to exactly ``text``. The note says how to fetch the next page,
    so the model knows the result is incomplete.

    Parameters
    ----------
    text : str
        The whole result.
    max_tokens : int
        Page size in proxy tokens, ``>= 1``.
    page : int, optional
        Which page, 1-based. Default 1.

    Returns
    -------
    Page

    Raises
    ------
    ValueError
        ``max_tokens`` or ``page`` is not an int >= 1, or ``page`` is past the last page.
    TypeError
        ``text`` is not a string.

    Examples
    --------
    >>> from mini_harness import paginate
    >>> p = paginate("one two three four five", max_tokens=2)
    >>> p.text, p.pages
    ('one two ', 3)
    >>> p.note
    '[page 1 of 3, at most 2 tokens each. More follows: call again with page=2.]'
    >>> paginate("one two three four five", 2, page=3).note
    '[page 3 of 3: end of the result.]'
    >>> "".join(paginate("one two three four five", 2, n).text for n in (1, 2, 3))
    'one two three four five'
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {type(text).__name__}: {text!r}")
    for name, value in (("max_tokens", max_tokens), ("page", page)):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be an int >= 1, got {value!r}")
    pages = _split_pages(text, max_tokens)
    if page > len(pages):
        raise ValueError(f"page must be between 1 and {len(pages)}, got {page}")
    if page < len(pages):
        note = (
            f"[page {page} of {len(pages)}, at most {max_tokens} tokens each. "
            f"More follows: call again with page={page + 1}.]"
        )
    else:
        note = f"[page {page} of {len(pages)}: end of the result.]"
    return Page(pages[page - 1], page, len(pages), note)


_RETRY_READ = "retry once; if it fails again, report the outage instead of retrying"
_RETRY_WRITE = (
    "this tool writes, and a timeout does not say whether the write took effect: check whether "
    "it did before trying again, or retry only with the same idempotency key, so the change "
    "cannot happen twice"
)
_RETRY_UNKNOWN = (
    "if the tool only reads, retry once and report the outage if it fails again; if it writes, "
    "check whether the first call took effect before trying again"
)


def _default_hint(error: BaseException, spec: ToolSpec | None) -> str:
    """What to try after ``error``, by its type; a timeout's advice depends on ``spec.writes``.

    Without a ``ToolSpec`` the hint cannot know whether the tool writes, so a timeout's hint
    covers both cases.

    Examples
    --------
    >>> refund = ToolSpec("start_refund", "Start a refund.", writes=True)
    >>> _default_hint(TimeoutError(), refund).startswith("this tool writes")
    True
    >>> _default_hint(TimeoutError(), ToolSpec("order_status", "Look up an order."))
    'retry once; if it fails again, report the outage instead of retrying'
    """
    if isinstance(error, TypeError):
        hint = "check the argument names and types against the tool's schema"
        if spec is not None:
            props = sorted(cast(Mapping[str, object], spec.schema.get("properties", {})))
            hint += f" (required: {list(spec.required)}; accepted: {props})"
        return hint
    if isinstance(error, LookupError):
        return "the identifier was not found; look it up again instead of guessing a new one"
    if isinstance(error, (TimeoutError, ConnectionError)):
        if spec is None:
            return _RETRY_UNKNOWN
        return _RETRY_WRITE if spec.writes else _RETRY_READ
    if isinstance(error, PermissionError):
        return "do not retry; ask the user or an operator for access"
    if isinstance(error, ValueError):
        return "check the argument values against what the tool accepts"
    return "retry with corrected arguments, or report the failure to the user"


def error_observation(
    tool: str | ToolSpec,
    error: BaseException,
    args: Mapping[str, object] | None = None,
    suggestion: str | None = None,
) -> str:
    """Turn a tool's exception into an observation the model can act on.

    The message says what failed (the call), why (the exception), and what to try. It starts
    with ``Tool error`` like ``mini_agent.run_agent``'s, so policies written for that loop still
    recognise it. The default hint depends on the exception's type, and for a timeout or a
    dropped connection on whether the tool writes: a read is retried once, while a write is
    checked first, because a timeout does not say whether the write took effect.

    Parameters
    ----------
    tool : str or ToolSpec
        The tool that failed. A ``ToolSpec`` lets a type error name the required arguments, and
        lets a timeout's hint tell a read from a write.
    error : BaseException
        What it raised.
    args : mapping, optional
        The arguments it was called with.
    suggestion : str, optional
        What to try, non-empty; a default chosen by the exception's type (and, for a timeout, by
        ``ToolSpec.writes``) otherwise.

    Returns
    -------
    str

    Raises
    ------
    TypeError
        ``error`` is not an exception, ``tool`` is neither a name nor a ``ToolSpec``, ``args``
        is neither a mapping nor None, or ``suggestion`` is neither a str nor None.
    ValueError
        ``suggestion`` is an empty or blank string.

    Examples
    --------
    >>> print(error_observation("order_status", KeyError("99999"), {"order_id": "99999"}))
    Tool error: order_status failed. What failed: order_status(order_id='99999'). \
Why: KeyError: '99999'. What to try: the identifier was not found; look it up again instead of \
guessing a new one.
    >>> refund = ToolSpec("start_refund", "Start a refund.", writes=True)
    >>> print(error_observation(refund, TimeoutError("no reply in 30 s"), {"order_id": "18342"}))
    Tool error: start_refund failed. What failed: start_refund(order_id='18342'). \
Why: TimeoutError: no reply in 30 s. What to try: this tool writes, and a timeout does not say \
whether the write took effect: check whether it did before trying again, or retry only with the \
same idempotency key, so the change cannot happen twice.
    """
    if not isinstance(error, BaseException):
        raise TypeError(f"error must be an exception, got {type(error).__name__}: {error!r}")
    if isinstance(tool, ToolSpec):
        spec, name = tool, tool.name
    elif isinstance(tool, str) and tool:
        spec, name = None, tool
    else:
        raise TypeError(f"tool must be a non-empty str or a ToolSpec, got {tool!r}")
    if args is not None and not isinstance(args, Mapping):
        raise TypeError(f"args must be a mapping or None, got {type(args).__name__}: {args!r}")
    if suggestion is not None:
        if not isinstance(suggestion, str):
            raise TypeError(f"suggestion must be a str or None, got {suggestion!r}")
        if not suggestion.strip():
            raise ValueError(f"suggestion must be a non-empty str or None, got {suggestion!r}")
    call_args = ", ".join(f"{k}={v!r}" for k, v in (args or {}).items())
    why = f"{type(error).__name__}: {error}" if str(error) else type(error).__name__
    hint = suggestion if suggestion is not None else _default_hint(error, spec)
    return (
        f"Tool error: {name} failed. What failed: {name}({call_args}). Why: {why}. "
        f"What to try: {hint}."
    )


def _check_loop_limits(max_steps: int, loop_window: int, max_obs_chars: int) -> None:
    """Validate the guard settings passed to ``mini_agent.run_agent``, which checks none of them.

    A ``loop_window`` below 2 would turn loop detection off without a word: the window could never
    hold the two earlier copies of an action that a repeat is measured against.

    Raises
    ------
    ValueError
        ``max_steps`` or ``max_obs_chars`` is not an int >= 1, or ``loop_window`` not an int >= 2.

    Examples
    --------
    >>> _check_loop_limits(8, 4, 500)
    >>> _check_loop_limits(8, 1, 500)
    Traceback (most recent call last):
    ValueError: loop_window must be an int >= 2 (a smaller window can never see a repeat), got 1
    """
    for name, value, low, why in (
        ("max_steps", max_steps, 1, ""),
        ("loop_window", loop_window, 2, " (a smaller window can never see a repeat)"),
        ("max_obs_chars", max_obs_chars, 1, ""),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < low:
            raise ValueError(f"{name} must be an int >= {low}{why}, got {value!r}")

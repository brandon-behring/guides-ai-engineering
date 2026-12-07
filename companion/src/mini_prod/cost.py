"""What a task costs once prompt caching and reasoning tokens are on the bill (Ch 4).

``mini_rag.budget.api_cost_usd`` prices one call as input x rate + output x rate. Three things
that dominate the bill of a reasoning model or an agent are missing from it:

- **Reasoning tokens.** A reasoning model's thinking is billed as output tokens, whether or not
  the API returns it to you (check the provider's price page). A short visible answer can carry
  a long, expensive thought.
- **Prompt caching.** A prompt prefix the provider has seen recently is billed at a cache-read
  rate, a small fraction of the input rate. Writing the prefix to the cache can cost more than
  plain input. The rates, the minimum cacheable length and the cache lifetime differ by
  provider; read them from the provider's price page.
- **Many calls.** An agent loop re-sends its whole context on every turn. Without a cache, the
  input tokens of a task grow with the square of the number of turns; with one, most of each
  re-sent prefix is billed at the cache-read rate.

Stdlib-only, **for learning, not production**: real bills add batch discounts, long-context
surcharges, tool fees and cache misses that this model ignores.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass, fields


@dataclass(frozen=True)
class TokenRates:
    """Rates in dollars per million tokens.

    Parameters
    ----------
    input : float
        Uncached input tokens.
    output : float
        Output tokens. Reasoning tokens are billed at this rate too.
    cache_read : float
        Input tokens served from the prompt cache.
    cache_write : float
        Input tokens written to the prompt cache. Some APIs bill writes above ``input``; where
        caching is automatic and has no write charge, set it equal to ``input``.

    Examples
    --------
    >>> TokenRates(input=2.0, output=10.0, cache_read=0.1, cache_write=2.5).cache_read
    0.1
    >>> TokenRates(input=-1.0, output=1.0, cache_read=0.0, cache_write=0.0)
    Traceback (most recent call last):
    ValueError: TokenRates.input must be a finite number >= 0, got -1.0
    """

    input: float
    output: float
    cache_read: float
    cache_write: float

    def __post_init__(self) -> None:
        for f in fields(self):
            value = getattr(self, f.name)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"TokenRates.{f.name} must be a number, got {value!r}")
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"TokenRates.{f.name} must be a finite number >= 0, got {value!r}")


@dataclass(frozen=True)
class CallTokens:
    """The token counts of one model call, split by how each is billed.

    Each field counts only its own tokens. Before filling them from a provider's usage report,
    check whether its output count already includes reasoning tokens and whether its input count
    already includes cached tokens; if so, subtract them, or they are billed twice.

    Parameters
    ----------
    input : int
        Uncached input tokens.
    cache_read : int
        Input tokens read from the prompt cache.
    cache_write : int
        Input tokens written to the prompt cache.
    output : int
        Output tokens billed as output, other than reasoning tokens (some providers bill
        formatting tokens the response does not show).
    reasoning : int
        Reasoning (thinking) tokens; billed as output, usually not returned.

    Examples
    --------
    >>> CallTokens(input=1000, output=200, reasoning=800).reasoning
    800
    >>> CallTokens(input=-5)
    Traceback (most recent call last):
    ValueError: CallTokens.input must be an int >= 0, got -5
    """

    input: int = 0
    cache_read: int = 0
    cache_write: int = 0
    output: int = 0
    reasoning: int = 0

    def __post_init__(self) -> None:
        for f in fields(self):
            value = getattr(self, f.name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"CallTokens.{f.name} must be an int, got {value!r}")
            if value < 0:
                raise ValueError(f"CallTokens.{f.name} must be an int >= 0, got {value!r}")

    @property
    def prompt_tokens(self) -> int:
        """All input the model read: uncached, cache-read and cache-written.

        Examples
        --------
        >>> CallTokens(input=10, cache_read=90, cache_write=5).prompt_tokens
        105
        """
        return self.input + self.cache_read + self.cache_write


def cost_breakdown_usd(calls: Sequence[CallTokens], rates: TokenRates) -> dict[str, float]:
    """Dollar cost of a sequence of calls, by billing line.

    Parameters
    ----------
    calls : Sequence[CallTokens]
        The calls of one task, in any order.
    rates : TokenRates
        Per-million-token rates.

    Returns
    -------
    dict[str, float]
        Keys ``input``, ``cache_read``, ``cache_write``, ``output``, ``reasoning`` (each in
        dollars) and ``total``, their sum.

    Examples
    --------
    >>> r = TokenRates(input=2.0, output=10.0, cache_read=0.2, cache_write=2.5)
    >>> b = cost_breakdown_usd([CallTokens(input=1_000_000, output=100_000, reasoning=400_000)], r)
    >>> b["input"], b["output"], b["reasoning"], b["total"]
    (2.0, 1.0, 4.0, 7.0)
    """
    if isinstance(calls, CallTokens):
        raise TypeError("calls must be a sequence of CallTokens; wrap a single call in a list")
    if not isinstance(rates, TokenRates):
        raise TypeError(f"rates must be TokenRates, got {type(rates).__name__}")
    if isinstance(calls, (str, bytes, dict)):
        raise TypeError(f"calls must be a sequence of CallTokens, got {type(calls).__name__}")
    # Sum exact integer token counts first and price each line once, so the result does not
    # depend on the order of the calls.
    tokens = {"input": 0, "cache_read": 0, "cache_write": 0, "output": 0, "reasoning": 0}
    for i, call in enumerate(calls):
        if not isinstance(call, CallTokens):
            raise TypeError(f"calls[{i}] must be CallTokens, got {type(call).__name__}")
        for name in tokens:
            tokens[name] += getattr(call, name)
    price = {"input": rates.input, "cache_read": rates.cache_read,
             "cache_write": rates.cache_write, "output": rates.output, "reasoning": rates.output}
    lines = {name: tokens[name] * price[name] / 1e6 for name in tokens}
    lines["total"] = sum(lines.values())
    return lines


def task_cost_usd(calls: Sequence[CallTokens], rates: TokenRates) -> float:
    """Total dollar cost of a task: every call, every billing line.

    Parameters
    ----------
    calls : Sequence[CallTokens]
        The calls of one task.
    rates : TokenRates
        Per-million-token rates.

    Returns
    -------
    float
        Dollars.

    Examples
    --------
    One call of 1,000 input and 200 output tokens at $2 / $10 per million costs what
    ``api_cost_usd`` says it costs; 800 reasoning tokens triple it.

    >>> r = TokenRates(input=2.0, output=10.0, cache_read=0.2, cache_write=2.5)
    >>> round(task_cost_usd([CallTokens(input=1000, output=200)], r), 6)
    0.004
    >>> round(task_cost_usd([CallTokens(input=1000, output=200, reasoning=800)], r), 6)
    0.012
    """
    return cost_breakdown_usd(calls, rates)["total"]


def agent_loop_calls(
    *,
    turns: int,
    system_tokens: int,
    step_input_tokens: int,
    step_output_tokens: int,
    reasoning_tokens: int = 0,
    cached: bool = False,
    carry_reasoning: bool = False,
) -> list[CallTokens]:
    """The calls of an agent loop that re-sends its growing context on every turn.

    Turn ``t`` (1-based) sends the system prompt, every earlier turn's step input and output,
    and its own step input (a user message or a tool result), then generates
    ``reasoning_tokens`` of thinking and ``step_output_tokens`` of output.

    With ``cached=True`` each call reads the previous call's whole prompt from the cache and
    writes only the new tokens (the cache breakpoint sits at the end of the prompt). The first
    call writes its whole prompt.

    Whether earlier reasoning stays in the context differs by API and model; ``carry_reasoning``
    chooses. By default it is dropped.

    Parameters
    ----------
    turns : int
        Number of model calls, >= 1.
    system_tokens : int
        System prompt and tool definitions, sent on every call.
    step_input_tokens : int
        New input each turn (a user message or a tool result).
    step_output_tokens : int
        Visible output per turn (a tool call or an answer).
    reasoning_tokens : int, default 0
        Reasoning tokens per turn.
    cached : bool, default False
        Whether the provider's prompt cache serves the repeated prefix.
    carry_reasoning : bool, default False
        Whether each turn's reasoning is sent back as context on later turns.

    Returns
    -------
    list[CallTokens]
        One entry per turn.

    Examples
    --------
    Uncached, the third call re-sends the system prompt, two earlier turns and its own input.

    >>> calls = agent_loop_calls(turns=3, system_tokens=1000, step_input_tokens=100,
    ...                          step_output_tokens=50)
    >>> [c.input for c in calls]
    [1100, 1250, 1400]
    >>> cached = agent_loop_calls(turns=3, system_tokens=1000, step_input_tokens=100,
    ...                           step_output_tokens=50, cached=True)
    >>> [(c.cache_read, c.cache_write) for c in cached]
    [(0, 1100), (1100, 150), (1250, 150)]
    """
    if isinstance(turns, bool) or not isinstance(turns, int) or turns < 1:
        raise ValueError(f"turns must be an int >= 1, got {turns!r}")
    for name, flag in (("cached", cached), ("carry_reasoning", carry_reasoning)):
        if not isinstance(flag, bool):
            raise TypeError(f"{name} must be a bool, got {flag!r}")
    for name, value in (
        ("system_tokens", system_tokens),
        ("step_input_tokens", step_input_tokens),
        ("step_output_tokens", step_output_tokens),
        ("reasoning_tokens", reasoning_tokens),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{name} must be an int >= 0, got {value!r}")
    carried = step_output_tokens + (reasoning_tokens if carry_reasoning else 0)
    calls: list[CallTokens] = []
    previous_prompt = 0
    for t in range(1, turns + 1):
        prompt = system_tokens + t * step_input_tokens + (t - 1) * carried
        out = {"output": step_output_tokens, "reasoning": reasoning_tokens}
        if cached:
            calls.append(
                CallTokens(cache_read=previous_prompt, cache_write=prompt - previous_prompt, **out)
            )
        else:
            calls.append(CallTokens(input=prompt, **out))
        previous_prompt = prompt
    return calls

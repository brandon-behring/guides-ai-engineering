"""Latency and cost arithmetic for a RAG request — back-of-envelope, on purpose.

Production conversations about RAG are conversations about two budgets: the
millisecond budget (will p95 hold?) and the dollar budget (what does a query
cost at 10K/day?). Both are arithmetic you can do before building anything.
The rules of thumb encoded here are first-principles estimates (label them as
estimates — then *measure*):

- **Prefill** (process the whole input, compute-bound):
  ~1 ms per billion params per 1K input tokens. A forward pass costs about
  2 operations per parameter per token (Kaplan et al. 2020), so this constant
  assumes 2e15 operations a second, sustained. It leaves out the attention term,
  which grows with the context and matters for long prompts. Hardware moves the
  constant; measure yours.
- **Decode** (generate one token at a time, memory-bandwidth-bound):
  ~0.5 ms per token per billion params. Each step reads every weight once, so
  at 2 bytes a parameter this assumes 4 TB/s of sustained memory bandwidth for
  the weights alone; reading the KV cache adds to it.
  Output length multiplies this — never quote a latency without stating the
  output-length assumption.
- **API cost**: (input_tokens x rate_in + output_tokens x rate_out) / 1e6.

Stdlib-only, **for learning, not production** — bridge to real profiling
(OpenTelemetry spans per stage), provider pricing pages, and serving engines
(continuous batching, prompt caching) that move these constants. For the
cache- and reasoning-token terms of a cost model, see ``mini_prod.cost``.
"""

from __future__ import annotations

import math

from dataclasses import dataclass


def prefill_ms(params_b: float, input_tokens: int) -> float:
    """Prefill time, roughly: ~1 ms per billion parameters per 1K input tokens.

    Compute-bound: about 2 x params x tokens operations, at an assumed sustained
    2e15 operations a second. Divide by your hardware's sustained rate instead.

    Examples
    --------
    >>> prefill_ms(8, 1500)
    12.0
    """
    return params_b * (input_tokens / 1000.0)


def decode_ms(params_b: float, output_tokens: int) -> float:
    """Generation time, roughly: ~0.5 ms per token per billion parameters.

    Memory-bandwidth-bound: each step reads the weights (and the KV cache) out of
    GPU memory. Scales linearly with output length — the term beginners forget.

    Examples
    --------
    >>> decode_ms(8, 200)
    800.0
    """
    return 0.5 * params_b * output_tokens


def llm_latency_ms(params_b: float, input_tokens: int, output_tokens: int) -> float:
    """Prefill + decode. For a short prompt the decode term dominates, and 500
    output tokens cost 25x more generation time than 20; a long prompt grows the
    prefill term with it.

    Examples
    --------
    >>> llm_latency_ms(8, 1500, 200)
    812.0
    """
    return prefill_ms(params_b, input_tokens) + decode_ms(params_b, output_tokens)


def api_cost_usd(input_tokens: int, output_tokens: int,
                 rate_in_per_m: float, rate_out_per_m: float) -> float:
    """Cost of one call at per-million-token rates."""
    return (input_tokens * rate_in_per_m + output_tokens * rate_out_per_m) / 1e6


@dataclass(frozen=True)
class RequestBudget:
    """One RAG request's latency ledger (ms per stage) and token ledger.
    ``total_ms`` is the sum — the number to hold against the SLA; the stage
    breakdown is the number to hold against your profiler."""

    embed_ms: float
    search_ms: float
    rerank_ms: float
    prefill_ms: float
    decode_ms: float
    input_tokens: int
    output_tokens: int

    @property
    def total_ms(self) -> float:
        return (self.embed_ms + self.search_ms + self.rerank_ms
                + self.prefill_ms + self.decode_ms)

    @property
    def ttft_ms(self) -> float:
        """Time to first token — everything before decode starts. What a
        *streaming* user actually waits for."""
        return self.embed_ms + self.search_ms + self.rerank_ms + self.prefill_ms


def rag_request_budget(*, params_b: float, k_chunks: int, chunk_tokens: int,
                       prompt_tokens: int, question_tokens: int,
                       output_tokens: int, embed_ms: float = 20.0,
                       search_ms: float = 15.0, rerank_ms: float = 0.0) -> RequestBudget:
    """Assemble a request budget from pipeline knobs. The RAG-specific move:
    input tokens = k x chunk size + prompt scaffolding + question — Chapter 4's
    context budget is literally a line item on the bill."""
    input_tokens = k_chunks * chunk_tokens + prompt_tokens + question_tokens
    return RequestBudget(
        embed_ms=embed_ms,
        search_ms=search_ms,
        rerank_ms=rerank_ms,
        prefill_ms=prefill_ms(params_b, input_tokens),
        decode_ms=decode_ms(params_b, output_tokens),
        input_tokens=input_tokens,
        output_tokens=output_tokens,
    )


def cascade_cost_usd(easy_fraction: float, cost_easy: float, cost_hard: float, *,
                     small_answers_first: bool = False) -> float:
    """Blended per-query cost when the easy fraction f is served by the cheap model.

    Two designs differ in who pays on an escalated query:

    - a *router* picks the tier before any model runs, so each query pays one model:
      f * cost_easy + (1 - f) * cost_hard, which is f/R + (1 - f) of the all-large
      bill when R = cost_hard / cost_easy;
    - a *cascade* in the strict sense (``small_answers_first=True``) has the small
      model answer every query and escalates on its own low confidence, so escalated
      queries pay both: cost_easy + (1 - f) * cost_hard, or 1/R + (1 - f).

    Here f is strictly the share of the all-large bill that the kept queries would have
    cost; it equals the share of queries when queries cost alike. Either way the bill
    never falls below (1 - f) of the all-large bill, so the cut is at most 1 / (1 - f)
    however cheap the small model is. At a given f the bill is the same whatever the
    routing signal; what a calibrated signal buys is quality, since a confidently-wrong
    small model keeps the queries it gets wrong (see the Evaluation guide on calibration).

    Examples
    --------
    >>> round(0.02 / cascade_cost_usd(0.7, 0.00025, 0.02), 2)   # router, 80x tiers, f = 0.7
    3.24
    >>> round(0.02 / cascade_cost_usd(0.7, 0.00025, 0.02, small_answers_first=True), 2)
    3.2
    >>> round(0.02 / cascade_cost_usd(0.7, 0.0, 0.02), 2)       # a free small model
    3.33
    """
    if not 0.0 <= easy_fraction <= 1.0:
        raise ValueError("easy_fraction must be in [0, 1]")
    if not (math.isfinite(cost_easy) and math.isfinite(cost_hard)):
        raise ValueError(f"costs must be finite, got {cost_easy!r} and {cost_hard!r}")
    if cost_easy < 0.0 or cost_hard < 0.0:
        raise ValueError("costs must be non-negative")
    escalated = (1.0 - easy_fraction) * cost_hard
    if small_answers_first:
        return cost_easy + escalated
    return easy_fraction * cost_easy + escalated


def effective_cost_usd(cost_per_query: float, cache_hit_rate: float,
                       cached_cost: float = 0.0) -> float:
    """Per-query cost after a response cache: hits cost ~nothing, misses cost
    full price. A 30% hit rate is a 30% discount on the whole bill."""
    if not 0.0 <= cache_hit_rate <= 1.0:
        raise ValueError("cache_hit_rate must be in [0, 1]")
    return cache_hit_rate * cached_cost + (1.0 - cache_hit_rate) * cost_per_query


def break_even_queries_per_day(gpu_monthly_usd: float, api_cost_per_query: float) -> float:
    """Daily query volume where self-hosting (fixed GPU cost) matches the API
    bill. Below this, the API is cheaper; far above it, self-hosting wins —
    unless latency or data residency already made the choice for you."""
    if api_cost_per_query <= 0:
        raise ValueError("api_cost_per_query must be positive")
    return gpu_monthly_usd / 30.0 / api_cost_per_query

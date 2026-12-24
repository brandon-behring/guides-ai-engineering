"""Correctness tests for mini_prod. Run with `pytest`, or directly:
`python companion/tests/test_mini_prod.py` (no pytest needed)."""

import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from mini_prod import (  # noqa: E402
    percentile, latency_summary, kv_cache_gb, max_batch_from_memory,
    request_service_ms, poisson_arrivals, simulate_queue, achieved_qps,
    route_cheap, cascade_metrics, cascade_sweep, baseline,
    Span, flatten, self_time_ms, total_duration_ms, rollup_by_attribute,
    slowest_span, span_rows,
    sample, golden_accuracy, regression_gate, sampling_plan,
    rolling_mean, mann_whitney_u, detect_drift, slo_breach_index,
    TokenRates, CallTokens, cost_breakdown_usd, task_cost_usd, agent_loop_calls,
)
from mini_prod import cost as cost_module  # noqa: E402
from mini_rag.budget import api_cost_usd  # noqa: E402


def _close(a: float, b: float, tol: float = 1e-9) -> bool:
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)


def _raises(fn) -> bool:
    try:
        fn()
    except (ValueError, ZeroDivisionError):
        return True
    return False


# ---- latency: percentiles ----------------------------------------------------

def test_percentile_exact_ranks():
    xs = list(range(101))                     # 0..100
    assert _close(percentile(xs, 0), 0.0)
    assert _close(percentile(xs, 50), 50.0)
    assert _close(percentile(xs, 99), 99.0)
    assert _close(percentile(xs, 100), 100.0)


def test_percentile_interpolates():
    # rank = 0.5 * (2-1) = 0.5 → halfway between 0 and 10
    assert _close(percentile([0.0, 10.0], 50), 5.0)
    # unsorted input is handled
    assert _close(percentile([10.0, 0.0], 50), 5.0)


def test_percentile_single_value():
    assert _close(percentile([7.0], 99), 7.0)


def test_percentile_errors():
    assert _raises(lambda: percentile([], 50))
    assert _raises(lambda: percentile([1.0], -1))
    assert _raises(lambda: percentile([1.0], 101))


def test_latency_summary_fields():
    xs = [float(i) for i in range(1, 101)]    # 1..100
    s = latency_summary(xs)
    assert s["n"] == 100
    assert _close(s["max"], 100.0)
    assert _close(s["mean"], 50.5)
    assert s["p50"] <= s["p95"] <= s["p99"] <= s["max"]


# ---- latency: memory ---------------------------------------------------------

def test_kv_cache_grouped_query_attention():
    dims = dict(seq_len=2048, layers=32, hidden=4096)
    mha = kv_cache_gb(batch=1, **dims)
    for n_kv, ratio in [(32, 1), (8, 4), (4, 8), (1, 32)]:
        gqa = kv_cache_gb(batch=1, n_heads=32, n_kv_heads=n_kv, **dims)
        assert _close(mha / gqa, ratio)
    # the published 8B shape (arXiv 2407.21783): 8 KV heads of 128 -> 128 KiB per token at fp16
    per_token = kv_cache_gb(batch=1, seq_len=1, layers=32, hidden=4096,
                            n_heads=32, n_kv_heads=8) * 1e9
    assert _close(per_token, 2 * 32 * 8 * 128 * 2, tol=1e-6)
    # a config that sets head_dim apart from hidden / n_heads: 16 heads of 256 on hidden 3,072
    wide = kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=3072, n_heads=16, n_kv_heads=16,
                       head_dim=256) * 1e9
    assert _close(wide, 2 * 16 * 256 * 2, tol=1e-6)
    assert _raises(lambda: kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=3072, head_dim=256))
    assert _raises(lambda: kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=3000, n_heads=16,
                                       n_kv_heads=16))
    assert max_batch_from_memory(kv_budget_gb=8.0, n_heads=32, n_kv_heads=8, **dims) == 29
    assert max_batch_from_memory(kv_budget_gb=8.0, **dims) == 7
    # an exact budget of seven requests is seven, not six
    seven = kv_cache_gb(batch=7, n_heads=32, n_kv_heads=8, **dims)
    assert max_batch_from_memory(kv_budget_gb=seven, n_heads=32, n_kv_heads=8, **dims) == 7
    for bad in (lambda: kv_cache_gb(batch=1, n_heads=32, n_kv_heads=True, **dims),
                lambda: kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=12, n_heads=6,
                                    n_kv_heads=1.5)):
        try:
            bad()
        except TypeError:
            continue
        raise AssertionError("a non-int head count must raise TypeError")
    assert _raises(lambda: kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=0, n_heads=32,
                                       n_kv_heads=8))
    assert _raises(lambda: kv_cache_gb(batch=1, n_heads=32, **dims))
    assert _raises(lambda: kv_cache_gb(batch=1, n_heads=32, n_kv_heads=5, **dims))
    assert _raises(lambda: kv_cache_gb(batch=1, n_heads=0, n_kv_heads=0, **dims))
    assert _raises(lambda: kv_cache_gb(batch=1, n_kv_heads=8, **dims))        # n_heads missing
    assert _raises(lambda: kv_cache_gb(batch=1, n_heads=32, n_kv_heads=64, **dims))
    assert _raises(lambda: kv_cache_gb(batch=1, seq_len=1, layers=1, hidden=-4096, n_heads=32,
                                       n_kv_heads=8))


def test_latency_doctests_pass():
    import doctest
    from mini_prod import latency
    result = doctest.testmod(latency)
    assert result.attempted >= 5 and result.failed == 0, result


def test_kv_cache_gb_formula():
    # 2(K,V) * 1 * 1000 * 10 * 1000 * 2 bytes / 1e9 = 0.04 GB
    assert _close(kv_cache_gb(batch=1, seq_len=1000, layers=10, hidden=1000), 0.04)
    # linear in batch
    assert _close(kv_cache_gb(batch=4, seq_len=1000, layers=10, hidden=1000), 0.16)


def test_max_batch_is_largest_that_fits():
    dims = dict(seq_len=1000, layers=10, hidden=1000)
    budget = 0.4
    m = max_batch_from_memory(kv_budget_gb=budget, **dims)
    # the defining property: m fits, m+1 does not
    assert kv_cache_gb(batch=m, **dims) <= budget
    assert kv_cache_gb(batch=m + 1, **dims) > budget


def test_longer_context_cuts_batch():
    short = max_batch_from_memory(kv_budget_gb=4.0, seq_len=1000, layers=24, hidden=2048)
    long = max_batch_from_memory(kv_budget_gb=4.0, seq_len=8000, layers=24, hidden=2048)
    assert long < short          # 8x the context, ~1/8 the batch


# ---- latency: service time bridges to mini_rag.budget ------------------------

def test_request_service_ms_matches_budget():
    # prefill 1*(1000/1000)=1.0 ; decode 0.5*1*100=50.0 ; total 51.0
    assert _close(request_service_ms(params_b=1, input_tokens=1000, output_tokens=100), 51.0)


# ---- latency: arrivals + queue -----------------------------------------------

def test_poisson_arrivals_deterministic_and_bounded():
    a = poisson_arrivals(rate_qps=100, seconds=2, seed=1)
    b = poisson_arrivals(rate_qps=100, seconds=2, seed=1)
    assert a == b                               # seeded → reproducible
    assert a == sorted(a)                        # monotone
    assert a and a[-1] < 2000.0                  # within the window
    # different seed → different sample
    assert poisson_arrivals(rate_qps=100, seconds=2, seed=2) != a


def test_poisson_arrivals_rate_error():
    assert _raises(lambda: poisson_arrivals(rate_qps=0, seconds=1, seed=1))


def test_queue_serializes_on_one_server():
    # three simultaneous arrivals, one slot, 10ms each → 10, 20, 30
    assert simulate_queue([0.0, 0.0, 0.0], servers=1, service_ms=10.0) == [10.0, 20.0, 30.0]


def test_queue_no_wait_with_enough_servers():
    # three simultaneous arrivals, three slots → each just its service time
    assert simulate_queue([0.0, 0.0, 0.0], servers=3, service_ms=10.0) == [10.0, 10.0, 10.0]


def test_queue_no_wait_when_spaced_out():
    # arrivals spaced wider than service → never queue
    assert simulate_queue([0.0, 100.0, 200.0], servers=1, service_ms=10.0) == [10.0, 10.0, 10.0]


def test_queue_tail_grows_under_overload():
    # offered load above capacity → p99 wait dominates; more servers tames it
    arr = poisson_arrivals(rate_qps=200, seconds=5, seed=3)
    hot = latency_summary(simulate_queue(arr, servers=1, service_ms=10.0))["p99"]
    cool = latency_summary(simulate_queue(arr, servers=8, service_ms=10.0))["p99"]
    assert hot > cool


def test_queue_errors():
    assert _raises(lambda: simulate_queue([0.0], servers=0, service_ms=10.0))


def test_achieved_qps():
    assert _close(achieved_qps([0.0, 1000.0]), 2.0)        # 2 reqs over 1s
    assert _raises(lambda: achieved_qps([5.0]))


# ---- cascade -----------------------------------------------------------------

def test_route_cheap_threshold_inclusive():
    assert route_cheap(0.9, 0.8) is True
    assert route_cheap(0.8, 0.8) is True       # >= is inclusive
    assert route_cheap(0.7, 0.8) is False


def test_cascade_all_cheap_at_zero_threshold():
    m = cascade_metrics(confidences=[0.1, 0.9], cheap_correct=[1, 0],
                        hard_correct=[1, 1], cost_easy=1.0, cost_hard=10.0,
                        threshold=0.0)
    assert _close(m["easy_fraction"], 1.0)
    assert _close(m["accuracy"], 0.5)          # mean(cheap_correct)
    assert _close(m["cost_q"], 1.0)            # blended = cost_easy when all cheap


def test_cascade_all_hard_above_max_confidence():
    m = cascade_metrics(confidences=[0.1, 0.9], cheap_correct=[1, 0],
                        hard_correct=[1, 1], cost_easy=1.0, cost_hard=10.0,
                        threshold=1.01)
    assert _close(m["easy_fraction"], 0.0)
    assert _close(m["accuracy"], 1.0)          # mean(hard_correct)
    assert _close(m["cost_q"], 11.0)           # the cheap model answered first, then escalated


def test_cascade_mixed_routing():
    m = cascade_metrics(
        confidences=[0.9, 0.4, 0.95, 0.3], cheap_correct=[1, 0, 1, 0],
        hard_correct=[1, 1, 1, 1], cost_easy=1.0, cost_hard=10.0, threshold=0.5)
    assert _close(m["easy_fraction"], 0.5)     # keep idx 0,2 ; escalate 1,3
    assert _close(m["accuracy"], 1.0)          # cheap right on kept, hard right on escalated
    assert _close(m["cost_q"], 6.0)            # cheap on all 4 (1) + 0.5*10 escalated
    assert _close(m["escalation_precision"], 1.0)  # both escalations warranted


def test_cascade_unwarranted_escalation_scores_zero_precision():
    # escalated a query the cheap model would have gotten right → wasted spend
    m = cascade_metrics(confidences=[0.1], cheap_correct=[1], hard_correct=[1],
                        cost_easy=1.0, cost_hard=10.0, threshold=0.5)
    assert _close(m["escalation_precision"], 0.0)


def test_cascade_cache_discounts_cost():
    base = cascade_metrics(confidences=[0.9], cheap_correct=[1], hard_correct=[1],
                           cost_easy=2.0, cost_hard=10.0, threshold=0.5)
    cached = cascade_metrics(confidences=[0.9], cheap_correct=[1], hard_correct=[1],
                             cost_easy=2.0, cost_hard=10.0, threshold=0.5,
                             cache_hit_rate=0.5)
    assert _close(cached["eff_cost_q"], 0.5 * base["cost_q"])


def test_cascade_errors():
    assert _raises(lambda: cascade_metrics(confidences=[0.1, 0.2], cheap_correct=[1],
                   hard_correct=[1, 1], cost_easy=1.0, cost_hard=10.0, threshold=0.5))
    assert _raises(lambda: cascade_metrics(confidences=[], cheap_correct=[],
                   hard_correct=[], cost_easy=1.0, cost_hard=10.0, threshold=0.5))


def test_cascade_sweep_easy_fraction_monotone():
    conf = [0.1, 0.3, 0.5, 0.7, 0.9]
    rows = cascade_sweep(confidences=conf, cheap_correct=[1, 1, 0, 1, 1],
                         hard_correct=[1, 1, 1, 1, 1], cost_easy=1.0, cost_hard=10.0,
                         thresholds=[0.0, 0.4, 0.6, 0.8, 1.01])
    fracs = [r["easy_fraction"] for r in rows]
    assert fracs == sorted(fracs, reverse=True)   # higher threshold → fewer kept
    assert _close(fracs[0], 1.0) and _close(fracs[-1], 0.0)


def test_baseline_endpoints():
    b = baseline(cheap_correct=[1, 0, 1, 0], hard_correct=[1, 1, 1, 1],
                 cost_easy=1.0, cost_hard=10.0)
    assert _close(b["all_cheap"]["accuracy"], 0.5)
    assert _close(b["all_cheap"]["cost_q"], 1.0)
    assert _close(b["all_hard"]["accuracy"], 1.0)
    assert _close(b["all_hard"]["cost_q"], 10.0)


# ---- trace -------------------------------------------------------------------

def _sample_trace():
    return Span("request", 0, 100, {"stage": "request"}, children=[
        Span("retrieve", 0, 40, {"stage": "retrieve"}, children=[
            Span("embed", 0, 20, {"stage": "embed"}),
        ]),
        Span("generate", 40, 100, {"stage": "generate"}),
    ])


def test_span_duration():
    assert _close(Span("x", 5, 30).duration_ms, 25.0)


def test_self_time_excludes_children():
    root = _sample_trace()
    retrieve = root.children[0]
    assert _close(self_time_ms(retrieve), 20.0)        # 40 total − 20 embed child
    assert _close(self_time_ms(root), 0.0)             # 100 − (40 + 60): pure wrapper


def test_flatten_is_preorder():
    names = [s.name for s in flatten(_sample_trace())]
    assert names == ["request", "retrieve", "embed", "generate"]


def test_rollup_by_attribute_sums_self_time():
    r = rollup_by_attribute(_sample_trace(), "stage")
    assert _close(r["generate"], 60.0)
    assert _close(r["retrieve"], 20.0)
    assert _close(r["embed"], 20.0)
    assert _close(r["request"], 0.0)
    assert _close(sum(r.values()), total_duration_ms(_sample_trace()))   # self-times tile the total


def test_slowest_span_by_self_time():
    assert slowest_span(_sample_trace()).name == "generate"


def test_span_rows_depth_and_offset():
    rows = span_rows(_sample_trace())
    assert rows[0]["depth"] == 0 and _close(rows[0]["start_ms"], 0.0)
    gen = next(r for r in rows if r["name"] == "generate")
    assert gen["depth"] == 1 and _close(gen["start_ms"], 40.0)


# ---- monitor -----------------------------------------------------------------

def test_sample_deterministic_and_bounds():
    items = list(range(1000))
    assert sample(items, rate=0.3, seed=5) == sample(items, rate=0.3, seed=5)
    assert sample(items, rate=1.0, seed=5) == items
    assert sample(items, rate=0.0, seed=5) == []
    assert _raises(lambda: sample(items, rate=1.5, seed=5))


def test_golden_accuracy_is_fraction_correct():
    assert _close(golden_accuracy([1, 1, 0, 1]), 0.75)
    assert _raises(lambda: golden_accuracy([]))


def test_regression_gate_identical_passes_as_noise():
    g = regression_gate([1, 1, 0, 1, 1, 0, 1, 1, 0, 1],
                        [1, 1, 0, 1, 1, 0, 1, 1, 0, 1], seed=0)
    assert _close(g["delta"], 0.0)
    assert g["passed"] is True
    assert g["significant"] is False


def test_regression_gate_clear_regression_fails():
    g = regression_gate([1] * 40, [1] * 20 + [0] * 20, seed=0)
    assert _close(g["delta"], -0.5)
    assert g["significant"] is True
    assert g["passed"] is False


def test_regression_gate_errors():
    assert _raises(lambda: regression_gate([1, 0], [1], seed=0))
    assert _raises(lambda: regression_gate([], [], seed=0))


def test_sampling_plan_arithmetic():
    p = sampling_plan(qpd=10000, rate=0.05, cost_per_eval_usd=0.002)
    assert p["sampled_per_day"] == 500
    assert _close(p["daily_cost"], 1.0)
    assert _close(p["monthly_cost"], 30.0)
    assert _raises(lambda: sampling_plan(qpd=100, rate=2.0, cost_per_eval_usd=0.01))


# ---- drift -------------------------------------------------------------------

def test_rolling_mean_trailing_window():
    assert rolling_mean([1, 2, 3, 4], 2) == [1.0, 1.5, 2.5, 3.5]
    assert rolling_mean([5, 6, 7], 1) == [5.0, 6.0, 7.0]
    assert _raises(lambda: rolling_mean([1, 2], 0))


def test_mann_whitney_same_distribution_high_p():
    a = list(range(20))
    assert mann_whitney_u(a, list(range(20)))["p"] > 0.9


def test_mann_whitney_shifted_low_p():
    a = list(range(20))
    b = [x + 100 for x in range(20)]               # fully separated
    assert mann_whitney_u(a, b)["p"] < 0.01
    assert _raises(lambda: mann_whitney_u([], [1.0]))


def test_mann_whitney_handles_ties():
    # heavy ties in both samples; a clear shift must still register (tie-corrected variance)
    assert mann_whitney_u([0] * 6 + [1] * 2, [2] * 6 + [1] * 2)["p"] < 0.05
    # identical tied samples → not significant
    assert mann_whitney_u([1, 1, 2, 2, 3, 3], [1, 1, 2, 2, 3, 3])["p"] > 0.5


def test_detect_drift():
    ref = [0.9, 0.91, 0.89, 0.9, 0.92, 0.9, 0.88, 0.9]
    same = [0.9, 0.9, 0.91, 0.89, 0.9, 0.92, 0.9, 0.9]
    shifted = [0.6, 0.58, 0.62, 0.59, 0.6, 0.57, 0.61, 0.6]
    assert detect_drift(ref, same) is False
    assert detect_drift(ref, shifted) is True


def test_slo_breach_index():
    series = [0.9, 0.88, 0.85, 0.7, 0.6]
    assert slo_breach_index(series, guardrail=0.8, window=1) == 3       # first day below
    assert slo_breach_index([0.9] * 5, guardrail=0.8, window=1) is None  # never breaches
    latency = [100, 120, 150, 300, 280]
    assert slo_breach_index(latency, guardrail=200, window=1, above=True) == 3


# ---- cost: reasoning tokens, prompt caching, agent loops -----------------------

RATES = TokenRates(input=2.0, output=10.0, cache_read=0.2, cache_write=2.5)


def test_cost_doctests_pass():
    import doctest
    result = doctest.testmod(cost_module)
    assert result.attempted >= 15 and result.failed == 0, result
    examples = {t.name.split(".")[-1]: len(t.examples)
                for t in doctest.DocTestFinder().find(cost_module)}
    for name in ("cost_breakdown_usd", "task_cost_usd", "agent_loop_calls"):
        assert examples.get(name, 0) >= 1, f"{name} lost its examples"


def test_task_cost_matches_api_cost_for_a_plain_call():
    for inp, out in [(0, 0), (1500, 200), (123_456, 7_890)]:
        got = task_cost_usd([CallTokens(input=inp, output=out)], RATES)
        assert _close(got, api_cost_usd(inp, out, 2.0, 10.0))


def test_task_cost_does_not_depend_on_call_order():
    rng = random.Random(7)
    calls = [CallTokens(input=rng.randrange(10**6), cache_read=rng.randrange(10**6),
                        cache_write=rng.randrange(10**5), output=rng.randrange(10**5),
                        reasoning=rng.randrange(10**5)) for _ in range(500)]
    forward = cost_breakdown_usd(calls, RATES)
    backward = cost_breakdown_usd(list(reversed(calls)), RATES)
    assert forward == backward, "the same calls in another order must cost exactly the same"


def test_reasoning_tokens_bill_at_the_output_rate():
    plain = task_cost_usd([CallTokens(input=1000, output=200)], RATES)
    thinking = task_cost_usd([CallTokens(input=1000, output=200, reasoning=2000)], RATES)
    assert _close(thinking - plain, 2000 * 10.0 / 1e6)
    lines = cost_breakdown_usd([CallTokens(input=1000, output=200, reasoning=2000)], RATES)
    assert _close(lines["reasoning"], 0.02) and _close(lines["output"], 0.002)
    assert _close(lines["total"], sum(v for k, v in lines.items() if k != "total"))


def test_uncached_loop_input_grows_quadratically():
    S, I, O = 2000, 300, 100
    for T in (1, 2, 5, 20):
        calls = agent_loop_calls(turns=T, system_tokens=S, step_input_tokens=I,
                                 step_output_tokens=O)
        total_in = sum(c.input for c in calls)
        assert total_in == T * S + I * T * (T + 1) // 2 + O * T * (T - 1) // 2
        assert all(c.cache_read == 0 and c.cache_write == 0 for c in calls)


def test_cached_loop_reads_the_same_tokens_it_would_have_sent():
    rng = random.Random(7)
    for _ in range(200):
        kw = dict(turns=rng.randint(1, 30), system_tokens=rng.randint(0, 5000),
                  step_input_tokens=rng.randint(0, 2000),
                  step_output_tokens=rng.randint(0, 800),
                  reasoning_tokens=rng.randint(0, 3000),
                  carry_reasoning=rng.random() < 0.5)
        plain = agent_loop_calls(**kw)
        cached = agent_loop_calls(cached=True, **kw)
        # Same prompt on every call; only the billing line differs.
        assert [c.prompt_tokens for c in plain] == [c.prompt_tokens for c in cached]
        # Each token of the final context is written to the cache exactly once.
        assert sum(c.cache_write for c in cached) == cached[-1].prompt_tokens
        assert all(c.input == 0 for c in cached)
        # Reads are billed at the cache-read rate, below what the same tokens cost as input.
        reads = sum(c.cache_read for c in cached)
        lines = cost_module.cost_breakdown_usd(cached, RATES)
        assert _close(lines["cache_read"], reads * RATES.cache_read / 1e6, tol=1e-12)
        writes = sum(c.cache_write for c in cached)
        assert _close(lines["cache_write"], writes * RATES.cache_write / 1e6, tol=1e-12)
        if reads:
            assert lines["cache_read"] < reads * RATES.input / 1e6


def test_caching_costs_more_on_one_call_and_less_on_a_long_loop():
    kw = dict(system_tokens=4000, step_input_tokens=500, step_output_tokens=150)
    one_plain = task_cost_usd(agent_loop_calls(turns=1, **kw), RATES)
    one_cached = task_cost_usd(agent_loop_calls(turns=1, cached=True, **kw), RATES)
    assert one_cached > one_plain            # the write premium, and no reads yet
    long_plain = task_cost_usd(agent_loop_calls(turns=30, **kw), RATES)
    long_cached = task_cost_usd(agent_loop_calls(turns=30, cached=True, **kw), RATES)
    assert long_cached < 0.5 * long_plain


def test_carrying_reasoning_grows_the_context():
    kw = dict(turns=4, system_tokens=100, step_input_tokens=10, step_output_tokens=5,
              reasoning_tokens=1000)
    dropped = agent_loop_calls(**kw)
    carried = agent_loop_calls(carry_reasoning=True, **kw)
    assert [c.input for c in carried] == [c.input + 1000 * t for t, c in enumerate(dropped)]


def test_cost_inputs_are_validated():
    assert _raises(lambda: TokenRates(input=1.0, output=float("nan"), cache_read=0, cache_write=0))
    assert _raises(lambda: CallTokens(output=-1))
    # A wrong type is a TypeError, as in task_cost_usd; a bad value is a ValueError.
    for bad in (lambda: TokenRates(input=True, output=1.0, cache_read=0, cache_write=0),
                lambda: TokenRates(input="1", output=1.0, cache_read=0, cache_write=0),
                lambda: CallTokens(output=1.5)):
        try:
            bad()
        except TypeError:
            continue
        raise AssertionError("a wrong type must raise TypeError")
    for bad in (lambda: agent_loop_calls(turns=2, system_tokens=1, step_input_tokens=1,
                                         step_output_tokens=1, cached="false"),
                lambda: cost_module.cost_breakdown_usd([], None),
                lambda: cost_module.cost_breakdown_usd("", RATES)):
        try:
            bad()
        except TypeError:
            continue
        raise AssertionError("a wrong type must raise TypeError")
    assert _raises(lambda: agent_loop_calls(turns=0, system_tokens=1, step_input_tokens=1,
                                            step_output_tokens=1))
    assert _raises(lambda: agent_loop_calls(turns=2, system_tokens=-1, step_input_tokens=1,
                                            step_output_tokens=1))
    try:
        task_cost_usd(CallTokens(input=1), RATES)
    except TypeError:
        pass
    else:
        raise AssertionError("a bare CallTokens must be rejected")


def _run_all() -> None:
    fns = [v for k, v in sorted(globals().items())
           if k.startswith("test_") and callable(v)]
    for fn in fns:
        fn()
        print(f"  ok  {fn.__name__}")
    print(f"\n{len(fns)} tests passed.")


if __name__ == "__main__":
    _run_all()

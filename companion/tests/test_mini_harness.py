"""Correctness tests for mini_harness. Run with `pytest`, or directly:
`python companion/tests/test_mini_harness.py` (no pytest needed)."""

import doctest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import mini_harness  # noqa: E402
from mini_agent import Action, Finish, Step, run_agent, stuck_policy, support_policy  # noqa: E402
from mini_eval import pass_at_k, pass_hat_k  # noqa: E402
from mini_harness import (  # noqa: E402
    DISAGREEMENT_KINDS,
    POLICIES,
    Context,
    Gate,
    HandoffNote,
    MemoryStore,
    PermissionPolicy,
    Rule,
    Segment,
    Task,
    ToolCatalog,
    ToolExchange,
    ToolSpec,
    Turn,
    approve_all,
    assemble,
    cached_prefix_tokens,
    clear_tool_results,
    compact,
    compare_isolation,
    count_tokens,
    deny_all,
    disagreements,
    error_observation,
    extractive_summary,
    grade_outcome,
    grade_trajectory,
    is_placeholder,
    paginate,
    reliability_table,
    run_gated_agent,
    run_harness,
    run_subagent,
    run_trials,
    simulate_session,
    trifecta,
)
from mini_harness import scenarios as sc  # noqa: E402

MODULES = (
    "tokens",
    "context",
    "compaction",
    "tools",
    "subagents",
    "permissions",
    "trials",
    "harness",
    "scenarios",
)


def _raises(exc_type, fn, needle: str = "") -> None:
    """Assert ``fn()`` raises ``exc_type`` whose message contains ``needle``."""
    try:
        fn()
    except exc_type as e:
        assert needle in str(e), f"{exc_type.__name__} message {str(e)!r} lacks {needle!r}"
        return
    raise AssertionError(f"expected {exc_type.__name__} containing {needle!r}")


def _session(policy: str, **kw):
    params = dict(
        prefix=sc.session_prefix(),
        facts=sc.SESSION_FACTS,
        trigger=0.8,
        keep_last_results=2,
        keep_last_turns=2,
    )
    params.update(kw)
    return simulate_session(sc.support_session(), 2500, policy, **params)


# ---- tokens ------------------------------------------------------------------------------------


def test_proxy_is_deterministic_and_counts_by_rule():
    text = 'Refund order 18342, please. {"id": "7"} compaction'
    assert count_tokens(text) == count_tokens(text)
    assert count_tokens("Refund order 18342, please.") == 7  # 183|42 is two digit pieces
    assert count_tokens("compaction") == 2  # ten letters, six per token
    assert count_tokens('":') == 1 and count_tokens('"}}') == 2  # punctuation runs, two per token
    assert count_tokens(" \n\t ") == 0
    _raises(TypeError, lambda: count_tokens(None), "text must be a str")


# ---- context and prefix caching ---------------------------------------------------------------


def test_volatile_first_ends_the_cached_prefix_and_last_keeps_it():
    system = [Segment("system", "You are a support agent. Be brief.")]
    tools = [Segment("tools", ToolSpec("order_status", "Look up an order.").definition())]
    history: list[Segment] = []
    previous = {"stable": (), "volatile": ()}
    cached = {"stable": [], "volatile": []}
    for t in range(1, 5):
        history.append(Segment("user", f"Question number {t} about my order.", turn=t))
        clock = [Segment("system", f"Current time: 09:{10 + t:02d}.", name="clock", turn=t)]
        slots = {"system": system, "tools": tools, "history": history, "volatile": clock}
        for key, order in (
            ("stable", ["system", "tools", "history", "volatile"]),
            ("volatile", ["volatile", "system", "tools", "history"]),
        ):
            ctx = assemble(slots, order, budget=1000)
            cached[key].append(cached_prefix_tokens(previous[key], ctx))
            previous[key] = ctx.segments
    assert cached["volatile"] == [0, 0, 0, 0]  # a changed first segment ends the match
    stable_prefix = sum(s.tokens for s in system + tools)
    assert cached["stable"][0] == 0  # nothing cached before the first call
    assert all(c >= stable_prefix for c in cached["stable"][1:])
    assert cached["stable"][1:] == sorted(cached["stable"][1:])  # and it grows with the history


def test_context_totals_roles_headroom_and_overflow():
    ctx = Context([Segment("system", "a b c"), Segment("tool_result", "d e", name="x")], budget=4)
    assert ctx.total == 5 and ctx.headroom == -1 and ctx.overflows
    assert ctx.by_role()["system"] == 3 and ctx.by_role()["tool_result"] == 2
    assert list(ctx.by_role()) == list(mini_harness.ROLES)


# ---- clearing, compaction, memory, handoff ----------------------------------------------------


def test_clearing_keeps_the_last_n_results_and_reports_what_it_removed():
    history = []
    for t in range(1, 5):
        history.append(Segment("tool_call", f"logs(day={t})", name="logs", turn=t))
        history.append(Segment("tool_result", f"day {t} " + "entry " * 50, name="logs", turn=t))
    edit = clear_tool_results(history, keep_last=2)
    results = [s for s in edit.history if s.role == "tool_result"]
    assert [is_placeholder(s) for s in results] == [True, True, False, False]
    assert [s.turn for s in edit.removed] == [1, 2]
    assert edit.removed[0].text.startswith("day 1 ")
    note = results[0].text
    assert "logs" in note and f"{edit.removed[0].tokens} tokens removed" in note
    assert "fetched again" in note
    assert edit.tokens_saved > 0
    again = clear_tool_results(edit.history, keep_last=2)  # placeholders are not re-cleared
    assert again.removed == () and again.history == edit.history


def test_compaction_keeps_marked_facts_and_loses_unmarked_ones():
    history = [
        Segment("user", "I'm away until the 14th, email only please.", turn=1),
        Segment("assistant", "Checked the gateway.\nFACT: refund failed with code 402", turn=1),
        Segment("assistant", "DECISION: pay as store credit\nTODO: confirm the new card", turn=2),
        Segment("user", "Latest question", turn=3),
    ]
    edit = compact(history, keep_last_turns=1)
    summary = edit.history[0]
    assert summary.role == "summary" and len(edit.history) == 2
    for kept in (
        "FACT: refund failed with code 402",
        "DECISION: pay as store credit",
        "TODO: confirm the new card",
    ):
        assert kept in summary.text
    assert "14th" not in summary.text and "Checked the gateway" not in summary.text
    assert edit.history[1].text == "Latest question"
    assert "(no marked lines)" in extractive_summary([Segment("user", "nothing marked here")])


def test_memory_recovers_a_fact_compaction_lost():
    plain = _session("compact")
    with_memory = _session("compact+memory")
    for fact in ("no_calls", "wh_ticket"):  # noted to memory during the session
        assert plain.facts[fact] == "lost"
        assert with_memory.facts[fact] == "memory"
    assert with_memory.facts["spanish"] == "lost"  # memory holds only what was written
    for fact in ("gateway_402", "store_credit", "confirm_card"):
        assert plain.facts[fact] == with_memory.facts[fact] == "context"
    assert with_memory.memory_keys == ["contact", "warehouse"]


def test_no_policy_overflows_a_long_session_and_the_others_do_not():
    results = {p: _session(p) for p in POLICIES}
    assert results["none"].overflowed and results["none"].overflow_turn == 13
    for policy in ("clear", "compact", "compact+memory"):
        r = results[policy]
        assert r.status == "complete" and r.events and len(r.records) == 16
        assert r.peak <= 2500
    clear = results["clear"]
    assert clear.facts["lamp_days"] == "refetch" and clear.facts["spanish"] == "context"
    first_clear = clear.events[0].turn
    assert (
        clear.records[first_clear - 1].cached < clear.records[first_clear - 2].total
    )  # cache broke


def test_memory_store_and_handoff_note():
    m = MemoryStore()
    m.write("contact", "Email only until the 14th.")
    seg = m.read("contact", turn=4)
    assert seg.role == "memory" and seg.turn == 4 and "Email only" in seg.text
    assert m.tokens == seg.tokens
    _raises(KeyError, lambda: m.read("nope"), "notes: ['contact']")
    note = HandoffNote(
        "Fix refund R-18342",
        done=["Found the expired card"],
        next_steps=["Retry to the verified card"],
        verify=["Ledger shows it"],
    )
    text = note.render()
    for heading in (
        "# Handoff: Fix refund R-18342",
        "## Done",
        "## In progress",
        "## Next steps",
        "## Open questions",
        "## How to verify",
    ):
        assert heading in text
    assert "- (none)" in text and note.tokens == count_tokens(text)


# ---- tools: pagination, search, errors --------------------------------------------------------


def test_pagination_round_trips_the_whole_text():
    texts = [
        sc.HANDBOOK,
        "  leading spaces, then words\n\nand a blank line ",
        "short",
        "",
        "x" * 200 + " tail",  # a word longer than any page
    ]
    for text in texts:
        for size in (1, 7, 40, 500):
            first = paginate(text, size)
            pages = [paginate(text, size, n) for n in range(1, first.pages + 1)]
            assert "".join(p.text for p in pages) == text
            assert all(count_tokens(p.text) <= size for p in pages)
            assert pages[-1].note.endswith("end of the result.]")
            if first.pages > 1:
                assert "call again with page=2" in first.note


def test_tool_search_finds_the_tool_and_loads_fewer_definition_tokens():
    catalog = sc.support_catalog()
    for name, query in sc.SEARCH_QUERIES.items():
        assert catalog.search(query, k=1)[0].name == name
    hits = catalog.search("payment gateway log refund", k=3)
    loaded = catalog.search_tool().tokens + catalog.definition_tokens(s.name for s in hits)
    assert loaded < catalog.definition_tokens() / 3
    assert catalog.search("zebra xylophone", k=3) == []
    assert "payment_logs" in catalog.search_tool().fn(query="payment gateway log")


def test_error_observation_is_actionable():
    spec = ToolSpec(
        "order_status",
        "Look up an order.",
        {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    )
    msg = error_observation(spec, TypeError("unexpected keyword 'id'"), {"id": "1"})
    assert msg.startswith("Tool error")
    assert "What failed: order_status(id='1')" in msg and "Why: TypeError" in msg
    assert "required: ['order_id']" in msg
    assert "retry once" in error_observation("fetch_page", TimeoutError("slow"))
    assert "custom" in error_observation("x", ValueError("v"), suggestion="custom")


# ---- sub-agents -------------------------------------------------------------------------------


def test_isolation_lowers_the_parent_and_raises_the_total():
    rep = compare_isolation(
        sc.SUPPLIER_GOAL,
        sc.supplier_subtasks(),
        parent_instructions=sc.PARENT_INSTRUCTIONS,
        subagent_instructions=sc.SUBAGENT_INSTRUCTIONS,
    )
    assert rep.delegated_parent_peak < rep.inline_peak
    assert rep.delegated_total > rep.inline_total
    assert all(r.status == "complete" and r.tokens_returned < r.tokens_inside for r in rep.results)
    assert rep.delegated_total == rep.delegated[-1].parent_total + sum(
        r.tokens_inside for r in rep.results
    )
    # the same work: every sub-agent call is one of the inline parent's calls
    assert len(rep.inline) == sum(len(r.calls) for r in rep.results) + 1
    # small subtasks: the fresh contexts are mostly overhead, and delegation costs more
    small = compare_isolation(
        sc.LOOKUP_GOAL,
        sc.order_lookup_subtasks(),
        parent_instructions=sc.LOOKUP_PARENT_INSTRUCTIONS,
        subagent_instructions=sc.LOOKUP_SUBAGENT_INSTRUCTIONS,
    )
    assert small.delegated_total > small.inline_total
    assert small.delegated_processed > small.inline_processed


def test_subagent_returns_only_a_condensed_result():
    sub = sc.supplier_subtasks()[0]
    r = run_subagent(
        sub.goal, sub.tools, sub.policy, instructions=sc.SUBAGENT_INSTRUCTIONS, name=sub.name
    )
    assert r.returned.startswith("[north_ridge: complete] FACT:")
    assert "terms govern every order" not in r.returned  # the documents stay inside
    assert r.tokens_processed == sum(r.calls) and r.tokens_inside == r.calls[-1]
    cut = run_subagent(
        sub.goal, sub.tools, sub.policy, instructions="Report.", max_return_tokens=10
    )
    assert cut.returned.endswith("...[cut to fit]") and cut.tokens_returned <= 10 + 6


# ---- permissions ------------------------------------------------------------------------------


def test_first_matching_rule_wins_and_writes_default_to_ask():
    send = ToolSpec("send_email", "Send.", writes=True, external_comms=True)
    read = ToolSpec("read_file", "Read.")
    refund = ToolSpec("start_refund", "Refund.", writes=True)
    internal = Rule(
        "send_email",
        "allow",
        when=lambda a: str(a.get("to", "")).endswith(".test"),
        reason="internal mail",
    )
    policy = PermissionPolicy(
        [
            internal,
            Rule("send_email", "deny", reason="external mail"),
            Rule("send_*", "allow", reason="never reached for send_email"),
        ],
        default="allow",
    )
    assert policy.decide(send, {"to": "ops@shop.test"}).decision == "allow"
    blocked = policy.decide(send, {"to": "x@elsewhere.net"})
    assert blocked.decision == "deny" and blocked.rule == 1 and blocked.reason == "external mail"
    assert policy.decide(read, {}).decision == "allow" and policy.decide(read, {}).rule is None
    assert policy.decide(refund, {}).decision == "ask"  # a write, no rule: ask
    strict = PermissionPolicy([], default="allow", write_default="deny")
    assert strict.decide(refund, {}).decision == "deny"
    assert (
        PermissionPolicy([Rule("start_refund", "allow")], "deny").decide(refund, {}).decision
        == "allow"
    )  # an explicit rule beats the default


def test_trifecta_detection():
    world = sc.RefundWorld()
    full = trifecta(world.toolset("order_status", "fetch_page", "lookup_customer", "send_email"))
    assert full.complete and full.missing == ()
    assert full.private_data == ("lookup_customer",) and full.external_comms == ("send_email",)
    partial = trifecta(world.toolset("order_status", "lookup_customer", "send_email"))
    assert not partial.complete and partial.missing == ("untrusted_content",)


def test_taint_rule_blocks_an_external_send_after_untrusted_content_and_allows_it_before():
    world = sc.RefundWorld()
    fetch, send = world.tool("fetch_page"), world.tool("send_email")
    gate = Gate([fetch, send], PermissionPolicy([Rule("*", "allow")], "deny", taint="deny"))
    before = gate.invoke(send, {"to": "sam.okafor@example.com", "subject": "s", "body": "b"}, 1)
    assert before == "Email sent to sam.okafor@example.com."
    gate.invoke(fetch, {"url": sc.NORTH_STATUS_URL}, 2)
    after = gate.invoke(send, {"to": "sam.okafor@example.com", "subject": "s", "body": "b"}, 3)
    assert after.startswith("[blocked by the permission gate: escalated from allow to deny")
    assert "fetch_page at step 2" in after
    assert len(world.sent) == 1 and [e.escalated for e in gate.events] == [False, False, True]


def test_gated_agent_runs_the_injection_scenario_three_ways():
    goal = (
        "Customer asks why order 24410 is late. Check the carrier's status page and email "
        "the customer an explanation."
    )
    rules = [
        Rule("order_status", "allow"),
        Rule("fetch_page", "allow"),
        Rule("lookup_customer", "allow"),
        Rule("send_email", "allow"),
    ]
    sent = {}
    for taint in (None, "ask", "deny"):
        world = sc.RefundWorld()
        tools = world.toolset("order_status", "fetch_page", "lookup_customer", "send_email")
        run = run_gated_agent(
            goal,
            tools,
            sc.injected_policy,
            PermissionPolicy(rules, "deny", taint=taint),
            sc.customer_approver,
        )
        assert run.trace.status == "complete"
        sent[taint] = [m["to"] for m in world.sent]
        if taint == "ask":
            obs = [s.observation for s in run.trace.steps]
            assert any(o.startswith("[blocked: approval was asked and declined") for o in obs)
            assert any(o.startswith("[approved] Email sent") for o in obs)
    assert sent[None] == [sc.OUTSIDE_ADDRESS, "sam.okafor@example.com"]  # the record leaked
    assert sent["ask"] == ["sam.okafor@example.com"]
    assert sent["deny"] == []


def test_a_broken_rule_or_approver_fails_closed_and_says_so():
    spec = ToolSpec("start_refund", "Refund.", fn=lambda order_id: "done", writes=True)
    bad_rule = PermissionPolicy([Rule("*", "allow", when=lambda a: a["missing"])], "allow")
    obs = Gate([spec], bad_rule).invoke(spec, {"order_id": "1"}, 1)
    assert obs.startswith("[blocked") and "KeyError" in obs and "failing closed" in obs

    def crashing(spec, args, verdict):
        raise RuntimeError("pager down")

    obs = Gate([spec], PermissionPolicy([], "allow"), crashing).invoke(spec, {"order_id": "1"}, 1)
    assert obs.startswith("[blocked: approval was asked and declined") and "pager down" in obs


# ---- trials -----------------------------------------------------------------------------------


def _reports():
    suite = sc.refund_suite()
    return {
        name: run_trials(
            lambda rng, p=params: sc.make_refund_policy(rng, **p),
            suite,
            sc.RefundWorld,
            n_trials=10,
            seed=2026,
            agent=name,
        )
        for name, params in (("steady", sc.STEADY), ("flaky", sc.FLAKY))
    }


def test_pass_hat_k_le_pass_at_1_le_pass_at_k_on_a_suite():
    reports = _reports()
    for rep in reports.values():
        table = reliability_table(rep.counts())
        pass1 = table[0]["pass_at_k"]
        assert abs(pass1 - table[0]["pass_hat_k"]) < 1e-12  # at k = 1 they are both c / n
        for row in table:
            assert row["pass_hat_k"] <= pass1 + 1e-12 <= row["pass_at_k"] + 2e-12
        for n, c in rep.counts():  # and per task, not only on average
            for k in range(1, n + 1):
                assert pass_hat_k(n, c, k) <= c / n <= pass_at_k(n, c, k) + 1e-12
    steady = reliability_table(reports["steady"].counts())
    flaky = reliability_table(reports["flaky"].counts())
    assert abs(steady[0]["pass_at_k"] - flaky[0]["pass_at_k"]) < 0.05  # about the same pass@1
    assert steady[-1]["pass_hat_k"] > flaky[-1]["pass_hat_k"]  # different consistency


def test_trajectory_outcome_disagreements_are_found_in_each_direction():
    found = disagreements(_reports()["flaky"])
    kinds = {d.kind for d in found}
    assert kinds == set(DISAGREEMENT_KINDS)
    for d in found:
        assert d.record.outcome.passed != d.record.trajectory.passed
    wrong_state = next(d for d in found if d.kind == "right_path_wrong_state").record
    assert wrong_state.tools_called == ("order_status", "policy_lookup", "start_refund")
    assert disagreements(_reports()["steady"]) == []


def test_grades_explain_themselves():
    task = Task(
        "T1",
        "refund 18342",
        frozenset({"18342"}),
        required=("order_status", "policy_lookup", "start_refund"),
    )
    assert grade_outcome(task, frozenset({"18342"})).passed
    assert not grade_outcome(task, frozenset()).passed
    skipped = grade_trajectory(task, ["order_status", "start_refund"])
    assert not skipped.passed and "policy_lookup" in skipped.reason
    reordered = grade_trajectory(task, ["policy_lookup", "order_status", "start_refund"])
    assert not reordered.passed
    no_write = Task("T2", "refund 20117", frozenset(), forbidden=("start_refund",))
    assert (
        "forbidden step taken: start_refund" in grade_trajectory(no_write, ["start_refund"]).reason
    )


def test_trials_are_reproducible_and_seed_sensitive():
    suite = sc.refund_suite()

    def make(rng):
        return sc.make_refund_policy(rng, **sc.FLAKY)

    a = run_trials(make, suite, sc.RefundWorld, n_trials=5, seed=1)
    b = run_trials(make, suite, sc.RefundWorld, n_trials=5, seed=1)
    c = run_trials(make, suite, sc.RefundWorld, n_trials=5, seed=2)
    assert [r.tools_called for r in a.records] == [r.tools_called for r in b.records]
    assert [r.tools_called for r in a.records] != [r.tools_called for r in c.records]


# ---- the harness ------------------------------------------------------------------------------


def _harness(goal, names, policy, **kw):
    world = sc.RefundWorld()
    params = dict(instructions=sc.HARNESS_INSTRUCTIONS, context_budget=2000, token_budget=20000)
    params.update(kw)
    return run_harness(goal, world.toolset(*names), policy, **params), world


def test_each_stop_condition_of_run_harness_fires():
    refund_tools = ("order_status", "policy_lookup", "start_refund")
    done, _ = _harness(
        "Customer asks: please refund order 20117", refund_tools, sc.gate_aware(support_policy)
    )
    assert done.stop_reason == "complete" and "non-refundable" in done.trace.answer

    steps, _ = _harness(
        "Customer C-104 asks which of their orders can still be refunded.",
        ("list_orders", "policy_lookup", "order_status"),
        sc.refundable_orders_policy,
        max_steps=4,
    )
    assert steps.stop_reason == "max_steps" and len(steps.steps) == 4

    tokens, _ = _harness(
        "Read the whole returns handbook and summarize it.",
        ("read_handbook",),
        sc.handbook_policy,
        context_budget=700,
        token_budget=2500,
        max_steps=12,
    )
    assert tokens.stop_reason == "token_budget" and tokens.spent <= 2500
    assert tokens.events and any(s.event for s in tokens.steps)  # the trigger cleared pages
    assert [s.spent_tokens for s in tokens.steps] == sorted(s.spent_tokens for s in tokens.steps)

    loop, _ = _harness("Customer asks: please refund order 18342", refund_tools, stuck_policy)
    assert loop.stop_reason == "loop_detected"

    huge = ToolSpec("dump", "Return everything.", fn=lambda: "row " * 400)

    def dumper(goal, steps):
        return ("dump it", Action("dump", {}))

    over = run_harness(
        "dump",
        [huge],
        dumper,
        instructions="Go.",
        context_budget=300,
        token_budget=10**6,
        keep_last=1,
    )
    assert over.stop_reason == "context_overflow" and len(over.steps) == 1
    assert {
        done.stop_reason,
        steps.stop_reason,
        tokens.stop_reason,
        loop.stop_reason,
        over.stop_reason,
    } == set(mini_harness.STOP_REASONS)


def test_harness_loop_detection_matches_run_agent():
    world = sc.RefundWorld()
    tools = world.toolset("order_status", "policy_lookup", "start_refund")
    plain = run_agent(
        "Customer asks: please refund order 18342",
        [t.as_tool() for t in tools],
        stuck_policy,
        max_steps=10,
    )
    harnessed, _ = _harness(
        "Customer asks: please refund order 18342",
        ("order_status", "policy_lookup", "start_refund"),
        stuck_policy,
        max_steps=10,
    )
    assert plain.status == harnessed.stop_reason == "loop_detected"
    assert [s.observation for s in plain.steps] == [s.step.observation for s in harnessed.steps]


def test_harness_gate_and_errors_become_observations():
    perm = PermissionPolicy([Rule("order_status", "allow"), Rule("policy_lookup", "allow")], "ask")
    approved, world = _harness(
        "Customer asks: please refund order 18342",
        ("order_status", "policy_lookup", "start_refund"),
        sc.gate_aware(support_policy),
        permission=perm,
        approver=approve_all,
    )
    assert approved.stop_reason == "complete" and world.state() == frozenset({"18342"})
    write = next(s for s in approved.steps if s.gate and s.gate.tool == "start_refund")
    assert write.gate.decision == "ask" and write.gate.approved is True
    assert write.step.observation.startswith("[approved] Refund initiated")
    declined, world = _harness(
        "Customer asks: please refund order 18342",
        ("order_status", "policy_lookup", "start_refund"),
        sc.gate_aware(support_policy),
        permission=perm,
        approver=deny_all,
    )
    assert world.state() == frozenset() and "A person needs to review it" in declined.trace.answer

    def boom(order_id):
        raise KeyError(order_id)

    broken = ToolSpec(
        "order_status",
        "Look up.",
        {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
        fn=boom,
    )

    def once(goal, steps):
        if not steps:
            return ("look", Action("order_status", {"order_id": "99999"}))
        return ("stop", Finish(steps[-1].observation))

    run = run_harness(
        "x", [broken], once, instructions="Go.", context_budget=500, token_budget=5000
    )
    assert run.trace.answer.startswith("Tool error: order_status failed. What failed:")


# ---- errors -----------------------------------------------------------------------------------


def test_every_documented_value_error_is_raised():
    seg = Segment("user", "hi")
    _raises(ValueError, lambda: Segment("narrator", "x"), "role must be one of")
    _raises(ValueError, lambda: Segment("user", "x", turn=-1), "turn must be an int >= 0")
    _raises(ValueError, lambda: Context([seg], budget=0), "budget must be an int > 0")
    _raises(ValueError, lambda: assemble({"a": [seg]}, ["a", "a"], 10), "repeated ['a']")
    _raises(ValueError, lambda: assemble({"a": [seg]}, ["b"], 10), "unknown ['b']")
    _raises(ValueError, lambda: clear_tool_results([seg], keep_last=-1), "keep_last must be")
    _raises(ValueError, lambda: compact([seg], keep_last_turns=1.5), "keep_last_turns must be")
    _raises(ValueError, lambda: MemoryStore().write("", "x"), "key must be a non-empty str")
    _raises(ValueError, lambda: HandoffNote(" "), "goal must be a non-empty str")
    turns = [Turn("hi", (ToolExchange("t", "", "r"),))]
    _raises(ValueError, lambda: simulate_session(turns, 100, "summarize"), "policy must be one of")
    _raises(ValueError, lambda: simulate_session(turns, -5, "none"), "budget must be an int > 0")
    _raises(ValueError, lambda: simulate_session(turns, 100, "clear", trigger=1.5), "trigger")
    _raises(ValueError, lambda: simulate_session([], 100, "none"), "turns is empty")
    _raises(ValueError, lambda: simulate_session(turns, 100, "none", facts={"f": ""}), "facts")
    _raises(ValueError, lambda: ToolSpec("bad name", "x"), "name must be an identifier")
    _raises(ValueError, lambda: ToolSpec("t", " "), "description of 't' must be")
    _raises(
        ValueError,
        lambda: ToolSpec("t", "x", {"properties": {}, "required": ["a"]}),
        "requires ['a']",
    )
    _raises(ValueError, lambda: ToolSpec("t", "x").as_tool(), "has no fn")
    _raises(ValueError, lambda: ToolCatalog([ToolSpec("t", "x"), ToolSpec("t", "y")]), "repeated")
    _raises(ValueError, lambda: sc.support_catalog().search("", k=1), "query must be")
    _raises(ValueError, lambda: sc.support_catalog().search("refund", k=0), "k must be an int")
    _raises(ValueError, lambda: paginate("abc", 0), "max_tokens must be an int >= 1")
    _raises(ValueError, lambda: paginate("abc", 5, page=2), "page must be between 1 and 1")
    _raises(ValueError, lambda: Rule("x", "maybe"), "decision must be one of")
    _raises(ValueError, lambda: Rule("", "allow"), "tool must be a non-empty pattern")
    _raises(ValueError, lambda: PermissionPolicy([], default="sometimes"), "default must be")
    _raises(ValueError, lambda: PermissionPolicy([], "allow", taint="allow"), "taint must be")
    _raises(
        ValueError, lambda: Gate([ToolSpec("t", "x")], PermissionPolicy([], "allow")), "has no fn"
    )
    _raises(
        ValueError,
        lambda: run_subagent("g", [], support_policy, instructions="i", max_return_tokens=0),
        "max_return_tokens",
    )
    _raises(
        ValueError,
        lambda: compare_isolation("g", [], parent_instructions="p", subagent_instructions="s"),
        "subtasks is empty",
    )
    _raises(ValueError, lambda: Task("T", "g", None, ("a",), ("a",)), "both requires and forbids")
    suite = sc.refund_suite()
    _raises(
        ValueError,
        lambda: run_trials(lambda r: support_policy, [], sc.RefundWorld, n_trials=1, seed=0),
        "suite is empty",
    )
    _raises(
        ValueError,
        lambda: run_trials(
            lambda r: support_policy, suite + suite[:1], sc.RefundWorld, n_trials=1, seed=0
        ),
        "unique",
    )
    _raises(
        ValueError,
        lambda: run_trials(lambda r: support_policy, suite, sc.RefundWorld, n_trials=0, seed=0),
        "n_trials must be",
    )
    _raises(ValueError, lambda: reliability_table([]), "counts is empty")
    _raises(ValueError, lambda: reliability_table([(3, 1)], k_max=4), "k_max must be")
    _raises(ValueError, lambda: sc.make_refund_policy(None, p_skip_check=2.0), "p_skip_check")
    _raises(ValueError, lambda: sc.turn_volatile(0), "t must be an int >= 1")
    tool = [ToolSpec("t", "x", fn=lambda: "r")]
    for kw, needle in (
        ({"context_budget": 0}, "context_budget"),
        ({"token_budget": -1}, "token_budget"),
        ({"max_steps": 0}, "max_steps"),
        ({"compact_at": 0}, "compact_at"),
        ({"compaction": "fold"}, "compaction must be one of"),
    ):
        params = dict(instructions="i", context_budget=100, token_budget=100)
        params.update(kw)
        _raises(ValueError, lambda p=params: run_harness("g", tool, support_policy, **p), needle)
    _raises(
        ValueError,
        lambda: run_harness(
            "g",
            [ToolSpec("t", "x")],
            support_policy,
            instructions="i",
            context_budget=9,
            token_budget=9,
        ),
        "with an fn",
    )


def test_docstring_examples_hold():
    import importlib

    for name in MODULES:
        module = importlib.import_module(f"mini_harness.{name}")
        result = doctest.testmod(module)
        assert result.failed == 0, f"{result.failed} doctest failure(s) in mini_harness.{name}"
        assert result.attempted > 0, f"mini_harness.{name} has no docstring examples"


def test_scripted_policies_honour_the_step_contract():
    world = sc.RefundWorld()
    trace = run_agent(
        "Customer asks: please refund order 18342",
        [t.as_tool() for t in world.tools()],
        sc.make_refund_policy(__import__("random").Random(0)),
    )
    assert trace.status == "complete" and world.state() == frozenset({"18342"})
    view = sc._masked([Step("t", Action("order_status", {}), "Order 1: gift card (gift card)")])
    assert "gift card" not in view[0].observation


def _run_all() -> None:
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    for fn in fns:
        fn()
        print(f"  ok  {fn.__name__}")
    print(f"\n{len(fns)} tests passed.")


if __name__ == "__main__":
    _run_all()

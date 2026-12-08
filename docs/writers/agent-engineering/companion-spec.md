# `mini_harness` — companion specification (Wave 3, Agent Engineering)

The plan of record (Wave 3, 3.2) asks for a stdlib, tested companion that extends `mini_agent`:
a context-budget and compaction simulator, tool-result clearing, sub-agent isolation, permission
gates and `pass_hat_k`. This file is the builder's contract. Chapters are written later, by blind
writers who read the companion's code and its demo JSON, so the code is the source of truth for
every computed number they quote.

## Ground rules

- **Stdlib only**, Python ≥ 3.10, like the other four packages. Type hints on every public
  function; NumPy-style docstrings; ruff and black at 100 characters.
- **Extend, do not copy.** Reuse `Tool`, `Action`, `Finish`, `Step` and `run_agent` from
  `mini_agent.loop`, and `pass_at_k`, `pass_hat_k`, `mean_pass_at_k`, `mean_pass_hat_k` from
  `mini_eval.agent`.
- **Never fail silently.** Bad input raises `ValueError` (or `TypeError`) with a message naming
  the argument and the value. No bare `except`; a tool's exception becomes an observation only
  where the loop's contract says so (as in `mini_agent.run_agent`).
- **Honest models of mechanisms, not of vendors.** Nothing in the package names a vendor, a model,
  a product or a price. Token counts come from a declared proxy (below), never presented as any
  vendor's tokenizer. Policies are scripted (deterministic or seeded), so every trace is honest and
  reproducible; a scripted summarizer stands in for a model and its docstring says what a real one
  would do differently.
- **For learning, not production**, as the other packages say in their module docstrings.

## Modules

1. **`tokens.py`** — `count_tokens(text) -> int`, a deterministic proxy (for example a regex count
   of word pieces and punctuation). The docstring states that it is a proxy, that real tokenizers
   differ by vendor and language, and that the demos compare quantities measured with the same
   proxy, so ratios are meaningful and absolute counts are not.
2. **`context.py`** — a `Segment` (role: system, tools, memory, user, assistant, tool_call,
   tool_result, summary; text; tokens), a `Context` (ordered segments plus a budget) with totals,
   a per-role breakdown, headroom and an overflow check. `cached_prefix_tokens(previous, current)`:
   the tokens in the longest run of identical leading segments, a generic model of prefix caching
   (a cache serves an exact prefix; any change ends the match). `assemble(...)` builds a context
   in a stated order, so a demo can show that putting a per-turn volatile segment (a timestamp, a
   retrieved snippet) ahead of the stable ones ends the cached prefix every turn.
3. **`compaction.py`** — over a history of segments:
   - `clear_tool_results(history, keep_last)`: older tool results replaced by a placeholder that
     names the tool and the tokens removed, and says the result can be fetched again.
   - `compact(history, keep_last_turns, summarize)`: older turns replaced by one summary segment.
   - `extractive_summary(segments)`: the scripted summarizer. It keeps lines marked `FACT:`,
     `DECISION:` and `TODO:` and drops the rest; the docstring says this is what makes loss
     visible (unmarked details are lost), not a claim about any model's summaries.
   - `MemoryStore`: notes kept outside the window (`write`, `read`, `keys`); reading a note costs
     its tokens when it enters the context.
   - `HandoffNote`: goal, done, in progress, next steps, open questions, how to verify; `render()`
     to Markdown, with its token count.
   - `simulate_session(turns, budget, policy, ...)`: runs a scripted multi-turn session under the
     policies `none`, `clear`, `compact` and `compact+memory`, and returns per-turn tokens by role,
     each compaction or clearing event, whether and when the context overflowed, and which planted
     facts are still recoverable at the end (in context, or in memory).
4. **`tools.py`** — `ToolSpec` (name, description, JSON-schema dict, capability flags used by
   `permissions.py`, and its definition's tokens); `ToolCatalog` with the tokens of the definitions
   loaded, and `search(query, k)` by a deterministic keyword score, so a demo can compare loading
   every definition with loading only the matches; `paginate(text, max_tokens, page)` that returns
   one page and an explicit note saying how to fetch the next; `error_observation(...)` that turns
   an exception into an actionable message (what failed, why, what to try).
5. **`subagents.py`** — `run_subagent(...)` runs `mini_agent.run_agent` in a fresh context and
   returns only a condensed result, with the tokens spent inside and the tokens returned;
   `compare_isolation(...)` measures the parent's context with every step inline against the
   parent's context when the work is delegated, and the total tokens across all contexts (which
   isolation raises, because each sub-agent pays for its own instructions and tool definitions).
   Both sides of the trade-off are in the result.
6. **`permissions.py`** — `Rule` (tool name pattern, decision allow / ask / deny, an optional
   predicate on the arguments, a reason) and `PermissionPolicy` (first matching rule wins; a
   stated default; a tool that writes defaults to ask). `trifecta(tools)` reports which of the
   three capabilities a tool set combines: access to private data, exposure to untrusted content,
   and the ability to communicate externally. A taint rule: once untrusted content has entered the
   context, an action that can communicate externally is escalated (ask or deny, by policy).
   `run_gated_agent(...)` runs the loop with the gate and an approver callable; blocked or
   approved actions appear as observations in the trace.
7. **`trials.py`** — `run_trials(...)` for a seeded stochastic scripted policy over a task suite;
   a reliability table from `mini_eval.agent`'s estimators; `grade_outcome(...)` (the end state)
   and `grade_trajectory(...)` (required steps in order, forbidden steps), and a function that
   lists the runs where the two grades disagree (right end state by a forbidden path; a correct
   path that ends in the wrong state).
8. **`harness.py`** — `run_harness(...)`: the loop with context accounting per step, a compaction
   trigger at a fraction of the budget, the permission gate, and the stop conditions (finish,
   step budget, token budget, loop detection with `mini_agent`'s semantics). Returns a trace with
   the context tokens at each step and the stop reason.

`__init__.py` gives a module map in the style of `mini_agent/__init__.py` and exports the public
names.

## Tests

`companion/tests/test_mini_harness.py`, runnable with `pytest` and directly with
`python3 companion/tests/test_mini_harness.py`, in the style of `test_mini_agent.py`. Real tests
of behaviour, at least: the proxy is deterministic; a volatile segment placed first ends the cached
prefix and placed last keeps it; clearing keeps the last n results and reports what it removed;
compaction keeps marked facts and loses unmarked ones; memory recovers a fact compaction lost;
`none` overflows on a long session and the others do not; pagination round-trips the whole text;
tool search finds the relevant tool and loads fewer definition tokens; isolation lowers the
parent's tokens and raises the total; first-match permission semantics and the write default;
trifecta detection; the taint rule blocks an external send after untrusted content and allows it
before; pass^k ≤ pass@1 ≤ pass@k on a suite; a trajectory/outcome disagreement is found in each
direction; each stop condition of `run_harness` fires; every documented `ValueError` is raised.

## Demos (`scripts/build_demo_data.py`)

Add one function per demo (seeded, floats rounded, importing from the companion), register each in
`main()`, run the script and keep the JSON in `src/data/`. Each `note` says what is computed, what
is authored (labels, prompts, lessons) and what is assumed (the token proxy, the scripted policies).
Any authored text in the JSON names no vendor, model, product or price.

| Chapter | Demo | Island |
|---|---|---|
| 1 harness anatomy | `harness_demo`: one task run to each stop condition (finish, step budget, token budget, loop detected) and one gated action | `AgentTraceExplorer` (its existing shape) |
| 2 context engineering | `context_demo`: per-turn context composition and cached-prefix tokens for stable-first versus volatile-first assembly | new `ContextBudgetExplorer` |
| 3 compaction | `compaction_demo`: the four policies on one scripted session; tokens per turn; facts recoverable at the end | `ContextBudgetExplorer` |
| 7 sub-agents | `isolation_demo`: the parent's context per step inline versus delegated; total tokens | `ContextBudgetExplorer` |
| 10 agent security | `gate_demo`: one task in which fetched content asks the agent to send private data out, run without and with the taint rule (describe the request in words; no working payload) | `AgentTraceExplorer` |
| 11 agent evals | `reliability_demo`: two agents with about the same pass@1 and different consistency; pass@k and pass^k for k = 1..K; the trajectory/outcome disagreements | a new island, or a backward-compatible extension of `PassAtKExplorer` that leaves the Evaluation guide's use unchanged |

New islands follow the existing components (React TSX, inline styles with the site's CSS
variables, no new dependency, the `note` rendered, keyboard-usable controls). At most two new
islands. Existing JSON in `src/data/` must not change when the script runs.

## Also

- Add `src/mini_harness` to `companion/pyproject.toml`'s wheel packages, a `mini_harness` section to
  `companion/README.md`, and a step for `test_mini_harness.py` in
  `.github/workflows/companion-test.yml`.
- Do not create or edit chapters, `CLAUDE.md`, `CORRECTIONS.md`, anything under `docs/research/`,
  or `docs/plans/`. Do not commit.

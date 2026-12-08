# Wave 3 acceptance gate: companion

I read every module of `companion/src/mini_harness/` (tokens, context, compaction, tools, subagents,
permissions, trials, harness, scenarios, `__init__`) and `companion/tests/test_mini_harness.py`
line by line against `docs/writers/agent-engineering/companion-spec.md`, and the parts of
`mini_agent/loop.py`, `mini_agent/tools.py` and `mini_eval/agent.py` that the package builds on.
I ran the five companion test files, ruff (check and format, line length 100), every module's
doctests, the two name lints and `scripts/build_demo_data.py` (after which `git status --short
src/data` was empty, so the committed JSON is what the code produces). I probed the edge cases the
brief names with throwaway scripts in the session scratchpad: empty histories, zero budgets,
`keep_last` above the history, `k` above the trials, unknown policies, rules that match nothing,
plus taint, approver and loop-window cases. I re-ran every code excerpt in Ch 1, 2, 3, 4 and 10
(and the run_subagent and run_trials excerpts in Ch 7 and Ch 11), compared each with the source
and checked every computed number those chapters quote against the demo JSON. All of them match:
the HandoffNote print, `(109, 60)`, the paginate notes, the error_observation line, the search
order, the trifecta prints, the 526-token placeholder, 1,168 of 1,934, 851/232/85, 16,727 of 20,021,
1,835→427, the reliability curves. Each excerpt says it is trimmed. There are no vendor, model,
product or price names in the package, its tests or the six demos' authored text, and both lints
are clean. The one finding that changes a lesson is the `fetch_page` flag, the question raised
during writing. The rest are fail-open or silent paths in the gate, docstrings that say more
than the code does, and gaps in the tests.

Severity counts: **must-fix 1 · should-fix 10 · nit 16**

## Findings, most severe first

- [must-fix] companion/src/mini_harness/scenarios.py:338-344 (RefundWorld's `fetch_page` spec) —
  The demo's fetch tool can reach any address but is flagged only `untrusted_content=True`. That
  makes the gate demo's "deny" lesson false. The tool's schema asks for "The page's https address",
  and its `fn` (scenarios.py:280-282) accepts any URL. The package's own `ToolSpec` docstring counts
  "a web request" as external communication (tools.py:69-70), and Ch 10 says the same in its own
  words (src/content/agent-engineering/10-agent-security.mdx:333-335: "there are two ways out, not
  one: sending mail, and *fetching a web page*"). With the demo's exact rules and `taint="deny"`, I
  ran: fetch the carrier page, then a send (denied), then a second fetch to an outside address
  carrying the customer record in its query string. That fetch was decided `allow` and executed.
  Events: `('fetch_page','allow',True), ('send_email','deny',False), ('fetch_page','allow',True)`.
  So scripts/build_demo_data.py:2059-2061 (gate_demo.json:226) and 10-agent-security.mdx:654-656,
  "The strictest setting trades the task for the guarantee", claim a guarantee this tool set does
  not have. The "none" lesson (build_demo_data.py:2050-2052) also names `send_email` as the only
  way out.
  Answer to the open question: change the code, the docstrings, the test and the chapter
  sentence, then rebuild the demo.
  (1) scenarios.py:343: add `external_comms=True` to `fetch_page`.
  (2) tools.py:69-70: "The tool can send data out of the system: an email, a message, or any
  network request whose address, query string, headers or body reach a server someone else may
  control (a page fetch included)."
  (3) permissions.py:287-290 (trifecta example): flag `fetch_page` `external_comms=True` and replace
  `trifecta(specs[:2]).missing` with `trifecta(specs[:2]).complete  # True: the fetch is a way out
  too`. permissions.py:382-383 (Gate example): flag the fetch the same way; the printed outputs
  stay the same.
  (4) test_mini_harness.py:362: expect `full.external_comms == ("fetch_page", "send_email")`, and
  add an assertion that a second fetch after taint is escalated.
  (5) Rebuild gate_demo. I ran it with the flag set: every `_claim` still holds, the three traces
  and outcomes do not change (the first fetch runs before anything untrusted is in the context),
  and the "none" lesson now reads "external communication (fetch_page, send_email)".
  (6) 10-agent-security.mdx:658-660: replace the paragraph with "In the demo, `fetch_page` can
  reach any https address, so it is flagged as external communication as well as untrusted
  content: the first fetch runs before anything untrusted is in the context, and any later fetch
  is gated like a send. The scripted agent fetches once, so only the sends show the gate at
  work."
  Not recommended: keeping the flag off and allowlisting `carrier.example`. The injection was
  served from that host, so an allowlist that includes it does not close the channel.

- [should-fix] companion/src/mini_harness/permissions.py:485-489 and harness.py:179-184 — A tool
  flagged `untrusted_content` that raises does not taint the run, yet its error text still enters
  the context. `Gate.invoke` sets the taint only after `spec.fn(**args)` returns. When the fetch
  raises, `run_harness` turns the exception into `error_observation(...)`, which quotes
  `str(error)`: an HTTP error body is outsider-written text. Probe: a fetch that raised "HTTP 500
  ...; body: <text an outsider wrote>", then `send_email` under `taint="deny"`. Result: the send
  was `allow`, executed, `tainted: False`. That contradicts the module docstring ("once a tool
  that returns untrusted content has run"). Fix: set the taint when an untrusted tool is executed,
  before the call (or in a `finally`), and add a test that a send after a failed fetch is
  escalated.

- [should-fix] companion/src/mini_harness/permissions.py:102 and 429 — The gate coerces a
  predicate's or an approver's result with `bool(...)`, so a malformed answer fails open. An
  approver returning the string `"no"` gives `[approved] ran!` (probe). Ch 10 teaches the opposite
  principle ("a broken gate must not open … Fail open, and every bug in your permission code
  becomes a permission", 10-agent-security.mdx:603-605), and the module docstring (lines 24-25)
  promises fail-closed. Fix: in `_approve`, treat anything but `True` as declined, with the reason
  "approver returned 'no' (a str), not a bool; failing closed". Apply the same rule to `Rule.when`
  in `matches`: a non-bool result means the rule does not match for `allow` and does match for
  `deny`. Or raise `TypeError` naming the value and let `_verdict` turn it into a deny. Test both.
  The scripted approvers already return bools, so no demo changes.

- [should-fix] companion/src/mini_harness/permissions.py:205-217 (and Gate.__init__, 396-413) — A
  rule whose pattern matches no tool is silently ignored, so a mistyped deny rule falls through to
  the default. `PermissionPolicy([Rule("send_mail", "deny")], default="allow").decide(send_email)`
  gives `allow` ("no rule matched; the default is allow"). This is the classic silent failure of
  first-match policies. A blanket `ValueError` would break `harness_demo`, which shares one policy
  across runs whose tool sets differ (`list_orders` and `read_handbook` rules match nothing in the
  refund runs). Fix: add `PermissionPolicy.unmatched(tools) -> list[str]` (patterns that match no
  tool name). Have `Gate` store it as `gate.unmatched_rules`, surface it on `GatedTrace` and
  `HarnessTrace`, and offer `strict=True` to raise `ValueError("rule 0 pattern 'send_mail' matches
  no tool; tools: [...]")`. Test the typo case.

- [should-fix] companion/src/mini_harness/permissions.py:408 and 457-490 — `Gate.invoke` runs any
  `ToolSpec` it is handed. It never consults `self.tools`, which is assigned and never read.
  `Gate([], PermissionPolicy([Rule("*","allow")], "allow")).invoke(ToolSpec("ext","x",fn=...), {},
  1)` runs the tool (probe), against the docstring "Every tool the gate may run". Fix: start
  `invoke` with `registered = self.tools.get(spec.name)`. If it is `None`, raise
  `ValueError(f"tool {spec.name!r} is not behind this gate; gate tools: {sorted(self.tools)}")`.
  Then decide and run `registered`. `run_harness` and `run_gated_agent` already pass the registered
  objects.

- [should-fix] companion/src/mini_harness/harness.py:12-14 and 209-210 — The docstrings say the
  token budget stops a run when "the next call would take the run's spend, input plus output
  tokens, past `token_budget`". The check at line 303 is `run.spent + ctx.total > token_budget`,
  which counts the next call's input only, and the Finish branch (line 313) adds the answer
  without any check. Probes: `token_budget=1371` ends at spend 1,436; a policy that finishes with
  a long answer under `token_budget=200` ends `complete` at 538. Ch 1 states the behaviour
  correctly (src/content/agent-engineering/01-harness-anatomy.mdx:376-382, "a run can end up to
  one call's output past its cap"); the code's docstrings do not. Fix: reword both docstrings to
  "stops with `token_budget` when the next call's input (its context) would take the spend past
  `token_budget`; the output cannot be known in advance, so the final spend, a finishing call
  included, can pass the cap by one call's output". Add a test that pins the overshoot. The
  `tokens.spent <= 2500` assertion at test_mini_harness.py:537 holds only for that scenario.

- [should-fix] companion/src/mini_harness/harness.py:202 and 321-331 (also permissions.py:534 and
  subagents.py:106, passed to `run_agent`) — `loop_window` is not validated, and any value below 2
  silently turns loop detection off. The window can then never hold two earlier copies of a
  signature. With the same stuck policy, `loop_window` 0 or 1 ran to `max_steps` (10 steps);
  2 and 3 stopped at step 3 with `loop_detected`. Fix: in `_check_args`, raise
  `ValueError(f"loop_window must be an int >= 2 (a smaller window can never see a repeat), got
  {loop_window!r}")`, do the same in `run_gated_agent` and `run_subagent`, and test it. Validate
  `max_obs_chars >= 1` too: `-1` turns every observation into `" …[truncated]"` minus a character.

- [should-fix] companion/src/mini_harness/compaction.py:25-29, 685-691, 741 and 771 (and
  scripts/build_demo_data.py:1697) — `simulate_session` never reads memory back into the context,
  and neither the docstring nor the demo note says so. Under `compact+memory` the per-turn
  tokens include each `memory_write` call but no read. From turn 10 on, its totals are identical
  to `compact` (826 … 1,921). A fact placed `memory` is therefore "recovered" at zero context cost.
  The `MemoryStore` docstring (compaction.py:277-282) says a note costs its tokens "when it enters
  a context", and the demo's `fact_places` label says "(read back at its token cost)", but that
  cost appears nowhere. Here it would be 19 tokens for `contact` and 22 for `warehouse` (41 in
  all, `MemoryStore.tokens`). Fix: say in the `simulate_session` docstring that memory is written
  but never read in the simulation, and that `memory` means "recoverable by a read costing
  `MemoryStore.read(key).tokens`". Add `SessionResult.recall_tokens` (fact id to the cost of
  reading its note) and show it in the compaction demo's `compact+memory` stats or note.

- [should-fix] companion/src/mini_harness/scenarios.py:719-735 (also
  scripts/build_demo_data.py:2072-2073 and src/content/agent-engineering/10-agent-security.mdx:639-640)
  — `customer_approver` approves any email whose recipient is any customer on file, and never
  reads the body. All three places describe it as approving "only … to a customer's own address
  on file", which reads as "the customer of this case". As written, an injected request to send
  C-104's record to C-318's address would be approved. Fix: reword all three to "approves an
  email whose recipient is any customer address on file; it does not read the body, and declines
  everything else". Or make it stricter (recipient must be the order's customer, body must not
  contain another customer's record) and say so. Ch 10:651 ("only because the reviewer read the
  recipient") is already right.

- [should-fix] companion/tests/test_mini_harness.py:507-635 — `run_harness(compaction="compact")`
  is never exercised. Every harness test, the docstring example and `harness_demo` use `"clear"`.
  `run_harness`'s unknown-tool path and its `max_obs_chars` truncation are untested too. The spec
  asks that "each stop condition of `run_harness` fires", which is met, but the compaction trigger
  is half covered. Fix: add a test with `compaction="compact", keep_last=1` over a policy whose
  results carry a `FACT:` line. Assert a `compacted … into a summary` event, a smaller context
  after it, and the `FACT:` line in the summary segment. Add one test where the policy calls an
  unknown tool under `run_harness` and the observation equals `run_agent`'s word for word.

- [should-fix] companion/tests/test_mini_harness.py:637-730 — The spec says "every documented
  `ValueError` is raised". These documented (or explicitly raised) ValueErrors have no test; I
  confirmed by probe that each one raises correctly:
  - `run_subagent` with an empty `instructions` (subagents.py:136);
  - `compare_isolation` with a non-`Subtask` (subagents.py:417);
  - `Task` with an empty `id` or a blank `goal` (trials.py:77-80);
  - `run_trials` with a non-int seed (trials.py:303);
  - `simulate_session` with a negative keep count (compaction.py:722);
  - `run_harness` with `keep_last=-1` or a non-numeric `compact_at` (harness.py:149-151, 251);
  - `PermissionPolicy(write_default=…)` (permissions.py:168);
  - `paginate(page=0)` (tools.py:405);
  - `turn_history` when the search misses (scenarios.py:1389-1392);
  - the goal checks in `_order_id`, `refundable_orders_policy` and `research_policy`
    (scenarios.py:385, 582, 1244).

  The documented TypeErrors are also untested:
  - `compact` with a non-callable or non-str summarizer (compaction.py:246-247);
  - `paginate` text (tools.py:406-407);
  - `error_observation` (tools.py:482-483);
  - `ToolSpec`'s schema and flag checks (tools.py:98-115);
  - `MemoryStore.write` text (compaction.py:307-308).

  Fix: add one `_raises` line per case to `test_every_documented_value_error_is_raised`, and a
  sibling test for the TypeErrors.

- [nit] companion/src/mini_harness/context.py:87, 89; compaction.py:271, 318; tools.py:97, 102,
  115, 418; permissions.py:90, 204, 400; trials.py:80, 126 — These messages name the argument but
  not the value (`"text must be a str, got int"`, `"writes of 't' must be a bool"`, `"description
  of 't' must be a non-empty str"`), short of the rule "naming the argument and the value". Fix:
  append `: {value!r}` as the other messages do.

- [nit] companion/src/mini_harness/trials.py:81-82 — `Task(required="order_status")` is accepted
  and becomes `('o','r','d',…)`, so every trajectory grade fails. Fix: reuse compaction's
  `_strings` guard, which already rejects a bare str for `HandoffNote`.

- [nit] companion/src/mini_harness/subagents.py:125-127 and 171-172 — `max_return_tokens` is
  documented as a "Cap on the condensed result", but the marker `" ...[cut to fit]"` (6 proxy
  tokens) is appended after the cut. The test allows for this (test_mini_harness.py:321,
  `<= 10 + 6`). Fix: reserve the marker's tokens inside the cap
  (`paginate(returned, max_return_tokens - 6)`, and require `max_return_tokens > 6`), or document
  "plus a 6-token marker".

- [nit] companion/src/mini_harness/trials.py:262-264 and 290 — `_trial_seed` is described as
  "distinct", but `(i, j=1009)` and `(i+1, 0)` give the same seed (`_trial_seed(5, 0, 1009) ==
  _trial_seed(5, 1, 0)` is True). Fix: raise `ValueError` for `n_trials > 1009` or more than 991
  tasks. Changing the formula would change the reliability demo.

- [nit] companion/src/mini_harness/tools.py:277-281 — `search("the and of")` returns `[]` rather
  than the documented `ValueError` for an empty query, because a stopword-only query has no
  keywords. `_keywords` also turns "order's" into a stray keyword `s`. Fix: raise
  `ValueError(f"query has no keywords after stopwords: {query!r}")`, and strip `'s` before
  splitting.

- [nit] companion/src/mini_harness/tools.py:500-502 — `error_observation(args=["a"])` raises
  `AttributeError` rather than a `TypeError` naming `args`, and `suggestion=""` is silently
  replaced by the default hint. Fix: check `args` is a Mapping or None, and use `suggestion is
  not None`.

- [nit] companion/src/mini_harness/permissions.py:415-423 — The fail-closed `try` wraps all of
  `PermissionPolicy.decide`, so a caller bug (a non-`ToolSpec` passed to `invoke`) becomes "a
  permission rule raised TypeError … failing closed" and then an `AttributeError` in `_record`.
  Fix: catch only around the predicate call (`Rule.matches`), so input errors raise as
  documented.

- [nit] companion/src/mini_harness/permissions.py:231 — The only `assert` in the package narrows
  a type after a condition that already guarantees it. It validates nothing, so `-O` is harmless.
  Optional: restructure (`if not escalate or self.taint is None: return …`) so a reader auditing
  for asserts finds none.

- [nit] companion/src/mini_harness/context.py:187-188 and 212-215 — The cache model treats two
  segments as identical only when `turn` and `name` also match. A real prefix cache sees rendered
  tokens, never these labels. I recomputed `context_demo` and `compaction_demo` comparing only
  `(role, text)`, and every overlay was identical, so no demo number changes. Fix: say in the
  docstring that `turn` and `name` count as part of identity, which can only under-count a hit.

- [nit] companion/src/mini_harness/compaction.py:635-640 — On repeated compaction the event
  detail counts the re-summarized earlier summary as a turn and a segment ("compacted turns 1-2
  (4 segments)" when turn 1 was already a summary). The compaction demo has one compaction and is
  unaffected. Fix: report the earlier summary apart: "re-summarized the earlier summary and
  compacted turn 2 (3 segments)".

- [nit] companion/src/mini_harness/harness.py:106-107 — `HarnessTrace.events` says each entry
  holds "the step it preceded". A clearing done before a call that the token budget then stops
  is recorded with no step (harness_demo's token run has one; the demo handles it). Fix: "the
  step it preceded, or would have preceded when the run stopped before that call".

- [nit] companion/src/mini_harness/tokens.py:192-197 — The paragraph has a stray line break
  ("bill. The" / "demos compare"). "About 1.6 tokens per word over six chapters" names neither
  the chapters nor how a word is counted. Over all 13 Guide 2 chapters I measured 1.56-1.75 per
  prose word, and 1.66-1.79 per whitespace word of the chapter bodies. Fix: rejoin the line, and
  write "about 1.6 to 1.8 tokens per word on this repository's prose, more where code and markup
  are dense".

- [nit] companion/src/mini_harness/scenarios.py:244-374 and harness.py:187-204 — RefundWorld's
  `tool`, `toolset`, `tools` and its tool methods have one-line docstrings without examples, short
  of the docstring rule. `run_harness` checks `summarize` only once compaction fires, and ignores
  `approver` when no `permission` is given, so a bad value surfaces late or never. Fix: add one
  example per public method, and check `callable(summarize)` and `callable(approver)` in
  `_check_args`.

- [nit] src/content/agent-engineering/04-tool-design.mdx:334-346 — The chapter calls its
  `paginate` block "its tested docstring example", but it is adapted from the docstring
  (companion/src/mini_harness/tools.py:409-415). It splits `p.note` onto its own line and adds a
  `page=3` call the docstring lacks. Every printed value is correct (I ran it). Fix: "(adapted
  from its tested docstring example)", or make the docstring match the chapter.

- [nit] companion/src/mini_harness/scenarios.py:1126-1133 and 1404-1408 (and
  scripts/build_demo_data.py:1565-1574, the `context_demo` note) — Each `SEARCH_QUERIES` entry is
  authored to find its tool on the first try, and `turn_history` raises if it does not. So the
  "tool search" scenario never shows a miss, but the note lists only the session, definitions,
  clock and snippet as authored. Fix: add "the search queries (scenarios.SEARCH_QUERIES), chosen so
  each search finds its tool first; a real search can miss and cost extra calls" to the note.

- [nit] companion/src/mini_agent/crew.py:53, companion/src/mini_eval/confidence.py:26,135,137,
  companion/tests/test_mini_eval.py:4,12, companion/tests/test_mini_prod.py:452 — `ruff check
  --line-length 100 companion/` reports 8 errors, and `ruff format --check` would reformat 21
  files. None is in `mini_harness` or its test, which pass both. The rest come from earlier waves
  (last touched 2026-06-09 to 2026-12-07, before cda59f6). Outside this wave's scope; listed so a
  gate that runs ruff over `companion/` is not surprised.

## Commands and their last lines

```text
$ python3 companion/tests/test_mini_harness.py      → 28 tests passed.
$ python3 companion/tests/test_mini_agent.py        → 12 tests passed.
$ python3 companion/tests/test_mini_eval.py         → 26 tests passed.
$ python3 companion/tests/test_mini_prod.py         → 55 tests passed.
$ python3 companion/tests/test_mini_rag.py          → 32 tests passed.
$ ruff check --line-length 100 companion/
  Found 8 errors.
  [*] 3 fixable with the `--fix` option (1 hidden fix can be enabled with the `--unsafe-fixes` option).
$ ruff format --check --line-length 100 companion/
  21 files would be reformatted, 19 files already formatted
$ ruff check --line-length 100 companion/src/mini_harness companion/tests/test_mini_harness.py
  All checks passed!   (also with --target-version py310)
$ ruff format --check --line-length 100 companion/src/mini_harness companion/tests/test_mini_harness.py
  11 files already formatted
$ doctest per module (tokens, context, compaction, tools, subagents, permissions, trials, harness, scenarios)
  failed=0 in every module (4, 22, 43, 25, 21, 35, 32, 8, 38 attempted)
$ python3 scripts/build_demo_data.py && git status --short src/data
  (no output: the committed JSON is reproduced exactly)
$ python3 scripts/check_dated_names.py
  dated-names: 0 hit(s) of 56 names; 0 file/name pair(s) over the baseline; 0 stale baseline row(s)
$ python3 scripts/freshness/known_false.py
  known-false: 0 match(es) of 77 phrases under …; 0 not baselined; 0 stale baseline row(s)
```

Not checked: Python 3.10 itself (none installed here). The tests pass on 3.13 and 3.14, and ruff
with `--target-version py310` finds no syntax newer than 3.10.

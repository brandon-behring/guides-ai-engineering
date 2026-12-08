# Wave 3 review findings: block-A

Counts: **must-fix 2 · should-fix 16 · nit 12**

## must-fix

- [must-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:331-334 — **The callout attaches
  a caveat to a sentence the source leaves unqualified.**
  - The callout says one team "reports regularly seeing single Codex runs work on one task for upwards of
    six hours, and warns that this depends heavily on its repository's structure and tooling and should not
    be assumed to generalize".
  - Evidence (cached `https://openai.com/index/harness-engineering/`): the six-hour sentence sits in the
    observability section and carries no caveat: "We regularly see single Codex runs work on a single task
    for upwards of six hours (often while the humans are sleeping)."
  - The caveat comes much later in the post. It follows the list of steps by which Codex drives a feature end
    to end ("Reproduce a reported bug … Open a pull request … Merge the change"): "This behavior depends
    heavily on the specific structure and tooling of this repository and should not be assumed to generalize
    without similar investment—at least, not yet."
  - The same misattachment is in `claims.yml` `claim_hc_long_single_runs_reported` (line 424).
  - Fix: end the sentence at "…upwards of six hours". If the caveat is wanted, give it its real object: "and
    warns that its agent's end-to-end autonomy, from reproducing a bug to merging the fix, depends heavily on
    that repository's structure and tooling and should not be assumed to generalize". Correct the claim text
    the same way.
  - _Reviewer: facts-1._

- [must-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:306-307 — **The 9% figure is
  widened from METR's new task suite to all its estimates.**
  - The callout says "Human baselines directly supply only 9% of its task-time estimates". It says this
    inside a callout about the pooled TH1.1 + TH2 numbers.
  - Evidence (cached METR Q4 update): the sentence sits in the paragraph about the new tasks. "Because our new
    tasks are harder … we collected substantially fewer human baselines … Human baselines are directly used
    for only 9% of our estimates for how long it takes a human to complete the task."
  - The same page says the original suite was baselined directly: "For most tasks in our original time
    horizon suite, we measured this directly by having skilled professionals attempt the same tasks … Because
    our new tasks are far harder … this was no longer feasible."
  - So 9% cannot describe the pooled estimates. As written, it makes the whole measurement look far less
    human-grounded than METR says it is.
  - `claims.yml` line 337 carries the same widening.
  - Fix: "For its new, harder tasks, human baselines directly supply only 9% of the task-time estimates; the
    rest come from an estimation procedure". Change the claim to match.
  - _Reviewer: facts-1._

## should-fix

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:254-257 — **The callout says
  more than the source in two places.**
  - It says "three engineers driving Codex". The source says "a small team of just three engineers driving
    Codex … the throughput has increased as the team has grown to now seven engineers."
  - It says "the result depends heavily on that repository's structure and tooling and should not be assumed
    to generalize". In the source that caveat is about the end-to-end autonomy behaviour (see the first
    must-fix), not about the experiment's result as a whole.
  - `claims.yml` `claim_ma_harness_engineering_experiment` (line 4902) has the same wording.
  - Fix: "with a team that began as three engineers driving Codex and has grown to seven", and "…says the
    level of autonomy it reached depends heavily on that repository's structure and tooling…". Correct the
    claim to match.
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:321-326 — **The ADK callout leaves out
  the only finite default among the SDKs.**
  - It says only that `RunConfig` "controls runtime behavior, including LLM call limits". Next to the
    no-limit defaults of the other SDKs, a reader infers that ADK has none.
  - Evidence (cached `adk.dev/runtime/runconfig/index.md`): "`max_llm_calls`: Caps the total number of LLM
    calls per run (default: 500). Set to 0 or negative for unlimited calls, though this is not recommended
    for production." The Kotlin sample adds: "Defaults to 500."
  - The durable sentence at :297-298 ("default to no limit or can be switched off") stays true, but the
    callout says less than the page.
  - `claim_hc_loop_limits_sdks` (claims.yml:149) has the same gap.
  - Fix: "…its `RunConfig` caps LLM calls per run with `max_llm_calls`, 500 by default, and 0 or a negative
    value removes the cap." Add the excerpt to the claim.
  - _Reviewer: facts-1._

- [should-fix] src/data/agents_why_agent_engineering_demo.json:93 (Ch 0 quiz, item `forgot-constraint`) —
  **The explanation blurs two canon terms.**
  - It says the first message can be "summarized away by compaction or dropped when older turns are
    cleared".
  - Evidence: the canon Terms define clearing as "replacing old tool results in the context with a short
    placeholder", and say "Three different things; never use one word for another." Clearing never removes
    a user's turn.
  - Fix: "…summarized away by compaction or dropped when the harness truncates older turns…".
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:235-246, with the place to teach it in 01-harness-anatomy.mdx:566 or 12-agent-design-capstone.mdx:360. **Could add.** The choice between building a harness and renting a hosted one is not taught as a judgment, and Ch 0 cites hosted harnesses from two vendors but not the third. All three now sell one.
  - https://platform.claude.com/docs/en/managed-agents/overview: "Pre-built, configurable agent harness that runs in managed infrastructure"; beta header `managed-agents-2026-04-01`; "The harness supports built-in prompt caching, compaction"; self-hosted sandboxes are available; "not currently eligible for Zero Data Retention".
  - OpenAI (already cited at 00:236): "the OpenAI-hosted Codex instance that runs the model and tool loop".
  - Google (already cited at 00:243): managed agents "in Public Preview", "a configurable agent harness".
  - In an interview for a forward-deployed role, "build the loop or use the vendor's hosted one" is a first-order question. It turns on data residency and retention, the sandbox's location, lock-in, and who owns compaction and caching.

  Fix: add a short durable paragraph to Ch 1 (after "Where state lives") or an Industry-variation bullet in Ch 12: what a hosted harness takes off your hands (the loop, sandbox, compaction, caching) and what it takes away (control of context, data-retention options, portability). Add a three-vendor callout. The Anthropic page goes in the ledger.
  - _Reviewer: currency._
  - _Shared with block F: edit only your own files._

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:147-150, :247-249, :279 (and the quiz item
  `agent-or-workflow`) — The capstone's model answer blurs the guide's first distinction, agent versus workflow.
  - **What is wrong.** The answer to "agent or workflow" is "a workflow with one model step". Yet the same design has
    a loop, tools, stop conditions and an eight-step budget (:152-155, :251-253), and the next quiz item opens "You
    have drawn the loop".
  - **Evidence.** By Ch 0's definitions, a model in a loop that chooses its next tool is an agent step. Ch 0's table
    names this exact build "A workflow with an agent step at that junction, and a harness around that step" (00:169).
  - **A second inconsistency: where eligibility lives.**
    - The prose puts eligibility in code that runs "before any refund" (:148-150).
    - Yet the agent calls a "check eligibility" tool (:161-162).
    - And the eval checks "that eligibility ran before every refund call" (:260-261), which is needed only if the
      agent can skip it.
  - **Fix.**
    - Write "a workflow with one agent step" at :149-150, :248-249 and :279, and in the quiz item's answer and
      explanation.
    - Settle eligibility as a precondition inside the refund tool: it refuses an ineligible order. Keep the
      trajectory check as defence in depth.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:179-184 and :240-282 — The capstone asks
  for a cost per ticket and a latency target, but no answer shows what one sounds like.
  - **What is wrong.**
    - The strong answer's excerpts skip Context and Cost.
    - The Practice's cost line (:340-342) is one sentence with no numbers.
    - Yet the grid's Trade-off 2 needs each choice set against a requirement, and an interviewer at minute 40 asks for
      exactly this.
  - **Evidence.** The guide built every piece of an estimate: Ch 1's re-read arithmetic (01:330-347), Ch 2's cached
    share, and the step budget.
  - **Fix.** Add a four-line "Cost" excerpt to the strong answer. Work it from assumed sizes, labelled as assumed:
    prefix tokens, steps per ticket, the re-read sum and the cached share, set against a person's minutes per ticket.
    Say what would change the design: a cost per ticket above the human cost.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:443-448 — Ch 1 sends the reader to the wrong
  chapter for instruction files.
  - **What is wrong.** It says "[Chapter 8] has the full account" of instructions versus rules.
  - **Evidence.** The canon gives instruction files to Ch 6 (docs/guide-06-agent-engineering.md:155, :157). Ch 6's
    Pitfall is "An instruction is a request, not a rule" (06:108).
  - **Fix.** Link Ch 6 (`skills-and-instructions/`), and Ch 10 for the gates that enforce what an instruction only
    asks.
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:572-605 (with 01:387-408, 08:200-232) — "Approval
  gates" re-teaches Ch 1 and Ch 8 before reaching its own material.
  - **What is wrong.** Taught already in Ch 1:
    - allow, ask and deny, and what the model reads back (01:387-406);
    - first-match rules, and writes falling to `ask` (01:389-392);
    - fail closed (01:407-408).
  - Taught already in Ch 8:
    - sandbox versus approval policy (08:200-213);
    - "ask means deny" when unattended (08:226-229);
    - the sandbox as the cure for approval fatigue (08:211-213).
  - What Ch 10 adds is the part interviews probe:
    - argument-level rules;
    - what the approver sees;
    - a model in the approver's seat as a grader with a false-negative rate;
    - approval fatigue, with its evidence.
  - **Fix.** Open with one sentence pointing back to Ch 1 and Ch 8, cut the restatement at :577-584 and the Ch 8
    repeats at :590 and :598-600, and keep the new material.
  - _Reviewer: pedagogy._
  - _Shared with block D, E: edit only your own files._

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:252-258 and :330-334;
  02-context-engineering.mdx:491-496; 03-compaction-memory-handoffs.mdx:543-551; 08-coding-agents-as-systems.mdx:403-417
  — One harness-engineering post is quoted in five callouts across four chapters, twice in Ch 0.
  - **Evidence.**
    - Ch 0 itself says "the full account belongs to [Chapter 8]" (00:248-250).
    - Ch 6 defers it to Ch 8 twice (06:146, :443).
    - Ch 2's prose (:463-466) already makes the point in one sentence with a link.
  - **Fix.**
    - Ch 8 keeps the home callout.
    - Ch 0 keeps :252, whose teaching point (a vendor's own experiment, scoped) turns on the specifics.
    - Cut 00:330-334, 02:491-496 and the post's sentence in 03:543-551. Each leaves a durable sentence and a link to
      Ch 8.
  - _Reviewer: pedagogy._
  - _Shared with block B, C, D: edit only your own files._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:223-228 — The long-running-agents callout ("must
  work in discrete sessions") is Ch 3's claim. Ch 3 quotes the same post twice, in its section on hand-offs (03:519,
  :531). **Fix:** cut the callout; the sentence at :218-221 already links Ch 3.
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:229-246 — Three callouts in a row (one
  each from Claude Code's, OpenAI's and Gemini's docs) make one naming point, already made at :223-227. **Fix:** one
  callout with three short quotes, or keep one and move the other two URLs to `sources:`.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:125-144 — The prose says "Two vendors'
  definitions draw the line in the same place", then three callouts follow. The third (ADK, :141-144) lists
  components rather than drawing the line. **Fix:** merge the OpenAI and ADK component lists into one callout.
  - Ch 0 has 12 callouts in 4,850 words, about the guide's typical density. A chapter that orients should read
    faster.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:117-135 — Three callouts support one sentence,
  "Vendors document the same loop and the same normal ending". **Fix:** one callout with three one-line wordings, or
  two callouts (the canon's two witnesses) with ADK moved to `sources:`.
  - _Reviewer: pedagogy._

- [should-fix] src/data/agents_why_agent_engineering_demo.json item `invoice-mismatch` (line 32) — The quiz gives away the Practice that follows it.
  - **Evidence:** the item's scenario is an invoice pipeline where mismatches need lookups "in an order that depends on what each one shows". Its correct answer is "A workflow with one agent step, entered only when the totals disagree".
  - Practice `ap-desk-agent-or-workflow` sits at `00-why-agent-engineering.mdx:369`, five lines after the quiz (line 364). It poses the same accounts-payable scenario ("resolving those means looking up the purchase order … in an order that depends on what each lookup shows"). Its answer at line 382 opens "a workflow with one agent step".
  - **Fix:** move the quiz item to another domain with the same shape, such as insurance claims that need an adjuster's lookups only when a damage estimate and a policy limit disagree. Alternatively, change the Practice's domain.
  - _Reviewer: demos._

- [should-fix] src/data/agents_why_agent_engineering_demo.json item `forgot-constraint` (line 84) — The item uses "cleared" for removing turns. The guide's term "clearing" means replacing old tool results only, and leaves user messages in place.
  - **Evidence:** the correct answer reads "Context: how the early turns were kept, summarized or cleared". The explanation reads "the first message can be summarized away by compaction or dropped when older turns are cleared".
  - **Canon:** Ch 3 line 127 defines "**Tool-result clearing** replaces old tool results in the context with a short placeholder". `clear_tool_results` keeps user turns. Under the guide's own definition, clearing cannot drop the user's first message.
  - **Fix:** in the answer, write "how the early turns were kept, summarized or dropped". In the explanation, write "or dropped when the harness truncates older turns".
  - _Reviewer: demos._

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
  - _Reviewer: companion._
  - _Shared with block companion: edit only your own files._

## nit

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:194-195 — **The callout adds a "because"
  the post does not have.**
  - It says "…not building agentic systems at all", because agentic systems often trade latency and cost
    for better task performance."
  - Fix: "…at all"; it notes that agentic systems often trade latency and cost for better task
    performance."
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:304-305 — **"Quite speculative" is given
  a wider object than in the source.**
  - The callout says METR calls its estimates for beyond-human tasks "quite speculative".
  - In the cached page the phrase closes the Train a Program and Minecraft Bot discussion: "Our estimates
    assume that a top expert could keep progressing … Overall, we consider these estimates quite
    speculative."
  - Fix: "…it calls its extrapolated estimates for two such task families 'quite speculative'…".
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:209-210 — **The callout drops two qualifiers.**
  - It says "Codex does not use it, to keep requests fully stateless…".
  - Source and claims.yml:285 excerpt: "Codex does not use it today, primarily to keep requests fully
    stateless and to support Zero Data Retention (ZDR) configurations."
  - Fix: restore "today" and "primarily".
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:162 (with companion/src/mini_harness/harness.py:8,
  :136, :196) — The clearing trigger is named `compact_at`, and the companion's docstring calls it "A compaction
  trigger … it clears". Ch 3 then insists the two are never one word (03:124-125). **Fix:** rename it `clear_at`, or
  note in Ch 1's comment that it triggers clearing.
  - _Reviewer: pedagogy._
  - _Shared with block B, companion: edit only your own files._

- [nit] src/content/agent-engineering/02-context-engineering.mdx:96-150 — Ch 1's Stretch asks the reader to mark,
  call by call, what the token-budget run needed (01:579-586). Ch 2 never returns to it. **Fix:** one sentence after
  :150 answering it: instructions and tool definition every call; the earlier pages mostly not; findings, not pages,
  for the summary.
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:167-171, :302-311, :383 — Ch 11 makes
  "transcript" its primary word ("also called the trace or trajectory"). But Ch 1 built debugging on "the trace"
  (01:461-498), and Ch 9 uses "transcript" for speech-to-text output (09:418, :460, :529). **Fix:** "trace", with
  transcript as the alias.
  - _Reviewer: pedagogy._
  - _Shared with block E, F: edit only your own files._

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:300-310 — The METR callout carries six facts in
  eleven lines. **Fix:** keep the doubling time with its CI, one horizon with its CI, and the overestimate warning.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:348 — Every other row of the map is a symptom;
  "Tools that live in another system or team" is a situation. **Fix:** "The same tools rebuilt for every host, or a
  server that loses its state between calls".
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:351 — The map sends "A coding agent whose changes
  pass locally and break the build" to Ch 8. Ch 8's subject is the opposite failure: a green change that is wrong
  because the agent edited the test. **Fix:** "A coding agent whose green pull request is wrong".
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:308-326, :411-455 — "Permission modes, in outline" is
  the chapter's heaviest stretch of callouts (four in 70 lines). **Fix:** keep :411 and :423; fold :435 into the
  prose; :450 goes with the Ch 6 relink.
  - _Reviewer: pedagogy._

- [nit] src/data/agents_why_agent_engineering_demo.json item `hidden-instruction` (line 97) — The distractor "The fetch tool, which should strip every sentence from pages" is a straw man. Fix: "The fetch tool, which should drop any sentence phrased as an instruction before returning the page". This is a real, insufficient defence, and the explanation already answers it.
  - _Reviewer: demos._

- [nit] src/data/agents_why_agent_engineering_demo.json item `whole-table` (line 58) — The answer blames "The tool executor: its results had no size bound or pagination", but Ch 4 puts pagination in the tool's own design (`paginate`, Ch 4 lines 338-345). Ch 0's harness table can be read either way, so the answer is defensible. Fix: "The tool layer: neither the tool nor its executor bounded or paginated the result".
  - _Reviewer: demos._

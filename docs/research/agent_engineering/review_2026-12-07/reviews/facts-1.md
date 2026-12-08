# Wave 3 acceptance gate: facts

**Scope.** Chapters 00–04 of `src/content/agent-engineering/`, all 69 `<DatedCallout>` blocks, the durable prose
around them, each chapter's frontmatter `sources:`, and the data each chapter imports. Ch 0 and Ch 4 import
ScenarioQuiz files (`agents_why_agent_engineering_demo.json`, `agents_tool_design_demo.json`). Ch 1–3 import
computed demos (`harness_demo.json`, `context_demo.json`, `compaction_demo.json`).

**How I checked.**
- **Callouts against evidence.** I read every callout against its `claims.yml` claim and that claim's evidence
  excerpts. I then read the cached page itself (`~/Claude/research_cache`, through `cache_manifest.yml`),
  stripped to text and searched for each figure, quote and scope word. I did not read from memory.
- **asOf.** I checked each callout's `asOf` against the page's own date or last-revised line, or against
  `accessed` where the page is undated.
- **Source strings.** I checked that each `source` string is consistent for its `href` across all 13 chapters.
  There is no conflict.
- **Durable prose.** I checked it against rule 3 (dated names), rule 4 (two vendors or a paper), the canon's
  rulings (`docs/guide-06-agent-engineering.md`), the canon's Terms section, and the CORRECTIONS
  never-reintroduce list.
- **Code and arithmetic.**
  - I re-ran the companion calls the chapters print. These gave (109, 60), the `error_observation` text, the
    `paginate` notes and the `ToolCatalog` search order, and all match.
  - I re-derived the Ch 1 budget arithmetic: 135,000; 10.35M; 101,500; the cap fires after call 25.
  - I ran `python3 scripts/build_demo_data.py`. Afterwards `git status --short src/data` was empty.
- **Lints.** All of these were clean:
  - `known_false.py`: 0 matches of 77 phrases.
  - `check_dated_names.py`: 0 hits.
  - `check_chapter_sources.py`: 0 problems.
  - `check_chapter_shape.py --require-draft` on each of the five chapters: 0 problems.

So the lints cannot see any of the findings below; each comes from comparing text with the cached source.

Several findings trace back to the wording of a `claims.yml` claim rather than to the writer. In those cases
the fix names the claim as well, so that the ledger and the chapter are corrected together.

Severity counts: **must-fix 5 · should-fix 10 · nit 10**

## Findings, most severe first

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

- [must-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:115-116 and :219-220 —
  **One vendor's warning is presented as what "the vendors" say (rule 4).**
  - The chapter says "The vendors who ship compaction warn about this themselves" (Pitfall). It also says
    "By the vendors' own account: subtle details whose importance shows only later, and detailed instructions
    from early in the conversation."
  - Evidence: both losses are Anthropic's words only.
    - `effective-context-engineering-for-ai-agents`: "overly aggressive compaction can result in the loss of
      subtle but critical context whose importance only becomes apparent later".
    - `code.claude.com/docs/en/agent-sdk/agent-loop.md`: "specific instructions from early in the
      conversation may not be preserved".
  - The other two vendors' cached compaction pages contain no such warning. I searched
    `developers.openai.com/api/docs/guides/compaction.md` and `adk.dev/context/compaction/index.md` for
    lose/loss/lost/detail/fidelity/risk and found none in this sense.
  - The chapter teaches what a summary drops as a general mechanism on one vendor's word.
  - Fix:
    - Pitfall: "One vendor that ships compaction warns about this in its own docs."
    - Line 219: "By one vendor's own account (its engineering post and its agent SDK docs): …".
    - The following sentence ("No controlled study … measures what compaction loses") then carries the rest
      of the point, as ruling 6 asks.

- [must-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:498-501 — **One vendor's
  report is attributed to "the vendors".**
  - The chapter says "The failure modes the vendors report make the case: an agent that saw progress and
    declared the whole job done, and an agent that changed code, even tested it, and still missed that a
    feature did not work end to end".
  - Evidence: both failure modes come from one post, Anthropic's "Effective harnesses for long-running
    agents" (Nov 26, 2025). The callouts at :519 and :531 cite only that post, and no other vendor's page in
    the ledger reports them.
  - Fix: "The failure modes one vendor reports from its own long-running harness make the case: …".

- [must-fix] src/content/agent-engineering/04-tool-design.mdx:222-224 — **A general mechanism is taught on
  one vendor's word, and the source does not say it (rule 4).**
  - The chapter says "Small changes to a description move which tool the model picks".
  - Evidence: the only witness is the callout beneath it, Anthropic's "Writing effective tools for AI agents".
    That post says "Even small refinements to tool descriptions can yield dramatic improvements".
  - That post's example is about an argument, not about which tool was chosen: "Claude was needlessly
    appending 2025 to the tool's query parameter".
  - No second vendor or paper in the ledger says that small wording changes move tool selection.
  - Fix: "The wording of a description changes how well the agent uses the tool: one vendor reports large
    gains from small refinements. So refine it against a set of tasks whose right tool you know…".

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

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:389-391 (callout) and :335-336
  (durable) — **The cache effect of a reasoning setting is overstated.**
  - The callout says that for Anthropic "changing effort invalidates them too".
  - Evidence (cached `prompt-caching.md`): "Changing the `output_config.effort` value can invalidate message
    blocks, and on some models tool and system caches too … Setting effort explicitly to the model's default
    is equivalent to omitting it and does not invalidate. On models that support per-message effort, an
    effort change carried in a `role: "system"` message inside `messages` leaves the cached prefix intact."
  - The durable rule "Choose it per session, not per call" ignores that two of the three vendors document a
    way to change effort mid-session without losing the prefix:
    - OpenAI's appended configuration update, which this same callout mentions;
    - Anthropic's per-message effort.
  - Fix:
    - Callout: "…and changing effort can invalidate them too, except when the change is sent as a
      per-message system message on models that support it".
    - Durable: "Three vendors say changing it mid-session can cost cache hits. Choose it per session, or use
      a documented append route where the API offers one."

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:115-116, :245, :263 — **The middle
  effect is stated as a current, general fact.**
  - The chapter says "Use falls as the context grows, worst for what sits in the middle" (Pitfall), and "the
    middle is the worst place for anything the model must not miss" (:245). It also says a rule buried in
    bulk material "sits in the middle" (:263).
  - Evidence: the only measurement is Lost in the Middle (2023). The chapter itself reports it as "often
    highest … at the beginning or the end … significantly lower when it sat in the middle" (:186-187).
  - The research gap note (`staging/hc_report.md`) says "The measured evidence (two papers, Chroma) predates
    the current models."
  - The chapter's own "Three lessons survive the age of those models" (:194-199) deliberately leaves the
    middle effect out, and the later lines put it back unhedged.
  - Fix:
    - Pitfall: "Use falls as the context grows, and in the published measurements it was often worst for
      what sat in the middle".
    - :245: "…add a measured caution from older models: the middle was often the worst place…".

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:199-201 (callout) and :362-363
  (durable) — **The warning's scope is dropped.**
  - The callout says "as the context approaches the clearing threshold, Claude receives an automatic warning
    to preserve important information". The durable text says "one vendor's clearing feature does this".
  - Evidence (cached `context-editing.md`): the sentence is under "Using with the memory tool". It reads:
    "Context editing can be combined with the memory tool. When your conversation context approaches the
    configured clearing threshold, Claude receives an automatic warning to preserve important information.
    This allows Claude to save tool results or context to its memory files before they're cleared".
  - Fix:
    - Callout: "…and say that when context editing is combined with its memory tool, Claude receives an
      automatic warning as the context nears the clearing threshold".
    - :363: "one vendor's clearing feature does this when paired with its memory tool."

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:135-143 — **"Three model vendors agree"
  overcounts.**
  - The chapter says "the tool-use guides of three model vendors agree on what it must carry", followed by
    three bullets.
  - Evidence: Google's cached best practices say only "Function and Parameter Descriptions: Be clear and
    specific … Strong Typing: Use specific types (integer, string, enum)". They are silent on what the tool
    returns and on when not to use it.
  - "When not to use it" comes from two vendors: Anthropic in the description; OpenAI "Use the system prompt
    to describe when (and when not) to use each function".
  - Each bullet has at least two witnesses, so rule 4 holds, but "three agree" on the whole list does not.
  - Fix: "the tool-use guides of the major model vendors converge on what it must carry (all three on
    precise, typed parameters; two on saying when not to use a tool)".

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:369-371 — **The Claude Code 25,000-token
  default is applied to every tool result.**
  - The callout says "Claude Code's MCP docs give 25,000 tokens as the default maximum for a tool result, and
    say an oversized result is saved to a file".
  - Evidence (cached `code.claude.com/docs/en/mcp.md`, "MCP output limits and warnings"):
    - "the default maximum is 25,000 tokens";
    - "the environment variable applies to tools that don't declare their own limit";
    - "when a successful result with no image content exceeds the token limit, Claude Code saves it to a
      file".
  - It is a limit on MCP tool output, with exceptions.
  - Fix: "…give 25,000 tokens as the default maximum for an MCP tool's output (tools may declare their own
    limit), and say an oversized successful text result is saved to a file…". The durable "One coding agent
    does exactly this by default" (:354) then reads "does this by default for its MCP tools".

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:194-196 — **"Two vendors" undercounts
  strict mode.**
  - The chapter says "two vendors document a mode that holds the model's arguments to the schema instead of
    leaving that to best effort".
  - Evidence: Anthropic's cached tool-use overview, which is a source of this chapter, also documents it:
    "Add `strict: true` to your custom tool definitions to ensure Claude's tool calls always match your
    schema exactly."
  - Fix: "all three vendors document a mode that holds the model's arguments to the schema…". Optionally add
    Anthropic's sentence to the :202 callout.

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:288-289 — **The callout hardens
  the 30 percent figure and drops its scope.**
  - The callout says queries at the end "improved response quality by up to 30 percent in its tests".
  - Evidence (claims.yml:654 excerpt, the cached page): "Queries at the end can improve response quality by
    up to 30 percent in tests, especially with complex, multidocument inputs."
  - `claims.yml:645` has the same hardened text.
  - Fix: "…and that queries at the end can improve response quality by up to 30 percent in its tests,
    especially with complex, multidocument inputs; the page does not describe the tests." Update the claim.

- [should-fix] src/data/agents_why_agent_engineering_demo.json:93 (Ch 0 quiz, item `forgot-constraint`) —
  **The explanation blurs two canon terms.**
  - It says the first message can be "summarized away by compaction or dropped when older turns are
    cleared".
  - Evidence: the canon Terms define clearing as "replacing old tool results in the context with a short
    placeholder", and say "Three different things; never use one word for another." Clearing never removes
    a user's turn.
  - Fix: "…summarized away by compaction or dropped when the harness truncates older turns…".

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:194-195 — **The callout adds a "because"
  the post does not have.**
  - It says "…not building agentic systems at all", because agentic systems often trade latency and cost
    for better task performance."
  - Fix: "…at all"; it notes that agentic systems often trade latency and cost for better task
    performance."

- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:304-305 — **"Quite speculative" is given
  a wider object than in the source.**
  - The callout says METR calls its estimates for beyond-human tasks "quite speculative".
  - In the cached page the phrase closes the Train a Program and Minecraft Bot discussion: "Our estimates
    assume that a top expert could keep progressing … Overall, we consider these estimates quite
    speculative."
  - Fix: "…it calls its extrapolated estimates for two such task families 'quite speculative'…".

- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:209-210 — **The callout drops two qualifiers.**
  - It says "Codex does not use it, to keep requests fully stateless…".
  - Source and claims.yml:285 excerpt: "Codex does not use it today, primarily to keep requests fully
    stateless and to support Zero Data Retention (ZDR) configurations."
  - Fix: restore "today" and "primarily".

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:243 and :302 — **"Triggers on a
  token count" is not the whole story for ADK.**
  - The chapter says "Vendors' compaction triggers on a token count" and "triggers on a token threshold at
    all three vendors".
  - ADK also offers a turn-based mode. Cached `adk.dev/context/compaction/index.md`: "Token-Based (Primary) …
    Sliding Window (Turn-Based): Triggers cleanup after a fixed number of conversational turns."
  - Fix: at :243, "Vendors' compaction triggers mainly on a token count (one also offers a turn count)"; in
    the callout, add "and also offers a turn-based sliding window".

- [nit] src/content/agent-engineering/04-tool-design.mdx:145-146 — **The SWE-agent finding has no year or
  scope.**
  - The chapter says "they do better with interfaces built for them than with interfaces built for people".
  - The canon asks for the finding "with its year and scope". The abstract says agents "would benefit from
    specially-built interfaces". The measured gain is one ablation: GPT-4 on SWE-bench Lite, 2024 (see
    claims.yml:4988).
  - Fix: "The SWE-agent paper (2024) made the general case … and in its own ablation an interface built for
    the agent solved more tasks than a plain shell."

- [nit] src/content/agent-engineering/04-tool-design.mdx:229-231 — **A colon joins two separate passages
  of the post.**
  - The callout joins "even small refinements to tool descriptions can yield dramatic improvements" to the
    "appending 2025" example.
  - In the source these are separate passages. The example comes from "Analyzing results", and the
    "small refinements" sentence is followed by a SWE-bench example.
  - Fix: make them two sentences ("It reports that … dramatic improvements. Separately, when Claude was
    needlessly appending 2025 …").

- [nit] src/content/agent-engineering/04-tool-design.mdx:551 — **A documented point is labelled as the
  guide's own.**
  - The chapter says "This guide adds that the program should reach nothing but the tools it is handed."
  - Two cached sources already say this:
    - OpenAI PTC: "Programs can interact with external systems only through tools enabled in the request";
    - Cloudflare: "Its only access to the outside world is through the TypeScript APIs representing its
      connected MCP servers."
  - Fix: "Both runtimes described below let the program reach nothing but the tools it is handed; hold
    yours to the same."

- [nit] src/data/agents_tool_design_demo.json:38-41 (Ch 4 quiz, item `stack-trace`) — **The explanation
  does not answer the candidate it rejects.**
  - The candidate is "A short code such as E404, which a table in the system prompt maps to an explanation".
  - The explanation dismisses it as "a bare code … opaque to the model". With the table, it is not bare.
  - Fix, in the explanation: "a code with a lookup table moves the explanation into the prompt, paid on
    every call, and still says nothing about what to try for this call."

- [nit] Frontmatter `sources:` labels: the same URL has different labels in different chapters, or a label
  that differs from the page title.
  - `code.claude.com/docs/en/agent-sdk/agent-loop.md`:
    - Ch 1:12 reads "Anthropic — Claude Agent SDK docs, How the agent loop works";
    - Ch 2:13 and Ch 3:23 read "Anthropic — Agent SDK: How the agent loop works".
  - `modelcontextprotocol.io/specification/2026-07-28/changelog`:
    - Ch 2:26 reads "2026-07-28 changelog";
    - Ch 4:29 and Ch 5:15 read "Key changes in revision 2026-07-28". The page title is "Key Changes".
  - `developers.openai.com/blog/run-long-horizon-tasks-with-codex.md`:
    - Ch 0:24 reads "OpenAI Developers — … (undated, accessed 2026-12-07)";
    - Ch 3:31 reads "OpenAI developer blog — … (accessed 2026-12-07)", which drops "undated".
  - `voice-latency-cost.md`: Ch 3:17 reads "Realtime cost optimization". The page title is "Cost
    optimization".
  - `tool-use/overview.md`: Ch 4:18 reads "Tool use overview". The page title is "Tool use with Claude".
  - Fix: use one label per URL across all chapters. Use the page's own title, and keep "undated" wherever the
    page is undated.

- [nit] src/content/agent-engineering/04-tool-design.mdx:30 — **Ch 4 lists a source that no claim links to
  Ch 4.**
  - Ch 4 lists the MCP roadmap (`blog.modelcontextprotocol.io/posts/mcp-roadmap/`) and uses its "tool
    selection tends to get worse as the list grows" at :238-240.
  - Both claims that hold that URL list only Ch 5: `claim_tm_mcp_roadmap_progressive_discovery` (chapters:
    `[agent-engineering/05-mcp-in-depth]`) and `claim_tm_mcp_structured_results`.
  - Fix: add `agent-engineering/04-tool-design` to the roadmap claim's `chapters`.

## Checked, no finding

- **Ch 0.**
  - Definitions: the Anthropic, OpenAI-PDF and ADK definitions.
  - Harness statements: Claude Code, the OpenAI Agents API, and the Gemini "configurable agent harness" in
    Public Preview.
  - METR arXiv paper: v4, last revised 2026-07-10; 207 days (166–240); seven months.
  - METR Q4 update: 3.61 (2.08–4.94); 40 h (13–2645) and 39 h (12–1253); TH1.1 saturated; the warning that
    results "could overestimate real-world capabilities".
  - METR time-horizons page: last updated 2026-09-08; no longer actively updated; above 16 hours unreliable.
  - Codex long-horizon post: 25 h, about 13M tokens, "an experiment, not a production rollout".
  - "Building effective agents": dated 2024-12-19.
- **Ch 1.**
  - Agent SDK no-limit defaults and the overshoot warning.
  - `MaxTurnsExceeded` and `max_turns=None`.
  - `LoopAgent` and `max_iterations=None`.
  - `previous_interaction_id` scope.
  - Permissions and approvals.
  - memory.md: "aren't enforced configuration".
- **Ch 2.**
  - Context-window and caching docs: Anthropic 5 min / 1 h / 512; OpenAI 1,024; Google 4,096 / 24 h.
  - Chroma, 2025-07-14.
  - RULER: 17 models, 13 tasks, 32K.
  - Manus: 2025-07-18, "single most important metric".
  - Codex MCP ordering bug.
  - MCP deterministic `tools/list` order.
- **Ch 3.**
  - Context-editing defaults: 100,000 / 3 / `clear_at_least`.
  - Compaction: 150,000 default, nothing below 50,000; OpenAI's opaque item; ADK `event_retention_size`.
  - SDK summary sections; memory stores.
  - Effective-harnesses: dated 2025-11-26.
  - Codex long-horizon post; fresh-window guidance.
- **Ch 4.**
  - Anthropic:
    - define-tools: "by far the most important factor", 3–4 sentences, about 100 and 200 tokens per example.
    - Writing-tools post: dated 2025-09-11; `user_id`, held-out sets, prefix vs suffix, UUIDs, ~⅓,
      "opaque error codes or tracebacks".
    - Advanced-tool-use post: dated 2025-11-24; 72%→90%, 58 tools / ~55K, 134K, 49%→74%, 79.5%→88.1%,
      85%, 43,588→27,297 (37%), 25.6%→28.5%, 46.5%→51.2%.
    - Code-execution post: dated 2025-11-04; 150,000→2,000 (98.7%); sandboxing.
    - Tool search: up to 5 by default; 10 tools or 10k tokens; keep 3–5 non-deferred; 30–50.
    - Tool-use overview: 286 tokens on Opus 5.5.
    - Prompt caching: "Entire cache (tools, system, messages)"; deferred tools are outside the prefix.
  - OpenAI:
    - Function calling: strict "instead of being best effort", "soft suggestion", examples may hurt
      reasoning models.
    - Tool search: `gpt-5.4` and later, name and description visible, fewer than 10 per namespace, found
      tools loaded at the end.
    - PTC: fresh isolated V8 runtime; when to use direct calls; start from a baseline.
    - Agents SDK: default error function; `error_as_result`.
  - Google:
    - Gemini function calling: 10–20; roughly 20 to 30; state machine and `400 INVALID_ARGUMENT`; deferred
      tools show name and description; a changed `tools` list breaks the cache.
    - Tool retrieval is in preview.
  - Others:
    - GitHub: dated 2025-11-19; 40→13; 2–5 points; 94.5 / 87.5 / 69.0%.
    - MCP tools specification: errors, `isError`, SHOULD disambiguate, SHOULD provide execution errors.
    - Cloudflare: dated 2025-09-26; TypeScript API; the "Perhaps…" quote.
- **Not checkable from the cache.** The OpenAI Agents SDK's default `max_turns` value is not cached. This is
  a gap that `hc_report.md` already lists. Ch 1 does not state it, so there is nothing to check.

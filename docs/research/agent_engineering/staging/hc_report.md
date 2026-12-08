# Researcher hc report: harness, context, compaction-memory (Wave 3, agent_engineering)

The claims are staged in `staging/hc_claims.yml`: 53 claims and 268 evidence rows, every row anchored.
`staging/hc_cache_manifest.yml` lists 59 cached pages. All pages were read on 2026-12-07.

Tiers follow CLAUDE.md:
- **T1** covers vendor docs, a vendor's engineering blog, a paper, and a company's report on its own
  practice or experiment.
- **Undated pages** are marked "accessed 2026-12-07".

## 1. Claims staged

Harness, the agent loop and the long-horizon trend (Ch 0 and Ch 1):

- `claim_hc_agent_vs_workflow`: a workflow runs on predefined code paths; an agent directs its own
  tool use. Anthropic "Building effective agents" (2024-12-19) and OpenAI's practical guide (undated
  PDF). T1.
- `claim_hc_agent_core_components`: an agent is a model, tools and instructions; the basic building
  block is an LLM with retrieval, tools and memory. OpenAI guide, Google ADK docs (accessed), and
  Anthropic (2024-12-19). T1.
- `claim_hc_harness_defined`: the harness is the layer around the model that provides tools,
  manages context and runs the loop.
  - Sources: Claude Code docs; the OpenAI Agents API architecture page; the OpenAI Codex post
    (2026-01-23); the Gemini API managed-agents page (Public Preview). Docs accessed 2026-12-07.
  - T1.
- `claim_hc_agent_loop`: call the model, run the tools, feed the results back, and stop when there
  are no tool calls.
  - Sources: the Claude Agent SDK, the Codex post, the OpenAI Agents SDK, ADK's event loop, and
    Anthropic (2024-12-19).
  - T1.
- `claim_hc_stop_conditions`: runs end on completion or on an exit condition such as a maximum number
  of turns or iterations. Anthropic (2024-12-19) and OpenAI's guide. T1.
- `claim_hc_loop_limits_sdks`: SDK loop limits and their defaults.
  - The Claude Agent SDK's max turns and max budget both default to no limit, and spend can overshoot
    the budget cap.
  - The OpenAI Agents SDK raises MaxTurnsExceeded.
  - ADK's RunConfig limits LLM calls, and its LoopAgent's max_iterations defaults to None.
  - Docs accessed. T1.
- `claim_hc_permissions_denied_tool`: tools can be auto-approved, blocked, or governed by a
  permission mode; a denied tool returns a rejection as its result; bypass mode is for isolated
  environments. Claude Agent SDK only. T1.
- `claim_hc_guardrails_and_approvals`: guardrails validate automatically; human review pauses the
  run; approvals are paused runs, not new turns. OpenAI Agents docs only. T1.
- `claim_hc_human_intervention_triggers`: hand control to a person when failure thresholds are
  exceeded or an action is high-risk; pause at checkpoints or blockers. OpenAI guide and Anthropic
  (2024-12-19). T1.
- `claim_hc_simplest_and_compounding_errors`: use the simplest solution; agents trade latency and
  cost for performance and can compound errors; test them in sandboxes. Anthropic (2024-12-19). T1.
- `claim_hc_conversation_state`: four ways to carry state; mixing them duplicates context.
  - Codex stays stateless for Zero Data Retention.
  - Google's previous_interaction_id persists turns only.
  - Sources: OpenAI docs, the Codex post and Google's caching docs. T1.
- `claim_hc_sessions_start_empty`: a new session starts with no history, which Anthropic calls the
  core challenge of long-running agents. Claude Code docs and the Anthropic harness post
  (2025-11-26). T1.
- `claim_hc_metr_2025_paper`: the paper defines the 50% time horizon and finds it doubling about
  every 7 months (207 days, 95% CI 166–240), possibly faster in 2024. METR, arXiv 2503.14499
  (2025-03-18). T1.
- `claim_hc_metr_q4_2026_doubling`: horizons double every 3.61 months (95% CI 2.08–4.94).
  - Pooled horizons: GPT-6 Astra at 40 h (13–2645) and Opus 5.5 at 39 h (12–1253).
  - METR calls its human-time estimates for the hardest tasks "quite speculative", and the trend
    "fairly robust" to them.
  - Source: METR (2026-11-20). T1.
- `claim_hc_metr_saturation_and_caveats`: the TH1.1 suite saturated within a year, and METR fears
  that containerized evals overstate real-world capability.
  - The time-horizons page is no longer updated, and says results above 16 h are unreliable.
  - Sources: METR (2026-11-20) and the time-horizons page (accessed). T1.
- `claim_hc_metr_what_horizon_means`: a horizon measures task difficulty, not run time; the tasks
  are mostly SWE, ML and cyber, self-contained, and scored with a scaffold. METR time-horizons page
  (accessed). T1.
- `claim_hc_long_single_runs_reported`:
  - One OpenAI team regularly sees runs of more than six hours, and says this should not be assumed
    to generalize (2026-02-11).
  - A separate 25-hour Codex experiment is "not a production rollout" (undated developer-blog post,
    accessed).
  - T1, for their own practice.

Context and prompt caching (Ch 2):

- `claim_hc_context_window_contents`: everything counts toward the window, including the system
  prompt, tools, history, tool I/O and output. Anthropic docs, the Claude Agent SDK and the Codex
  post (2026-01-23). T1.
- `claim_hc_context_rot_vendors`: more context degrades accuracy and recall; a flooded window
  distracts the model, and cost and time-to-first-token grow.
  - Sources: Anthropic docs and its post (2025-09-29); Google's ADK post (2025-12-04) and Google's
    long-context doc.
  - T1.
- `claim_hc_context_engineering_defined`: curate the smallest high-signal set of tokens; context is
  a compiled view, rebuilt per call from durable state. Anthropic (2025-09-29) and Google's ADK post
  (2025-12-04). T1.
- `claim_hc_attention_budget_explanation`: n² attention pairs give a gradient, not a cliff.
  Anthropic (2025-09-29); this is an explanation, not a measurement. T1.
- `claim_hc_lost_in_the_middle`: accuracy is highest when the relevant information is at the start
  or end of the context, and drops in the middle. arXiv 2307.03172. T1.
- `claim_hc_ruler`: 17 models on 13 tasks; only half hold up at the 32K they claim. arXiv
  2404.06654. T1.
- `claim_hc_chroma_context_rot`: 18 LLMs; performance degrades with input length alone; focused
  prompts of about 300 tokens beat full prompts of about 113k. Chroma (2025-07-14). T1, for its own
  experiment.
- `claim_hc_query_at_end`: put long material first and the query last. Anthropic's prompting guide
  ("up to 30 percent in tests") and Google's long-context doc. T1.
- `claim_hc_just_in_time_context`: keep identifiers in context and load content with tools.
  Anthropic (2025-09-29), Google ADK post (2025-12-04), Manus (2025-07-18). T1.
- `claim_hc_tool_definitions_cost_context`: tool definitions take window space; deferred loading
  cuts it. Anthropic docs and OpenAI's caching guide. T1.
- `claim_hc_instruction_file_as_map`: a giant instruction file crowds out the task; a short file of
  about 100 lines serves as a map. One OpenAI team (2026-02-11). T1, for its own practice.
- `claim_hc_subagent_returns_summary`: a subagent returns a condensed summary, often 1,000–2,000
  tokens. Anthropic (2025-09-29) and the Claude Agent SDK. T1.
- `claim_hc_manus_input_output_ratio`: the context grows each step while output stays short, an
  input-to-output ratio of about 100:1, so KV-cache hit rate is the key metric. Manus (2025-07-18).
  T1, for its own practice.
- `claim_hc_cache_exact_prefix`: all three vendors cache only an exact prefix; the cache holds KV
  state and has no effect on output. Anthropic, OpenAI and Google caching docs. T1.
- `claim_hc_cache_static_first`: order content from stable to volatile. Three vendors' docs, the
  Codex post and Google's ADK post. T1.
- `claim_hc_cache_render_order`: Anthropic renders tools → system → messages; Google serializes
  tools before system_instruction; a change invalidates everything after it. Docs. T1.
- `claim_hc_cache_tool_changes`: changing, adding or reordering tools invalidates the cache.
  Three vendors' docs, plus the Codex MCP tool-order bug (2026-01-23). T1.
- `claim_hc_cache_volatile_content`: timestamps, IDs and unstable JSON key order break the cache.
  Anthropic and Google docs, and Manus. T1.
- `claim_hc_cache_reasoning_setting`: changing thinking or effort mid-session costs cache hits;
  OpenAI offers an appended configuration update instead. Three vendors' docs. T1.
- `claim_hc_cache_append_not_edit`: append; do not rewrite earlier turns or the system field.
  OpenAI and Anthropic docs, Codex, Manus. T1.
- `claim_hc_cache_saves_cost_not_context`: cached tokens still count toward the window. Anthropic
  and Google docs. T1.
- `claim_hc_cache_defaults_dated`: opt-in versus default-on; lifetimes of 5 min, 30 min and a
  best-effort 24 h; minimums of 512, 1,024 and 4,096 tokens. Three vendors' docs (accessed). T1.
- `claim_hc_compaction_vs_cache`: compaction and clearing reduce cache reuse, so compare total cost
  and clear enough tokens to be worth it. OpenAI and Anthropic docs. T1.

Compaction, clearing, memory and hand-off artifacts (Ch 3):

- `claim_hc_compaction_defined`: compaction summarizes older history to continue in a fresh window.
  - Sources: Anthropic's post (2025-09-29) and API docs, OpenAI's docs and the Codex post, and ADK.
  - T1.
- `claim_hc_compaction_kept_dropped`: what each vendor keeps.
  - Anthropic drops all blocks before the compaction block.
  - OpenAI's item is opaque, and its window may also hold retained items.
  - ADK keeps N recent events raw and writes the summary back as an event.
  - Docs. T1.
- `claim_hc_compaction_triggers_dated`: Anthropic's default trigger is 150,000 tokens, with a
  50,000 minimum; OpenAI's threshold is configured by the caller; ADK uses token_threshold. Docs
  (accessed). T1.
- `claim_hc_compaction_summary_contents`: Anthropic's default SDK summary prompt has five sections;
  Claude Code keeps decisions and bugs, plus the five most recent files. Anthropic docs and post
  (2025-09-29). T1.
- `claim_hc_compaction_is_lossy`: aggressive compaction loses context whose importance shows only
  later; early instructions may not survive; persistent rules belong in files.
  - Sources: Anthropic's post, the Claude SDK and Claude Code docs, and Manus.
  - T1.
- `claim_hc_tool_result_clearing`: clear the oldest tool results first and leave a placeholder.
  - Defaults: trigger at 100k tokens and keep the last 3 tool uses.
  - Tools can be excluded from clearing.
  - Google drops context with rule-based plugins.
  - Sources: Anthropic docs (beta) and post; Google's ADK post. T1.
- `claim_hc_memory_stores`: memory outside the window.
  - Anthropic: client-side files.
  - OpenAI: a memory store of notes plus a history store.
  - ADK: session state plus a searchable MemoryService.
  - Docs. T1.
- `claim_hc_structured_note_taking`: the agent writes notes outside the window and reads them back;
  Manus recites a todo.md. Anthropic (2025-09-29), Anthropic memory docs, Manus. T1.
- `claim_hc_memory_with_compaction`: use memory together with compaction, with a warning before
  clearing. Anthropic docs only. T1.
- `claim_hc_handoff_initializer_pattern`: an initializer session writes a progress file, a feature
  list and a git commit; later sessions take one feature at a time.
  - Sources: Anthropic's harness post (2025-11-26) and its memory docs.
  - T1.
- `claim_hc_handoff_failure_modes`: the agent did too much at once, compaction instructions were
  unclear, it declared done early, and it missed end-to-end failures; testing tools helped; JSON was
  safer than Markdown. Anthropic (2025-11-26). T1.
- `claim_hc_handoff_openai_artifacts`: spec, plan, constraints and status files; plans and decision
  logs checked into the repo. OpenAI developer blog (undated) and OpenAI (2026-02-11). T1.
- `claim_hc_fresh_window_vs_compaction`: a brand-new window may beat compaction, because the model
  rediscovers state from the filesystem. Anthropic prompting guide only. T1.

## 2. Per family

### harness

**Supported.**
- Two or more vendors document each of the following:
  - The agent/workflow distinction: Anthropic and OpenAI.
  - The components: OpenAI, Google ADK and Anthropic.
  - The word "harness" for the layer around the model:
    - Anthropic: Claude Code docs.
    - OpenAI: the Agents API, and the Codex post.
    - Google: Gemini API managed agents.
  - The loop that ends when the model emits no tool calls: Anthropic, OpenAI (two sources) and
    Google ADK.
  - Stop conditions: Anthropic and OpenAI.
  - Loop limits in three SDKs.
  - Human intervention points: OpenAI and Anthropic.
  - Where conversation state lives: OpenAI and Google.
- METR is grounded in its paper, the Q4 2026 update and the time-horizons page, with intervals and
  caveats (C15).

**Agree.**
- Every vendor's loop ends when the model answers without a tool call.
- No vendor documented here caps the loop for you by default:
  - Claude Agent SDK: "No limit".
  - ADK LoopAgent: `max_iterations` defaults to None.
  - OpenAI Agents SDK: `max_turns` has a default that `None` disables, but the default value was not
    staged.

**Differ.**
- How a limit surfaces:
  - The Claude Agent SDK returns a result with an error subtype.
  - The OpenAI Agents SDK raises an exception.
  - ADK counts LLM calls in RunConfig.
- Only the Claude Agent SDK has a dollar budget, with documented overshoot.
- Codex keeps requests stateless (for ZDR), while OpenAI's Agents SDK documents server-managed state
  as one of four options.

**Only one vendor documents:**
- Permission modes and what a denied tool returns: Anthropic.
- Approvals as paused runs: OpenAI.
- Budget overshoot: Anthropic.

**Gaps a writer must not fill from memory.**
- **Agent = model + harness.** No page says this in those words. The vendors define "harness",
  ADK and OpenAI list the components, and METR runs "a model with a scaffold". The equation is the
  guide's synthesis and must be written as such.
- **Harness choice versus outcome.** There is no cross-vendor or independent measurement of how
  much the harness changes results. METR's scaffold remark is the only primary mention.
- **Not cached:**
  - Google's human-approval doc.
  - The OpenAI Agents SDK's default `max_turns` value.
- **Newest METR numbers** are on METR's own suites, with wide intervals.
- **Long single runs** are one team's experiment and one undated developer-blog experiment.

### context (including prompt caching)

**Supported.**
- Window contents: Anthropic and OpenAI.
- Context rot:
  - Two vendors: Anthropic docs and post; Google doc and post.
  - Two papers: Lost in the Middle and RULER.
  - Chroma's experiment.
- Query at the end: Anthropic and Google.
- Just-in-time loading: Anthropic, Google and Manus.
- Tool-definition cost: Anthropic and OpenAI.
- Caching, all from all three vendors' docs:
  - exact-prefix matching
  - stable content first
  - tool changes, volatile content and reasoning-setting changes as invalidators
  - append rather than edit
  - cached tokens still fill the window
  - compaction reduces cache reuse

**Agree.**
- All three vendors cache an exact prefix and advise stable content first.
- All three invalidate the cache on tool changes and on a mid-session change of reasoning setting.
- Anthropic and Google both say to place the query at the end.
- Anthropic and Google both say cached tokens still count toward the window.

**Differ.**
- **Opt-in versus default.** Anthropic opts in with `cache_control`; OpenAI and Google cache by
  default.
- **Lifetime.**
  - Anthropic: 5 min, refreshed on use, with a 1 h option.
  - OpenAI (GPT-5.6 and later): 30 min, with a 12 h option.
  - Google implicit caching: best effort, up to 24 h, with no guarantee.
- **Minimum length.**
  - Anthropic: model-specific; 512 tokens on one listed model.
  - OpenAI: 1,024 tokens.
  - Google: 4,096 tokens on Gemini 4 and 3.
- **Changing settings without rewriting the prefix.**
  - Anthropic (on listed models): an appended system message.
  - OpenAI (on supported models): an appended `configuration_update`.
  - Google: no equivalent was found in the cached pages.
- **Render order.**
  - Anthropic renders tools → system → messages.
  - Google serializes tools before system_instruction.
  - OpenAI's cached guide says only "entire rendered prefix" and gives no order.

**Only one vendor documents:**
- Subagent summary size: Anthropic.
- The n² attention explanation: Anthropic.
- The instruction file as a map: one OpenAI team.

**Gaps.**
- No independent (non-vendor, non-Manus) measurement of cache hit rates in agent loops.
- The vendor docs assert context rot without publishing curves for their current models.
- The measured evidence (two papers, Chroma) predates the current models.
- Anthropic's "up to 30 percent in tests" gives no method.
- Google's explicit caching (ADK context-cache config) was cached but not staged.

### compaction-memory

**Supported.**
- All three vendors document:
  - compaction
  - what each keeps or drops
  - token-threshold triggers
  - memory stores
- Tool-result clearing:
  - Anthropic's API and post.
  - Google's rule-based plugins.
  - Manus's restorable compression (its own practice).
- Lossiness: Anthropic and Manus.
- Hand-off artifacts: Anthropic (post and memory docs) and OpenAI (two posts).

**Differ.**
- **The summary.**
  - Anthropic's is readable; the default prompt is published and can be customized.
  - OpenAI's compaction item is encrypted and opaque.
  - ADK's is an LLM summary written back into the session as an event.
- **What survives.**
  - Anthropic drops every block before the compaction block.
  - OpenAI's compacted window may hold retained items.
  - ADK keeps `event_retention_size` raw events and also has a sliding-window mode.
- **Memory.**
  - Anthropic: client-side files the application runs.
  - OpenAI: a hosted memory store of notes with revisions, plus a history store.
  - ADK: a MemoryService filled from completed sessions.

**Only one vendor documents:**
- Tool-result clearing as an API feature, with its trigger and keep defaults: Anthropic.
- An automatic warning before clearing: Anthropic.
- "Start fresh rather than compact": Anthropic.
- JSON is less likely than Markdown to be overwritten: one Anthropic experiment.

**Gaps.**
- **What compaction loses.** There is no measured, cross-vendor evaluation; the vendors only warn.
- **Hand-off patterns.** The evidence is vendors' own experiments, with no controlled comparison.
- **Not cached:** the Kaggle "Sessions & Memory" whitepaper.

## 3. Leads not used

- **Kaggle whitepaper** "Context Engineering: Sessions & Memory": the page is a stub with no text.
  Not cached.
- **`anthropic.com/engineering/*` URLs**: these 308-redirect to `/research/`. The `/research/`
  copies (same posts) are cached and cited.
- **METR's 50-minute figure.** The arXiv abstract gives "around 50 minutes" for Claude 3.7 Sonnet,
  and the Q4 2026 update gives "around 1 hour (Sonnet 3.7)". The cached text has no interval for
  either point estimate, so both are left out under C15.
- **The OpenAI long-horizon blog's "~7 month doubling" of METR**: secondhand, and superseded by
  METR's own 3.61-month estimate.
- **Wave 1 claims:**
  - Re-grounded as hc claims:
    - `claim_metr_doubling` → `claim_hc_metr_q4_2026_doubling`
    - `claim_lost_in_the_middle` and `claim_ruler_effective_context` → `claim_hc_lost_in_the_middle`
      and `claim_hc_ruler`
    - `claim_pas_prompt_cache_conditions` → `claim_hc_cache_defaults_dated`
  - `claim_lae_prompt_cache_latency`: only in part (prefix reuse, in `claim_hc_cache_exact_prefix`);
    latency itself was not staged.
  - `claim_lae_orchestrator_workers_moved` is multi-agent scope (another cluster) and was not
    re-staged.
- **Cached but not cited**, most of them overlapping a page already cited:
  - Anthropic compaction variants: `compaction-keep-recent-turns.md` and `compaction-on-demand.md`.
    The threshold page covers the mechanism. Use these if Ch 3 shows the variants.
  - Anthropic `tool-use-with-prompt-caching.md` and `how-tool-use-works.md`: overlap the
    prompt-caching and agent-loop pages.
  - OpenAI `conversation-state.md`, `agents/results.md`, `agents.md`, and the agents-python
    `sessions/` page: overlap `running-agents.md`.
  - OpenAI blog `skills-shell-tips.md` and `rethinking-skills-and-prompts-for-gpt-6-astra.md`: out of
    scope (skills and tools, model-specific).
  - Google:
    - `interactions-overview.md` and ADK `context/index.md`: overview pages.
    - ADK `sessions/state/index.md`: state prefixes, too fine for these chapters.
    - ADK `context/caching/index.md`: explicit-cache config, a candidate for Ch 2.
  - The arXiv HTML pages for 2307.03172 and 2404.06654: the abstract pages carry the claims.

## 4. Scope warnings

- **METR (C15).**
  - Every horizon carries its 95% interval and METR's model names.
  - Horizons are measured on METR's suites: mostly SWE, ML and cyber, "self-contained and
    well-specified".
  - A horizon is task difficulty in human time, not agent run time. Never set the 25-hour Codex run
    beside a METR horizon as if they were the same quantity.
  - The time-horizons page is "no longer actively updated" and says results above 16 h are
    unreliable "with our current task suite". The Q4 2026 update pools TH1.1 and TH2. Quote each
    source with its own scope.
  - METR worries that containerized evals overstate real-world capability.
- **OpenAI "Harness engineering" (2026-02-11):** one team, a five-month internal experiment, and
  "should not be assumed to generalize".
- **OpenAI long-horizon blog:** undated (accessed 2026-12-07), and "an experiment, not a production
  rollout".
- **Anthropic harness post (2025-11-26):** internal experiments, in a demo "optimized for full-stack
  web app development". The JSON-versus-Markdown point is an observation from that work.
- **Chroma:** a vendor's own report, on a filtered LongMemEval_s subset. The 18 models it tested are
  now old.
- **Manus:** its own practice only. 100:1 is Manus's average.
- **Anthropic's figures:** "up to 30 percent" is from unspecified tests. The n² account is an
  explanation, not a measurement.
- **Defaults and status are dated:**
  - Compaction trigger: 150,000 tokens (minimum 50,000).
  - Clearing: trigger at 100,000 tokens, keep 3.
  - Cache lifetimes and minimums.
  - Context editing is "in beta".
  - Gemini managed agents are in "Public Preview".
- **Model-scoped features:** Anthropic's appended system message works on the models its docs
  list; OpenAI's `configuration_update` works on supported models.
- **Codex statefulness:** "does not use it today" holds as of 2026-01-23.
- **"Agent = model + harness"** is the guide's synthesis, not a vendor's sentence (see §2).

## 5. Dated names

**Names used in the claims:**

- **Companies and organizations:** Anthropic, OpenAI, Google, Manus, Chroma, METR.
- **Models:**
  - GPT-6 Astra, GPT-5.6, GPT-4.1
  - Opus 5.5, Claude 4, Claude Fable 5.2
  - Gemini 4, Gemini 3, Gemini 2.5
  - Qwen3
- **Products and frameworks:**
  - Anthropic: Claude Code, Claude Agent SDK, Messages API, the memory tool, context editing
  - OpenAI: Codex, OpenAI Agents SDK, Agents API, Responses API
  - Google: Gemini API managed agents, ADK (Agent Development Kit) with LoopAgent, RunConfig and
    MemoryService
  - MCP
- **File and parameter names that are product surface:** `CLAUDE.md`, `AGENTS.md`,
  `claude-progress.txt`, `cache_control`, `previous_interaction_id`, `configuration_update`,
  `max_turns`, `max_budget_usd`, `event_retention_size`, `token_threshold`.
- **Benchmarks and papers (durable as paper names):** RULER, LongMemEval_s, Lost in the Middle.

**Already in `dated_names.tsv`:** Anthropic, OpenAI, Google, Claude, GPT-n, Gemini, Opus, Sonnet,
Fable, Qwen and Codex.

**Suggested new rows:**

| id | pattern | kind |
|---|---|---|
| `manus` | `\bManus\b` | company |
| `chroma` | `\bChroma\b` | company |
| `metr` | `\bMETR\b` | company |
| `agent-frameworks` | `\bADK\b\|\bAgent Development Kit\b\|\bAgents? SDK\b` | product |
| `vendor-apis` | `\bResponses API\b\|\bAgents API\b\|\bInteractions API\b\|\bMessages API\b` | product |
| `instruction-files` | `\bCLAUDE\.md\b\|\bAGENTS\.md\b` | product |

Before adding the `METR` row, run `check_dated_names.py` over the whole repository: Wave 1 chapters
may name METR outside a callout. MCP is a protocol and may count as durable open infrastructure; the
integrator decides.

## 6. Durable statements

1. An agent is a loop in which the model picks the next action, the surrounding code runs the
   tools and returns their results, and the run ends when the model answers without a tool call
   or a limit stops it.
   (`claim_hc_agent_loop`, `claim_hc_harness_defined`, `claim_hc_stop_conditions`,
   `claim_hc_loop_limits_sdks`)
2. Turn, call and spend limits must be set on purpose, because the frameworks documented here
   default to none or leave termination to you, and a limit checked between steps can be overshot.
   (`claim_hc_loop_limits_sdks`, `claim_hc_stop_conditions`)
3. Everything the agent reads and writes competes for one window, and quality degrades gradually
   as it fills, worst for material in the middle.
   (`claim_hc_context_window_contents`, `claim_hc_context_rot_vendors`,
   `claim_hc_lost_in_the_middle`, `claim_hc_ruler`, `claim_hc_chroma_context_rot`,
   `claim_hc_attention_budget_explanation`)
4. Keep references in context and load content through tools when it is needed; send sub-tasks
   out and take back only their summaries.
   (`claim_hc_just_in_time_context`, `claim_hc_tool_definitions_cost_context`,
   `claim_hc_subagent_returns_summary`, `claim_hc_instruction_file_as_map`)
5. A prompt cache matches only an exact prefix, so order every request from stable to volatile
   and append new content instead of editing earlier content.
   (`claim_hc_cache_exact_prefix`, `claim_hc_cache_static_first`, `claim_hc_cache_render_order`,
   `claim_hc_cache_append_not_edit`)
6. Any change to the rendered prefix costs the cache from that point on: a new tool list or tool
   order, a timestamp, a changed reasoning setting, or reordered JSON keys.
   (`claim_hc_cache_tool_changes`, `claim_hc_cache_volatile_content`,
   `claim_hc_cache_reasoning_setting`)
7. Caching cuts cost and reprocessing but not window space, and shrinking the context trades cache
   hits for fewer tokens, so judge it by total cost.
   (`claim_hc_cache_saves_cost_not_context`, `claim_hc_compaction_vs_cache`)
8. Compaction is a lossy summary, so rules that must persist belong in a file outside the
   conversation and not only in its early turns.
   (`claim_hc_compaction_defined`, `claim_hc_compaction_kept_dropped`,
   `claim_hc_compaction_summary_contents`, `claim_hc_compaction_is_lossy`)
9. The lightest way to shrink context is to drop old tool results while keeping a reference that
   lets the agent fetch them again.
   (`claim_hc_tool_result_clearing`, `claim_hc_just_in_time_context`)
10. A long task survives session boundaries through artifacts that the next session reads: a
    progress log, a list of features with their test status, a plan, and version-control history.
    (`claim_hc_sessions_start_empty`, `claim_hc_memory_stores`, `claim_hc_structured_note_taking`,
    `claim_hc_handoff_initializer_pattern`, `claim_hc_handoff_failure_modes`,
    `claim_hc_handoff_openai_artifacts`)

## 7. `--check` output

Command:

```
python3 scripts/research/build_ledger.py docs/research/agent_engineering --check docs/research/agent_engineering/staging/hc_claims.yml --extra-manifest docs/research/agent_engineering/staging/hc_cache_manifest.yml --content-root src/content
```

The run exited 0. Its whole output is one line:

```
check: 53 claims, 268 evidence entries, 268 anchored links in hc_claims.yml
```

The known-false phrases also found no match. That check ran `scripts/freshness/known_false.py` over
a copy of `hc_claims.yml` placed under a scratch content root, and reported "0 match(es) of 77
phrases".

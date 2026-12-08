# Packet A: The agent and its harness (Ch 0–1)

Read `COMMON.md` first; it binds you. Your files, and only these:
- `src/content/agent-engineering/00-why-agent-engineering.mdx` and `src/data/agents_why_agent_engineering_demo.json`
- `src/content/agent-engineering/01-harness-anatomy.mdx`

The sections below are the integrator's plan for each chapter. The section ideas are a starting
point: change a heading or an example if the chapter teaches better, but keep the scope, the
boundaries, the weighted dimension and the handoff. Say in your report what you changed and why.

## Ch 0 `why-agent-engineering` (weighted: Trade-off Awareness)

- **Opener.** A team swaps in a stronger model, expecting its support agent's failure rate to fall.
  It barely moves: the failures were a loop with no stop condition, a tool that returned a whole
  database table, and a refund tool that ran without confirmation. Predict: which change would have
  moved the failure rate more, the model or the code around it?
- **Sections.**
  - What an agent is, and what a workflow is (anchor `what-an-agent-is`); vendors' definitions in
    callouts, at least two.
  - When an agent is the wrong tool: fixed steps belong in a workflow (anchor `agent-or-workflow`).
  - The harness decides reliability: the guide's own framing (canon ruling 1), the harness's parts
    named, each part a place where agents fail (anchor `harness-decides`).
  - Reading the long-horizon trend: what a time horizon measures, its success threshold, its
    interval, its task suite, and why it is not a forecast (anchor `long-horizon-trend`); METR's
    numbers only in callouts, with intervals and caveats (ruling 8, CORRECTIONS C15).
  - The guide's map: which chapter answers which failure (anchor `guide-map`).
- **Demo.** Authored quiz `src/data/agents_why_agent_engineering_demo.json`: agent or workflow, and
  which part of the harness a described failure belongs to.
- **Stretch.** Hand off to Ch 1: the parts of a harness, one by one.

## Ch 1 `harness-anatomy` (weighted: Technical Correctness)

- **Opener.** An agent run never ends on its own: the model keeps calling a search tool with
  slightly different queries. The only limit is 200 steps, and nobody set a token or cost budget.
  Predict which stop condition would have ended it first, and what the run should return when it
  stops.
- **Sections.**
  - The loop and its parts: model call, tool executor, state, context assembly, the trace (anchor
    `loop-and-parts`); vendors' descriptions of the loop in callouts.
  - Stop conditions: finish, step budget, token or cost budget, loop detection, wall-clock; what
    each returns, and why partial progress must be returned, not dropped (anchor
    `stop-conditions`).
  - Budgets as design parameters, not afterthoughts (anchor `budgets`); vendor SDK parameters only
    in callouts.
  - Permission modes in outline: allow, ask, deny; link Ch 10 for depth (anchor `permission-modes`).
  - The trace as the debugging surface: what to record per step, including context size (anchor
    `the-trace`); link Production AI Systems Ch 5.
- **Demo.** Computed: `src/data/harness_demo.json` in `AgentTraceExplorer` (see § Demo). Show
  `run_harness` from `companion/src/mini_harness/harness.py` as Python where it carries load.
- **companion_modules:** `[mini_harness, mini_agent]`.
- **Stretch.** Hand off to Ch 2: what goes into each model call.

**The computed demo.** Island `AgentTraceExplorer`, data `src/data/harness_demo.json`, generator `harness_demo()` in `scripts/build_demo_data.py`. Its `note`, verbatim:

> Every trace is real mini_harness.run_harness output over the scenarios world: scripted policies (deterministic stand-ins for the model), the permission gate (reads allowed by rule; writes default to ask; scenarios.refund_reviewer is a scripted reviewer), and the stop conditions. Before each call the harness measures the context with the package's token proxy; spend is each call's input plus its output, cumulative. Authored: the world, the policies, the reviewer and the predict and lesson text.

What it shows: One run per ending: finish (3 steps, 1,234 tokens spent); step budget (stops at 4 steps with 2 of 3 orders checked); token budget (stops at 2,490 spent, because the next call would reach 2,992 of 2,500); loop detected (aborted at step 3); a gated write (the gate asks, a scripted reviewer approves, the refund runs). The budgets were chosen so that each stop condition fires. Say only what the `note` and the code allow. Token counts are `mini_harness.tokens.count_tokens`, a declared proxy: compare numbers within the demo, never quote them as any model's counts or costs. Every policy and reviewer is scripted. Read the generator and the modules it calls before you describe a number.

## Evidence granted

You may cite these claims and no others. Each line is the claim id and the start of its
`text`; read the full `text` and its evidence in `docs/research/agent_engineering/claims.yml` before
you use it, and say no more than the full text says. Read the cluster reports
(`docs/research/agent_engineering/staging/*_report.md`) for the gaps and scope warnings.

### Home claims (17): their callouts live in your chapters

- `claim_hc_agent_vs_workflow` (harness): Anthropic's engineering post 'Building effective agents' (2024-12-19) separates workflows, where LLMs and tools are orchestrated through predefined code paths, from …
- `claim_hc_agent_core_components` (harness): OpenAI's practical guide names three core components of an agent: the model, tools, and instructions (explicit guidelines and guardrails). Google's ADK docs (accessed …
- `claim_hc_harness_defined` (harness): Three vendors call the code around the model the harness. Claude Code's docs (accessed 2026-12-07) say Claude Code is the layer around the model that provides the tools …
- `claim_hc_agent_loop` (harness): Vendors describe the same loop: call the model, execute any tool calls it requests and feed the results back, and stop when the model responds without tool calls. The …
- `claim_hc_stop_conditions` (harness): Anthropic's 'Building effective agents' says an agent's task often ends on completion but that it is common to add stopping conditions such as a maximum number of …
- `claim_hc_loop_limits_sdks` (harness): Agent SDKs expose loop limits as settings (docs accessed 2026-12-07). In the Claude Agent SDK, max turns and max budget both default to no limit, and reaching either …
- `claim_hc_permissions_denied_tool` (harness): In one vendor's docs (Claude Agent SDK, accessed 2026-12-07), the caller can auto-approve tools, block tools and set a permission mode; a denied tool call returns to the …
- `claim_hc_guardrails_and_approvals` (harness): OpenAI's Agents SDK docs (accessed 2026-12-07) separate guardrails, which validate input, output or tool behavior automatically, from human review, which pauses the run …
- `claim_hc_human_intervention_triggers` (harness): OpenAI's practical guide names two triggers for handing control to a human: exceeding failure thresholds (limits on retries or actions) and high-risk actions that are …
- `claim_hc_simplest_and_compounding_errors` (harness): Anthropic's 'Building effective agents' (2024-12-19) recommends the simplest solution that works, possibly no agentic system at all, because agentic systems often trade …
- `claim_hc_conversation_state` (harness context): Where conversation state lives is a harness choice. OpenAI's Agents SDK docs list four common ways to carry state into the next turn and warn that mixing local replay …
- `claim_hc_sessions_start_empty` (harness compaction-memory): Claude Code's docs say each new session starts with a fresh context window, without the conversation history of previous sessions; Anthropic's post 'Effective harnesses …
- `claim_hc_metr_2025_paper` (harness): METR's paper 'Measuring AI Ability to Complete Long Tasks' (arXiv 2503.14499, submitted 2025-03-18) defines the 50%-task-completion time horizon as the time humans …
- `claim_hc_metr_q4_2026_doubling` (harness): METR's capability update of 2026-11-20 finds, across its TH1.1 and TH2 task suites, time horizons doubling roughly every 3.61 months (95% CI 2.08-4.94). In its pooled …
- `claim_hc_metr_saturation_and_caveats` (harness): METR's 2026-11-20 update says that within a year of the metric's first release, models had saturated its TH1.1 suite, which includes tasks up to 30 hours; METR is …
- `claim_hc_metr_what_horizon_means` (harness): METR's time-horizons page (accessed 2026-12-07) says a time horizon is a measure of a task's difficulty, not the time an AI spends on it; its tasks are mainly software …
- `claim_hc_long_single_runs_reported` (harness): OpenAI reports long single agent runs in scoped settings. One OpenAI team, in a five-month internal experiment (post of 2026-02-11), regularly sees single Codex runs …

### Shared claims (5): their home is another chapter

Use one of these only to support a durable sentence (cite it in `sources:`), or a short
callout if your chapter needs the specific fact for its own point. The full quote lives in the
home chapter named; link there instead of re-teaching.

- `claim_ma_cc_loop_harness` (home Ch 8): Claude Code's docs (accessed 2026-12-07) describe its agentic loop as three phases, gather context, take action and verify results, in which each tool result feeds back …
- `claim_ma_codex_loop` (home Ch 8): OpenAI's post on the Codex agent loop (January 23, 2026) says each inference either produces a final response or requests a tool call, which the agent executes and …
- `claim_ma_instructions_not_enforced` (home Ch 8): Claude Code's docs (accessed 2026-12-07) say CLAUDE.md files are context, not enforced configuration; they recommend under 200 lines per file because longer files …
- `claim_ma_harness_engineering_experiment` (home Ch 8): OpenAI's harness-engineering post (February 11, 2026) reports one internal team's experiment over five months building an internal beta product with 0 lines of manually …
- `claim_ma_harness_engineering_map` (home Ch 8): The same post reports that the team tried a “one big AGENTS.md” approach, which failed in predictable ways, and that instead a short AGENTS.md of roughly 100 lines …

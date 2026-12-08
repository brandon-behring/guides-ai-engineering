# Researcher `ma`: report (Wave 3, agent_engineering)

Families: `multi-agent` (chapter 7) and `coding-agents` (chapter 8). This cluster staged 60 claims
with 296 evidence entries, quoted from 49 of the 57 pages cached in `ma_cache_manifest.yml`. All
pages were read on 2026-12-07. `--check` exits 0.

Tiers: T1 means the vendor's own docs or engineering blog, a specification, a standards body's own
page or a primary paper. T2 means secondary. Every claim below is T1 except where noted.

## 1. Claims staged

### Multi-agent: measured costs and gains (Anthropic, Cognition, papers)

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_ma_research_system_internal_eval | Opus 4 lead with Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on Anthropic's internal research eval; best on breadth-first queries | Anthropic, multi-agent research system, 2025-06-13 | T1 |
| claim_ma_research_system_token_variance | On BrowseComp, three factors explain 95% of variance; token usage alone explains 80% | same | T1 |
| claim_ma_research_system_token_cost | In Anthropic's data, agents use about 4× the tokens of chat and multi-agent systems about 15× | same | T1 |
| claim_ma_research_system_poor_fit | Shared-context or dependency-heavy domains are a poor fit; coding has fewer parallel subtasks than research | same | T1 |
| claim_ma_subagent_compression | Subagents act as compression: they explore at length and return 1,000–2,000-token summaries | Anthropic, 2025-06-13 and context-engineering post 2025-09-29 | T1 |
| claim_ma_delegation_and_effort | A delegation needs an objective, an output format, tools and boundaries; effort-scaling rules sit in the prompt; early versions spawned 50 subagents | Anthropic, 2025-06-13 | T1 |
| claim_ma_research_system_parallel_sync | Running 3–5 subagents in parallel cut research time by up to 90%; synchronous execution is a bottleneck | same | T1 |
| claim_ma_artifacts_by_reference | Subagents store outputs externally and pass back lightweight references | same | T1 |
| claim_ma_when_multi_agent_helps | Three situations where multiple agents win; outside them coordination costs exceed the benefits | Claude blog, 2026-01-23 | T1 |
| claim_ma_token_overhead_3_10x | Multi-agent uses 3–10× the tokens of single-agent in Anthropic's testing; it is often slower; the gain is thoroughness | same | T1 |
| claim_ma_context_isolation_when | Isolation pays off when a subtask produces more than 1000 tokens that are mostly irrelevant | same | T1 |
| claim_ma_context_centric_decomposition | Split work by context, not by role; a role-split experiment spent more tokens on coordination than on work | same | T1 |
| claim_ma_coordination_patterns | Five patterns; start simple; a verifier is only as good as its criteria; orchestrator bottleneck; termination conditions | Claude blog, 2026-04-10 | T1 |
| claim_ma_cognition_2025_against | Share full traces; actions carry implicit decisions; use a single-threaded agent; 2025 collaboration is fragile | Cognition, 2025-06-12 | T1 |
| claim_ma_cognition_2026_revision | Swarms still fail; single-threaded writes with read-only helper agents work; map-reduce-and-manage | Cognition, 2026-04-22 | T1 |
| claim_ma_cognition_clean_reviewer | Review agent: 2 bugs per PR, about 58% severe; a reviewer with clean context works best | Cognition, 2026-04-22 (vendor product figure) | T1 |
| claim_ma_mast_taxonomy | 1642 traces, 7 frameworks, 14 failure modes in 3 categories; gains over single-agent often minimal | MAST, arXiv 2503.13657 | T1 |
| claim_ma_mast_verification_design | Failures come from system design; verifiers are superficial; adding objective verification gave +15.6% (ChatDev, ProgramDev) | same | T1 |
| claim_ma_scaling_agent_systems | 260 controlled configurations; −70.0% to +80.8% relative to a single agent, depending on the task | Kim et al., arXiv 2512.08296 v3, 2026-04-08 | T1 |
| claim_ma_scaling_patterns | Diminishing returns over strong single agents; tool-heavy overhead; error propagation without central verification; R²=0.373; 87% held-out | same | T1 |

### Multi-agent: frameworks and coding agents' sub-agents

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_ma_openai_sdk_handoffs_vs_tools | Agents as tools versus handoffs; handoffs carry history, tool-agents do not inherit state; code orchestration is more predictable | OpenAI Agents SDK docs, accessed 2026-12-07 | T1 |
| claim_ma_openai_guide_single_first | Maximize a single agent first; tool overload depends on overlap; manager edges are tool calls, decentralized edges are handoffs | OpenAI practical guide PDF, undated | T1 |
| claim_ma_adk_delegation | Coordinator delegates by LLM-driven delegation or AgentTool; task mode and single-turn mode | Google ADK docs, accessed 2026-12-07 | T1 |
| claim_ma_cc_subagent_isolation | A fresh, isolated context; a delegation message; only a summary comes back | Claude Code docs, accessed 2026-12-07 | T1 |
| claim_ma_cc_when_not_subagent | Context and token costs; stay in the main thread for shared phases or when latency matters | same | T1 |
| claim_ma_cc_fork_and_nesting | A fork inherits the conversation and reuses the cache, so it costs less; nesting goes up to three layers | same | T1 |
| claim_ma_cc_agent_teams | Agent teams are experimental and off by default; overhead; same-file edits overwrite | same | T1 |
| claim_ma_codex_subagents | More tokens; parallel reads are fine, parallel writes risky; return summaries; sandbox inherited; approval failures go back to the parent | Codex docs, accessed 2026-12-07 | T1 |
| claim_ma_gemini_subagents | Independent context loop; exposed as a tool; remote subagents over A2A | Gemini CLI docs, accessed 2026-12-07 | T1 |

### Multi-agent: A2A

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_ma_a2a_version | The spec page lists 1.0.0 as the latest released version; there is a v0.3.0→v1.0 change document; GitHub has a 1.0.1 release dated 2026-05-26 | a2a-protocol.org, accessed 2026-12-07; GitHub releases | T1 |
| claim_ma_a2a_opaque_agents | An open standard for opaque agents; async-first | A2A spec | T1 |
| claim_ma_a2a_agent_card | An Agent Card is required; it sits at a well-known URI and can carry a JWS signature | A2A spec; what's new in v1 | T1 |
| claim_ma_a2a_task_lifecycle | A stateful Task with interrupted and terminal states | A2A spec | T1 |
| claim_ma_a2a_bindings | JSON-RPC, gRPC and HTTP/REST bindings with identical functionality; streaming; push webhooks | A2A spec | T1 |
| claim_ma_a2a_vs_mcp | A2A connects agents to agents, MCP connects an agent to its tools | A2A docs; A2A blog, 2026-08-27 | T1 (one side's framing) |
| claim_ma_a2a_governance | Launched as a Linux Foundation project 2025-06-23; AAIF Growth Stage project 2026-08-27 | Linux Foundation press release; A2A blog | T1 |

### Coding agents

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_ma_cc_loop_harness | Gather context, act, verify; the harness supplies the tools and manages context | Claude Code docs, accessed 2026-12-07 | T1 |
| claim_ma_codex_loop | Inference, tool call, append, repeat; exact-prefix prompts for cache hits; compaction past a threshold | OpenAI, Codex agent loop, 2026-01-23 | T1 |
| claim_ma_codex_sandbox_approvals | The sandbox and the approval policy are separate; CLI/IDE defaults to no network and workspace writes; MCP tools are not sandboxed by Codex | Codex docs, accessed 2026-12-07; OpenAI post, 2026-01-23 | T1 |
| claim_ma_codex_cloud_two_phase | Codex Cloud (Legacy): a networked setup phase, then an offline agent phase; secrets removed before the agent phase | Codex docs, accessed 2026-12-07 | T1 |
| claim_ma_cc_sandbox | An OS-enforced shell sandbox, off by default; workspace writes; broad reads including credential files; a proxy allowlist that starts empty; file tools, MCP and hooks run outside it | Claude Code docs, accessed 2026-12-07 | T1 |
| claim_ma_cc_permission_modes | Auto, manual, accept-edits and plan modes; checkpoints cover only file changes, and remote actions cannot be checkpointed | same | T1 |
| claim_ma_gemini_sandbox_policy | Sandbox enabled by flag, environment variable or setting; policy engine of allow, deny and ask_user; plan, default and yolo modes | Gemini CLI docs, accessed 2026-12-07 | T1 |
| claim_ma_instruction_files_three_agents | Codex concatenates AGENTS.md (32 KiB cap); Claude Code falls back to AGENTS.md; Gemini sends GEMINI.md with every prompt and loads more just in time | Codex, Claude Code and Gemini CLI docs, accessed 2026-12-07 | T1 |
| claim_ma_instructions_not_enforced | CLAUDE.md is context, not enforcement; keep it under 200 lines; use hooks, deny rules or managed settings for hard rules | Claude Code docs, accessed 2026-12-07 | T1 |
| claim_ma_check_to_run | Give the agent a pass/fail check and the command that runs it; define what "done" means | Claude Code and Codex best practices, accessed 2026-12-07 | T1 |
| claim_ma_repo_setup_guidance | Write only what the agent cannot discover; keep it short; many quality issues are setup issues; tight permissions by default | same | T1 |
| claim_ma_agents_md_format | A README for agents; the nearest file wins; checks are run; stewarded by AAIF; "60k" projects | agents.md, accessed 2026-12-07 | T1 |
| claim_ma_harness_engineering_experiment | One team, five months, 0 manually written lines, about 1,500 PRs, three engineers; "should not be assumed to generalize" | OpenAI, harness engineering, 2026-02-11 | T1 |
| claim_ma_harness_engineering_map | One big AGENTS.md failed; a 100-line map pointing into docs/; per-worktree app; lint messages that say how to fix | same | T1 |
| claim_ma_sweagent_aci | Agent-computer interface principles; a linter in the edit command; +10.7 points over a shell-only baseline on 300 SWE-bench Lite instances | SWE-agent, arXiv 2405.15793 | T1 |
| claim_ma_swebench_grading | Hidden tests; the issue and the pre-fix repository; the agent passes only if all tests pass | OpenAI, 2026-02-23 | T1 |
| claim_ma_swebv_stopped_reporting | Contaminated; gold patches reproduced; OpenAI stopped reporting Verified and recommends SWE-bench Pro | same | T1 |
| claim_ma_swebv_audit | A 27.6% audited subset; at least 59.4% flawed; 35.5% narrow tests, 18.8% wide | same | T1 |
| claim_ma_swebench_pro | 1,865 problems from 41 repositories; public, held-out and commercial sets; long-horizon tasks | arXiv 2509.16941 | T1 |
| claim_ma_swebench_pro_v2_harness | 480 of 731 tasks repaired or retired; hardened protocol; up to 99.4% on 642 tasks | arXiv 2610.24206 v2, 2026-11-11 | T1 |
| claim_ma_swebench_git_leak | `git log --all` leaked future fixes on Verified; V2 hardening prevents this | SWE-bench issue #465, 2025-09-03 (T2), paired with V2 (T1) | T2+T1 |
| claim_ma_terminal_bench_2 | 89 terminal tasks with tests; frontier scores below 65% at publication | arXiv 2601.11868, 2026-01-17 | T1 |
| claim_ma_metr_rct_2025 | 16 developers, 246 tasks: AI made completion take 19% longer; developers had forecast 24% faster | METR, arXiv 2507.09089 | T1 |
| claim_ma_metr_2026_update | Follow-up gives an "unreliable signal": selection effects; −18% and −4% with intervals; original result +2% to +39% | METR, 2026-02-24 | T1 |

## 2. Per family

### `multi-agent`

**What the evidence supports**

- **When multi-agent helps.** Every source that measures it, or speaks from building such systems,
  says the answer depends on the task.
  - Anthropic names three situations where multiple agents win: context pollution, parallelizable
    work, and specialization. It says breadth-first research is the strong case and coding the
    weak one (`research_system_poor_fit`, `when_multi_agent_helps`).
  - Kim et al. are the only controlled, cross-architecture measurement found: +80.8% on
    decomposable financial reasoning, −70.0% on sequential planning
    (`scaling_agent_systems`, `scaling_patterns`).
  - MAST says the gains over single-agent systems and best-of-N "often remain minimal"
    (`mast_taxonomy`).
  - OpenAI's guide says to maximize a single agent first (`openai_guide_single_first`).
  - The two vendors (Anthropic, OpenAI), Cognition and both papers agree on the direction: try a
    single agent first.
- **What it costs.** Two vendors agree on the direction; one vendor gives the numbers.
  - Anthropic gives two multiples on different baselines. About 15× chat tokens comes "in our
    data" (`research_system_token_cost`). 3–10× single-agent tokens comes "in our testing"
    (`token_overhead_3_10x`).
  - Codex's docs say only "more tokens than comparable single-agent runs" (`codex_subagents`).
  - Claude Code says agent teams use "significantly more tokens" (`cc_agent_teams`).
  - Anthropic also says multi-agent systems are often slower overall, and that the gain is
    thoroughness. This cuts against "parallel means faster", and only one vendor states it.
- **What isolation buys the parent.**
  - Three coding agents document the same mechanism, each in its own docs: the subagent runs in
    its own context and returns a summary. These are Claude Code (`cc_subagent_isolation`),
    Codex (`codex_subagents`, "return summaries") and Gemini CLI (`gemini_subagents`, "saves
    tokens in your main conversation history").
  - Anthropic supplies the only figures. A summary is often 1,000–2,000 tokens after tens of
    thousands spent exploring (`subagent_compression`). Isolation pays when a subtask yields more
    than 1000 tokens that are mostly irrelevant (`context_isolation_when`).
  - Cognition (2025) describes the same benefit for question-answering subagents
    (`cognition_2025_against`).
- **Where vendors differ.**
  - On whether the receiving agent sees history: OpenAI's handoffs pass the conversation history
    by default, while its agents-as-tools do not inherit it (`openai_sdk_handoffs_vs_tools`).
  - Only Claude Code documents a fork, a subagent that inherits the whole conversation and reuses
    the cache (`cc_fork_and_nesting`).
  - Only Codex documents that subagents inherit the sandbox policy, and that an approval they
    cannot surface fails back to the parent.
- **The arguments against.** Cognition's 2025 post makes the case. Its 2026 follow-up narrows it
  rather than retracting it: swarms of parallel writers still fail, while single-threaded writes
  with read-only helper agents work.
  - Two vendors' coding-agent docs say the same about writes: Codex says to be careful with
    write-heavy parallel work, and Claude Code says two teammates editing the same file leads to
    overwrites.
  - Anthropic's own posts concede two points: teams spent months on multi-agent architectures that
    better prompting matched, and a role-split coding experiment spent more tokens on coordination
    than on work.
  - MAST supplies the primary-paper taxonomy: system design, inter-agent misalignment and task
    verification.
- **Orchestration patterns.**
  - Anthropic names five: generator-verifier, orchestrator-subagent, agent teams, message bus and
    shared state.
  - OpenAI names two: manager (agents as tools) and decentralized (handoffs).
  - Google ADK documents two delegation mechanisms: LLM-driven delegation and AgentTool.
  - Kim et al. use their own taxonomy: independent, centralized, decentralized and hybrid.
  - The three vendors agree on one split: the parent either calls a specialist as a tool, or hands
    control to it.
- **Verification.**
  - MAST finds verifiers that check only surface features, and a +15.6% gain from adding
    objective-level verification, as a maximum, in one framework on one task set.
  - Kim et al. find that architectures without centralized verification propagate errors.
  - Anthropic says a verifier is only as good as its criteria.
  - Cognition reports that a reviewer with clean context works best.
  - These are independent sources and they agree.
- **A2A**, from the specification read on 2026-12-07:
  - The spec page names **1.0.0** as the "Latest Released Version".
  - The parts: Agent Card (required, at a well-known URI, with a JWS signature), stateful Task
    with a lifecycle (interrupted states and four terminal states), three protocol bindings with
    identical functionality, streaming and push notifications, and opaque execution.
  - Governance: launched as a Linux Foundation project on 2025-06-23, and accepted as an AAIF
    Growth Stage project per A2A's blog of 2026-08-27.
  - Gemini CLI is the one coding agent in this cluster that documents connecting to remote A2A
    subagents.

**What the evidence does not support**

- No cost figure for multi-agent from anyone but the vendor that builds it. Kim et al. report
  performance, not token cost, in the abstract staged here.
- No measurement of how much a parent's task success improves because of isolation, as opposed to
  the size of the returned summary.
- No figure for how often agent teams, or Codex parallel subagents, conflict in practice.
- A2A adoption in production. The A2A blog says "backed by over 150 organizations"; this was found
  and not staged, because it is a self-reported count that will change.
- How A2A relates to MCP in MCP's own documents. The staged framing comes from A2A's side only.
- The A2A 1.0.0 release date. The GitHub releases page shows "12 Mar" without a year. Not staged.
- Whether Codex or Claude Code speak A2A. Only Gemini CLI documents it.

### `coding-agents`

**What the evidence supports**

- **The loop.** Two vendors describe it, each from its own docs.
  - Claude Code: gather context, take action, verify results. Each tool result feeds the next
    decision. The harness provides the tools and manages the context (`cc_loop_harness`).
  - Codex: inference, then a tool call whose output is appended, repeated until no tool calls
    remain. Prompts keep an exact prefix so that cache hits make sampling linear. Compaction runs
    past a threshold (`codex_loop`).
  - SWE-agent supplies the primary paper on interface design: simple actions, concise feedback,
    and guardrails such as a linter in the edit command, worth +10.7 points in its ablation on
    SWE-bench Lite (`sweagent_aci`).
- **Sandbox and approvals.** Three vendors agree on the structure: a technical sandbox, and a
  separate policy for when to ask.
  - Codex states the split outright (`codex_sandbox_approvals`).
  - Claude Code splits it into the sandbox and permission modes (`cc_sandbox`,
    `cc_permission_modes`).
  - Gemini CLI splits it into the sandbox and its policy engine (`gemini_sandbox_policy`).
  - Two vendors agree that a shell sandbox leaves other tools outside it. Codex says MCP tools are
    not sandboxed by Codex. Claude Code says file tools, MCP servers and hooks run outside its
    sandbox.
  - The vendors differ on defaults:

    | Agent | Sandbox default | What its docs say |
    |---|---|---|
    | Claude Code | Off | Allows broad reads, including credential files, when on |
    | Codex CLI / IDE | No network; writes limited to the workspace | |
    | Gemini CLI | Not stated | Enabled by flag, environment variable or setting |

  - Codex Cloud (Legacy) adds a two-phase runtime: a networked setup phase, then an offline agent
    phase with secrets removed.
- **Repository instructions.** Three vendors load instruction files into context.
  - Codex concatenates them from the root down, so the closer file wins, with a 32 KiB default cap.
  - Claude Code reads AGENTS.md when no CLAUDE.md exists.
  - Gemini CLI sends its files with every prompt, loads more just in time, and can be configured
    to read AGENTS.md.
  - The AGENTS.md site agrees that the nearest file wins.
  - Only Claude Code states outright that instruction files "aren't enforced configuration" and
    points to hooks, deny rules or managed settings for hard rules.
  - On length, Claude Code and Codex agree: keep the file short and limited to what the agent
    cannot discover.
  - One OpenAI team reports that a large AGENTS.md failed and a 100-line map worked
    (`harness_engineering_map`).
- **Tests and fast feedback.** The sources agree: give the agent a check it can run.
  - Claude Code: something that comes back pass or fail, with its command in CLAUDE.md.
  - Codex: build, test and lint commands, plus what "done" means.
  - The AGENTS.md site says agents run the listed checks.
  - The OpenAI team wrote lint error messages that tell the agent how to fix the error, and made
    the app bootable per worktree.
  - SWE-agent's linter in the edit command is the primary-paper version.
- **Benchmarks.**
  - SWE-bench's grading: hidden tests, and the agent passes only if all tests pass.
  - OpenAI stopped reporting SWE-bench Verified because of contamination and flawed tests.
  - SWE-Bench Pro: its structure and splits.
  - SWE-Bench Pro V2 repaired or retired 480 of 731 tasks and hardened the harness, and frontier
    agents now resolve up to 99.4% of its 642 tasks.
  - A third-party report of a `git log --all` leak.
  - Terminal-Bench 2.0: 89 tasks, and below 65% at publication.
- **Field productivity.** The METR RCT: 19% longer, with its interval from the 2026 update.
  METR's 2026 update calls its new data an unreliable signal.

**What the evidence does not support**

- No independent study of how instruction-file length or content affects agent success. The
  under-200-lines target (Claude Code), the 32 KiB cap (Codex) and the 100-line map (one OpenAI
  team) are vendor guidance or one team's experience.
- No measurement of how well a sandbox or a permission mode works. The docs describe the
  mechanisms only.
- No current leaderboard number for any coding agent. None was staged, deliberately: these change
  monthly.
- The SWE-bench Verified audit covers a 27.6% subset of problems that models often failed. It
  does not give a flaw rate for the whole set.
- Nothing staged on what Claude Code's Auto mode classifier blocks, or on its default status. The
  permission-modes page ties the default to a client version and a plan.

## 3. Leads not used

| Lead | Reason |
|---|---|
| google.github.io/adk-docs/agents/multi-agents/ | Stub without text (a redirect). Used adk.dev `.md` pages, found through `llms.txt`. |
| developers.openai.com Codex docs pages | Superseded: the docs moved to learn.chatgpt.com, and the `.md` pages there were cached and quoted. |
| www.anthropic.com/engineering/multi-agent-research-system | Same bytes as the `/research/` URL. The `/research/` URL is cited, as Wave 1 does. |
| arxiv.org/html/2512.08296 | Cached, not quoted. Numbers inside MathML come out doubled. The v3 abstract page carries the claims. |
| metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | Cached, not quoted. The arXiv paper and the 2026 update carry the claims. |
| adk.dev/a2a/intro, adk.dev/workflows/index | Cached, not needed. ADK's A2A support could give a second vendor for A2A use. Left for the integrator. |
| code.claude.com permission-modes and permissions pages | Cached, not quoted. Their defaults depend on client version and plan, which is too volatile. The mode list in "how Claude Code works" was used. |
| LangGraph supervisor and swarm repos and docs (multi_agent dossier) | Out of scope: framework repos that document an API, not a measured result. LangGraph is already a dated framework name. |
| "Harness engineering for coding agent users", "Maintainability sensors", "Advanced Context Engineering for Coding Agents", "My AI Adoption Journey", the ADR post (repo_design dossier) | Practitioner blogs (T3), which cannot carry a claim alone. The vendor pages cover the same points. |
| "Subagents in the SDK", "How and when to use subagents in Claude Code", "Explore the context window", Code Review pages (sub_agents dossier) | Not opened. They are the same vendor as the Claude Code subagents docs already quoted, so they add no vendor balance. The Code Review pages are product announcements. |
| "Scaling Managed Agents", Claude Agent SDK and OpenAI Agents SDK overviews, "Building effective agents" (harness_buildvsbuy dossier) | Out of scope: these belong to the `harness` family. Wave 1 already holds "Building effective agents". |
| LLM Critics; LLM evaluators favour their own generations; Large Language Monkeys; Correlated Errors; Rethinking Mixture-of-Agents; Multi-Agent Debate; MT-Bench; Aider's architect/editor post (external_model_delegation dossier) | Not opened in this cluster. They bear on the generator-verifier and cross-model review point, and are the natural primary papers for it (see the gaps). MT-Bench is Guide 1 material. The Aider post is T3. |
| Search snippets on METR's follow-up figures and on differences between Kim et al. versions | Replaced by the primary pages. No snippet is quoted. |
| Linux Foundation press release; the two claude.com blog posts | The cache tool flagged them as JS stubs, but the cached text holds the full articles. Used, with every excerpt found by `find_excerpt.py`. |

## 4. Scope warnings a writer must keep

- **90.2%** is Anthropic's **internal research eval**: Claude Opus 4 as lead, Claude Sonnet 4 as
  subagents, against single-agent Opus 4, in June 2025. It is not a general multi-agent gain.
- **80% of variance** is Anthropic's analysis of **BrowseComp**, not of agents in general.
- **Two token multiples, two baselines; do not merge them.**
  - "About 15× more tokens than chats" (and agents about 4×) is "in our data".
  - "3–10x more tokens than single-agent approaches" is "in our testing".
  - Both come from Anthropic.
- **"Up to 90%"** is research time saved on complex queries in Anthropic's own system, from
  parallelization changes.
- **The role-split coding experiment** is "one experiment", reported by Anthropic.
- **Cognition's review-agent figures** (2 bugs per PR, about 58% severe) are a vendor's claim
  about its own product.
- **Kim et al.** Cite v3 (revised 2026-04-08), because earlier versions carry different text.
  - +80.8% and −70.0% are relative changes on two specific benchmarks: financial reasoning and
    sequential planning.
  - Its model's cross-validated R² is 0.373, a modest fit. Say so rather than "predicts".
- **MAST.** The study covers 7 frameworks with GPT-4-series and Claude-series models. +15.6% is a
  "max" improvement, for ChatDev on ProgramDev.
- **Claude Code agent teams** are "experimental and disabled by default".
- **A2A version.**
  - Say "specification 1.0.0, the latest released version on the spec page (accessed
    2026-12-07)".
  - A 1.0.1 release exists on GitHub (2026-05-26). The spec page did not name it.
  - "Accepted as a Growth Stage project" at AAIF is the wording. It does not mean donated or
    graduated.
  - "Will remain vendor neutral" is the Linux Foundation's stated intent.
- **A2A versus MCP** is A2A's own framing.
- **Codex surfaces differ.** CLI/IDE defaults, Codex Cloud (Legacy) and current Codex Cloud are
  documented separately. Keep "Legacy" on the two-phase claim.
- **Claude Code's sandbox** is off by default, and when on it still allows reads of credential
  files by default. Do not write "sandboxed agents cannot read secrets".
- **Gemini CLI's sandbox.** The page does not say whether it is on by default. Do not fill that in.
- **Harness engineering** is one OpenAI team, one internal beta, five months. OpenAI says it
  "should not be assumed to generalize without similar investment". "0 lines of manually-written
  code" is that team's description of its own experiment.
- **AGENTS.md "60k open-source projects"** links to a live GitHub code search, so it is perishable.
- **SWE-bench Verified.** OpenAI "stopped reporting" it (C1, C11). It was not "retired". The flaw
  rates are for the audited 27.6% subset of problems that models often failed, not for the whole
  set.
- **SWE-Bench Pro V2.** "Up to 99.4%" is on the 642 V2 tasks. The Hard split (51 tasks) spreads
  from 52.9% to 98.0%.
- **The `git log --all` leak** is a third-party report (T2). Always pair it with the V2 paper.
- **Terminal-Bench 2.0's "less than 65%"** was at publication (January 2026).
- **METR.**
  - The RCT covers 16 experienced open-source developers, mature projects, and AI tools from
    February to June 2025.
  - Quote "19% longer, with a confidence interval between +2% and +39%" (C15 requires the
    interval).
  - The 2026 update itself also summarizes the original as "a 20% slowdown". Use the
    interval-bearing form.
  - The 2026 estimates (−18% and −4% "speedup", with intervals) come with METR's own verdict:
    "unreliable signal" and "likely a bad proxy". Quote METR's sign convention as METR writes it.
- **Undated docs pages** (Claude Code, Codex, Gemini CLI, ADK, the OpenAI Agents SDK, the OpenAI
  guide PDF) are "as of 2026-12-07 (accessed)".

## 5. Dated names (for `scripts/freshness/dated_names.tsv`)

**Already caught by existing rows:**

| Names | Existing row |
|---|---|
| Anthropic | `anthropic` |
| OpenAI | `openai` |
| Google | `google` |
| Claude, Claude Code | `claude` |
| Opus, Sonnet (Claude Opus 4, Claude Sonnet 4) | `anthropic-tiers` |
| GPT-4, ChatGPT | `gpt` |
| Gemini, Gemini CLI | `gemini` |
| Codex (Codex CLI, Codex Cloud), Devin (Devin Review) | `coding-products` |
| LangGraph | `llm-frameworks` |

**New, proposed:**

| Name(s) | Proposed kind | Note |
|---|---|---|
| Cognition | company | Needs care: it is also a common noun. Match the capitalised name outside sentence starts, or require "Cognition AI" or "at Cognition". |
| Agents SDK (OpenAI Agents SDK) | product | |
| Agent Development Kit, ADK | product | |
| CLAUDE.md, GEMINI.md | product | Vendor-specific instruction-file names. The `claude` and `gemini` rows are case-sensitive and miss the all-caps forms. |
| Linux Foundation, Agentic AI Foundation, AAIF | company | Governance bodies. Membership and stage change. |
| METR | company | Its results are dated. |
| BrowseComp, SWE-bench, SWE-bench Verified, SWE-bench Lite, SWE-Bench Pro, SWE-Bench Pro V2, Terminal-Bench 2.0, ProgramDev | benchmark (no such kind exists yet) | Perishable results: `reminder="source"`. The kinds today are only company, product, model and law; the integrator decides. |

**Probably durable under rule 3:**

- **Protocols and long-lived open infrastructure:** A2A (Agent2Agent), MCP, JSON-RPC, gRPC,
  HTTP/REST, JWS, JSON Canonicalization, Docker, Podman, gVisor (`runsc`), LXC, macOS
  `sandbox-exec`/Seatbelt. A2A's and MCP's version numbers are dated, so give them in a callout.
- **AGENTS.md:** an open format stewarded by a foundation. It sits on the line; the integrator
  decides.
- **A paper's own system** (with `names-ok`): SWE-agent, MAST, ChatDev.

## 6. Durable statements (no vendor, model or version)

1. A sub-agent explores in its own context window and returns a condensed summary, so the parent's
   context grows by the summary rather than by the exploration. (`cc_subagent_isolation`,
   `codex_subagents`, `gemini_subagents`, `subagent_compression`, `cognition_2025_against`)
2. A multi-agent system spends more tokens than a single agent on the same task. The extra comes
   from context duplicated across agents, coordination messages and handoff summaries. Parallelism
   buys breadth and thoroughness more reliably than speed. (`token_overhead_3_10x`,
   `research_system_token_cost`, `codex_subagents`, `cc_agent_teams`)
3. Whether more agents help depends on the task's structure. Decomposable, breadth-first work can
   gain. Sequential or tightly coupled work can lose badly. Returns shrink as the single agent gets
   stronger. (`scaling_agent_systems`, `scaling_patterns`, `research_system_poor_fit`,
   `when_multi_agent_helps`, `mast_taxonomy`)
4. Parallel agents that write make conflicting implicit decisions. Keep writes single-threaded and
   let the extra agents search, read or review. (`cognition_2025_against`,
   `cognition_2026_revision`, `codex_subagents`, `cc_agent_teams`,
   `context_centric_decomposition`)
5. A delegated agent starts without the parent's context. The delegation must state the
   objective, the output format, the tools and the boundaries, or the agents duplicate work and
   leave gaps. (`delegation_and_effort`, `cc_subagent_isolation`, `cognition_2026_revision`)
6. Many multi-agent failures are failures of system design and verification, not of the model. A
   verifier is only as good as its criteria, and it works better without the generator's context.
   (`mast_taxonomy`, `mast_verification_design`, `coordination_patterns`, `scaling_patterns`,
   `cognition_clean_reviewer`)
7. An agent-to-agent protocol across organizations treats the remote agent as opaque.
   - The remote agent publishes a capability card.
   - It accepts stateful tasks whose lifecycle includes states that pause for input or
     authentication.
   - It reports progress by streaming or by callback.
   - Such a protocol complements, and does not replace, a protocol that connects an agent to its
     tools.

   (`a2a_opaque_agents`, `a2a_agent_card`, `a2a_task_lifecycle`, `a2a_bindings`, `a2a_vs_mcp`)
8. A coding agent's loop alternates model calls and tool calls, appending each result, until the
   model stops calling tools. The harness, not the model, owns context management, including
   compaction. (`cc_loop_harness`, `codex_loop`)
9. A sandbox (what commands can technically reach) and an approval policy (when the agent must
   ask) are separate controls. A shell sandbox does not cover tools that run outside it.
   (`codex_sandbox_approvals`, `cc_sandbox`, `cc_permission_modes`, `gemini_sandbox_policy`)
10. Repository instruction files are context, not enforcement. Keep them short. Limit them to what
    the agent cannot discover. Include the command for a pass/fail check. Enforce must-always rules
    with deterministic mechanisms. (`instruction_files_three_agents`,
    `instructions_not_enforced`, `check_to_run`, `repo_setup_guidance`,
    `harness_engineering_map`, `agents_md_format`)

A benchmark statement also has support, though it falls outside the ten. Benchmarks graded by
hidden tests decay through contamination, flawed tests and harness leaks, and their successors
are repaired, hardened, and saturate. (`swebv_stopped_reporting`, `swebv_audit`,
`swebench_pro_v2_harness`, `swebench_git_leak`)

## 7. `--check` output (verbatim, last 5 lines)

The command printed a single line:

```
check: 60 claims, 296 evidence entries, 301 anchored links in ma_claims.yml
```

Exit status: 0. Command:

```bash
python3 scripts/research/build_ledger.py docs/research/agent_engineering \
  --check docs/research/agent_engineering/staging/ma_claims.yml \
  --extra-manifest docs/research/agent_engineering/staging/ma_cache_manifest.yml \
  --content-root src/content
```

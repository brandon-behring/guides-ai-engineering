# Research plan — Agent Engineering (Wave 3, guide 6)

Plan of record: `docs/plans/active/2026-12-07_late-2026-rebuild.md`, Wave 3. This folder holds the
guide's evidence: `claims.yml` → `scripts/research/build_ledger.py` → `evidence_ledger.yml`, cached
pages listed in `cache_manifest.yml`, checked by `/citation-audit`.

**Where the dossier lives.** The plan says to refresh `~/Claude/research-dossiers/research_agent_mcp_design`
and serve this guide and `claude-books` from one dossier. That repository's dossiers use another
ledger format, which this repository's tools (`build_ledger.py`, `check_chapter_sources.py`,
`blind_check.py`) do not read, and its working tree holds another session's uncommitted work. The
evidence is therefore gathered here; the `research_agent_*` dossiers there are read as lead lists
only, and their refresh is a tracked issue on that repository.

## Scope

- **In:** how an agent is built and judged in late 2026, at the depth an interview asks: the
  harness around the model (loop, tools, state, stop conditions, budgets, permissions); context as a
  budget and how it meets prompt caching; compaction, tool-result clearing, memory and hand-offs;
  tool design; MCP's current revision; Agent Skills and repository instruction files; sub-agents,
  multi-agent systems and A2A; coding agents; computer-use and voice agents; agent security; agent
  evaluation. Each mechanism from at least two vendors or a primary paper (CLAUDE.md rule 4).
- **Out:** Claude-specific depth (link `claude-books`, do not restate it); framework tutorials and
  SDK walkthroughs; anything from `career_search/`, `job_applications/` or an interview the owner
  sat; the seed volumes vol08, vol09 and `vol_ai_eng_interview`.
- **Durable versus dated.** The chapters teach mechanisms and judgment that survive the next
  release. A model, a hosted product, a fast-moving framework, a price, a benchmark score and a
  protocol's revision date are dated: they go in a `<DatedCallout>`. A protocol (MCP, A2A), a file
  convention (AGENTS.md, SKILL.md) and a paper's own system may be named in durable prose; their
  version numbers and dates may not.

## Claim families and the chapters they feed

| Family | Questions the evidence must answer | Chapters |
|---|---|---|
| `harness` | What vendors and papers say an agent is (model plus loop, tools, state); the loop's parts; stop conditions, step and token budgets, permission modes; the long-horizon trend (METR, with its intervals and caveats). | 0, 1 |
| `context` | Context as a finite budget: what the vendors' context-engineering guidance says; measured degradation with length or position (context rot, lost in the middle, RULER); how prompt caching works on each vendor (prefix match, what breaks a hit, ordering static content first). | 2 |
| `compaction-memory` | What compaction, tool-result clearing and memory are in each vendor's docs; what a long-running agent hands to the next session (progress files, plans, tests); what is lost. | 3 |
| `tools` | Tool descriptions and schemas; bounded and paginated outputs; errors returned as results; tool search and deferred loading; the token cost of tool definitions; code execution as a tool interface. | 4 |
| `mcp` | MCP's current revision and what it changed (stateless core, authorization, extensions, deprecations); the primitives; governance; the registry; when a server is worth building. | 5 |
| `skills` | Agent Skills (the format, progressive disclosure, who adopts it); AGENTS.md and the instruction files coding agents read; how instructions are loaded and scoped. | 6, 8 |
| `multi-agent` | Sub-agents and context isolation; measured costs and gains of multi-agent systems; published arguments against them; orchestration patterns; A2A (what it is, its parts, its governance, how it differs from MCP). | 7 |
| `coding-agents` | How coding agents work (loop, sandbox, permissions, repository instructions, tests); preparing a repository for them; what the benchmarks for them measure and their known flaws. | 8 |
| `computer-use` | How GUI and browser agents work (screenshots, actions, the loop) in at least two vendors' docs; their benchmarks and what those measure; their stated risks. | 9 |
| `voice` | Realtime voice agents: speech-to-speech versus chained pipelines, turn detection, interruption, latency; what the vendors' docs say; human turn-taking gaps from a primary paper. | 9 |
| `security` | Prompt injection against agents; the lethal trifecta and the agents rule of two; design patterns that isolate untrusted data; sandboxing and least privilege; OWASP's agentic list; MCP's security guidance. | 10 |
| `agent-evals` | pass@k and pass^k; outcome versus trajectory grading; validating graders; reward hacking measured in agents; benchmark flaws and churn. | 11 |

Chapter 12 (the capstone) draws on all of them and needs no family of its own.

## Seeds (each is a lead until its page is opened, cached and quoted)

- **Already in Wave 1's ledger** (`docs/research/existing_guides_refresh/claims.yml`; re-stage what
  this guide uses, since a chapter cites only its own guide's ledger): MCP's current revision and
  its deprecations; MCP's donation to the Agentic AI Foundation; tool descriptions; tool poisoning;
  the orchestrator-workers pattern; METR's doubling time with its interval; pass^k (tau-bench) and
  the pass estimators; Terminal-Bench, tau2/tau3-bench and OSWorld (with OSWorld 2.0); OWASP's
  LLM01 prompt injection; spotlighting, the instruction hierarchy and CaMeL; lost in the middle and
  RULER; the reasoning-carry-over difference between vendors.
- **Lead lists, read only:** `~/Claude/research-dossiers/research_agent_*` (mcp_design,
  env_skills, tool_minimization, context_assembly, context_rot, memory, multi_agent, sub_agents,
  ops_security, guardrails, eval_harnesses, harness_frame, repo_design) and
  `research_browser_agent_pi_bench_v3`, `research_pi_attacks_defenses`, `research_mcp_server_security`.
  They were current in mid-2026 at best: open every page again, and prefer a newer page.
- **Do not cite:** a search snippet, a summary or memory; a vendor's marketing claim as a measured
  result; a number without its population, setup or interval.

## Rules for every claim

- A claim's `text` states no more than its excerpts, with the source's own scope: who, which
  setup, when ("in Anthropic's internal research eval", "on OSWorld-Verified", "one vendor's docs").
- A mechanism the chapter teaches as general needs two vendors or a primary paper; a single vendor's
  page supports only "one vendor's docs say".
- A secondary report supports only what that report itself says, labelled as secondary. A T3 or T4
  source (a practitioner's blog, a forum) never carries a claim alone; it may carry who coined a
  term, alongside a primary source for the substance.
- Read `CORRECTIONS.md` § "Never reintroduce" first: C1, C3, C11, C13, C14, C15, C21 and C22 concern this
  guide's subjects.

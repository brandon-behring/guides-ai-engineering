# Guide #6 — Agent Engineering (outline + status)

Plan of record: `docs/plans/active/2026-12-07_late-2026-rebuild.md`, Wave 3. Writing rules:
`CLAUDE.md`. Evidence: `docs/research/agent_engineering/` (research plan, claims, ledger).
Companion: `companion/src/mini_harness/` (contract: `docs/writers/agent-engineering/companion-spec.md`).

## Status: in progress (Wave 3, branch `wave3/agent-engineering`)

Every chapter is `draft: true` until the guide passes the acceptance gate and the owner publishes it.

## What this guide is

- **The harness, not the vendor.** An agent is a model in a loop, and most of what makes it work or
  fail is the code around the model: what enters its context, which tools it may call and how,
  when it stops, what it may do without asking, and how it is measured. Chapters teach those
  mechanisms and the judgment they call for, at the depth an interview probes.
- **Durable by design.** Chapters are `volatility: architectural-pattern` (180-day review). A model,
  a hosted product, a fast-moving framework, a price, a benchmark score and a protocol's revision
  date go in a `<DatedCallout reminder="source">`. Protocols (MCP, A2A), file conventions
  (AGENTS.md, SKILL.md) and a paper's own system may be named in durable prose; their versions and
  dates may not.
- **Vendor-neutral, with two witnesses.** A mechanism taught as general cites two vendors or a
  primary paper (CLAUDE.md rule 4). Where only one vendor documents something, the prose says "one
  vendor's docs" and the specifics go in a callout. Claude-specific depth is linked to the
  `claude-books` design book, never restated.
- **Computed where it can be.** Six chapters carry a demo computed by `mini_harness` (the table in
  `docs/writers/agent-engineering/companion-spec.md` § Demos); the
  others carry a hand-authored `ScenarioQuiz`. No demo shows fabricated model output.

## Spine and outline (13 chapters, 0–12)

| Mvt | Ch | Slug | What it does | Families |
|---|---|---|---|---|
| **A — The agent** | 0 | `why-agent-engineering` | Agent = model + harness; when an agent is the wrong tool; the long-horizon trend, read with its intervals | harness |
| | 1 | `harness-anatomy` | The loop, the tool executor, state, stop conditions, budgets, permission modes, the trace | harness |
| **B — Context** | 2 | `context-engineering` | Context as a budget; what enters a call and in what order; degradation with length; prefix caching | context |
| | 3 | `compaction-memory-handoffs` | Clearing, compaction and memory, and what each loses; hand-offs between sessions | compaction-memory |
| **C — Interfaces** | 4 | `tool-design` | Descriptions and schemas, bounded outputs, errors as results, tool search, code as the interface | tools |
| | 5 | `mcp-in-depth` | MCP's architecture and primitives, the current revision's changes, authorization, extensions, when to build a server | mcp |
| | 6 | `skills-and-instructions` | Skills and progressive disclosure; repository instruction files; scoping and upkeep | skills |
| **D — Systems** | 7 | `subagents-and-multi-agent` | Context isolation; orchestration patterns; when several agents pay; A2A across systems | multi-agent |
| | 8 | `coding-agents-as-systems` | How coding agents work; sandbox and approvals; tests as the signal; preparing a repository | coding-agents, skills |
| | 9 | `computer-use-and-voice` | Screenshot-and-action agents; realtime voice agents, turn-taking and latency | computer-use, voice |
| **E — Trust** | 10 | `agent-security` | Injection against agents; the lethal trifecta; isolating untrusted data; sandboxing; least privilege; approval gates | security |
| | 11 | `agent-evals-in-practice` | pass^k beside pass@k; outcome and trajectory grades; validating graders; reward hacking | agent-evals |
| **F — Capstone** | 12 | `agent-design-capstone` | A rubric-scored agent design mock | all |

## Terms (use these words, with these meanings, in every chapter)

- **Agent:** a system in which a model, called in a loop, chooses the next action (a tool call or a
  final answer) from what it has seen. **Workflow:** a system whose steps are fixed in code, with
  model calls inside them. Ch 0 owns the distinction.
- **Harness:** everything around the model that turns its outputs into actions and the world into
  its context: the loop, the tool registry and executor, state, context assembly, stop conditions,
  budgets, permissions and the trace. Not "scaffold" or "framework" for this. "Agent = model +
  harness" is this guide's own synthesis: three vendors define a harness and name its parts, but no
  source in the evidence states the equation, so Ch 0 presents it as the guide's framing, not as a
  quotation.
- **Context:** the tokens one model call receives. **Context window:** the most a model accepts.
  **Context budget:** the share of the window the harness lets a call use, set below the window.
- **Prefix cache:** a provider's reuse of work for an identical leading part of a request ("prompt
  caching" in vendor docs). **Cached prefix:** that leading part. Say what the vendors' docs say
  breaks a hit; do not promise a hit rate.
- **Tool-result clearing:** replacing old tool results in the context with a short placeholder,
  keeping the record that the call happened. **Compaction:** replacing older turns with a
  summary. **Memory:** notes kept outside the context and read back on demand. Three different
  things; never use one word for another.
- **Hand-off note:** what one session leaves for the next: the goal, what is done, what is next,
  open questions and how to verify. `mini_harness.HandoffNote` is its model. The bare word
  "hand-off" means this and nothing else. **Escalation:** passing a decision or an action to a
  person ("escalate to a person"), never "a hand-off". **Control hand-off:** one agent passing the
  conversation to another, as one SDK names it (Ch 7); say "control hand-off" at first use in a
  chapter. Stages of a chained voice pipeline are "stages" and what passes between them is a
  "conversion".
- **Tool definition:** a tool's name, description and input schema. **Tool result:** what the
  harness returns to the model after a call, including an error. **Tool search:** loading tool
  definitions on demand, after a search, instead of all of them up front.
- **MCP host, client, server:** as the MCP specification defines them; Ch 5 owns them.
- **Skill:** a folder holding instructions (a `SKILL.md` file) and resources that an agent loads
  only when the task needs them. **Progressive disclosure:** loading a short description first and
  the body and resources only when used. **Instruction file:** a repository file a coding agent
  reads at the start of a session (AGENTS.md, and each vendor's own file names in callouts).
- **Sub-agent:** an agent another agent starts with a fresh context, which returns a condensed
  result. **Multi-agent system:** several agents, each with its own context, that coordinate.
  **Orchestrator / worker:** the agent that plans and delegates / the agents that carry out the
  delegated parts.
- **Computer-use agent:** an agent that acts through screenshots and input events (clicks, keys).
  **Browser agent:** one confined to a browser. **Voice agent:** one that listens and speaks in real
  time. **Speech-to-speech** versus **chained** (speech-to-text, a text model, text-to-speech).
  **Turn detection:** deciding when the user has finished speaking. **Interruption** (barge-in):
  the user speaking over the agent.
- **Untrusted content:** any input the agent did not get from its user or its developer (a web
  page, an email, a tool result, a file). **Prompt injection:** instructions inside untrusted
  content that the model follows. **Lethal trifecta:** access to private data, exposure to
  untrusted content and a way to communicate externally, in one agent. **Taint:** the state of a
  context after untrusted content has entered it.
- **Permission mode:** allow, ask or deny for an action, set by rules. **Sandbox:** an execution
  boundary that limits what a tool can touch (files, network, processes). **Least privilege:** each
  agent or tool gets only the access its task needs.
- **pass@k / pass^k:** at least one of k trials succeeds / all k succeed. The Evaluation guide
  (Ch 10) owns the estimators; this guide uses them. **Outcome grade:** a grade of the end state.
  **Trajectory grade:** a grade of the path (which steps, in which order, which forbidden).
  **Reward hacking:** reaching a high score by a route the task's author did not intend.

## Rulings from the evidence (bind every chapter)

The five research clusters (`docs/research/agent_engineering/staging/*_report.md`) found where the
evidence is thin, split or scoped. These rulings say how the guide writes each case.

1. **Agent = model + harness is the guide's framing** (Terms). Teach it as the guide's own; cite the
   vendors for the parts of a harness they name, not for the equation.
2. **A vendor measuring its own system is one witness.** Token multiples for multi-agent systems,
   tool-search and code-execution savings, browser-agent attack rates, approval-classifier error
   rates, long-run demonstrations: each is the vendor's own measurement of its own product, in its
   own setup. Quote it in a callout with that scope; never present it as a general result, and
   never compare two vendors' internal numbers as if they shared a setup.
3. **Two numbers with different baselines are never merged.** The two multi-agent token multiples
   in the evidence compare against different baselines (chat versus a single agent); quote each
   with its own.
4. **Where the vendors disagree, teach the disagreement.** Tool-count guidance differs by vendor and
   no vendor publishes the curve behind its number: the durable point is to measure selection
   accuracy on your own tasks as tools are added. Trajectory grading differs too (grade the outcome,
   not a fixed path; match an expected tool list; check the end state and key intermediate actions);
   the durable point is that the end state is necessary but not sufficient where a path can do harm,
   and that a rigid path check fails correct agents. Say which is the guide's synthesis.
5. **Judgment is labelled as judgment.** No primary source says when an MCP server is worth
   building, how long an instruction file should be (beyond one vendor's guidance), or what latency
   a voice agent must meet. The chapters give the reasoning as the guide's own and keep vendor
   numbers in callouts.
6. **Thin or conflicting evidence is said to be thin.** Whether skills and instruction files improve
   agents rests on few, conflicting preprints with different setups; no controlled study measures
   what compaction loses or what isolation buys a parent's task success. Say so; the companion
   demos show the mechanism, not a measured effect size.
7. **Human turn-taking is not a machine requirement.** The turn-gap study measures people in
   conversation (its languages, its question type). It may motivate a latency budget; it does not
   set one.
8. **Long-horizon results carry their intervals and caveats** (CORRECTIONS C15): METR's horizons with
   their 95% intervals, METR's own caveats as METR words them, and no extrapolation in durable prose.
9. **Retired or superseded products are not current.** A vendor feature the evidence shows shut down
   or replaced (for example a trace-grading workflow shut down on 2026-11-30) is not described as
   available. Benchmarks follow C1, C11 and C22: "stopped reporting", never "retired"; resistant,
   never proof. Three cases from the Wave 3 review:
   - **Deprecated or legacy:** a deprecated feature (one vendor's client-side SDK compaction) and a
     product the vendor labels legacy (a "Legacy" cloud runtime) are described as such, in the past
     or with the label, never as the current option.
   - **Products in transition:** one vendor's command-line coding agent remains offered to paid API
     keys while its unpaid users moved to a successor on 2026-06-18 (`claim_tm_skill_adopter_gemini_cli`
     and the claims the review adds). It stays a witness for what it documents; the first callout in
     each chapter that names it says this in one clause.
   - **Versioned benchmarks:** a benchmark that ships numbered releases is named in durable prose as
     the benchmark (a paper's own system); its version, task counts and scores go in a callout that
     names the version the source reports.
10. **Clearing as a technique, the feature in a callout.** Tool-result clearing is taught as a harness
    technique (the companion implements it; vendors' computer-use docs advise pruning old
    screenshots); that one vendor offers it as an API feature is a callout.
11. **A protocol's mechanisms are durable; its revision is dated.** Ch 5 teaches what a stateless
    protocol asks of a server (state in explicit handles checked against the caller, server requests
    as round trips the server need not remember, cacheable and deterministically ordered lists,
    deprecated is not removed). The revision date, the field and method names, the list of what was
    removed or deprecated, and the next release's target go in callouts. "Deprecated" and "removed"
    follow the specification page word for word (C13): one revision can deprecate a feature and
    remove some of its methods.

## Who owns what

Each topic is taught in one chapter. Other chapters link to it in one sentence and do not re-teach
it.

| Ch | Owns | Links out to, instead of re-teaching |
|---|---|---|
| 0 | What an agent is; agent versus workflow; why the harness decides reliability; the long-horizon trend and how to read it | LLM App Engineering Ch 8 for the basic loop; Ch 1 for the anatomy |
| 1 | The harness's parts; stop conditions and budgets; permission modes (allow, ask, deny; first match; writes default to ask; fail closed); the trace as the debugging surface; building a harness or renting a hosted one | LLM App Engineering Ch 8 for guards; Ch 3 for long-running work across sessions; Ch 6 for instruction files; Ch 10 for gates beyond the modes; Production AI Systems Ch 5 for traces in production |
| 2 | Context as a budget; assembly order; measured degradation; prefix caching and what breaks it; just-in-time retrieval versus preloading | LLM App Engineering Ch 2 and 4 for retrieval; Production AI Systems Ch 4 for cost; Ch 3 for what to do when the budget runs out; Ch 4 for tool search; Ch 7 for what a sub-agent returns |
| 3 | Clearing, compaction and memory, and what each loses; hand-off notes between sessions; long-running work in discrete sessions | Ch 2 for the budget; Ch 7 for isolation as another answer; Ch 8 for the harness-engineering experiment |
| 4 | Tool definitions; bounded and paginated results; errors as results (and which errors a write may retry); tool search, including its effect on the cached prefix; code execution as an interface | LLM App Engineering Ch 8 for tool calling basics; Ch 5 for MCP; Ch 10 for tool poisoning |
| 5 | MCP: hosts, clients, servers; primitives; tool annotations as untrusted hints; transports; what a stateless protocol asks of a server (ruling 11); authorization: the token's audience check and no token passthrough; extensions; governance; when a server is worth building, including on hosts that defer tool definitions | LLM App Engineering Ch 8 (MCP in brief); Ch 4 for tool search; Ch 10 for scope minimisation, the confused deputy, local servers and tool poisoning |
| 6 | Skills and progressive disclosure; instruction files; scope, precedence and upkeep | Ch 8 for preparing a repository; Ch 4 for tool definitions |
| 7 | Sub-agents and isolation, including what a sub-agent returns; orchestration patterns and control hand-offs; the measured costs and gains of several agents; A2A | LLM App Engineering Ch 9 for the supervisor pattern and hand-off records |
| 8 | Coding agents as systems: the loop; sandbox and approval policy as coding agents configure them (the per-vendor defaults callout); tests as the feedback signal; preparing a repository (must-hold rules go to a hook, a deny rule or CI); the harness-engineering experiment; what coding benchmarks measure, including SWE-bench Verified and METR's tests-versus-mergeable result | Working with AI Ch 9 for the engineer's working loop; Evaluation Ch 8 for benchmark literacy; Ch 6 for instruction files; Ch 10 for what any sandbox must cover |
| 9 | Computer-use and browser agents; voice agents: architectures, turn detection, interruption, latency | Ch 10 for injection through pages; Production AI Systems Ch 2 for latency anatomy |
| 10 | Injection against agents; tool poisoning; the trifecta; design patterns that isolate untrusted data; what any sandbox must cover (enforced by the OS, every subprocess, filesystem and network, credentials outside, an allowlist only as narrow as its widest entry); evaluation and training environments as production sandboxes, and what a monitor sees; least privilege, scope minimisation, the confused deputy and local servers; approval gates beyond Ch 1's modes (argument-level rules, what the approver sees, a model as approver, approval fatigue) | Production AI Systems Ch 8 for guardrails; LLM App Engineering Ch 8; Ch 1 for permission modes; Ch 5 for MCP authorization and annotations; Ch 8 for coding agents' sandbox defaults |
| 11 | pass^k in practice; outcome versus trajectory grading; grader validation; reward hacking; building a suite from traces | Evaluation Ch 10 for the estimators; Evaluation Ch 7 for judges; Evaluation Ch 8 for benchmarks; Ch 8 for SWE-bench Verified and METR's tests-versus-mergeable result |
| 12 | A full agent-design mock on the rubric | every chapter; LLM App Engineering Ch 11 and Production AI Systems Ch 11 for system design |

Durable prose never leans on a callout's position or wording. It states the point as the guide's
own; the callout illustrates it, so the prose still stands when the callout is cut or goes stale.

## Weighted rubric dimension per chapter

Ch 0 Trade-off Awareness · Ch 1 Technical Correctness · Ch 2 Trade-off Awareness · Ch 3 Trade-off
Awareness · Ch 4 Technical Correctness · Ch 5 Technical Correctness · Ch 6 Communication · Ch 7
Trade-off Awareness · Ch 8 Evaluation Rigor · Ch 9 Trade-off Awareness · Ch 10 Technical
Correctness · Ch 11 Evaluation Rigor · Ch 12 Communication.

**Format** (the series' format). The four bullets in series order, Technical Correctness ·
Trade-off Awareness · Evaluation Rigor · Communication, each `- **Dimension** — …`, with the
weighted one reading `- **Dimension** — this chapter's weighted dimension: …`; no lead sentence.
`### Industry variation` bullets read `- **Segment** — …`.

## Callouts

- Every callout in this guide is `reminder="source"`: nothing here is a rule that binds a candidate.
- **Dates:** `asOf` is the page's own date; an undated page uses the access date with `accessed`.
  The page's own date is one a reader can see on it (a byline, "Published", "Last updated"); a date
  only in the page's metadata does not count. Where a page shows both a published and a
  last-updated date, `asOf` is the last-updated one. A dated footnote or clarification inside the
  text is not a last-updated date. An arXiv page's date is its "last revised" line; the callout may
  give the first submission date in its text.
- **One source string per URL:** every callout citing the same `href` uses the same `source` text.
- **One home per claim:** a claim is quoted in its home chapter (the chapter of its first family).
  Another chapter says the point in one durable sentence, links the home chapter, and keeps the URL
  in its `sources:`. It carries its own short callout only when its own teaching point turns on the
  vendor specifics, and then the two callouts agree in date, source string and scope. One page can
  hold claims of several homes and be quoted in each. The ledger's `chapters:` list names every
  chapter that relies on a claim, so a refresh finds all of them.

## Cross-link URLs (the frontmatter `slug`, not the file name)

- LLM App Engineering: `/ai-engineering/chapters/llm-app-engineering/<slug>/`, with
  `retrieval-101` (2), `rag-end-to-end` (4), `agents-tool-use` (8), `multi-agent-orchestration` (9),
  `system-design-capstone` (11).
- Production AI Systems: `/ai-engineering/chapters/production-ai-systems/<slug>/`, with
  `latency-anatomy` (2), `cost-engineering` (4), `observability-stack` (5), `guardrails` (8),
  `system-design-capstone` (11).
- Evaluation: `/ai-engineering/chapters/evaluation/<slug>/`, with `llm-as-judge` (7),
  `benchmark-literacy` (8), `agentic-task-eval` (10).
- Working with AI: `/ai-engineering/chapters/working-with-ai/agentic-workflows/` (Ch 9).
- This guide: `/ai-engineering/chapters/agent-engineering/<slug>/`, with the slugs in the outline.
- claude-books (Claude-specific depth): `https://claude-books.brandon-behring.dev/design/chapters/<slug>/`,
  with `ch01-harness-frame`, `ch03-environment-repo-design`, `ch04-environment-instruction-layer`,
  `ch05-environment-skills`, `ch08-context-rot`, `ch09-context-assembly`, `ch10-context-memory`,
  `ch14-tool-minimization`, `ch15-mcp`, `ch18-sub-agents`, `ch19-multi-agent`, `ch23-evaluating-an-agent`,
  `ch27-security`. A link, with a phrase saying it is Claude-specific; never a restatement. The word
  "Claude" trips the name lint, so the line holding it carries `{/* names-ok: claude-books link */}`
  (the comment must be on the same line as the name).
- **Links to guides that are drafts** (Interview Loops) **or not yet built** (LLM Foundations):
  none. Wave 5 adds them.

## Conventions

- **Frontmatter:** `part: 6`; `volatility: architectural-pattern`; `freshness: literature-survey`;
  `draft: true`; LOS ids `AGE-<chapter>.<n>`, each with an anchor that exists in the body;
  `companion_modules: [mini_harness]` (and `mini_agent` or `mini_eval` where a chapter uses them).
- **Shape:** the §5 chapter shape in `CLAUDE.md`, unchanged. A chapter has one objective per
  principle anchor (five or six here) and three `<YouWillLearn>` bullets; each bullet mirrors one or
  two objectives, and every objective is mirrored by a bullet. A demo sits in its own unanchored
  `## See it: …` section after the material it shows.
- **`companion_modules`:** left out when a chapter uses no companion code.
- **Industry variation:** the four base segments are spelled "Startup", "Enterprise or regulated",
  "Big tech" and "Frontier lab". A chapter may add segments of its own.
- **`sources:` labels:** one label per URL across the guide, built from the page's own title, with
  "undated" kept for an undated page.
- **Papers' results in durable prose:** a published paper's own finding may be stated in durable
  prose as the paper's, with its year and scope ("a 2023 study of 17 models found …"), naming no
  model. A current model's score, a leaderboard and a vendor's measurement of its own product go in
  a callout.
- **Rubric:** the series' four dimensions; each chapter names its weighted dimension above.

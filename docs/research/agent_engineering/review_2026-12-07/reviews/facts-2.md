# Wave 3 acceptance gate: facts (chapters 05–08)

Scope: `05-mcp-in-depth.mdx`, `06-skills-and-instructions.mdx`, `07-subagents-and-multi-agent.mdx` and `08-coding-agents-as-systems.mdx`, with their 59 `<DatedCallout>` blocks (13 + 15 + 17 + 14). Also the quizzes they import: `agents_mcp_in_depth_demo.json`, `agents_skills_and_instructions_demo.json` and `agents_coding_agents_as_systems_demo.json`, plus the computed `isolation_demo.json` that Ch 7 quotes.

**Method.**
- **Callouts.** I compared each callout with its claim(s) in `claims.yml`: text, scope, `asOf` and `href`. I then read the cached page under `~/Claude/research_cache/` with the HTML stripped, and quoted it rather than relying on the ledger excerpt alone.
- **Durable prose.** I read it against CLAUDE.md rules 3 and 4 and against the canon's rulings and callout rules (`docs/guide-06-agent-engineering.md`, lines 103–132 and 180–195, and line 228 on papers in durable prose).
- **MCP (C13).** I compared the revision 2026-07-28 removed/deprecated/added items with the cached changelog and versioning pages.
- **Mechanical checks, all clean:**
  - `check_chapter_sources.py`: 0 problems.
  - `check_dated_names.py`: no hits in 05–08.
  - `known_false.py`: 0 matches.
  - `python3 scripts/build_demo_data.py`: exit 0; `git status --short src/data` is empty afterwards.
  - The isolation-demo figures at Ch 7:174–177 match `isolation_demo.json` exactly.

**Not checkable from the evidence.** I did not run the companion tests. Nothing in the evidence says whether MAST was peer-reviewed; the cache holds only arXiv HTML v3. Nothing says whether the successor to Codex Cloud (Legacy) keeps the two-phase runtime.

Severity counts: **must-fix 3 · should-fix 16 · nit 15**

## Findings, most severe first

### Must-fix

- [must-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:296-298 (with :284-291 and quiz `deprecated-feature` in src/data/agents_mcp_in_depth_demo.json) — "Deprecated, not removed" is fine at the feature level. But "'Removed' and 'deprecated' are different claims, and only one of them is true of these features" is contradicted by the same revision, which removed methods belonging to two of the three deprecated features. The quiz explanation repeats this: "the revision that deprecates them does not remove them". C13 requires removed versus deprecated to match the spec exactly, and an implementer who reads this will keep sending `logging/setLevel`.
  - Evidence, from the cached changelog https://modelcontextprotocol.io/specification/2026-07-28/changelog:
    - "Remove `ping`, `logging/setLevel`, and `notifications/roots/list_changed`. Log level is now set per-request via `io.modelcontextprotocol/logLevel` in `_meta`"
    - "Deprecate the Roots, Sampling, and Logging features (SEP-2577). These features remain fully functional during the deprecation window"
    - The chapter's own item 3 (:273-276) says MRTR replaced the server-initiated `roots/list` and `sampling/createMessage`.
  - Fix:
    - Replace the last sentence of :296-298 with: "The features are deprecated and still work, but the same revision removed or replaced some of their methods: `logging/setLevel` is gone (the log level now travels per request in `_meta`), `notifications/roots/list_changed` is gone, and server-initiated `roots/list` and `sampling/createMessage` became round trips. Check each method you call against the changelog, not only the feature's status."
    - Quiz: change "the revision that deprecates them does not remove them" to "the features stay functional for the window, though the same revision removed some of their methods".
    - Optionally add `ping`/`logging/setLevel` removal to the changelog callout (:310-324), which lists the removed handshake but not the removal of `ping`, `logging/setLevel` or `notifications/roots/list_changed`.

- [must-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:218-221 (and quiz `outside-the-sandbox`, src/data/agents_coding_agents_as_systems_demo.json:28) — The passage reads: "Tools that run in the harness or on a server, such as file-edit tools, MCP servers and hooks, are outside it; two vendors say so of their own agents." The quiz says "an MCP server's tools or the harness's own file tools, are outside it, as two vendors' docs say of their own agents". Only one vendor says file tools are outside. The other says its sandbox covers built-in file operations, so attributing this to "two vendors" is false for file tools.
  - Evidence:
    - Claude Code sandboxing (claim_ma_cc_sandbox): "The sandbox covers shell commands only." … "Claude's file tools, MCP servers, and hooks".
    - Codex sandboxing (https://developers.openai.com/codex/concepts/sandboxing.md, cached): "The sandbox applies to spawned commands, not just to built-in file operations."
    - Codex agent-loop post: "other tools, such as those provided from MCP servers, are not sandboxed by Codex".
    - So both vendors agree only on MCP tools.
  - Fix:
    - :218-221: "Tools that run in the harness or on a server can sit outside it. Both vendors say MCP servers' tools are outside their sandboxes. One vendor's file-edit tools and hooks also run outside, while the other's sandbox also covers its built-in file operations."
    - Quiz: "Tools that run elsewhere, such as an MCP server's tools, are outside it, as two vendors' docs say of their own agents (one vendor's file tools are outside too)."

- [must-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:550-551 — The callout says: "The specification says every A2A server must make an Agent Card available, at the well-known URI `/.well-known/agent-card.json`." That turns one of three discovery mechanisms into a MUST.
  - Evidence: the cached A2A spec §8.1 says "A2A Servers MUST make an Agent Card available." §8.2 says "Clients can find Agent Cards through: Well-Known URI: Accessing https://{server_domain}/.well-known/agent-card.json … Registries/Catalogs … Direct Configuration: Pre-configured Agent Card URLs or content". §14.3 constrains only what that URI returns if it is served: "The resource at this URI MUST return an AgentCard object".
  - Fix:
    - Callout: "The specification says every A2A server must make an Agent Card available; clients find it at the well-known URI `/.well-known/agent-card.json`, in a registry, or by direct configuration, and the specification defines a JWS signature for it."
    - Durable bullet at :518 ("publishes at a well-known address"): add "or lists in a registry".

### Should-fix

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:515-519 (with :470-473 and frontmatter :39) — The issue-465 callout leaves out that SWE-bench's maintainers acknowledged the leak and later reported it fixed in SWE-bench Verified. Its last sentence makes the remedy look like SWE-Bench Pro V2's: "SWE-Bench Pro V2's hardened protocol is designed so that agents cannot retrieve upstream fixes."
  - Evidence (the cached issue page, comments of the "Member" role): closji, Sep 4, 2025: "We're adapting the harness and building new images very shortly". ofirpress, Feb 3, 2026: "This issue has been fixed in SWE-bench Verified by @carlosejimenez. It has been fixed in SWE-bench Multilingual". The page shows the issue Closed.
  - Fix:
    - Add to the callout: "SWE-bench's maintainers acknowledged it the next day and reported on February 3, 2026 that it had been fixed in SWE-bench Verified."
    - Keep the V2 sentence as a second, independent hardening.
    - The durable bullet (:470-473) is fine as a mechanism.
    - The frontmatter label (:39) can then cite the maintainer response, which settles the T2/T3 question for this row.

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:415-416 — The callout reads: "**The post's own caveat:** this behaviour depends heavily on the specific structure and tooling of that repository". It follows straight after the pattern-replication sentence, so it reads as a caveat on pattern replication or on the whole experiment. In the post, it qualifies only the end-to-end autonomy list.
  - Evidence (cached https://openai.com/index/harness-engineering/): "the repository recently crossed a meaningful threshold where Codex can end-to-end drive a new feature. Given a single prompt, the agent can now: Validate … Merge the change This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet. Entropy and garbage collection … Codex replicates patterns".
  - Fix: "**The post's own caveat**, on the team's report that Codex can now drive a feature end to end from a single prompt (reproduce, fix, validate, open, revise and merge a pull request): that behaviour depends heavily on …".

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:315-318 (and quiz `green-tests`) — The prose reads: "one study of an agent's pull requests on real open-source tasks found that changes which passed the maintainers' tests still needed fixing before anyone would merge them". "Before anyone would merge them" widens the source. The mergeability judgments are METR's own rough estimates, not maintainers' decisions, on 15 hand-reviewed PRs from 18 tasks with one early-2025 agent.
  - Evidence (cached METR update, Aug 13, 2025):
    - "these estimates are made by comparing the agent's PRs to the reference human PR, and are not done by the original PR authors. These estimates should be interpreted as a very rough/high variance, subjective judgment"
    - "When filtering to runs where the agent passed the human-written test cases, we estimate that these PRs would take on average 26 minutes to fix (with a minimum time of 15 minutes)."
  - Rule: CLAUDE.md rule 2 (never widen a sample). Canon line 228 ("with its year and scope").
  - Fix:
    - Prose: "a 2025 study of one agent's pull requests on 18 real open-source tasks judged that even the changes which passed the maintainers' tests needed further work before they would be mergeable (the reviewers' own rough estimate)."
    - Quiz: "…found changes that passed the maintainers' tests and that its reviewers still judged not mergeable as-is."

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:537-538 — The callout quotes "a speedup of -18% with a confidence interval between -38% and +9%" verbatim, with no gloss. In METR's convention the figures are percentage changes in task completion time, so negative means faster: the 2025 "+19% (CI +2% to +39%)" was a slowdown and −18% is a reduction in time. A reader who sees "a speedup of −18%" next to a slowdown of +19% will read the sign backwards. The brief names METR's sign convention as a check point.
  - Evidence (cached https://metr.org/blog/2026-02-24-uplift-update/): "Our raw results show some evidence for speedup. Our early 2025 study found the use of AI causes tasks to take 19% longer, with a confidence interval between +2% and +39%. For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% …".
  - Fix: after the quotes, add "(METR reports these as changes in task completion time, so a negative figure means tasks took less time with AI, on the same scale on which the 2025 study's +19% meant they took longer)".

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:302-303 — "Tests the agent writes after its own change tend to confirm what the change does." This empirical generalisation has no source in the ledger and no judgment label.
  - Rule: canon ruling 5, "Judgment is labelled as judgment"; CLAUDE.md rule 1.
  - Fix: "Tests the agent writes after its own change can only confirm what the change does, since they are written from it: this guide's reasoning, not a measured result." Alternatively, cite a ledger source.

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:332-335 and :339-340 — The prose says: "Its authors report … that multi-agent systems' gains over a single agent, or over simple best-of-N sampling, often remain minimal". It also says "both papers found the gains over a single agent smaller or less dependable". In MAST this is a motivating statement that cites earlier work, and it is scoped to popular benchmarks. It is not a MAST measurement.
  - Evidence (cached https://arxiv.org/html/2503.13657):
    - Abstract: "their performance gains on popular benchmarks are often minimal".
    - Introduction: "their performance gains often remain minimal compared to single-agent frameworks [18] or simple baselines like best-of-N sampling [19]".
    - MAST's own measurements are failure annotations: "1642 annotated execution traces", 14 modes.
  - Fix:
    - :332-335: "…and, citing earlier work, that multi-agent systems' gains on popular benchmarks over a single agent or simple best-of-N sampling are often minimal."
    - :339-340: "and both papers report gains over a single agent that are smaller or less dependable than the architectures promise (MAST citing earlier benchmark results, Kim et al. measuring them)."

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:392 and :30 — The MAST callout uses `asOf="2026-12-07" accessed`, and the frontmatter label reads "(accessed 2026-12-07)" with no authors. The cached page is dated.
  - Evidence: the cached https://arxiv.org/html/2503.13657 header reads "arXiv:2503.13657v3 [cs.AI] 26 Oct 2025 Why Do Multi-Agent LLM Systems Fail? Mert Cemri Melissa Z. Pan Shuyi Yang Lakshya A Agrawal …". The canon (line 185) says "An arXiv page's date is its 'last revised' line"; an undated page uses `accessed`, and this page is not undated.
  - Fix:
    - Callout: `asOf="2025-10-26"`, drop `accessed`, and add "(Cemri et al., arXiv 2503.13657 v3)".
    - Label: "Cemri et al. — Why Do Multi-Agent LLM Systems Fail? (MAST), arXiv 2503.13657 v3 (2025-10-26)".
    - Or cache `https://arxiv.org/abs/2503.13657` for its "last revised" line and cite that.

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:210 and :13 — The same Anthropic post appears in this guide under two URLs and two source strings.
  - Ch 7 cites `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents` with `source="Anthropic Engineering, Effective context engineering for AI agents"`.
  - Ch 2 (:168, :475) and Ch 3 (:324, :405) cite `https://www.anthropic.com/research/effective-context-engineering-for-ai-agents` with "Anthropic, Effective context engineering for AI agents".
  - The ledger caches two copies (both "Published Sep 29, 2025"). This breaks the spirit of "one source string per URL" (canon line 187) and doubles the ledger entry.
  - Fix: use the one URL Ch 2 and Ch 3 use, and the same `source` string, in Ch 7's callout and frontmatter (or move all three chapters to the canonical /engineering/ URL in one change).

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:222-226 and the callout :271-276 — The prose says "Three vendors' frameworks and docs let a parent call a specialist … and keep control; one of them also documents the other choice, handing control to the specialist". This undercounts: Google's ADK also documents handing control over. The callout lists only ADK's task and single-turn modes and omits the default mode, which is that hand-over.
  - Evidence:
    - Cached https://adk.dev/workflows/patterns/index.md: "Coordinator using LLM Transfer … Coordinator's LLM should call transfer_to_agent(agent_name='Billing')".
    - Cached https://adk.dev/workflows/collaboration/index.md: "***Chat***: Full user interaction, manual return to parent agent (default, current behavior) - ***Task***: … - ***Single-turn:*** …".
  - Fix:
    - :224-225: "two of them also document the other choice, handing control to the specialist".
    - Callout: "…a sub-agent runs in a chat mode (the default: full user interaction, returning to the parent only when handed back), a task mode, which may ask the user for clarification and returns to the parent automatically, or a single-turn mode…".
    - Name `transfer_to_agent` as the LLM-driven delegation mechanism.

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-206 and :552-554; src/content/agent-engineering/08-coding-agents-as-systems.mdx:267-272 — Gemini CLI appears as a current coding agent in three callouts with no scope. Ch 6 records from the ledger that it has been replaced for some users. The pages cited in Ch 7 and 8 (subagents.md, remote-agents.md, sandbox.md, policy-engine.md) carry no such banner; the skills page does.
  - Evidence: Ch 6:368, and claims.yml:3034 "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - Fix: in one of the Ch 8 and Ch 7 callouts that name Gemini CLI, add the same scoped sentence Ch 6 carries ("Google's docs say that for unpaid-tier and Google One users Gemini CLI was replaced by Antigravity CLI on June 18th, 2026"), so the guide does not present it as current for everyone in three chapters and as replaced in a fourth.

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:130-131 — "The reason is general and does not depend on that vendor: anything the model reads, it weighs against everything else it reads." Only one vendor's docs are cited (Claude Code memory: "aren't enforced configuration"). The generalisation is the guide's reasoning, stated as fact. This is CLAUDE.md rule 4 (a mechanism taught as general on one vendor's word) and canon ruling 5.
  - Fix: "This guide's reasoning is that the point is general: anything the model reads, it weighs against everything else it reads, so no instruction file enforces anything." Or cite a second witness; claim_ma_instructions_not_enforced, if it carries another vendor, would serve.

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:338 and :20 — `asOf="2025-12-18"`. The page's byline date is "Published Oct 16, 2025". "Dec 18, 2025 Update We've published Agent Skills as an open standard" is a dated update note in the page, and the canon (lines 184-185) says "A dated footnote or clarification inside the text is not a last-updated date". The two chapters also disagree: Ch 6's frontmatter label reads "(2025-10-16, updated 2025-12-18)" and Ch 10's label for the same URL reads "(2025-10-16)". The callout text already names both dates correctly.
  - Fix: `asOf="2025-10-16"` and make the two labels agree. Since the page's H1 is "Equipping agents for the real world with Agent Skills", consider using it in the label and `source`.

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:421-422 — "MCP has published governance, membership for individuals rather than companies, a foundation it is being donated to, and a release calendar." An undated, present-progressive perishable fact sits in durable prose. The callout (:451-462) dates the announcement to Dec. 9, 2025, and the governance page now says the project "has been established as Model Context Protocol a Series of LF Projects, LLC".
  - Fix: "…membership for individuals rather than companies, a home under a Linux Foundation fund (dated in the callout below), and a release calendar." Or drop the clause.

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:150-151 — "Two transports appear in the current revision's pages: STDIO and Streamable HTTP, with an older HTTP transport deprecated." This perishable detail of the current revision has no claim in claims.yml stating the transport set. Only the HTTP+SSE reclassification (changelog claim) and an STDIO mention inside the authorization claim exist.
  - Fix: add a ledger claim from the 2026-07-28 transports page that quotes the transport list, or cut the sentence to "the HTTP+SSE transport is deprecated (callout below)".

- [should-fix] src/data/agents_mcp_in_depth_demo.json, item `annotation-trust` — The explanation says "a guarantee that a tool cannot send data out comes from approval, network controls or a sandbox". An approval is not a guarantee, and the source names only two mechanisms. The chapter itself (:207-208) correctly says "comes from network controls or a sandbox".
  - Evidence (cached https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/): "If you need a guarantee that a tool can't exfiltrate data, that's a job for network controls or sandboxing, not a boolean hint."
  - Fix: drop "approval, ".

- [should-fix] Papers' findings in durable prose without year (canon line 228: "stated in durable prose as the paper's, with its year and scope"):
  - 07-subagents-and-multi-agent.mdx:320 — "Kim et al. measured this directly…". Fix: "A 2025 preprint by Kim et al. (260 configurations, six benchmarks) measured…".
  - 07-subagents-and-multi-agent.mdx:329 — "The MAST study annotated execution traces from several multi-agent frameworks…". Fix: "A 2025 study (MAST) annotated 1,642 execution traces from seven…".
  - 06-skills-and-instructions.mdx:417-418 — "One study of thousands of repositories found…". Fix: "A 2026 study of 2,853 repositories found…".
  - 08-coding-agents-as-systems.mdx:488-490 — "In the one randomized trial in this guide's evidence, experienced developers expected AI to speed them up…". Fix: "In the one randomized trial in this guide's evidence (2025; 16 experienced open-source developers on their own mature projects)…".

### Nit

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:199-201 — "A server cannot know which of the two forms a given client puts in front of the model" is stated as permanent. The ledger's roadmap source says "a server developer today has no way to know". Fix: "A server cannot know today…".

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:205-206 and :548 — "a host must treat annotations from a server it does not trust as untrusted" and "no host should trust them". The spec assigns the duty to the client: "clients MUST consider tool annotations to be untrusted unless they come from trusted servers" (cached 2026-07-28 tools page). In a chapter that teaches roles by their duties, write "client".

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:31 — The label for https://openai.com/index/harness-engineering/ says "(accessed 2026-12-07)". The page is dated: "OpenAI February 11, 2026". Ch 8:32 gives "(2026-02-11)". Fix: use the page date.

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:430-431 — The callout calls the Galster study "a preprint". The arXiv comment says: "based on 'Configuring Agentic AI Coding Tools: An Exploratory Study' published in Proceedings of the 3rd ACM/IEEE International Conference on AI-powered Software (AIware 2026)". Fix: "an extended arXiv version (v5) of a paper published at AIware 2026".

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:318-319 — "the one benchmark of skills" implies there is only one in the world. Fix: "the one benchmark of skills in this guide's evidence".

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:323 — "Two adopters' docs say the same thing". One of the two is Anthropic, which originated the format (per the agentskills.io quote at :346-347). Fix: "Two vendors' docs say…".

- [nit] src/data/agents_skills_and_instructions_demo.json, item `nested-precedence` — "as the AGENTS.md site and several agents document it". The chapter (:135) says "two coding agents' docs". Fix: "two agents".

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:464 — "raised inference cost by over a fifth" drops the source's "on average" ("increasing inference cost by over 20% on average"). Fix: "by over a fifth on average".

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:302-303 — "Only one vendor publishes multiples". Fix: "Only one vendor in this guide's evidence publishes multiples".

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:388 — "R² of 0.373 across the six benchmarks, a modest fit". "A modest fit" is the guide's gloss inside a callout that otherwise reports the paper. Fix: move it out of the callout, or write "(this guide reads that as a modest fit)".

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:393-394 — "run with GPT-4-series and Claude-series models". The source says "two main model families (GPT-4 series and Claude series)". MAST-Data also includes Qwen2.5 and CodeLlama traces (its Table 1; abstract: "across models (GPT4, Claude 3, Qwen2.5, CodeLlama)"). Fix: "run mainly with GPT-4-series and Claude-series models".

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:335-336 — "none of the 15 pull requests it reviewed by hand": "it" reads as the agent, the nearest subject. Ch 11:498 has it right ("METR reviewed"). Fix: "that METR reviewed by hand".

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:405-406 — "roughly 1,500 pull requests opened and merged by three engineers driving Codex". The post says "with a small team of just three engineers driving Codex … the throughput has increased as the team has grown to now seven engineers". Fix: "by a team that started at three engineers driving Codex".

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:370-372 — "Two preprints with different setups disagree". The canon (ruling 6) calls them conflicting, so the word is allowed. But they agree on task success ("does not generally improve" / "comparable task completion") and measure cost differently (inference cost +20% on average, against median runtime −28.64% and output tokens −16.58%). Fix: "…agree that task success did not clearly change, and differ on cost, which they measure differently".

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx frontmatter (:14-23, :36-41) — Two labelling problems:
  - The arXiv rows carry no authors (SWE-agent: Yang et al.; Evaluating AGENTS.md: Gloaguen et al.; the AGENTS.md efficiency paper: Lulla et al.; SWE-Bench Pro: Deng et al.; SWE-Bench Pro V2: Dan et al.; Terminal-Bench: Merrill et al.).
  - Two pairs of rows cite the same Codex page twice under different URLs and labels, and resolve to the same cache:
    - :16 and :22, learn.chatgpt.com and developers.openai.com `agent-approvals-security.md`, both cache fa9553….
    - :17 and :23, the sandboxing pages.
  - Fix: add authors to the arXiv labels, and keep one URL per Codex page (or label the second as a mirror).

## Verified with no finding (for the record)

- **MCP (Ch 5):**
  - Versioning: 2026-07-28 current; "at least twelve months, or at least ninety days under the policy's expedited-removal exception".
  - Changelog items listed in the callout at :310-324, apart from the omission noted above.
  - Release post: "any request can land on any instance behind a plain round-robin load balancer".
  - Handle guidance: "a handle is a name, not a capability".
  - Security best practices; authorization; extensions; registry; governance callout (Dec. 9, 2025; "is donating" kept in present tense inside the dated callout).
  - Vendor-API callout (Streamable HTTP or HTTP/SSE; Remote MCP only with Streamable HTTP; connector beta).
- **Skills (Ch 6):**
  - Claude Code memory and hooks; Codex AGENTS.md (32 KiB, root down); agents.md (60k, closest wins, "stewarded by the Agentic AI Foundation").
  - GitHub, Gemini GEMINI.md, and the Agent Skills spec (64/1024 characters, ~100 tokens, <5000 tokens, 500 lines, `allowed-tools` experimental).
  - Codex skills (2%, 8,000 characters); Gemini skills and the Antigravity banner; VS Code.
  - SkillsBench v4 (87 tasks, 33.9→50.5, +4.1 to +25.7); Gloaguen v3 (29 Sep 2026); Lulla v2 (28.64%, 16.58%); Galster v5 (2,853 repositories).
- **Multi-agent (Ch 7):**
  - Research-system post (Jun 13, 2025): 90.2%; 4× and 15× against chat; 95%/80%; up to 90%; 50 subagents; scaling rules; lightweight references; "not a good fit today".
  - Claude blog (January 23, 2026): three situations; 3–10× against a single agent; more than 1000 tokens; thoroughness, not speed; planner/implementer/tester/reviewer.
  - Coordination patterns (April 10, 2026): five patterns; "critical details are often lost or summarized away"; termination conditions.
  - Cognition 2025.06.12 and 2026.04.22: 2 bugs per PR, ~58% severe, labelled as a vendor's figures for its own product; "readonly" subagents; no shared context beforehand.
  - Kim et al. v3 (8 Apr 2026): 260 configurations; +80.8% / −70.0%; R² 0.373; 87%. MAST: 1642 traces, 7 frameworks, 14 modes, +15.6% on ProgramDev.
  - OpenAI Agents SDK: `as_tool`, handoffs "for the rest of the turn", nested run does not inherit state. Practical-guide PDF: >15 / <10 tools, one-way handoffs.
  - Claude Code subagents: fork, three layers. Agent teams (experimental, overwrites). Codex subagents (read-heavy first, inherit sandbox).
  - A2A: 1.0.0; release notes "1.0.1 (2026-05-26)"; task states; functional equivalence across bindings; LF press release June 23, 2025; AAIF Growth Stage, August 27, 2026.
- **Coding agents (Ch 8):**
  - Codex agent-loop post (January 23, 2026; exact prefix; linear rather than quadratic; compaction threshold; MCP tools not sandboxed).
  - SWE-agent v3 (300 Lite instances; 10.7 points).
  - Sandbox and permission-mode claims; Codex Cloud (Legacy) two-phase runtime.
  - Harness-engineering figures (0 lines, ~1,500 PRs, ~100-line AGENTS.md, "one big AGENTS.md" failed, worktree, remediation lints, CI on the knowledge base).
  - Codex best practices ("wrong model defaults, or missing tools and connectors").
  - METR August 2025: the page reads "DATE August 13, 2025", and its title matches the label and `source`.
  - OpenAI on SWE-bench Verified (February 23, 2026; 27.6%, 59.4%, 35.5%, 18.8%; "stopped reporting", correctly not widened to "retired").
  - SWE-Bench Pro v2 (1,865 / 41 / 11-12-18); V2 v2 (11 Nov 2026; 480 of 731; 642; 99.4%).
  - Terminal-Bench 2.0 (v1 only, 17 Jan 2026; 89 tasks; <65%).
  - METR RCT v2 (16 developers, 246 tasks, +19%, forecast −24%, estimate −20%); METR February 24, 2026 (57/143/800+).

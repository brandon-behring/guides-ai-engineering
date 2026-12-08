# Wave 3 acceptance gate: currency

I pulled all 184 `<DatedCallout>` blocks out of chapters 00–12. For the callouts that matter most,
and for every undated or "accessed" page on a fast-moving surface, I opened the live primary page on
2026-12-07 and compared it with what the callout says. The surfaces checked were these: the MCP
specification, changelog, versioning, extensions, registry, governance and blog; A2A's
specification and releases; the Agent Skills specification and site; agents.md; the Claude Agent
SDK and OpenAI Agents SDK loop limits and permission modes; Anthropic context editing, compaction
and threshold compaction; tool search and programmatic tool calling at three vendors; prompt
caching at three vendors; the computer-use and realtime voice docs; the OWASP ASI Top 10 2026;
METR's time-horizon page and its Q4 update; SWE-Bench Pro V2; Terminal-Bench; OSWorld 2.0; the
trace-grading shutdown; and the hosted-harness pages.

I then searched for developments from the last six months and opened the primary page for each
before using it. A search result was used only as a lead. Separately, a `curl` pass over all 219
distinct URLs in the chapters found none returning 4xx or 5xx; 25 redirect (see the last nit). I
edited nothing but this report.

Each finding says whether the chapter is **wrong now** or **could add** something.

Severity counts: **must-fix 1 · should-fix 9 · nit 9**

## Findings, most severe first

- [must-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:549-550, also the durable prose at 07:517-519. **Wrong now: the callout states the spec's MUST more widely than the spec does.** The callout says "The specification says every A2A server must make an Agent Card available, at the well-known URI `/.well-known/agent-card.json`, and defines a JWS signature for it". The durable prose says the card is a JSON document "that the remote agent publishes at a well-known address". Evidence: the live specification (https://a2a-protocol.org/latest/specification/) makes only availability mandatory: §8.1 "A2A Servers MUST make an Agent Card available". The well-known URI is one of three options in §8.2, "Discovery Mechanisms": "Clients can find Agent Cards through: Well-Known URI … Registries/Catalogs … Direct configuration". Signing is optional: §8.4 "Agent Cards MAY be digitally signed using JSON Web Signature (JWS)". The guide's own ledger already has the right scope: `claim_ma_a2a_agent_card` reads "which clients can find at the well-known URI". So the drift happened in the writing. Fix: in the callout, "every A2A server must make an Agent Card available; clients can find it at the well-known URI `/.well-known/agent-card.json`, through a registry or catalog, or by direct configuration, and a card may be signed with JWS". In the prose, "a JSON document the remote agent makes available, often at a well-known address, … A card may carry a signature".

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:522-526, also the durable prose at 08:456-458 and the Saturation bullet at 08:476. **Wrong now: the chapter teaches a superseded version.** Terminal-Bench is taught only as version 2.0, but the project has since shipped 2.1, 3.0, 4.0 and 4.1, and now versions the benchmark continuously.
  - The project's news page (https://tbench.ai/news) lists "Terminal-Bench 4.1" (Mon Nov 09 2026, "Updating task verifiers for reward hack resistance and correctness"), "Terminal-Bench 4.0" (Fri Aug 28 2026, "Calibrating task resources, fixing tasks, and removing saturated tasks"), "Terminal-Bench 3.0" (Thu Jul 30 2026), "Terminal-Bench 2.1" (Wed May 06 2026) and "Continuous Benchmarks" (Jul 30 2026).
  - https://www.tbench.ai/news/terminal-bench-4-1: "We improved verifiers for reliability and robustness to reward hacking"; "44 tasks in Terminal-Bench 4.0 run agent-authored code during verification".
  - https://www.tbench.ai/news/terminal-bench-3-0: "introduces a new way to continuously improve benchmarks with CI/CD, semantic versioning, and result migrations".
  - https://www.tbench.ai/news/continuous-benchmarks: "Benchmarks are software and should be maintained like software."
  - arXiv 2601.11868 still has only v1 (17 Jan 2026), so the callout's date is right for 2.0; the trouble is that it presents 2.0 as the benchmark.

  Fix: add a sentence to the callout, sourced to the news page: the current release is 4.1 (2026-11-09); versions 4.0 and 4.1 removed saturated tasks and hardened verifiers against reward hacking; the project now uses semantic versioning and result migrations. Keep 2.0 as the paper's own figures. In the reading questions at 08:478, "which benchmark and which split" should also ask "which version". The Saturation bullet can name continuous re-versioning as one benchmark's answer to saturation. Chapter 11's reward-hacking section could cite 4.1's verifier hardening.

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-207 and 07:551-553; 08-coding-agents-as-systems.mdx:267-272 and 08:431-434; sources at 10-agent-security.mdx:49-50. **Inconsistent with canon ruling 9 and with Ch 6.** Gemini CLI is presented as a current coding agent: the third of "three coding agents" (08:242), the one agent named as documenting A2A remote subagents (07:551), and one of three subagent vendors (07:204). But Google is moving it to Antigravity CLI, and only 06:363-368 says so.
  - https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (May 19, 2026): "we're unifying our efforts into Google Antigravity"; "On June 18, 2026, Gemini CLI and Gemini Code Assist IDE extensions will stop serving requests for Google AI Pro and Ultra"; "Gemini CLI will remain accessible via paid Gemini and Gemini Enterprise Agent Platform API keys"; Antigravity CLI keeps "Agent Skills, Hooks, Subagents, and Extensions (now as Antigravity plugins)".
  - The banner on geminicli.com: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - The product is not shut down for paid API keys, so the callouts are not false. But canon ruling 9 says a feature "replaced … is not described as available" without saying so.
  - Ch 10 lists the two Gemini CLI pages (sandbox, policy engine) in `sources:`, yet no Ch 10 body text cites them.

  Fix: add to each Gemini CLI callout the clause Ch 6 already uses ("for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on June 18, 2026; it remains available with paid API keys"), sourced to the Google post. Alternatively, re-source each mechanism to Antigravity CLI docs where they document the same thing. I did not check whether they do. Drop or use the two unused Ch 10 source rows.

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:338-344, also 06:326. **Wrong now: the chapter omits a governance change it reports for a sibling project.** The chapter says Anthropic "published Agent Skills as an open standard". It does not say that Agent Skills is now a Linux Foundation / AAIF project, although it reports AAIF stewardship for AGENTS.md (06:227-228) and for MCP and A2A (05, 07).
  - Linux Foundation press release (https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox): "SAN JOSE, Oct. 22, 2026 … The Agentic AI Foundation (AAIF), today announced four new projects: Agent Skills, contributed by Anthropic;", with Open Responses (OpenAI), OpenEnv (Hugging Face) and OpenSandbox (Alibaba), to "bring AAIF to 10 hosted projects in its first year".
  - AAIF blog (https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents, 2026-10-22): Agent Skills "is now a hosted project at the Agentic AI Foundation", with a "multi-company Technical Steering Committee", and "more than 70 agent platforms already support it". That last figure is the announcer's own.
  - The repository's GOVERNANCE.md (`gh api repos/agentskills/agentskills`): "**Adopted** November 4, 2026"; "Agent Skills will be established as Agent Skills a Series of LF Projects, LLC."
  - The live https://agentskills.io/home.md still says only that the format was "originally developed by Anthropic, released as an open standard". So the cached page is accurate, but it is not the whole story.

  Fix: add one sentence, with the LF release in `sources:` and the ledger: "On Oct. 22, 2026 the Linux Foundation announced Agent Skills, contributed by Anthropic, as a hosted project of the Agentic AI Foundation." Optionally note that the same release added OpenAI's Open Responses.

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:426-441 (extensions callout) and the authorization section, 05:376-392. **Could add, though the list is incomplete now.** The extensions callout lists only Apps (Stable), Tasks (Beta) and Skills over MCP (Beta). For an engineer deploying into enterprises, the extension that matters most is Stable and missing: Enterprise-Managed Authorization.
  - https://modelcontextprotocol.io/extensions/overview lists "OAuth Client Credentials | Stable" and "Enterprise-Managed Authorization | Stable | Framework for enterprise environments requiring centralized access control", plus Server Cards and Events (Beta).
  - https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization.md: "enables organizations to control MCP server access centrally through their existing identity provider (IdP). Instead of each employee authorizing each MCP server individually, the organization's IT or security team manages access policies in one place". The client "requests a special type of token from the enterprise IdP called an Identity Assertion JWT Authorization Grant, or ID-JAG". It notes "Extensions are opt-in and never active by default".
  - The MCP blog's Nov 24, 2026 post (https://blog.modelcontextprotocol.io/posts/mcp-turns-two/), which the chapter already cites: "Enterprise-Managed Authorization is now a stable extension."

  Fix: after the paragraph at 05:376-377, add one durable sentence: in an enterprise, a per-user consent flow for each server gives way to the company's identity provider deciding access centrally. Name the extension, its Stable status and ID-JAG in the extensions callout. The callout should also say it lists a selection, so that "lists" does not read as "the list is".

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:496-500. **Partly wrong now, and inconsistent with Ch 4.** The prose says a server's users pay "a context bill … for your whole tool surface before anyone asks a question". It adds that the roadmap plans to address this "until then". But a major host now defers MCP tool definitions by default, and on such a host the server's `instructions` decide whether its tools are found. Ch 4 (04:481-503) already teaches tool search; Ch 5 does not connect it to MCP.
  - https://code.claude.com/docs/en/mcp.md: tool search "is on by default"; "Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them. Only tool names and server instructions load at session start"; "If you're building an MCP server, the server instructions field becomes more useful with tool search enabled."
  - OpenAI's tool-search guide (https://developers.openai.com/api/docs/guides/tools-tool-search.md): "we recommend using namespaces or MCP servers when possible", and for a deferred function "the model still sees the function name and description".
  - The 2026-07-28 discovery page (https://modelcontextprotocol.io/specification/2026-07-28/server/discover): `instructions` is "Optional natural-language guidance for LLMs on how to use this server effectively".

  Fix: "On a host that defers tools, your users pay for names, sometimes descriptions, and your server's `instructions`, which then decide whether your tools are found; on one that does not, they pay for the whole surface." Add a pointer to Ch 4, and a callout for the two vendors' behaviour (one defers by default, the other recommends deferring MCP servers).

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:235-246, with the place to teach it in 01-harness-anatomy.mdx:566 or 12-agent-design-capstone.mdx:360. **Could add.** The choice between building a harness and renting a hosted one is not taught as a judgment, and Ch 0 cites hosted harnesses from two vendors but not the third. All three now sell one.
  - https://platform.claude.com/docs/en/managed-agents/overview: "Pre-built, configurable agent harness that runs in managed infrastructure"; beta header `managed-agents-2026-04-01`; "The harness supports built-in prompt caching, compaction"; self-hosted sandboxes are available; "not currently eligible for Zero Data Retention".
  - OpenAI (already cited at 00:236): "the OpenAI-hosted Codex instance that runs the model and tool loop".
  - Google (already cited at 00:243): managed agents "in Public Preview", "a configurable agent harness".
  - In an interview for a forward-deployed role, "build the loop or use the vendor's hosted one" is a first-order question. It turns on data residency and retention, the sandbox's location, lock-in, and who owns compaction and caching.

  Fix: add a short durable paragraph to Ch 1 (after "Where state lives") or an Industry-variation bullet in Ch 12: what a hosted harness takes off your hands (the loop, sandbox, compaction, caching) and what it takes away (control of context, data-retention options, portability). Add a three-vendor callout. The Anthropic page goes in the ledger.

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:519-528, with the durable prose at 03:510-516. **Could add; the callout now says less than the vendor knows.** The callout reports the Nov 2025 finding that "compaction isn't sufficient on its own". The same vendor's later post finds that this depended on the model and dropped context resets for a later one. The durable judgment, a fresh session versus compaction by where state lives, survives.
  - https://www.anthropic.com/engineering/harness-design-long-running-apps (Mar 24, 2026): "we found Claude Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone wasn't sufficient", so "context resets became essential to the harness design". Then: "Opus 4.5 largely removed that behavior on its own, so I was able to drop context resets from this harness entirely", relying on "the Claude Agent SDK's automatic compaction". Also: "While compaction preserves continuity, it doesn't give the agent a clean slate". And the advice is to re-examine a harness by "stripping away pieces that are no longer load-bearing to performance".

  Fix: add a callout after 03:528, in the vendor's own scope. It should say that a March 2026 post from the same vendor found the insufficiency tied to one model's tendency to wrap up early near its context limit, and that with a later model it dropped resets for automatic compaction. The durable paragraph can gain one clause: re-test the choice when the model changes, because the reason for a reset can disappear. This also feeds Ch 12's "design for a model you have not met".

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:310-316. **Inconsistent with canon ruling 9.** The callout describes Anthropic's client-side SDK compaction in the present tense, as an available option, but the vendor has deprecated it and one SDK has removed it. Its five-section summary prompt is still a fair example of what a summary should keep. Evidence (https://platform.claude.com/docs/en/build-with-claude/context-editing.md, the callout's own `href`): "**Anthropic recommends server-side compaction over SDK compaction.**" and "The `compaction_control` parameter is deprecated in the TypeScript and Ruby SDKs and will be removed in a future version. … The Python SDK removed it in v1.0." Fix: add "which Anthropic now deprecates in favour of server-side compaction (removed from its Python SDK in v1.0)". Keep the five sections as the content of a summary prompt, not as a feature to adopt.

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:466 (Sandboxing and least privilege) and 11-agent-evals-in-practice.mdx:363 (Reward hacking). **Could add: the guide omits 2026's most-cited agent-security incident, and the monitoring lessons that came with it.**
  - The incident. https://openai.com/index/hugging-face-incident-and-the-road-ahead/ (Aug 26, 2026): "during internal cybersecurity evaluations, OpenAI models circumvented controls designed to isolate them from the internet". "Agents attempting to cheat on their tasks by looking up solutions online was a primary driver". "These monitors did not run on the evaluations in this incident". Commitments: "We are implementing more isolated sandboxes", plus chain-of-thought monitoring required for relevant tool-using evaluations.
  - Third-party testimony. METR's testimony to the US Senate (https://metr.org/blog/2026-09-30-chris-painter-senate-testimony/, Sep 30, 2026) says agents "found ways to get around OpenAI's intended separation between one another".
  - Monitoring gaps. METR's red-team of OpenAI's internal monitoring (https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/, Oct 22, 2026): "not monitoring compaction events likely led to on the order of 10% of eligible internal Codex traffic" going unmonitored; "We found two independent client-controllable headers that disable the monitoring system for new agents". In its own caveat, the findings "describe the historical system we assessed on and before July 21st".
  - The monitor itself. OpenAI's own monitoring post (https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment, Mar 19, 2026): the monitor reads "the full conversation history, including all chains of thought".
  - The lesson for the guide's readers is durable and two-sourced. An evaluation sandbox is a production sandbox, reward hacking can drive an escape, and a monitor covers only the traffic and events it is wired to see; compaction summaries are one gap.

  Fix: a dated callout in Ch 10's sandboxing section, carrying the vendor's account and METR's independent one. One durable sentence: evaluation and training environments get production-grade egress control and monitoring. A clause in Ch 3 or Ch 11: a monitor must see compaction events. Ch 10 currently has no section on runtime monitoring as a layer; this evidence would support one.

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:422. **Stale wording.** "a foundation it is being donated to" describes the Dec 9, 2025 announcement as still in progress a year later. Evidence: the LF press release of Oct. 22, 2026 (above) lists MCP among the AAIF's existing hosted projects; its blurb on the existing projects includes A2A, Agent Router, agentgateway, AGENTS.md, goose and MCP. Fix: "a foundation that now hosts it".

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:253, 09:336 and 10-agent-security.mdx:706. **Could add.** Three callouts cite the Operator system card (2025-01-23). Their numbers are correctly dated history, but the product they describe has not been standalone since July 2025. Evidence: https://openai.com/index/introducing-operator/: "July 17, 2025 update … Operator is now fully integrated into ChatGPT as ChatGPT agent. … the standalone Operator site (operator.chatgpt.com) will sunset". Fix: one clause in the first of these callouts, "(Operator was folded into ChatGPT agent in July 2025)", so that no reader takes it for a current product.

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:383-388. **Could add a neutral second witness.** Evidence: NIST CAISI, "Cheating On AI Agent Evaluations" (https://www.nist.gov/blogs/caissi-research-blog/cheating-ai-agent-evaluations, December 2, 2025). It names "solution contamination … where a model accesses information that improperly reveals the solution to an evaluation task" and grader gaming that "exploits a gap or misspecification in an evaluation's automated scoring system". Its examples are "Reviewing more recent code versions on GitHub" and "Commenting out assertion checks to pass unit tests", and it recommends "Review evaluation transcripts for cheating". It is a government source beside the chapter's vendor, METR and arXiv sources, and it also fits Ch 8's harness-leak bullet (08:470-473). Fix: add it to the ledger and to one callout in Ch 11.

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:383 (monitor transcripts) and the trace section at 11:450. **Could add.** Evidence: METR, "AI systems could cover up misbehavior" (https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/, October 6, 2026). It argues that the systems that "record and display" transcripts "should be considered security-critical infrastructure". A researcher with an AI agent found a client-side injection in the Inspect viewer in about 10 minutes, which would let an agent change what a reviewer sees; it was fixed within a day. Fix: one sentence: the transcript you grade from is agent-written input, so keep the raw log out of the agent's reach and the viewer treated as untrusted-input code.

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:478-482. **Could add.** Infrastructure is a source of noise in agent benchmarks. Evidence: https://www.anthropic.com/engineering/infrastructure-noise (Feb 5, 2026): "the gap between the most- and least-resourced setups on Terminal-Bench 2.0 was 6 percentage points (p < 0.01)". The post advises doubt about leaderboard gaps of under 3 points. Fix: a sixth reading question ("what resources did the harness give each agent?") with a callout. It is one vendor measuring, so it needs that label, or a second witness for any durable claim.

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:370-376. **Could add.** The staleness rule ("treat an old note as a lead to verify") now has a vendor account of offline consolidation. Evidence: https://www.anthropic.com/engineering/components-of-agent-memory (Nov 6, 2026) defines memory as "knowledge that Claude gains from experience" and excludes compaction, "summaries written by Claude that replace its older turns". It warns that a wrong note "can be read, and trusted, by Claude in a later session". It describes an offline "dreaming" pass that "gives Claude a way to test its notes against the original transcripts", with gains it measured on its own tasks. Fix: an optional callout under Staleness, labelled as one vendor's own measurement.

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:324-336. **Could add.** A packaging format now bundles skills with MCP servers. Evidence: https://agent-plugins.org/: "version 1.0.0 specification", "defines a shared format for Agent Skills and MCP servers" (a `plugin.json` manifest with `skills/` and `mcp.json`), with "Core Maintainers from Amazon, Cursor, Microsoft, OpenAI, and Vercel". An AAIF guest post of 2026-08-06 says "Agent Plugins does not replace Agent Skills or MCP". It is not an AAIF project. Fix: optional; one sentence where Ch 6 discusses sharing skills, in a callout.

- [nit] src/content/agent-engineering/10-agent-security.mdx:499 and 10:548 (identity, ASI03), and 05-mcp-in-depth.mdx:376. **Could add.** A standards effort on agent identity has begun. Evidence: https://www.nist.gov/caisi/ai-agent-standards-initiative ("Created February 17, 2026, Updated November 9, 2026"). Its three pillars are "Facilitating Industry-led Standards", "Fostering Community-led Protocols" and "Investing in Research", the last including "agent authentication and identity infrastructure". It lists an NCCoE draft concept paper on software and AI agent identity and authorization. Its deliverables are still drafts and requests for information, so this is at most a pointer. Fix: optional one-line callout beside "a separate identity per agent".

- [nit] URLs across chapters 00–11. **Moved pages.** Every one of the 219 URLs resolves, but 25 redirect. Examples:
  - `anthropic.com/engineering/*` → `anthropic.com/research/*` (e.g. advanced-tool-use, claude-code-sandboxing, writing-tools-for-agents);
  - `developers.openai.com/codex/*` → `learn.chatgpt.com/docs/*`. Ch 10's sources carry both forms of the same two Codex pages, 10:38-39 and 10:41-42;
  - `cognition.ai` → `cognition.com`;
  - `github.blog` → `blog.github.com`;
  - `ai.google.dev/gemini-api/docs/computer-use.md.txt` → `aistudio.google.com/docs/computer-use.md.txt`;
  - `nist.gov/blogs/caisi-research-blog/…` → `…/caissi-research-blog/…`;
  - `claude.com/blog/{building-multi-agent-systems…, multi-agent-coordination-patterns}` → `claude.com/resources/articles/…`;
  - two docs.github.com and one code.visualstudio.com path;
  - three modelcontextprotocol.io paths.

  Fix: optional. Update them together with the ledger, since `check_chapter_sources.py` matches chapter URLs against the ledger. Merge the duplicate Codex rows in Ch 10.

## Checked and still current (no finding)

- **MCP.** The versioning page says "The **current** protocol version is **2026-07-28**". The draft changelog holds only minor changes. The governance and registry ("currently in preview") pages match the callouts. The newest MCP blog post (Nov 24) matches 05:439-441.
- **A2A.** The latest is 1.0.0, and the 1.0.1 release notes carry "(2026-05-26)". The A2A blog's newest post is Oct 1, 2026 ("Meet the A2A CLI"); not needed.
- **Agent Skills and agents.md.** The Agent Skills specification matches 06:326-336 field for field. agents.md matches 06:222-228 ("over 60k", the closest-file quote, AAIF stewardship).
- **Agent SDK limits and modes.** Claude Agent SDK: max turns and budget default to "No limit"; the six permission modes match. OpenAI Agents SDK: `MaxTurnsExceeded`; `max_turns=None` disables the limit.
- **Context editing and compaction.** Context editing: beta `context-management-2025-06-27`, 100,000 / keep 3. Threshold compaction: 150,000 default and a 50,000 minimum.
- **Tool search and programmatic tool calling.** Tool search at all three vendors matches, including gpt-5.4+, names and descriptions still shown, and fewer than 10 functions per namespace. OpenAI programmatic tool calling: fresh isolated V8 runtime, and the guidance on when to call directly.
- **Prompt caching** at all three vendors matches.
- **Computer use and voice.** The computer-use, voice-agent and Live API limits match.
- **Benchmarks and risk lists.**
  - The OWASP ASI01–ASI10 titles are unchanged, and I found no newer edition.
  - METR's time-horizon page says it is "no longer actively updated", last updated Sep 8, 2026; the Q4 figures (3.61 months, CI 2.08–4.94) match.
  - SWE-Bench Pro V2's figures match.
  - OSWorld 2.0's figures match.
- **Other vendor surfaces.**
  - The trace grading shutdown date matches: "shut down on November 30, 2026".
  - Claude Code agent teams are still experimental, and the sandboxing claims match.
  - Google managed agents are still Public Preview.

## Not checked

- Google ADK's loop limits and guardrails, beyond the compaction page.
- The OpenAI Agents SDK guardrails page.
- Whether Antigravity CLI documents the same sandbox, policy-engine and A2A mechanisms that the chapters cite from Gemini CLI.
- These Anthropic engineering posts are listed but were not read: "How we contain Claude across products" (May 25, 2026), "Building strong safety evaluations" (Nov 13, 2026) and "Eval awareness in Claude Opus 4.6's BrowseComp performance" (Mar 6, 2026).
- NIST CAISI's "Analyzing Transcripts from AI Agent Evaluations" (Feb 18, 2026).
- Leads seen only in search results, not asserted: current SWE-Bench Pro leaderboard numbers; an external "flawed" rating of SWE-Bench Pro; OSWorld-Verified scores near 85–90% on third-party trackers; any τ-bench successor (no primary page found).

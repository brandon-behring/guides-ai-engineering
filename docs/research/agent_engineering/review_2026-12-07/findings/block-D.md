# Wave 3 review findings: block-D

Counts: **must-fix 3 · should-fix 24 · nit 14**

## must-fix

- [must-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:218-221 (and quiz `outside-the-sandbox`, src/data/agents_coding_agents_as_systems_demo.json:28) — The passage reads: "Tools that run in the harness or on a server, such as file-edit tools, MCP servers and hooks, are outside it; two vendors say so of their own agents." The quiz says "an MCP server's tools or the harness's own file tools, are outside it, as two vendors' docs say of their own agents". Only one vendor says file tools are outside. The other says its sandbox covers built-in file operations, so attributing this to "two vendors" is false for file tools.
  - Evidence:
    - Claude Code sandboxing (claim_ma_cc_sandbox): "The sandbox covers shell commands only." … "Claude's file tools, MCP servers, and hooks".
    - Codex sandboxing (https://developers.openai.com/codex/concepts/sandboxing.md, cached): "The sandbox applies to spawned commands, not just to built-in file operations."
    - Codex agent-loop post: "other tools, such as those provided from MCP servers, are not sandboxed by Codex".
    - So both vendors agree only on MCP tools.
  - Fix:
    - :218-221: "Tools that run in the harness or on a server can sit outside it. Both vendors say MCP servers' tools are outside their sandboxes. One vendor's file-edit tools and hooks also run outside, while the other's sandbox also covers its built-in file operations."
    - Quiz: "Tools that run elsewhere, such as an MCP server's tools, are outside it, as two vendors' docs say of their own agents (one vendor's file tools are outside too)."
  - _Reviewer: facts-2._

- [must-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:550-551 — The callout says: "The specification says every A2A server must make an Agent Card available, at the well-known URI `/.well-known/agent-card.json`." That turns one of three discovery mechanisms into a MUST.
  - Evidence: the cached A2A spec §8.1 says "A2A Servers MUST make an Agent Card available." §8.2 says "Clients can find Agent Cards through: Well-Known URI: Accessing https://{server_domain}/.well-known/agent-card.json … Registries/Catalogs … Direct Configuration: Pre-configured Agent Card URLs or content". §14.3 constrains only what that URI returns if it is served: "The resource at this URI MUST return an AgentCard object".
  - Fix:
    - Callout: "The specification says every A2A server must make an Agent Card available; clients find it at the well-known URI `/.well-known/agent-card.json`, in a registry, or by direct configuration, and the specification defines a JWS signature for it."
    - Durable bullet at :518 ("publishes at a well-known address"): add "or lists in a registry".
  - _Reviewer: facts-2._

- [must-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:549-550, also the durable prose at 07:517-519. **Wrong now: the callout states the spec's MUST more widely than the spec does.** The callout says "The specification says every A2A server must make an Agent Card available, at the well-known URI `/.well-known/agent-card.json`, and defines a JWS signature for it". The durable prose says the card is a JSON document "that the remote agent publishes at a well-known address". Evidence: the live specification (https://a2a-protocol.org/latest/specification/) makes only availability mandatory: §8.1 "A2A Servers MUST make an Agent Card available". The well-known URI is one of three options in §8.2, "Discovery Mechanisms": "Clients can find Agent Cards through: Well-Known URI … Registries/Catalogs … Direct configuration". Signing is optional: §8.4 "Agent Cards MAY be digitally signed using JSON Web Signature (JWS)". The guide's own ledger already has the right scope: `claim_ma_a2a_agent_card` reads "which clients can find at the well-known URI". So the drift happened in the writing. Fix: in the callout, "every A2A server must make an Agent Card available; clients can find it at the well-known URI `/.well-known/agent-card.json`, through a registry or catalog, or by direct configuration, and a card may be signed with JWS". In the prose, "a JSON document the remote agent makes available, often at a well-known address, … A card may carry a signature".
  - _Reviewer: currency._

## should-fix

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:515-519 (with :470-473 and frontmatter :39) — The issue-465 callout leaves out that SWE-bench's maintainers acknowledged the leak and later reported it fixed in SWE-bench Verified. Its last sentence makes the remedy look like SWE-Bench Pro V2's: "SWE-Bench Pro V2's hardened protocol is designed so that agents cannot retrieve upstream fixes."
  - Evidence (the cached issue page, comments of the "Member" role): closji, Sep 4, 2025: "We're adapting the harness and building new images very shortly". ofirpress, Feb 3, 2026: "This issue has been fixed in SWE-bench Verified by @carlosejimenez. It has been fixed in SWE-bench Multilingual". The page shows the issue Closed.
  - Fix:
    - Add to the callout: "SWE-bench's maintainers acknowledged it the next day and reported on February 3, 2026 that it had been fixed in SWE-bench Verified."
    - Keep the V2 sentence as a second, independent hardening.
    - The durable bullet (:470-473) is fine as a mechanism.
    - The frontmatter label (:39) can then cite the maintainer response, which settles the T2/T3 question for this row.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:415-416 — The callout reads: "**The post's own caveat:** this behaviour depends heavily on the specific structure and tooling of that repository". It follows straight after the pattern-replication sentence, so it reads as a caveat on pattern replication or on the whole experiment. In the post, it qualifies only the end-to-end autonomy list.
  - Evidence (cached https://openai.com/index/harness-engineering/): "the repository recently crossed a meaningful threshold where Codex can end-to-end drive a new feature. Given a single prompt, the agent can now: Validate … Merge the change This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment—at least, not yet. Entropy and garbage collection … Codex replicates patterns".
  - Fix: "**The post's own caveat**, on the team's report that Codex can now drive a feature end to end from a single prompt (reproduce, fix, validate, open, revise and merge a pull request): that behaviour depends heavily on …".
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:315-318 (and quiz `green-tests`) — The prose reads: "one study of an agent's pull requests on real open-source tasks found that changes which passed the maintainers' tests still needed fixing before anyone would merge them". "Before anyone would merge them" widens the source. The mergeability judgments are METR's own rough estimates, not maintainers' decisions, on 15 hand-reviewed PRs from 18 tasks with one early-2025 agent.
  - Evidence (cached METR update, Aug 13, 2025):
    - "these estimates are made by comparing the agent's PRs to the reference human PR, and are not done by the original PR authors. These estimates should be interpreted as a very rough/high variance, subjective judgment"
    - "When filtering to runs where the agent passed the human-written test cases, we estimate that these PRs would take on average 26 minutes to fix (with a minimum time of 15 minutes)."
  - Rule: CLAUDE.md rule 2 (never widen a sample). Canon line 228 ("with its year and scope").
  - Fix:
    - Prose: "a 2025 study of one agent's pull requests on 18 real open-source tasks judged that even the changes which passed the maintainers' tests needed further work before they would be mergeable (the reviewers' own rough estimate)."
    - Quiz: "…found changes that passed the maintainers' tests and that its reviewers still judged not mergeable as-is."
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:537-538 — The callout quotes "a speedup of -18% with a confidence interval between -38% and +9%" verbatim, with no gloss. In METR's convention the figures are percentage changes in task completion time, so negative means faster: the 2025 "+19% (CI +2% to +39%)" was a slowdown and −18% is a reduction in time. A reader who sees "a speedup of −18%" next to a slowdown of +19% will read the sign backwards. The brief names METR's sign convention as a check point.
  - Evidence (cached https://metr.org/blog/2026-02-24-uplift-update/): "Our raw results show some evidence for speedup. Our early 2025 study found the use of AI causes tasks to take 19% longer, with a confidence interval between +2% and +39%. For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% …".
  - Fix: after the quotes, add "(METR reports these as changes in task completion time, so a negative figure means tasks took less time with AI, on the same scale on which the 2025 study's +19% meant they took longer)".
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:302-303 — "Tests the agent writes after its own change tend to confirm what the change does." This empirical generalisation has no source in the ledger and no judgment label.
  - Rule: canon ruling 5, "Judgment is labelled as judgment"; CLAUDE.md rule 1.
  - Fix: "Tests the agent writes after its own change can only confirm what the change does, since they are written from it: this guide's reasoning, not a measured result." Alternatively, cite a ledger source.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:332-335 and :339-340 — The prose says: "Its authors report … that multi-agent systems' gains over a single agent, or over simple best-of-N sampling, often remain minimal". It also says "both papers found the gains over a single agent smaller or less dependable". In MAST this is a motivating statement that cites earlier work, and it is scoped to popular benchmarks. It is not a MAST measurement.
  - Evidence (cached https://arxiv.org/html/2503.13657):
    - Abstract: "their performance gains on popular benchmarks are often minimal".
    - Introduction: "their performance gains often remain minimal compared to single-agent frameworks [18] or simple baselines like best-of-N sampling [19]".
    - MAST's own measurements are failure annotations: "1642 annotated execution traces", 14 modes.
  - Fix:
    - :332-335: "…and, citing earlier work, that multi-agent systems' gains on popular benchmarks over a single agent or simple best-of-N sampling are often minimal."
    - :339-340: "and both papers report gains over a single agent that are smaller or less dependable than the architectures promise (MAST citing earlier benchmark results, Kim et al. measuring them)."
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:392 and :30 — The MAST callout uses `asOf="2026-12-07" accessed`, and the frontmatter label reads "(accessed 2026-12-07)" with no authors. The cached page is dated.
  - Evidence: the cached https://arxiv.org/html/2503.13657 header reads "arXiv:2503.13657v3 [cs.AI] 26 Oct 2025 Why Do Multi-Agent LLM Systems Fail? Mert Cemri Melissa Z. Pan Shuyi Yang Lakshya A Agrawal …". The canon (line 185) says "An arXiv page's date is its 'last revised' line"; an undated page uses `accessed`, and this page is not undated.
  - Fix:
    - Callout: `asOf="2025-10-26"`, drop `accessed`, and add "(Cemri et al., arXiv 2503.13657 v3)".
    - Label: "Cemri et al. — Why Do Multi-Agent LLM Systems Fail? (MAST), arXiv 2503.13657 v3 (2025-10-26)".
    - Or cache `https://arxiv.org/abs/2503.13657` for its "last revised" line and cite that.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:210 and :13 — The same Anthropic post appears in this guide under two URLs and two source strings.
  - Ch 7 cites `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents` with `source="Anthropic Engineering, Effective context engineering for AI agents"`.
  - Ch 2 (:168, :475) and Ch 3 (:324, :405) cite `https://www.anthropic.com/research/effective-context-engineering-for-ai-agents` with "Anthropic, Effective context engineering for AI agents".
  - The ledger caches two copies (both "Published Sep 29, 2025"). This breaks the spirit of "one source string per URL" (canon line 187) and doubles the ledger entry.
  - Fix: use the one URL Ch 2 and Ch 3 use, and the same `source` string, in Ch 7's callout and frontmatter (or move all three chapters to the canonical /engineering/ URL in one change).
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:222-226 and the callout :271-276 — The prose says "Three vendors' frameworks and docs let a parent call a specialist … and keep control; one of them also documents the other choice, handing control to the specialist". This undercounts: Google's ADK also documents handing control over. The callout lists only ADK's task and single-turn modes and omits the default mode, which is that hand-over.
  - Evidence:
    - Cached https://adk.dev/workflows/patterns/index.md: "Coordinator using LLM Transfer … Coordinator's LLM should call transfer_to_agent(agent_name='Billing')".
    - Cached https://adk.dev/workflows/collaboration/index.md: "***Chat***: Full user interaction, manual return to parent agent (default, current behavior) - ***Task***: … - ***Single-turn:*** …".
  - Fix:
    - :224-225: "two of them also document the other choice, handing control to the specialist".
    - Callout: "…a sub-agent runs in a chat mode (the default: full user interaction, returning to the parent only when handed back), a task mode, which may ask the user for clarification and returns to the parent automatically, or a single-turn mode…".
    - Name `transfer_to_agent` as the LLM-driven delegation mechanism.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-206 and :552-554; src/content/agent-engineering/08-coding-agents-as-systems.mdx:267-272 — Gemini CLI appears as a current coding agent in three callouts with no scope. Ch 6 records from the ledger that it has been replaced for some users. The pages cited in Ch 7 and 8 (subagents.md, remote-agents.md, sandbox.md, policy-engine.md) carry no such banner; the skills page does.
  - Evidence: Ch 6:368, and claims.yml:3034 "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - Fix: in one of the Ch 8 and Ch 7 callouts that name Gemini CLI, add the same scoped sentence Ch 6 carries ("Google's docs say that for unpaid-tier and Google One users Gemini CLI was replaced by Antigravity CLI on June 18th, 2026"), so the guide does not present it as current for everyone in three chapters and as replaced in a fourth.
  - _Reviewer: facts-2._

- [should-fix] Papers' findings in durable prose without year (canon line 228: "stated in durable prose as the paper's, with its year and scope"):
  - 07-subagents-and-multi-agent.mdx:320 — "Kim et al. measured this directly…". Fix: "A 2025 preprint by Kim et al. (260 configurations, six benchmarks) measured…".
  - 07-subagents-and-multi-agent.mdx:329 — "The MAST study annotated execution traces from several multi-agent frameworks…". Fix: "A 2025 study (MAST) annotated 1,642 execution traces from seven…".
  - 06-skills-and-instructions.mdx:417-418 — "One study of thousands of repositories found…". Fix: "A 2026 study of 2,853 repositories found…".
  - 08-coding-agents-as-systems.mdx:488-490 — "In the one randomized trial in this guide's evidence, experienced developers expected AI to speed them up…". Fix: "In the one randomized trial in this guide's evidence (2025; 16 experienced open-source developers on their own mature projects)…".
  - _Reviewer: facts-2._
  - _Shared with block C: edit only your own files._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:522-526, also the durable prose at 08:456-458 and the Saturation bullet at 08:476. **Wrong now: the chapter teaches a superseded version.** Terminal-Bench is taught only as version 2.0, but the project has since shipped 2.1, 3.0, 4.0 and 4.1, and now versions the benchmark continuously.
  - The project's news page (https://tbench.ai/news) lists "Terminal-Bench 4.1" (Mon Nov 09 2026, "Updating task verifiers for reward hack resistance and correctness"), "Terminal-Bench 4.0" (Fri Aug 28 2026, "Calibrating task resources, fixing tasks, and removing saturated tasks"), "Terminal-Bench 3.0" (Thu Jul 30 2026), "Terminal-Bench 2.1" (Wed May 06 2026) and "Continuous Benchmarks" (Jul 30 2026).
  - https://www.tbench.ai/news/terminal-bench-4-1: "We improved verifiers for reliability and robustness to reward hacking"; "44 tasks in Terminal-Bench 4.0 run agent-authored code during verification".
  - https://www.tbench.ai/news/terminal-bench-3-0: "introduces a new way to continuously improve benchmarks with CI/CD, semantic versioning, and result migrations".
  - https://www.tbench.ai/news/continuous-benchmarks: "Benchmarks are software and should be maintained like software."
  - arXiv 2601.11868 still has only v1 (17 Jan 2026), so the callout's date is right for 2.0; the trouble is that it presents 2.0 as the benchmark.

  Fix: add a sentence to the callout, sourced to the news page: the current release is 4.1 (2026-11-09); versions 4.0 and 4.1 removed saturated tasks and hardened verifiers against reward hacking; the project now uses semantic versioning and result migrations. Keep 2.0 as the paper's own figures. In the reading questions at 08:478, "which benchmark and which split" should also ask "which version". The Saturation bullet can name continuous re-versioning as one benchmark's answer to saturation. Chapter 11's reward-hacking section could cite 4.1's verifier hardening.
  - _Reviewer: currency._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-207 and 07:551-553; 08-coding-agents-as-systems.mdx:267-272 and 08:431-434; sources at 10-agent-security.mdx:49-50. **Inconsistent with canon ruling 9 and with Ch 6.** Gemini CLI is presented as a current coding agent: the third of "three coding agents" (08:242), the one agent named as documenting A2A remote subagents (07:551), and one of three subagent vendors (07:204). But Google is moving it to Antigravity CLI, and only 06:363-368 says so.
  - https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (May 19, 2026): "we're unifying our efforts into Google Antigravity"; "On June 18, 2026, Gemini CLI and Gemini Code Assist IDE extensions will stop serving requests for Google AI Pro and Ultra"; "Gemini CLI will remain accessible via paid Gemini and Gemini Enterprise Agent Platform API keys"; Antigravity CLI keeps "Agent Skills, Hooks, Subagents, and Extensions (now as Antigravity plugins)".
  - The banner on geminicli.com: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - The product is not shut down for paid API keys, so the callouts are not false. But canon ruling 9 says a feature "replaced … is not described as available" without saying so.
  - Ch 10 lists the two Gemini CLI pages (sandbox, policy engine) in `sources:`, yet no Ch 10 body text cites them.

  Fix: add to each Gemini CLI callout the clause Ch 6 already uses ("for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on June 18, 2026; it remains available with paid API keys"), sourced to the Google post. Alternatively, re-source each mechanism to Antigravity CLI docs where they document the same thing. I did not check whether they do. Drop or use the two unused Ch 10 source rows.
  - _Reviewer: currency._
  - _Shared with block C, E: edit only your own files._

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:404-406 (and companion/src/mini_harness/tools.py:444-445)
  — The retry policy for a timeout makes no exception for writes.
  - **What is wrong.** The policy reads "a timeout or a dropped connection: retry once, and report the outage if it
    fails again". Ch 4 presents it as "the part teams most often forget" (:401-402). For a write, a timeout does not
    say whether the write happened, so a blind retry can start the same refund twice.
  - **Evidence.**
    - LLM App Engineering Ch 8 teaches the remedy: make writes idempotent, so that "starting the same refund twice
      returns the same confirmation, not a second payout" (src/content/llm-app-engineering/08-agents-tool-use.mdx:170-173).
    - Ch 4's own practice marks `start_refund` "idempotent" (04:620), and the capstone's quiz warns about duplicate
      refunds. But no principle section of this guide says it, and the one rule it states points the other way.
    - The companion carries the same gap. `_default_hint` returns "retry once; if it fails again, report the outage
      instead of retrying" for any `TimeoutError`. It is passed the `ToolSpec`, whose `writes` field "changes
      something outside the agent" (tools.py:63-64), and ignores it.
  - **Fix.**
    - Change the bullet to: "retry a read once; for a write, check whether it happened before trying again, or retry
      only if the tool is idempotent".
    - Link LLM App Engineering Ch 8.
    - Branch `_default_hint` on `spec.writes`, with a test, so that the printed policy and the companion agree.
  - _Reviewer: pedagogy._
  - _Shared with block C, companion: edit only your own files._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:472-490 and :516-541 (with 08:200-278) —
  Sandboxing is taught twice, from the same vendor pages.
  - **What is wrong.** Ch 8 and Ch 10 quote the same facts:
    - the shell sandbox is off by default, covers shell only and can read credential files (08:256-261, 10:534-537);
    - the defaults are no network and workspace-only writes (08:247-249, 10:522-523);
    - subprocesses are covered (08:249-250, 10:521-522);
    - MCP tools run outside the sandbox (08:251-252, 10:485-487);
    - credentials are kept out of cloud runs, with the legacy two-phase runtime (08:234-238 and :275-277,
      10:481-483 and :525-528).
  - 10:475-483 also restates 08:203-206 and 08:234-238.
  - **Evidence.** The overlap starts in the canon: "sandbox and approvals" goes to Ch 8 and "sandboxing" to Ch 10
    (docs/guide-06-agent-engineering.md:157, :159).
  - **Fix.** Record one split in the canon:
    - Ch 10 owns what any sandbox must cover: enforced by the OS, every subprocess, filesystem and network both,
      credentials outside, and an allowlist only as narrow as its widest entry.
    - Ch 8 keeps the coding-agent questions and the per-vendor defaults callout, and links to Ch 10.
    - Cut 10:516-541 to what Ch 8 lacks: why both kinds of isolation are needed; "a risk reducer, not a complete
      isolation boundary"; broad domains as an exfiltration path; managed egress.
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:360-363 and :419-447 (with 06:120-158,
  06:222-259) — Ch 8 re-teaches Ch 6's instruction files.
  - **What is wrong.**
    - Item 5 restates "Instructions enforce nothing" (06:128-133) nearly word for word, and the Pitfall says it a
      third time (08:122-124).
    - :419-435 repeats four claims Ch 6 already quotes from the same pages:
      - under 200 lines, and "may pick one arbitrarily" (06:152-158);
      - AGENTS.md read only as a fallback (06:244-249);
      - one agent's root-down concatenation with a 32 KiB cap (06:236-242);
      - another agent's loading rules (06:251-259).
    - :437-447 repeats the "60k projects", "closest wins" and stewardship facts (06:222-234).
  - **Evidence.** The canon tells Ch 8 to link "Ch 6 for instruction files" (docs/guide-06-agent-engineering.md:157).
  - **Fix.**
    - Item 5 becomes one sentence: an instruction file is context, not a control (Chapter 6); a must-hold rule needs a
      hook, a deny rule or a CI check.
    - Cut :419-435 to the one clause about pointing must-hold rules to a hook, a deny rule or a managed setting.
    - Cut the AGENTS.md half of :437-447.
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
  - _Shared with block A, E: edit only your own files._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:495-508 (with 08:315-319, 08:332-340,
  08:493-502) — METR's tests-versus-mergeable result and OpenAI's SWE-bench Verified audit each get a full callout in
  both Ch 8 and Ch 11.
  - **What is wrong.**
    - The pairs agree in `asOf`, source string and scope. Both say "stopped reporting", and both keep METR's "very
      rough, high-variance, subjective". So nothing contradicts.
    - But 11:495-502 is a near-verbatim copy of 08:332-340.
    - And Ch 11's durable sentence (:476-478) does not turn on the specifics.
  - **Evidence.** The canon's "One home per claim" (docs/guide-06-agent-engineering.md:188-193).
  - **Fix.**
    - Ch 8 is home for both.
    - Cut 11:495-508.
    - Add "(Chapter 8 gives both cases)" with a link at :476-478.
    - Keep the URLs in `sources:`.
    - Keep the METR clause at :489-492, which serves Ch 11's own point about isolating trials.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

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
  - _Shared with block A, B, C: edit only your own files._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:234-238, :251 (with 03:434-517,
  09:286, 09:424, 11:276, 11:313, 12:153, 12:252, 12:268) — "Hand-off" carries four meanings across the guide:
  - Ch 3's session **hand-off note**, the only meaning the canon defines (docs/guide-06-agent-engineering.md:68-69);
  - Ch 7's **control transfer** between agents (one SDK's term);
  - **escalation to a person** in Ch 9 ("which actions need a hand-off to the person", 09:286), Ch 11 ("hand-offs
    with nothing checked", 11:276, :313) and Ch 12 ("a hand-off to a person", 12:153);
  - Ch 9's **stage boundaries** in a chained voice pipeline ("cuts the hand-offs", 09:424).
  - Ch 12 uses two of these within a hundred lines (12:153, 12:268).
  - **Evidence.** The canon's rule for the parallel case: "never use one word for another" (:64-67).
  - **Fix.**
    - Keep "hand-off note" for Ch 3.
    - Ch 7: "a control hand-off (one SDK's term …)" at first use.
    - Ch 9, 11 and 12: "escalate to a person" or "an escalation".
    - 09:424: "cuts the conversions between stages".
  - _Reviewer: pedagogy._
  - _Shared with block B, E, F: edit only your own files._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:475-489 — A just-in-time callout carries
  Ch 7's isolation claims: the sub-agent's "condensed summary, often 1,000–2,000 tokens" and the SDK line on how the
  parent's context grows. Ch 7 quotes the same post at 07:210. **Fix:** cut both clauses; the bullet at :467-470
  already links Ch 7.
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:167-182 — The computed demo sits inside
  the principle section "Isolation is the point" with no `## See it: …` heading.
  - **Evidence.** The canon: "A demo sits in its own unanchored `## See it: …` section after the material it shows"
    (docs/guide-06-agent-engineering.md:224-225). Every other chapter complies, and `check_chapter_shape.py` does not
    catch this.
  - **Fix.** Add `## See it: one task inline and delegated` before :167, and keep "The working rule …" (:184) after
    it. The position works; only the heading is missing.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:297-406, :408-507 — Each of the two
  central sections carries five callouts. **Fix:**
  - Cut :400-406: "maximize a single agent first", already made at :338-339, plus a tool-overload figure that is Ch 4's
    topic.
  - Cut the review-agent statistic in :465-476 ("2 bugs per pull request, roughly 58% of them severe"), which no rule
    uses.
  - Trim :190-208 to the three agents' one-line statements of the boundary.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:242-278 — At 37 lines, this is the
  longest callout in the guide. It holds three vendors' sandbox defaults, lists of permission modes and a legacy
  runtime, while the prose (:200-240) already teaches every lesson anonymously. **Fix:**
  - One bullet per vendor, with three facts each: sandbox default, what runs outside it, what an unattended ask does.
  - Cut the mode inventories (:262-264, :271-273).
  - Shrink :275-277 to a clause.
  - _Reviewer: pedagogy._

## nit

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:302-303 — "Only one vendor publishes multiples". Fix: "Only one vendor in this guide's evidence publishes multiples".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:388 — "R² of 0.373 across the six benchmarks, a modest fit". "A modest fit" is the guide's gloss inside a callout that otherwise reports the paper. Fix: move it out of the callout, or write "(this guide reads that as a modest fit)".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:393-394 — "run with GPT-4-series and Claude-series models". The source says "two main model families (GPT-4 series and Claude series)". MAST-Data also includes Qwen2.5 and CodeLlama traces (its Table 1; abstract: "across models (GPT4, Claude 3, Qwen2.5, CodeLlama)"). Fix: "run mainly with GPT-4-series and Claude-series models".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:335-336 — "none of the 15 pull requests it reviewed by hand": "it" reads as the agent, the nearest subject. Ch 11:498 has it right ("METR reviewed"). Fix: "that METR reviewed by hand".
  - _Reviewer: facts-2._
  - _Shared with block F: edit only your own files._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:405-406 — "roughly 1,500 pull requests opened and merged by three engineers driving Codex". The post says "with a small team of just three engineers driving Codex … the throughput has increased as the team has grown to now seven engineers". Fix: "by a team that started at three engineers driving Codex".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:370-372 — "Two preprints with different setups disagree". The canon (ruling 6) calls them conflicting, so the word is allowed. But they agree on task success ("does not generally improve" / "comparable task completion") and measure cost differently (inference cost +20% on average, against median runtime −28.64% and output tokens −16.58%). Fix: "…agree that task success did not clearly change, and differ on cost, which they measure differently".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx frontmatter (:14-23, :36-41) — Two labelling problems:
  - The arXiv rows carry no authors (SWE-agent: Yang et al.; Evaluating AGENTS.md: Gloaguen et al.; the AGENTS.md efficiency paper: Lulla et al.; SWE-Bench Pro: Deng et al.; SWE-Bench Pro V2: Dan et al.; Terminal-Bench: Merrill et al.).
  - Two pairs of rows cite the same Codex page twice under different URLs and labels, and resolve to the same cache:
    - :16 and :22, learn.chatgpt.com and developers.openai.com `agent-approvals-security.md`, both cache fa9553….
    - :17 and :23, the sandboxing pages.
  - Fix: add authors to the arXiv labels, and keep one URL per Codex page (or label the second as a mirror).
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:383-388. **Could add a neutral second witness.** Evidence: NIST CAISI, "Cheating On AI Agent Evaluations" (https://www.nist.gov/blogs/caissi-research-blog/cheating-ai-agent-evaluations, December 2, 2025). It names "solution contamination … where a model accesses information that improperly reveals the solution to an evaluation task" and grader gaming that "exploits a gap or misspecification in an evaluation's automated scoring system". Its examples are "Reviewing more recent code versions on GitHub" and "Commenting out assertion checks to pass unit tests", and it recommends "Review evaluation transcripts for cheating". It is a government source beside the chapter's vendor, METR and arXiv sources, and it also fits Ch 8's harness-leak bullet (08:470-473). Fix: add it to the ledger and to one callout in Ch 11.
  - _Reviewer: currency._
  - _Shared with block F: edit only your own files._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:478-482. **Could add.** Infrastructure is a source of noise in agent benchmarks. Evidence: https://www.anthropic.com/engineering/infrastructure-noise (Feb 5, 2026): "the gap between the most- and least-resourced setups on Terminal-Bench 2.0 was 6 percentage points (p < 0.01)". The post advises doubt about leaderboard gaps of under 3 points. Fix: a sixth reading question ("what resources did the harness give each agent?") with a callout. It is one vendor measuring, so it needs that label, or a second witness for any durable claim.
  - _Reviewer: currency._

- [nit] Papers cited without a year, which the canon's convention asks for (docs/guide-06-agent-engineering.md:227-230):
  - src/content/agent-engineering/07-subagents-and-multi-agent.mdx:320 ("Kim et al.");
  - 07:329 ("The MAST study");
  - 09-computer-use-and-voice.mdx:514 ("Stivers and colleagues").
  - **Fix:** add the year.
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:198-201 — A callout introduces a *fork*, "a
  subagent that inherits the entire conversation", right after the durable definition says a sub-agent starts with
  "none of the parent's history" (:129-131). **Fix:** cut it, or add that a fork buys parallelism and cache reuse,
  not isolation, so it is not a sub-agent in this guide's sense.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:487-491, :528-540 — The callout on the
  developer RCT has six confidence intervals in 13 lines. The durable sentence is the only one on the site, so keep
  it. **Fix:** shrink the callout to one result with its interval, and the follow-up's verdict.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:302 — The link to Working with AI's
  `preregistration` chapter (published) is apt, but the canon's cross-link list (docs/guide-06-agent-engineering.md:205)
  does not name it. **Fix:** update the canon.
  - _Reviewer: pedagogy._

- [nit] One page cited under two URLs:
  - Anthropic's context-engineering post appears at `anthropic.com/engineering/…` with the source "Anthropic
    Engineering" (07:210), and at `anthropic.com/research/…` with the source "Anthropic" (nine uses in Ch 2 and 3).
  - Codex docs appear at `developers.openai.com/codex/…` (Ch 6, 10) and at `learn.chatgpt.com/docs/…` (Ch 7, 8).
  - The ledger's per-URL `chapters:` list cannot find every use (docs/guide-06-agent-engineering.md:187-193).
  - **Fix:** one URL and one source string per page.
  - _Reviewer: pedagogy._

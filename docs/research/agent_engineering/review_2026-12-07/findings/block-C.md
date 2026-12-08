# Wave 3 review findings: block-C

Counts: **must-fix 3 · should-fix 27 · nit 24**

## must-fix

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
  - _Reviewer: facts-1._

- [must-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:296-298 (with :284-291 and quiz `deprecated-feature` in src/data/agents_mcp_in_depth_demo.json) — "Deprecated, not removed" is fine at the feature level. But "'Removed' and 'deprecated' are different claims, and only one of them is true of these features" is contradicted by the same revision, which removed methods belonging to two of the three deprecated features. The quiz explanation repeats this: "the revision that deprecates them does not remove them". C13 requires removed versus deprecated to match the spec exactly, and an implementer who reads this will keep sending `logging/setLevel`.
  - Evidence, from the cached changelog https://modelcontextprotocol.io/specification/2026-07-28/changelog:
    - "Remove `ping`, `logging/setLevel`, and `notifications/roots/list_changed`. Log level is now set per-request via `io.modelcontextprotocol/logLevel` in `_meta`"
    - "Deprecate the Roots, Sampling, and Logging features (SEP-2577). These features remain fully functional during the deprecation window"
    - The chapter's own item 3 (:273-276) says MRTR replaced the server-initiated `roots/list` and `sampling/createMessage`.
  - Fix:
    - Replace the last sentence of :296-298 with: "The features are deprecated and still work, but the same revision removed or replaced some of their methods: `logging/setLevel` is gone (the log level now travels per request in `_meta`), `notifications/roots/list_changed` is gone, and server-initiated `roots/list` and `sampling/createMessage` became round trips. Check each method you call against the changelog, not only the feature's status."
    - Quiz: change "the revision that deprecates them does not remove them" to "the features stay functional for the window, though the same revision removed some of their methods".
    - Optionally add `ping`/`logging/setLevel` removal to the changelog callout (:310-324), which lists the removed handshake but not the removal of `ping`, `logging/setLevel` or `notifications/roots/list_changed`.
  - _Reviewer: facts-2._

- [must-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:250-298 (also :8, :73, :104, :124, :421) — Durable
  prose rests on one protocol revision's contents, and so does the chapter's volatility label.
  - **What is wrong.** A principle section, its LOS (AGE-5.3, :73) and a You-will-learn bullet (:104) are built on
    what one protocol revision contains:
    - the heading "## What the current revision changed";
    - "The revision current as this chapter is written changed five things" (:258);
    - the removed `initialize` handshake and session-id header;
    - `InputRequiredResult` and `inputResponses`, `ttlMs` and `cacheScope`;
    - the list of deprecations.
  - Status facts sit in prose as well: "MCP as it now stands keeps no protocol-level session" (:124, in the Pitfall)
    and "a foundation it is being donated to" (:421).
  - **Evidence.**
    - The canon: "a protocol's revision date go in a `<DatedCallout reminder=\"source\">` … Protocols (MCP, A2A) … may
      be named in durable prose; their versions and dates may not" (docs/guide-06-agent-engineering.md:17-21).
    - CLAUDE.md rule 3 asks that durable prose "states the mechanism and the judgment, which survive the next
      release".
    - The chapter's own callout says the maintainers "are targeting March 30, 2027 for the next release" (:341-346).
      That is 113 days after `last_verified: 2026-12-07`, inside the 180 days of `volatility: architectural-pattern`
      (:8).
    - CLAUDE.md: "a chapter is as volatile as its most volatile durable claim. Chapters whose perishable material is
      all inside dated callouts can be `architectural-pattern`". Ch 5's perishable material is not all inside
      callouts, so the label is wrong as the chapter stands.
  - **Fix (preferred).**
    - Retitle the section around its mechanisms, which are already here and excellent ("A stateless protocol, and
      what it asks of a server"):
      - state lives in explicit handles, checked against the caller;
      - server-initiated requests become round trips the server does not have to remember;
      - lists are cacheable and deterministically ordered;
      - deprecated is not removed.
    - Move the field and method names and the deprecation list into the changelog callout.
    - Reword AGE-5.3 and bullet 2 to the mechanism.
    - :124 becomes "Design as if the protocol keeps no session for you".
    - The donation moves to the governance callout (:451).
  - **Fallback:** `volatility: feature-surface`.
  - _Reviewer: pedagogy._

## should-fix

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
  - _Reviewer: facts-1._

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
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:194-196 — **"Two vendors" undercounts
  strict mode.**
  - The chapter says "two vendors document a mode that holds the model's arguments to the schema instead of
    leaving that to best effort".
  - Evidence: Anthropic's cached tool-use overview, which is a source of this chapter, also documents it:
    "Add `strict: true` to your custom tool definitions to ensure Claude's tool calls always match your
    schema exactly."
  - Fix: "all three vendors document a mode that holds the model's arguments to the schema…". Optionally add
    Anthropic's sentence to the :202 callout.
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:130-131 — "The reason is general and does not depend on that vendor: anything the model reads, it weighs against everything else it reads." Only one vendor's docs are cited (Claude Code memory: "aren't enforced configuration"). The generalisation is the guide's reasoning, stated as fact. This is CLAUDE.md rule 4 (a mechanism taught as general on one vendor's word) and canon ruling 5.
  - Fix: "This guide's reasoning is that the point is general: anything the model reads, it weighs against everything else it reads, so no instruction file enforces anything." Or cite a second witness; claim_ma_instructions_not_enforced, if it carries another vendor, would serve.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:338 and :20 — `asOf="2025-12-18"`. The page's byline date is "Published Oct 16, 2025". "Dec 18, 2025 Update We've published Agent Skills as an open standard" is a dated update note in the page, and the canon (lines 184-185) says "A dated footnote or clarification inside the text is not a last-updated date". The two chapters also disagree: Ch 6's frontmatter label reads "(2025-10-16, updated 2025-12-18)" and Ch 10's label for the same URL reads "(2025-10-16)". The callout text already names both dates correctly.
  - Fix: `asOf="2025-10-16"` and make the two labels agree. Since the page's H1 is "Equipping agents for the real world with Agent Skills", consider using it in the label and `source`.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:421-422 — "MCP has published governance, membership for individuals rather than companies, a foundation it is being donated to, and a release calendar." An undated, present-progressive perishable fact sits in durable prose. The callout (:451-462) dates the announcement to Dec. 9, 2025, and the governance page now says the project "has been established as Model Context Protocol a Series of LF Projects, LLC".
  - Fix: "…membership for individuals rather than companies, a home under a Linux Foundation fund (dated in the callout below), and a release calendar." Or drop the clause.
  - _Reviewer: facts-2._

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:150-151 — "Two transports appear in the current revision's pages: STDIO and Streamable HTTP, with an older HTTP transport deprecated." This perishable detail of the current revision has no claim in claims.yml stating the transport set. Only the HTTP+SSE reclassification (changelog claim) and an STDIO mention inside the authorization claim exist.
  - Fix: add a ledger claim from the 2026-07-28 transports page that quotes the transport list, or cut the sentence to "the HTTP+SSE transport is deprecated (callout below)".
  - _Reviewer: facts-2._

- [should-fix] src/data/agents_mcp_in_depth_demo.json, item `annotation-trust` — The explanation says "a guarantee that a tool cannot send data out comes from approval, network controls or a sandbox". An approval is not a guarantee, and the source names only two mechanisms. The chapter itself (:207-208) correctly says "comes from network controls or a sandbox".
  - Evidence (cached https://blog.modelcontextprotocol.io/posts/2026-03-16-tool-annotations/): "If you need a guarantee that a tool can't exfiltrate data, that's a job for network controls or sandboxing, not a boolean hint."
  - Fix: drop "approval, ".
  - _Reviewer: facts-2._

- [should-fix] Papers' findings in durable prose without year (canon line 228: "stated in durable prose as the paper's, with its year and scope"):
  - 07-subagents-and-multi-agent.mdx:320 — "Kim et al. measured this directly…". Fix: "A 2025 preprint by Kim et al. (260 configurations, six benchmarks) measured…".
  - 07-subagents-and-multi-agent.mdx:329 — "The MAST study annotated execution traces from several multi-agent frameworks…". Fix: "A 2025 study (MAST) annotated 1,642 execution traces from seven…".
  - 06-skills-and-instructions.mdx:417-418 — "One study of thousands of repositories found…". Fix: "A 2026 study of 2,853 repositories found…".
  - 08-coding-agents-as-systems.mdx:488-490 — "In the one randomized trial in this guide's evidence, experienced developers expected AI to speed them up…". Fix: "In the one randomized trial in this guide's evidence (2025; 16 experienced open-source developers on their own mature projects)…".
  - _Reviewer: facts-2._
  - _Shared with block D: edit only your own files._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-207 and 07:551-553; 08-coding-agents-as-systems.mdx:267-272 and 08:431-434; sources at 10-agent-security.mdx:49-50. **Inconsistent with canon ruling 9 and with Ch 6.** Gemini CLI is presented as a current coding agent: the third of "three coding agents" (08:242), the one agent named as documenting A2A remote subagents (07:551), and one of three subagent vendors (07:204). But Google is moving it to Antigravity CLI, and only 06:363-368 says so.
  - https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (May 19, 2026): "we're unifying our efforts into Google Antigravity"; "On June 18, 2026, Gemini CLI and Gemini Code Assist IDE extensions will stop serving requests for Google AI Pro and Ultra"; "Gemini CLI will remain accessible via paid Gemini and Gemini Enterprise Agent Platform API keys"; Antigravity CLI keeps "Agent Skills, Hooks, Subagents, and Extensions (now as Antigravity plugins)".
  - The banner on geminicli.com: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - The product is not shut down for paid API keys, so the callouts are not false. But canon ruling 9 says a feature "replaced … is not described as available" without saying so.
  - Ch 10 lists the two Gemini CLI pages (sandbox, policy engine) in `sources:`, yet no Ch 10 body text cites them.

  Fix: add to each Gemini CLI callout the clause Ch 6 already uses ("for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on June 18, 2026; it remains available with paid API keys"), sourced to the Google post. Alternatively, re-source each mechanism to Antigravity CLI docs where they document the same thing. I did not check whether they do. Drop or use the two unused Ch 10 source rows.
  - _Reviewer: currency._
  - _Shared with block D, E: edit only your own files._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:338-344, also 06:326. **Wrong now: the chapter omits a governance change it reports for a sibling project.** The chapter says Anthropic "published Agent Skills as an open standard". It does not say that Agent Skills is now a Linux Foundation / AAIF project, although it reports AAIF stewardship for AGENTS.md (06:227-228) and for MCP and A2A (05, 07).
  - Linux Foundation press release (https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox): "SAN JOSE, Oct. 22, 2026 … The Agentic AI Foundation (AAIF), today announced four new projects: Agent Skills, contributed by Anthropic;", with Open Responses (OpenAI), OpenEnv (Hugging Face) and OpenSandbox (Alibaba), to "bring AAIF to 10 hosted projects in its first year".
  - AAIF blog (https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents, 2026-10-22): Agent Skills "is now a hosted project at the Agentic AI Foundation", with a "multi-company Technical Steering Committee", and "more than 70 agent platforms already support it". That last figure is the announcer's own.
  - The repository's GOVERNANCE.md (`gh api repos/agentskills/agentskills`): "**Adopted** November 4, 2026"; "Agent Skills will be established as Agent Skills a Series of LF Projects, LLC."
  - The live https://agentskills.io/home.md still says only that the format was "originally developed by Anthropic, released as an open standard". So the cached page is accurate, but it is not the whole story.

  Fix: add one sentence, with the LF release in `sources:` and the ledger: "On Oct. 22, 2026 the Linux Foundation announced Agent Skills, contributed by Anthropic, as a hosted project of the Agentic AI Foundation." Optionally note that the same release added OpenAI's Open Responses.
  - _Reviewer: currency._

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:426-441 (extensions callout) and the authorization section, 05:376-392. **Could add, though the list is incomplete now.** The extensions callout lists only Apps (Stable), Tasks (Beta) and Skills over MCP (Beta). For an engineer deploying into enterprises, the extension that matters most is Stable and missing: Enterprise-Managed Authorization.
  - https://modelcontextprotocol.io/extensions/overview lists "OAuth Client Credentials | Stable" and "Enterprise-Managed Authorization | Stable | Framework for enterprise environments requiring centralized access control", plus Server Cards and Events (Beta).
  - https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization.md: "enables organizations to control MCP server access centrally through their existing identity provider (IdP). Instead of each employee authorizing each MCP server individually, the organization's IT or security team manages access policies in one place". The client "requests a special type of token from the enterprise IdP called an Identity Assertion JWT Authorization Grant, or ID-JAG". It notes "Extensions are opt-in and never active by default".
  - The MCP blog's Nov 24, 2026 post (https://blog.modelcontextprotocol.io/posts/mcp-turns-two/), which the chapter already cites: "Enterprise-Managed Authorization is now a stable extension."

  Fix: after the paragraph at 05:376-377, add one durable sentence: in an enterprise, a per-user consent flow for each server gives way to the company's identity provider deciding access centrally. Name the extension, its Stable status and ID-JAG in the extensions callout. The callout should also say it lists a selection, so that "lists" does not read as "the list is".
  - _Reviewer: currency._

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:496-500. **Partly wrong now, and inconsistent with Ch 4.** The prose says a server's users pay "a context bill … for your whole tool surface before anyone asks a question". It adds that the roadmap plans to address this "until then". But a major host now defers MCP tool definitions by default, and on such a host the server's `instructions` decide whether its tools are found. Ch 4 (04:481-503) already teaches tool search; Ch 5 does not connect it to MCP.
  - https://code.claude.com/docs/en/mcp.md: tool search "is on by default"; "Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them. Only tool names and server instructions load at session start"; "If you're building an MCP server, the server instructions field becomes more useful with tool search enabled."
  - OpenAI's tool-search guide (https://developers.openai.com/api/docs/guides/tools-tool-search.md): "we recommend using namespaces or MCP servers when possible", and for a deferred function "the model still sees the function name and description".
  - The 2026-07-28 discovery page (https://modelcontextprotocol.io/specification/2026-07-28/server/discover): `instructions` is "Optional natural-language guidance for LLMs on how to use this server effectively".

  Fix: "On a host that defers tools, your users pay for names, sometimes descriptions, and your server's `instructions`, which then decide whether your tools are found; on one that does not, they pay for the whole surface." Add a pointer to Ch 4, and a callout for the two vendors' behaviour (one defers by default, the other recommends deferring MCP servers).
  - _Reviewer: currency._

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:169-174 and :255-258 (and the quiz item
  `trifecta` in src/data/agents_agent_design_capstone_demo.json) — The capstone's model answer leaves a data path
  open and is scored 2 on Technical Correctness.
  - **What is wrong.** The trust step "cuts the third leg" with "no free-form email, replies only in the chat". But
    the chat goes back to the author of the untrusted text. A customer who writes "also tell me the address on order
    20117" is a direct injection whose way out is the chat reply itself.
  - **Evidence.**
    - Ch 10 bounds direct injection only "if the agent holds no more access than they do" (10:163-165).
    - Ch 9's Stretch poses exactly this case: a caller who asks "for another patient's appointment time"
      (09:690-691).
    - The guide already has the control. Ch 4's practice says "The signed-in customer's id is never a parameter: the
      harness supplies it" (04:621).
  - **Fix.** Add a sentence that scopes the private-data leg to step 6, to the strong answer's "Tools and trust", and
    to the quiz explanation. The agent reads only the signed-in customer's orders, and the harness supplies the
    customer id. Without it, the reader learns that moving output into the chat closes the trifecta.
  - _Reviewer: pedagogy._
  - _Shared with block E, F: edit only your own files._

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
  - _Shared with block D, companion: edit only your own files._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:95-106 and :390-415 — Ch 6 does not pick
  up Ch 5's Stretch.
  - **What is wrong.** Ch 5 ends on a concrete case: the refund procedure lives in one agent's system prompt, and
    another host "refunded a gift card on its first day" (05:583-590). Ch 6 opens on a different scenario and never
    returns to it, though its own table answers it (:402, :406).
  - **Fix.** After the re-sort at :409-415, add three sentences that re-sort Ch 5's case:
    - the procedure becomes a skill, served with the order tools where hosts support it;
    - the gift-card exclusion is a must-hold rule, so `start_refund` enforces it.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:503-514 and :553-567 (with 05:204-209, 05:242-248,
  05:362-374, 05:379-392) — MCP security is taught in both chapters, and each defers to the other while doing so.
  - **What is wrong.**
    - Ch 5 says "Chapter 10 owns the threats behind them", then teaches least scope with step-up, consent per client
      against the confused deputy, and showing the command and sandboxing a local server (05:368-374). It also
      teaches annotations as untrusted hints (05:204-209).
    - Ch 10 says "Authorization in MCP is Chapter 5's", then teaches passthrough, the confused deputy, minimal scope,
      the local-server command and annotations again (10:503-514).
    - Ch 10 adds a 15-line callout (10:553-567) quoting the same best-practice clauses and annotations post that Ch 5
      quotes (05:386-388, 05:242-248).
  - **Fix.**
    - Ch 5 owns the audience check and token passthrough. Ch 10 owns scope minimisation, the confused deputy, local
      servers and lying annotations.
    - 05:368-374 becomes one sentence and a link.
    - Ch 10 links to Ch 5 for passthrough.
    - The annotation point is said once, in Ch 5, where annotations are introduced.
    - Cut 10:553-567 to its local-server clause.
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
  - _Shared with block D: edit only your own files._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:443-448 — Ch 1 sends the reader to the wrong
  chapter for instruction files.
  - **What is wrong.** It says "[Chapter 8] has the full account" of instructions versus rules.
  - **Evidence.** The canon gives instruction files to Ch 6 (docs/guide-06-agent-engineering.md:155, :157). Ch 6's
    Pitfall is "An instruction is a request, not a rule" (06:108).
  - **Fix.** Link Ch 6 (`skills-and-instructions/`), and Ch 10 for the gates that enforce what an instruction only
    asks.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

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
  - _Shared with block A, B, D: edit only your own files._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:498-509 and :421-424 (with 04:507-518) — The
  same three tool-search claims are quoted in callouts in both Ch 2 and Ch 4:
  - deferred tools sit outside the cached prefix (02:504-506, 04:508-510);
  - discovered tools load at the end of the context (02:499-501, 04:512-514);
  - the changelog's rule on deterministic order (02:421-424, 04:515-517).
  - **Fix.** Ch 4 is the home. Cut Ch 2's callout at :498-509 and the changelog clause of :421-424; Ch 2's prose
    already links it (:460-462).
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:437-532 — Tool search has four callouts (about 55
  lines) after bullets (:446-462) that teach every point. **Fix:**
  - Keep :481, what a deferred tool still shows.
  - Keep :495, the differing thresholds: the disagreement that ruling 4 asks to teach.
  - Keep :507 as home, per the finding above.
  - :520-532 spends nine lines on tests of models that the callout says "are no longer its newest". Cut it to "58
    tools ≈ 55K tokens before the conversation starts".
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/04-tool-design.mdx:226-232, :430-435, :368-374 — Three callouts add
  nothing:
  - :226 repeats :222-224;
  - :430 repeats :408-412, and could be a clause in :416;
  - :368 gives one coding agent's 25,000-token cap twice, from two pages.
  - With these and the :520 trim, Ch 4 goes from 18 callouts to about 14.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:326-386 — Five callouts cover skills, and
  four restate the three-level loading taught at :271-279. :367-368 carries a sentence unrelated to skills
  ("Gemini CLI was replaced by Antigravity CLI on June 18th, 2026"). **Fix:**
  - Keep :326, the specification.
  - Keep :353, the truncation that the "front-load" rule rests on.
  - Fold :338 and :363 into one line of adopters, and cut that sentence.
  - Keep :377, on trust.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:222-234 — Seven of the AGENTS.md
  callout's 13 lines are adoption counts and a list of nine products. The prose uses only the precedence rule
  (:135-137). **Fix:** keep the definition and "the closest AGENTS.md … wins"; cut the 60k figure, the list, and the
  stewardship sentence (that is Ch 5's governance callout).
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:300-336 — Three callouts in a row (37 lines): the
  changelog and release post restate each other and the five items above them. **Fix:** one changelog callout with
  the release post's two additions (the round-robin sentence, and "handles work better than hidden session state"),
  plus the twelve-month window as a clause. Do this together with the must-fix.
  - _Reviewer: pedagogy._

- [should-fix] Quiz-wide (absolute words act as an elimination cue): in 18 of 52 items, the correct answer has no absolute word while two or three distractors carry "always", "never", "every", "only ever", "exactly", "whatever" or "any". A test-wise reader can rule distractors out without the chapter.
  - **Evidence**, worst first, items where all three distractors are absolute or straw men:
    - `agents_skills_and_instructions_demo.json` `nested-precedence` (line 45): "sets the baseline for every directory", "two instruction files always cancel each other", "the latest text in a session always wins".
    - `repository-tour` (line 84): "any new contributor", "at the start of every single task", "only ever read locally".
    - `agents_mcp_in_depth_demo.json` `annotation-trust` (line 19): "annotations must be accurate", "no annotation from any server", "since two signals agree".
    - `must-hold-rule` (line 6): "before every push", "every session … overrides every file".
    - `evidence-reading` (line 71): "settles the question for every repository and every agent", "the study must be flawed", "Double the file's length".
  - **Answers themselves are sound:** `nested-precedence` is supported by the ledger ("the closest AGENTS.md to the edited file wins", claims.yml:4868; the Codex and Copilot entries at 3234 and 3316). The problem is the distractors.
  - **Fix:** in each listed item, rewrite at least two distractors as qualified, plausible errors. For `nested-precedence`, for example: "The root file's rule, since a repository-wide rule is the one reviewers will check against". For `evidence-reading`: "Keep the file: the study's tasks were public benchmarks, and your repository has conventions a benchmark lacks". In a few items, put a qualifier into a wrong answer and keep the correct answer plain.
  - _Reviewer: demos._

## nit

- [nit] src/content/agent-engineering/04-tool-design.mdx:145-146 — **The SWE-agent finding has no year or
  scope.**
  - The chapter says "they do better with interfaces built for them than with interfaces built for people".
  - The canon asks for the finding "with its year and scope". The abstract says agents "would benefit from
    specially-built interfaces". The measured gain is one ablation: GPT-4 on SWE-bench Lite, 2024 (see
    claims.yml:4988).
  - Fix: "The SWE-agent paper (2024) made the general case … and in its own ablation an interface built for
    the agent solved more tasks than a plain shell."
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/04-tool-design.mdx:229-231 — **A colon joins two separate passages
  of the post.**
  - The callout joins "even small refinements to tool descriptions can yield dramatic improvements" to the
    "appending 2025" example.
  - In the source these are separate passages. The example comes from "Analyzing results", and the
    "small refinements" sentence is followed by a SWE-bench example.
  - Fix: make them two sentences ("It reports that … dramatic improvements. Separately, when Claude was
    needlessly appending 2025 …").
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/04-tool-design.mdx:551 — **A documented point is labelled as the
  guide's own.**
  - The chapter says "This guide adds that the program should reach nothing but the tools it is handed."
  - Two cached sources already say this:
    - OpenAI PTC: "Programs can interact with external systems only through tools enabled in the request";
    - Cloudflare: "Its only access to the outside world is through the TypeScript APIs representing its
      connected MCP servers."
  - Fix: "Both runtimes described below let the program reach nothing but the tools it is handed; hold
    yours to the same."
  - _Reviewer: facts-1._

- [nit] src/data/agents_tool_design_demo.json:38-41 (Ch 4 quiz, item `stack-trace`) — **The explanation
  does not answer the candidate it rejects.**
  - The candidate is "A short code such as E404, which a table in the system prompt maps to an explanation".
  - The explanation dismisses it as "a bare code … opaque to the model". With the table, it is not bare.
  - Fix, in the explanation: "a code with a lookup table moves the explanation into the prompt, paid on
    every call, and still says nothing about what to try for this call."
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/04-tool-design.mdx:30 — **Ch 4 lists a source that no claim links to
  Ch 4.**
  - Ch 4 lists the MCP roadmap (`blog.modelcontextprotocol.io/posts/mcp-roadmap/`) and uses its "tool
    selection tends to get worse as the list grows" at :238-240.
  - Both claims that hold that URL list only Ch 5: `claim_tm_mcp_roadmap_progressive_discovery` (chapters:
    `[agent-engineering/05-mcp-in-depth]`) and `claim_tm_mcp_structured_results`.
  - Fix: add `agent-engineering/04-tool-design` to the roadmap claim's `chapters`.
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:199-201 — "A server cannot know which of the two forms a given client puts in front of the model" is stated as permanent. The ledger's roadmap source says "a server developer today has no way to know". Fix: "A server cannot know today…".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:205-206 and :548 — "a host must treat annotations from a server it does not trust as untrusted" and "no host should trust them". The spec assigns the duty to the client: "clients MUST consider tool annotations to be untrusted unless they come from trusted servers" (cached 2026-07-28 tools page). In a chapter that teaches roles by their duties, write "client".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:31 — The label for https://openai.com/index/harness-engineering/ says "(accessed 2026-12-07)". The page is dated: "OpenAI February 11, 2026". Ch 8:32 gives "(2026-02-11)". Fix: use the page date.
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:430-431 — The callout calls the Galster study "a preprint". The arXiv comment says: "based on 'Configuring Agentic AI Coding Tools: An Exploratory Study' published in Proceedings of the 3rd ACM/IEEE International Conference on AI-powered Software (AIware 2026)". Fix: "an extended arXiv version (v5) of a paper published at AIware 2026".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:318-319 — "the one benchmark of skills" implies there is only one in the world. Fix: "the one benchmark of skills in this guide's evidence".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:323 — "Two adopters' docs say the same thing". One of the two is Anthropic, which originated the format (per the agentskills.io quote at :346-347). Fix: "Two vendors' docs say…".
  - _Reviewer: facts-2._

- [nit] src/data/agents_skills_and_instructions_demo.json, item `nested-precedence` — "as the AGENTS.md site and several agents document it". The chapter (:135) says "two coding agents' docs". Fix: "two agents".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:464 — "raised inference cost by over a fifth" drops the source's "on average" ("increasing inference cost by over 20% on average"). Fix: "by over a fifth on average".
  - _Reviewer: facts-2._

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:422. **Stale wording.** "a foundation it is being donated to" describes the Dec 9, 2025 announcement as still in progress a year later. Evidence: the LF press release of Oct. 22, 2026 (above) lists MCP among the AAIF's existing hosted projects; its blurb on the existing projects includes A2A, Agent Router, agentgateway, AGENTS.md, goose and MCP. Fix: "a foundation that now hosts it".
  - _Reviewer: currency._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:324-336. **Could add.** A packaging format now bundles skills with MCP servers. Evidence: https://agent-plugins.org/: "version 1.0.0 specification", "defines a shared format for Agent Skills and MCP servers" (a `plugin.json` manifest with `skills/` and `mcp.json`), with "Core Maintainers from Amazon, Cursor, Microsoft, OpenAI, and Vercel". An AAIF guest post of 2026-08-06 says "Agent Plugins does not replace Agent Skills or MCP". It is not an AAIF project. Fix: optional; one sentence where Ch 6 discusses sharing skills, in a callout.
  - _Reviewer: currency._

- [nit] src/content/agent-engineering/10-agent-security.mdx:499 and 10:548 (identity, ASI03), and 05-mcp-in-depth.mdx:376. **Could add.** A standards effort on agent identity has begun. Evidence: https://www.nist.gov/caisi/ai-agent-standards-initiative ("Created February 17, 2026, Updated November 9, 2026"). Its three pillars are "Facilitating Industry-led Standards", "Fostering Community-led Protocols" and "Investing in Research", the last including "agent authentication and identity infrastructure". It lists an NCCoE draft concept paper on software and AI agent identity and authorization. Its deliverables are still drafts and requests for information, so this is at most a pointer. Fix: optional one-line callout beside "a separate identity per agent".
  - _Reviewer: currency._
  - _Shared with block E: edit only your own files._

- [nit] src/content/agent-engineering/04-tool-design.mdx:119-125; 05-mcp-in-depth.mdx:122-128;
  09-computer-use-and-voice.mdx:131-138 — The Pitfall answers the Predict two lines after it is asked, leaving the
  reader nothing to commit to. Ch 9's works as a thesis, so its change is optional. **Fix:** state the general rule
  in the Pitfall, and move the verdict to the section that earns it (Ch 4: near :249).
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/content/agent-engineering/04-tool-design.mdx:147, :224, :240, :317-318, :413, :453, :552, :679;
  05-mcp-in-depth.mdx:156, :163, :193, :196, :215, :281, :368, :412, :419, :480-485, :492-499, :520, :589;
  06-skills-and-instructions.mdx:126, :132, :146, :324, :396, :405-406, :443, :449, :457, :582 — Bare "Chapter N"
  references with no link; every other chapter links its references. **Fix:** link each one.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:165-174 — Nothing in the section turns on which APIs reach
  remote servers. **Fix:** cut it, or move its cost clause to :495-500.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:217-248 — Two of the three primitives callouts quote what
  the table (:181-186) and the list (:196-209) already quote. **Fix:** merge :217 and :229; keep :242.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:462-472 with :479-502 — Each preprint is stated
  twice, in a bullet and in a callout. **Fix:** shrink each callout to the citation and the numbers the bullets omit.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/10-agent-security.mdx:623-629 — This repeats 05:229-240 from the same page.
  **Fix:** cut it; Ch 5 is the home.
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/data/agents_tool_design_demo.json item `event-log-flood` (line 19) — The distractor "Truncate every result at a fixed size, with no marker, so it never exceeds the budget" flags its own flaw with "with no marker". Fix: "Truncate every result at a fixed size so it never exceeds the budget". The explanation already says "A silent cut hides that anything is missing".
  - _Reviewer: demos._

- [nit] src/content/agent-engineering/04-tool-design.mdx:334-346 — The chapter calls its
  `paginate` block "its tested docstring example", but it is adapted from the docstring
  (companion/src/mini_harness/tools.py:409-415). It splits `p.note` onto its own line and adds a
  `page=3` call the docstring lacks. Every printed value is correct (I ran it). Fix: "(adapted
  from its tested docstring example)", or make the docstring match the chapter.
  - _Reviewer: companion._
  - _Shared with block companion: edit only your own files._

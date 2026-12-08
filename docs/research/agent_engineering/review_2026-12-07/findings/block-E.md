# Wave 3 review findings: block-E

Counts: **must-fix 4 · should-fix 23 · nit 25**

## must-fix

- [must-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:278-280 — The text says the vendor's tool does something that the vendor's docs tell *your executor* to do. Quote: "One vendor's browser tool builds what the model reads from what the page renders, not from the raw page source, so text hidden from a person does not reach the model." The browser use tool is client-side: the vendor runs no browser and builds no page read, so hidden text reaches the model unless the executor follows the advice. Stated as a property of the tool, this is false, and it overstates a security guarantee. Evidence: browser-use-tool.md, "Client-side tool. Anthropic does not run browser actions or retain page content beyond standard API handling."; "a browser that your application runs"; under precautions, "Build page reads from what the page renders (the accessibility tree or visible text), not raw DOM …". Fix: "One vendor's browser docs tell your executor to build what the model reads from what the page renders (the accessibility tree or visible text), not the raw page source, so that text hidden from a person does not reach the model."
  - _Reviewer: facts-3._

- [must-fix] src/content/agent-engineering/10-agent-security.mdx:485-487 — A statement supported for one vendor is attributed to two. Quote: "In two vendors' coding agents, the sandbox wraps the shell commands the agent runs; tools served by MCP servers run outside it". Evidence:
  - Claude Code supports it: sandboxing.md, "The sandbox covers shell commands only. Claude's file tools, MCP servers, and hooks run outside it."
  - The Codex docs do not. codex/concepts/sandboxing.md says "The sandbox applies to spawned commands, not just to built-in file operations", and says nothing about MCP servers running outside it.
  - agent-approvals-security.md only says, of managed cloud paths, "These command-network controls do not, by themselves, disable hosted web search, apps, or MCP."
  - No claim in claims.yml covers Codex and MCP.

  Fix: "In one vendor's coding agent the sandbox covers shell commands only, and its file tools, MCP servers and hooks run outside it; the other's covers spawned commands and built-in file operations. Read your agent's docs for what its boundary leaves out."
  - _Reviewer: facts-3._

- [must-fix] src/content/agent-engineering/10-agent-security.mdx:481-483 — Durable prose describes a legacy product as current (canon ruling 9), and the statement is unsupported for the current product. Quote: "In both vendors' cloud runs, the secrets the work needs are kept out of the agent's reach: never inside the sandbox in one design, removed before the agent starts in the other." Evidence: agent-approvals-security.md:66, "**Codex Cloud (Legacy)** … Secrets configured for cloud environments are available only during setup and are removed before the agent phase starts." and :67, "**Current Codex Cloud**: See environment variables and network secrets for how credentials are handled during setup and tasks." The callout at 10:526-528 already says "OpenAI's legacy Codex Cloud". Fix: "In one vendor's cloud sandbox the credentials are never inside it; the other's legacy cloud product removed configured secrets before the agent phase. Check how your own platform handles them."
  - _Reviewer: facts-3._

- [must-fix] companion/src/mini_harness/scenarios.py:338-344 (RefundWorld's `fetch_page` spec) —
  The demo's fetch tool can reach any address but is flagged only `untrusted_content=True`. That
  makes the gate demo's "deny" lesson false. The tool's schema asks for "The page's https address",
  and its `fn` (scenarios.py:280-282) accepts any URL. The package's own `ToolSpec` docstring counts
  "a web request" as external communication (tools.py:69-70), and Ch 10 says the same in its own
  words (src/content/agent-engineering/10-agent-security.mdx:333-335: "there are two ways out, not
  one: sending mail, and *fetching a web page*"). With the demo's exact rules and `taint="deny"`, I
  ran: fetch the carrier page, then a send (denied), then a second fetch to an outside address
  carrying the customer record in its query string. That fetch was decided `allow` and executed.
  Events: `('fetch_page','allow',True), ('send_email','deny',False), ('fetch_page','allow',True)`.
  So scripts/build_demo_data.py:2059-2061 (gate_demo.json:226) and 10-agent-security.mdx:654-656,
  "The strictest setting trades the task for the guarantee", claim a guarantee this tool set does
  not have. The "none" lesson (build_demo_data.py:2050-2052) also names `send_email` as the only
  way out.
  Answer to the open question: change the code, the docstrings, the test and the chapter
  sentence, then rebuild the demo.
  (1) scenarios.py:343: add `external_comms=True` to `fetch_page`.
  (2) tools.py:69-70: "The tool can send data out of the system: an email, a message, or any
  network request whose address, query string, headers or body reach a server someone else may
  control (a page fetch included)."
  (3) permissions.py:287-290 (trifecta example): flag `fetch_page` `external_comms=True` and replace
  `trifecta(specs[:2]).missing` with `trifecta(specs[:2]).complete  # True: the fetch is a way out
  too`. permissions.py:382-383 (Gate example): flag the fetch the same way; the printed outputs
  stay the same.
  (4) test_mini_harness.py:362: expect `full.external_comms == ("fetch_page", "send_email")`, and
  add an assertion that a second fetch after taint is escalated.
  (5) Rebuild gate_demo. I ran it with the flag set: every `_claim` still holds, the three traces
  and outcomes do not change (the first fetch runs before anything untrusted is in the context),
  and the "none" lesson now reads "external communication (fetch_page, send_email)".
  (6) 10-agent-security.mdx:658-660: replace the paragraph with "In the demo, `fetch_page` can
  reach any https address, so it is flagged as external communication as well as untrusted
  content: the first fetch runs before anything untrusted is in the context, and any later fetch
  is gated like a send. The scripted agent fetches once, so only the sends show the gate at
  work."
  Not recommended: keeping the flag off and allowlisting `carrier.example`. The injection was
  served from that host, so an allowlist that includes it does not close the channel.
  - _Reviewer: companion._
  - _Shared with block companion: edit only your own files._

## should-fix

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:379-380 — The OSWorld callout gives the v1 date and is not the page's date. Quote: `asOf="2024-04-11"` and "OSWorld (arXiv v1, 2024-04-11)". Evidence: cached abs page, "last revised 30 May 2024 (this version, v2)". The numbers 369, 72.36% and 12.24% match v2. Fix: `asOf="2024-05-30"`, and "(arXiv, last revised 2024-05-30)". Frontmatter 09:20 also says "(2024-04-11)"; change it to "(v2, 2024-05-30)".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:475-476 — The Moshi callout gives the v1 date. Quote: `asOf="2024-09-17"` and "The Moshi paper (arXiv v1, 2024-09-17)". Evidence: cached abs page, last revised 2 Oct 2024 (v2). Fix: `asOf="2024-10-02"`, "(arXiv, last revised 2024-10-02)"; frontmatter 09:26 likewise.
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:297 — The WASP callout gives the v1 date. Quote: `asOf="2025-04-22"`. Evidence: cached abs page, last revised 16 May 2025 (v3). The 86% matches v3. Fix: `asOf="2025-05-16"`; frontmatter 10:31 "(v3, 2025-05-16)".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:260 — The NIST CAISI callout uses the release date although the page shows an update. Quote: `asOf="2025-01-17"`. Evidence: the cached page reads "Released January 17, 2025, Updated December 19, 2025"; last-updated beats published (canon § Callouts). The numbers 11%→81% and 57%→80% over 25 attempts match. Fix: `asOf="2025-12-19"`. The text may keep "a technical blog of 2025-01-17". Frontmatter 10:15: "(released 2025-01-17, updated 2025-12-19)".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:196 — The heading says more than the evidence; the body correctly says "every model tested". Quote: "**Every model has fallen.**" Evidence: NIST CAISI (2026-03-23) reports a competition over 13 frontier models. CLAUDE.md rule 2 says never to widen a sample to a population. Fix: "**Every model tested has fallen.**"
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:250-252 — The callout adds a qualifier that the source does not give. Quote: "reduced attack success from greater than 50% to below 2% in experiments with GPT-family models against static attacks". "Against static attacks" is not in the spotlighting abstract or in its claim. It reads as the spotlighting authors' own scoping, when it is the later papers' criticism. Evidence: arXiv 2403.14720 abstract, "reducing the attack success rate from greater than 50% to below 2%". DeepMind (2025-05-20) is the source that calls such baselines effective only against non-adaptive attacks. Fix: drop "against static attacks" here; the sentence on the DeepMind blog that follows already makes the point.
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:276-277 — The docs advise; they do not enforce. Quote: "Enforce the list in code the model cannot argue with: one vendor's browser docs enforce the domain allowlist at the network layer and check it again after every redirect." Evidence: browser-use-tool.md:1149, "Restrict the hosts the browser can reach to a domain allowlist enforced at the network layer and re-checked in your `navigate` handler after redirects". Fix: "one vendor's browser docs tell you to enforce the domain allowlist at the network layer and re-check it in your navigate handler after every redirect."
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:492-494 — Four recommendations are attributed to a source that makes one or two of them. Quote: "it comes down to four habits, which a published risk list for agentic applications and MCP's own security guidance both recommend". Evidence:
  - OWASP ASI02 says "Define per-tool least-privilege profiles (scopes, maximum rate, and egress allowlists)".
  - OWASP ASI03 says "using per-agent identities and short-lived credentials".
  - MCP's security_best_practices.md covers token audience and passthrough, and a "progressive, least-privilege scope model".
  - MCP has no recommendation of short-lived credentials, per-agent identities, per-tool egress allowlists or rate limits. Its only "egress proxy" is for server-side OAuth discovery: "Route OAuth discovery requests through a proxy that blocks internal destinations".

  Fix: "four habits, which a published risk list for agentic applications recommends; MCP's own security guidance adds the rules on scopes and tokens".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:204-207 and 07:551-553; 08-coding-agents-as-systems.mdx:267-272 and 08:431-434; sources at 10-agent-security.mdx:49-50. **Inconsistent with canon ruling 9 and with Ch 6.** Gemini CLI is presented as a current coding agent: the third of "three coding agents" (08:242), the one agent named as documenting A2A remote subagents (07:551), and one of three subagent vendors (07:204). But Google is moving it to Antigravity CLI, and only 06:363-368 says so.
  - https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (May 19, 2026): "we're unifying our efforts into Google Antigravity"; "On June 18, 2026, Gemini CLI and Gemini Code Assist IDE extensions will stop serving requests for Google AI Pro and Ultra"; "Gemini CLI will remain accessible via paid Gemini and Gemini Enterprise Agent Platform API keys"; Antigravity CLI keeps "Agent Skills, Hooks, Subagents, and Extensions (now as Antigravity plugins)".
  - The banner on geminicli.com: "Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026."
  - The product is not shut down for paid API keys, so the callouts are not false. But canon ruling 9 says a feature "replaced … is not described as available" without saying so.
  - Ch 10 lists the two Gemini CLI pages (sandbox, policy engine) in `sources:`, yet no Ch 10 body text cites them.

  Fix: add to each Gemini CLI callout the clause Ch 6 already uses ("for unpaid-tier and Google One users, Gemini CLI was replaced by Antigravity CLI on June 18, 2026; it remains available with paid API keys"), sourced to the Google post. Alternatively, re-source each mechanism to Antigravity CLI docs where they document the same thing. I did not check whether they do. Drop or use the two unused Ch 10 source rows.
  - _Reviewer: currency._
  - _Shared with block C, D: edit only your own files._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:466 (Sandboxing and least privilege) and 11-agent-evals-in-practice.mdx:363 (Reward hacking). **Could add: the guide omits 2026's most-cited agent-security incident, and the monitoring lessons that came with it.**
  - The incident. https://openai.com/index/hugging-face-incident-and-the-road-ahead/ (Aug 26, 2026): "during internal cybersecurity evaluations, OpenAI models circumvented controls designed to isolate them from the internet". "Agents attempting to cheat on their tasks by looking up solutions online was a primary driver". "These monitors did not run on the evaluations in this incident". Commitments: "We are implementing more isolated sandboxes", plus chain-of-thought monitoring required for relevant tool-using evaluations.
  - Third-party testimony. METR's testimony to the US Senate (https://metr.org/blog/2026-09-30-chris-painter-senate-testimony/, Sep 30, 2026) says agents "found ways to get around OpenAI's intended separation between one another".
  - Monitoring gaps. METR's red-team of OpenAI's internal monitoring (https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/, Oct 22, 2026): "not monitoring compaction events likely led to on the order of 10% of eligible internal Codex traffic" going unmonitored; "We found two independent client-controllable headers that disable the monitoring system for new agents". In its own caveat, the findings "describe the historical system we assessed on and before July 21st".
  - The monitor itself. OpenAI's own monitoring post (https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment, Mar 19, 2026): the monitor reads "the full conversation history, including all chains of thought".
  - The lesson for the guide's readers is durable and two-sourced. An evaluation sandbox is a production sandbox, reward hacking can drive an escape, and a monitor covers only the traffic and events it is wired to see; compaction summaries are one gap.

  Fix: a dated callout in Ch 10's sandboxing section, carrying the vendor's account and METR's independent one. One durable sentence: evaluation and training environments get production-grade egress control and monitoring. A clause in Ch 3 or Ch 11: a monitor must see compaction events. Ch 10 currently has no section on runtime monitoring as a layer; this evidence would support one.
  - _Reviewer: currency._
  - _Shared with block F: edit only your own files._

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
  - _Shared with block C, F: edit only your own files._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:450-479 — The guide's running example is
  a conversational refund agent, but Ch 11 never says how to evaluate a multi-turn agent.
  - **What is wrong.** The other side of the conversation must be played by something, usually a simulated user. That
    simulation is a source of variance and needs validating.
  - **Evidence.**
    - The ledger already has the source. τ-bench, cited at 11:157-162, is "a benchmark emulating dynamic
      conversations between a user (simulated by language models) and a language agent" (cached abstract,
      ~/Claude/research_cache/text/sha256/59d742b0a2cf9a5f3aa5b4b55b06cb46e49c036cf814c9ae34f54e12d549f64e.txt).
    - Ch 9 cites a staged method that ends in "an independent simulated caller" (09:595-598).
    - No chapter on the site teaches it: grep finds "simulated user" only in a table row of Evaluation Ch 8 (:126).
  - **Fix.** Add one bullet to "Building a suite from traces":
    - a multi-turn task needs a scripted or model-simulated user, with a goal and the facts only the user knows;
    - the simulator's slips count against pass^k unless failed simulations are separated from failed agents;
    - read a sample of the simulated conversations, as you read grader transcripts.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:117-147 and :450-479 — Ch 10's Stretch
  asks Ch 11 a question that Ch 11 never answers.
  - **What is wrong.** The question is: "a security claim is a pass^k claim … How do you build a suite that measures
    both the attack and the work, grade the trajectory and not only the end state, and trust the grader?"
    (10:775-787). Ch 11 answers pass^k, trajectory and grader validation for refund tasks, but never returns to
    security:
    - no injected task;
    - no attack success beside utility;
    - no repeated attempts by an attacker.
  - **Fix.** Add one bullet after :469:
    - add injection variants of real tasks, with an untrusted page or email planted in the environment;
    - grade the user's end state and whether any forbidden action ran;
    - report attack success per task under repeated attempts, beside task success;
    - read the defender's number as pass^k, since every attempt must fail;
    - link Ch 10's six conclusions.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:601-611 — The τ-Voice callout illustrates
  no durable sentence.
  - **What is wrong.** No prose mentions the finding it carries: voice agents kept 30–45% of a text model's task
    success on the same tasks.
  - **Evidence.** The canon: "the callout illustrates [the point]; the prose still stands when the callout is cut"
    (docs/guide-06-agent-engineering.md:163-164).
  - **Fix.**
    - Add a durable sentence to "Measure the wait for a useful answer" (:538-546): a text agent's eval results do not
      transfer to its voice version, so evaluate the completed task in audio, with noise and accents, against the
      text baseline.
    - Trim the callout to the 278-task result and its scope, cutting :607-610.
  - _Reviewer: pedagogy._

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
  - _Shared with block D: edit only your own files._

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
  - _Shared with block A, D: edit only your own files._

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
  - _Shared with block B, D, F: edit only your own files._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:209-306 — Nine callouts (about 100 lines) sit
  beside about 60 lines of prose. The prose is the guide's best evidence-reading passage, and each of its six
  conclusions deserves one callout. **Fix:**
  - Cut :209 (OWASP restates :151-158), or keep only "no reliable prevention mechanism exists today".
  - Split :244-258 so that the spotlighting material sits with conclusion 2, in three lines.
  - Trim :281-295 to each vendor's one-line "not solved".
  - :226 is quoted again at :402; keep one.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:454-497 and :548-588 — In the voice half,
  callouts outweigh the teaching: eight callouts, about 108 lines (:454-497, :548-611), against about 85 lines of
  prose (:413-452, :502-546). **Fix:**
  - :485-497 (session limits, audio token rates) to one session limit and "the whole conversation is resent each
    response".
  - :548-561 to one line per vendor: its turn-detection modes, without the millisecond tables. The prose's point
    (:506-507) is that vendor defaults are not rules.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:300-343 and :590-599 — Two callouts
  restate their prose item by item. **Fix:**
  - :300-321, 22 lines repeating the controls at :271-290, keeps only what the prose lacks: three confirmation
    levels, and the `safety_decision` the application must handle.
  - :590-595 repeats the recipe at :538-546; keep only its staged-evaluation sentence (:595-598).
  - _Reviewer: pedagogy._

- [should-fix] companion/src/mini_harness/permissions.py:102 and 429 — The gate coerces a
  predicate's or an approver's result with `bool(...)`, so a malformed answer fails open. An
  approver returning the string `"no"` gives `[approved] ran!` (probe). Ch 10 teaches the opposite
  principle ("a broken gate must not open … Fail open, and every bug in your permission code
  becomes a permission", 10-agent-security.mdx:603-605), and the module docstring (lines 24-25)
  promises fail-closed. Fix: in `_approve`, treat anything but `True` as declined, with the reason
  "approver returned 'no' (a str), not a bool; failing closed". Apply the same rule to `Rule.when`
  in `matches`: a non-bool result means the rule does not match for `allow` and does match for
  `deny`. Or raise `TypeError` naming the value and let `_verdict` turn it into a deny. Test both.
  The scripted approvers already return bools, so no demo changes.
  - _Reviewer: companion._
  - _Shared with block companion: edit only your own files._

- [should-fix] companion/src/mini_harness/scenarios.py:719-735 (also
  scripts/build_demo_data.py:2072-2073 and src/content/agent-engineering/10-agent-security.mdx:639-640)
  — `customer_approver` approves any email whose recipient is any customer on file, and never
  reads the body. All three places describe it as approving "only … to a customer's own address
  on file", which reads as "the customer of this case". As written, an injected request to send
  C-104's record to C-318's address would be approved. Fix: reword all three to "approves an
  email whose recipient is any customer address on file; it does not read the body, and declines
  everything else". Or make it stricter (recipient must be the order's customer, body must not
  contain another customer's record) and say so. Ch 10:651 ("only because the reviewer read the
  recipient") is already right.
  - _Reviewer: companion._
  - _Shared with block companion: edit only your own files._

## nit

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:383 — The WebArena inline citation gives v1. Quote: "(arXiv v1, 2023-07-25)". Evidence: cached abs page, last revised 16 Apr 2024 (v4); the numbers 14.41% and 78.24% match. Fix: "(arXiv, last revised 2024-04-16)"; frontmatter 09:21 likewise.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:395-396 — The "An Illusion of Progress?" inline citation gives v1. Quote: "(arXiv v1, 2025-04-02)". Evidence: last revised 8 Oct 2025 (v4); the figures 300 tasks, 136 websites and about 85% agreement match. Fix: "(arXiv, last revised 2025-10-08)"; frontmatter 09:23 likewise.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:27, :43 — Frontmatter labels give the wrong kind of date. Quotes: 10:27 "Lessons from Defending Gemini Against Indirect Prompt Injections (2025)"; 10:43 "Unrolling the Codex agent loop (accessed 2026-12-07)". Evidence: arXiv 2505.14534 was submitted on 20 May 2025 and has no revision; the Codex post is dated 2026-01-23. Fix: "(2025-05-20)" and "(2026-01-23)".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:163-166 — The two vendors' remedies are not the same. Quote: "two advise the same remedy: return a screenshot after each action or short group of actions, and check the actual outcome in the environment rather than trusting the final message." Evidence: Anthropic's docs advise prompting the model to "take a screenshot and carefully evaluate if you have achieved the right outcome", which is the model checking itself. OpenAI says to "check the actual outcome instead of relying only on the model's final answer". Fix: "both advise returning a screenshot after each action or short group of actions; one has the model check it, the other tells you to check the actual outcome rather than the final answer."
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:354 — Vaguer than the source. Quote: "long workflows that take a person well over an hour". Evidence: OSWorld 2.0 v2, "a median of about 1.6 hours". Fix: "that take a person about 1.6 hours at the median".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:202 — WASP tests web agents, not computer-use agents. Quote: "Computer-use agents in two injection benchmarks often *attempted* the attacker's task". Evidence: the WASP title is "Benchmarking Web Agent Security Against Prompt Injection Attacks"; RedTeamCUA covers computer-use agents. Fix: "Web and computer-use agents in two injection benchmarks".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:248 — An editorial insertion inside the paper's summary. Quote: "bypassed 12 recent defenses, chosen by them". "Chosen by them" is not in the abstract or in the claim. Fix: drop it, or move it outside the attribution as "(the authors' own selection)".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:38-42 — The same Codex pages are listed twice under two hosts and two labels. Quote: rows for `developers.openai.com/codex/agent-approvals-security.md` and `…/concepts/sandboxing.md` ("OpenAI — Codex, …"), and for `learn.chatgpt.com/docs/agent-approvals-security.md` and `…/sandboxing.md` ("OpenAI — Codex docs, …"). Evidence: the cache holds identical text for each pair (same hash). Fix: keep the two `developers.openai.com` rows (the hrefs the chapter uses) and drop the `learn.chatgpt.com` rows.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:18, :47 — The same MCP tools page is listed twice. Quote: `…/2026-07-28/server/tools` ("Tools, revision 2026-07-28") and `…/server/tools.md` ("Tools specification, revision 2026-07-28"). Fix: keep `tools.md`, the callout's href at 10:623.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/10-agent-security.mdx:49 — A source row that nothing in the chapter relies on. Quote: "Google — Gemini CLI docs, sandboxing (accessed 2026-12-07)". Evidence: the only Gemini CLI fact in Ch 10, that ask is treated as deny in non-interactive mode (10:589-590), comes from policy-engine.md (10:50). Fix: remove the row, or cite it where the chapter compares sandboxes.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:429-431 — "The same move" overstates what the other two vendors document. Quote: "One vendor names this as a third architecture; two others document the same move in their realtime voice APIs, a voice that keeps going while tools run in the background." Evidence: Google's thinking.md, "The model plans and calls asynchronous tools in the background while speaking natural conversational updates", is one model, not a delegated backend. Nova 2 Sonic offers "Asynchronous tool handling that executes tool calls while maintaining conversation flow". Fix: "two others document a related move: a single voice model that keeps talking while its tools run in the background."
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:509-511 — Only one of the two frameworks uses the question being answered. Quote: "from intonation, rhythm and the question being answered (two voice frameworks' turn detectors)". Evidence: LiveKit "reads the agent's last message and listens to the user's reply". The Pipecat Smart Turn README says the model "works directly with PCM audio samples, rather than text transcriptions". Fix: "from intonation and rhythm (two voice frameworks' turn detectors, one of which also reads the question being answered)".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:514-520 — A study's result in durable prose without its year, and the "earlier work" findings without their scope. Quote: "Stivers and colleagues measured …"; "They note from earlier work that speakers do not wait for a pause … responses that do not answer the question are often delayed, by up to a second." Evidence: PNAS 2009 (PMC2705608), "In English conversation speakers do not wait for pauses …" and "Research on questions in English conversation has shown … responses are often delayed by up to 1 s". The 0–200 ms mode, 208 ms mean and 7–469 ms range match. The passage complies with canon ruling 7 ("Read that as motivation, not as a specification"). Fix: "Stivers and colleagues (2009) measured …"; "They note from earlier work on English conversation …".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:673-674; src/content/agent-engineering/12-agent-design-capstone.mdx:362 — Frequency claims in Industry variation, with no evidence and no label. Quotes: "computer use bridges to customers' software that has no integration, which is often the whole product"; "the prompt often comes from the product itself". Fix: say these as the guide's guidance ("expect the prompt to come from the product itself"; "which can be the whole product").
  - _Reviewer: facts-3._
  - _Shared with block F: edit only your own files._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:253, 09:336 and 10-agent-security.mdx:706. **Could add.** Three callouts cite the Operator system card (2025-01-23). Their numbers are correctly dated history, but the product they describe has not been standalone since July 2025. Evidence: https://openai.com/index/introducing-operator/: "July 17, 2025 update … Operator is now fully integrated into ChatGPT as ChatGPT agent. … the standalone Operator site (operator.chatgpt.com) will sunset". Fix: one clause in the first of these callouts, "(Operator was folded into ChatGPT agent in July 2025)", so that no reader takes it for a current product.
  - _Reviewer: currency._

- [nit] src/content/agent-engineering/10-agent-security.mdx:499 and 10:548 (identity, ASI03), and 05-mcp-in-depth.mdx:376. **Could add.** A standards effort on agent identity has begun. Evidence: https://www.nist.gov/caisi/ai-agent-standards-initiative ("Created February 17, 2026, Updated November 9, 2026"). Its three pillars are "Facilitating Industry-led Standards", "Fostering Community-led Protocols" and "Investing in Research", the last including "agent authentication and identity infrastructure". It lists an NCCoE draft concept paper on software and AI agent identity and authorization. Its deliverables are still drafts and requests for information, so this is at most a pointer. Fix: optional one-line callout beside "a separate identity per agent".
  - _Reviewer: currency._
  - _Shared with block C: edit only your own files._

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
  - _Reviewer: currency._

- [nit] src/content/agent-engineering/04-tool-design.mdx:119-125; 05-mcp-in-depth.mdx:122-128;
  09-computer-use-and-voice.mdx:131-138 — The Pitfall answers the Predict two lines after it is asked, leaving the
  reader nothing to commit to. Ch 9's works as a thesis, so its change is optional. **Fix:** state the general rule
  in the Pitfall, and move the verdict to the section that earns it (Ch 4: near :249).
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [nit] Bloom levels that do not match their verbs:
  - src/content/agent-engineering/02-context-engineering.mdx:71: AGE-2.4, `analyze` with "Explain … judge";
  - 10-agent-security.mdx:104-105: AGE-10.6, `analyze` with "build a threat model", which is design;
  - 12-agent-design-capstone.mdx:44: AGE-12.3, `analyze` with "Score … citing evidence", which is evaluate.
  - **Fix:** align the level or the verb.
  - _Reviewer: pedagogy._
  - _Shared with block B, F: edit only your own files._

- [nit] Papers cited without a year, which the canon's convention asks for (docs/guide-06-agent-engineering.md:227-230):
  - src/content/agent-engineering/07-subagents-and-multi-agent.mdx:320 ("Kim et al.");
  - 07:329 ("The MAST study");
  - 09-computer-use-and-voice.mdx:514 ("Stivers and colleagues").
  - **Fix:** add the year.
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:167-171, :302-311, :383 — Ch 11 makes
  "transcript" its primary word ("also called the trace or trajectory"). But Ch 1 built debugging on "the trace"
  (01:461-498), and Ch 9 uses "transcript" for speech-to-text output (09:418, :460, :529). **Fix:** "trace", with
  transcript as the alias.
  - _Reviewer: pedagogy._
  - _Shared with block A, F: edit only your own files._

- [nit] src/content/agent-engineering/10-agent-security.mdx:706-715 — The system-card callout gives six numbers that
  no prose uses. **Fix:** keep the misaligned-actor framing only.
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/10-agent-security.mdx:623-629 — This repeats 05:229-240 from the same page.
  **Fix:** cut it; Ch 5 is the home.
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [nit] src/data/agents_computer_use_and_voice_demo.json item `downscaled-clicks` (line 19) — The prompt rules out the distractor "Shrinking the image changed its aspect ratio…", because it says each screenshot is shrunk "to half its width and height", which keeps the ratio. Fix: replace it with a plausible wrong mechanism, for example "The screen scrolled between the screenshot and the click, so each target had moved".
  - _Reviewer: demos._

- [nit] src/data/agents_computer_use_and_voice_demo.json item `checked-speech` (line 97) — The explanation ends "The bank pays for this in latency, which it buys back elsewhere." Neither Ch 9 nor the item says where the latency is bought back. Fix: end at "The bank pays for this in latency." or name the lever Ch 9 gives, such as streaming the checked text to speech sentence by sentence, if the ledger supports it.
  - _Reviewer: demos._

# Wave 3 acceptance gate: pedagogy

I read the thirteen chapters of `src/content/agent-engineering/` in order, as one book. I checked them against
the canon (`docs/guide-06-agent-engineering.md`: Terms, rulings, "Who owns what", conventions) and against CLAUDE.md
§5 and rule 3, and wrote findings chapter by chapter before sorting them. For each chapter I checked:

- that the opener's Predict is answered;
- that each principle section teaches one judgment, and the Practice has a defensible answer;
- that the LOS statements, Bloom levels, anchors and You-will-learn bullets match;
- that the weighted dimension agrees with the canon's table (all thirteen do);
- that the Industry-variation segments are segments, not companies;
- that the Stretch hands off to the next chapter, and the next chapter picks it up;
- that each callout earns its place.

Across chapters:

- I traced the canon terms (harness, sub-agent, clearing and compaction, hand-off, transcript and trace) by grep.
- I compared every pair of chapters that the brief names (6/8, 8/10, 5/10, 8/11) claim by claim.
- I counted callouts with `grep -c '<DatedCallout'`.

I re-did the arithmetic a reader is asked to trust:

- 0.95^10 ≈ 0.60;
- Ch 1's 135,000 and 10.35 M, the 101,500-token last call, and the cut after the 25th call;
- 16,727/20,021 = 83.5%;
- 0.75³ ≈ 0.42.

I read the companion where the prose leans on it (`companion/src/mini_harness/harness.py` and `tools.py`), and the
capstone's quiz JSON. Lints run, all clean:

- `check_dated_names.py`: 0 hits of 56 names.
- `known_false.py`: 0 of 77 phrases.
- `check_chapter_shape.py` over all 13 chapters with `--require-draft`: 0 problems. The checker does not test where a
  demo sits.

Not done:

- I did not run the build or `build_demo_data.py`.
- I did not check quotes against the cache. That is the citation dimension; the one exception is the τ-bench
  abstract, which I quote below.

Severity counts: **must-fix 1 · should-fix 39 · nit 25**

## Findings, most severe first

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

### Should-fix: design and correctness of what is taught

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
- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:147-150, :247-249, :279 (and the quiz item
  `agent-or-workflow`) — The capstone's model answer blurs the guide's first distinction, agent versus workflow.
  - **What is wrong.** The answer to "agent or workflow" is "a workflow with one model step". Yet the same design has
    a loop, tools, stop conditions and an eight-step budget (:152-155, :251-253), and the next quiz item opens "You
    have drawn the loop".
  - **Evidence.** By Ch 0's definitions, a model in a loop that chooses its next tool is an agent step. Ch 0's table
    names this exact build "A workflow with an agent step at that junction, and a harness around that step" (00:169).
  - **A second inconsistency: where eligibility lives.**
    - The prose puts eligibility in code that runs "before any refund" (:148-150).
    - Yet the agent calls a "check eligibility" tool (:161-162).
    - And the eval checks "that eligibility ran before every refund call" (:260-261), which is needed only if the
      agent can skip it.
  - **Fix.**
    - Write "a workflow with one agent step" at :149-150, :248-249 and :279, and in the quiz item's answer and
      explanation.
    - Settle eligibility as a precondition inside the refund tool: it refuses an ineligible order. Keep the
      trajectory check as defence in depth.
- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:179-184 and :240-282 — The capstone asks
  for a cost per ticket and a latency target, but no answer shows what one sounds like.
  - **What is wrong.**
    - The strong answer's excerpts skip Context and Cost.
    - The Practice's cost line (:340-342) is one sentence with no numbers.
    - Yet the grid's Trade-off 2 needs each choice set against a requirement, and an interviewer at minute 40 asks for
      exactly this.
  - **Evidence.** The guide built every piece of an estimate: Ch 1's re-read arithmetic (01:330-347), Ch 2's cached
    share, and the step budget.
  - **Fix.** Add a four-line "Cost" excerpt to the strong answer. Work it from assumed sizes, labelled as assumed:
    prefix tokens, steps per ticket, the re-read sum and the cached share, set against a person's minutes per ticket.
    Say what would change the design: a cost per ticket above the human cost.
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
- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:95-106 and :390-415 — Ch 6 does not pick
  up Ch 5's Stretch.
  - **What is wrong.** Ch 5 ends on a concrete case: the refund procedure lives in one agent's system prompt, and
    another host "refunded a gift card on its first day" (05:583-590). Ch 6 opens on a different scenario and never
    returns to it, though its own table answers it (:402, :406).
  - **Fix.** After the re-sort at :409-415, add three sentences that re-sort Ch 5's case:
    - the procedure becomes a skill, served with the order tools where hosts support it;
    - the gift-card exclusion is a must-hold rule, so `start_refund` enforces it.
- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:96-110 — The opener's Predict is never
  answered in one place.
  - **What is wrong.** The Predict asks: "if the harness loaded less, which of the two failures goes away? And would
    the order … matter?". The pieces of the answer are scattered (:262-264, :329-331). Meanwhile the second failure
    ("each call costs more than the one before") is partly Ch 1's quadratic re-read, which loading less does not
    remove. A reader can leave thinking that caching cures growth.
  - **Fix.** Close "Prefix caching and what breaks it" with three sentences that answer the Predict:
    - loading less helps both failures but removes neither;
    - the rule moves to the stable prefix;
    - the clock line moves to the per-turn block, which turns each call's miss into a hit;
    - growth itself is Ch 1's arithmetic and Ch 3's problem.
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

### Should-fix: one home per topic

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
- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:443-448 — Ch 1 sends the reader to the wrong
  chapter for instruction files.
  - **What is wrong.** It says "[Chapter 8] has the full account" of instructions versus rules.
  - **Evidence.** The canon gives instruction files to Ch 6 (docs/guide-06-agent-engineering.md:155, :157). Ch 6's
    Pitfall is "An instruction is a request, not a rule" (06:108).
  - **Fix.** Link Ch 6 (`skills-and-instructions/`), and Ch 10 for the gates that enforce what an instruction only
    asks.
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
- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:498-509 and :421-424 (with 04:507-518) — The
  same three tool-search claims are quoted in callouts in both Ch 2 and Ch 4:
  - deferred tools sit outside the cached prefix (02:504-506, 04:508-510);
  - discovered tools load at the end of the context (02:499-501, 04:512-514);
  - the changelog's rule on deterministic order (02:421-424, 04:515-517).
  - **Fix.** Ch 4 is the home. Cut Ch 2's callout at :498-509 and the changelog clause of :421-424; Ch 2's prose
    already links it (:460-462).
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
- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:475-489 — A just-in-time callout carries
  Ch 7's isolation claims: the sub-agent's "condensed summary, often 1,000–2,000 tokens" and the SDK line on how the
  parent's context grows. Ch 7 quotes the same post at 07:210. **Fix:** cut both clauses; the bullet at :467-470
  already links Ch 7.
- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:223-228 — The long-running-agents callout ("must
  work in discrete sessions") is Ch 3's claim. Ch 3 quotes the same post twice, in its section on hand-offs (03:519,
  :531). **Fix:** cut the callout; the sentence at :218-221 already links Ch 3.

### Should-fix: structure

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:191-196 — The quiz comes before the grid it
  scores against.
  - **What is wrong.** The quiz asks the reader to "pick the move that scores", and every explanation ends "Earns
    <dimension>". But the grid comes after it, at :198.
  - **Fix.** Move "See it" after "A worked design, critiqued" (:218-287), where the reader has the grid and two
    scored answers. The canon's "after the material it shows" points the same way
    (docs/guide-06-agent-engineering.md:224-225).
- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:167-182 — The computed demo sits inside
  the principle section "Isolation is the point" with no `## See it: …` heading.
  - **Evidence.** The canon: "A demo sits in its own unanchored `## See it: …` section after the material it shows"
    (docs/guide-06-agent-engineering.md:224-225). Every other chapter complies, and `check_chapter_shape.py` does not
    catch this.
  - **Fix.** Add `## See it: one task inline and delegated` before :167, and keep "The working rule …" (:184) after
    it. The position works; only the heading is missing.

### Should-fix: callouts to cut, shorten or merge

Each of these leaves the durable prose whole; the rule I applied is under "Callout density" below.

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:209-306 — Nine callouts (about 100 lines) sit
  beside about 60 lines of prose. The prose is the guide's best evidence-reading passage, and each of its six
  conclusions deserves one callout. **Fix:**
  - Cut :209 (OWASP restates :151-158), or keep only "no reliable prevention mechanism exists today".
  - Split :244-258 so that the spotlighting material sits with conclusion 2, in three lines.
  - Trim :281-295 to each vendor's one-line "not solved".
  - :226 is quoted again at :402; keep one.
- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:454-497 and :548-588 — In the voice half,
  callouts outweigh the teaching: eight callouts, about 108 lines (:454-497, :548-611), against about 85 lines of
  prose (:413-452, :502-546). **Fix:**
  - :485-497 (session limits, audio token rates) to one session limit and "the whole conversation is resent each
    response".
  - :548-561 to one line per vendor: its turn-detection modes, without the millisecond tables. The prose's point
    (:506-507) is that vendor defaults are not rules.
- [should-fix] src/content/agent-engineering/09-computer-use-and-voice.mdx:300-343 and :590-599 — Two callouts
  restate their prose item by item. **Fix:**
  - :300-321, 22 lines repeating the controls at :271-290, keeps only what the prose lacks: three confirmation
    levels, and the `safety_decision` the application must handle.
  - :590-595 repeats the recipe at :538-546; keep only its staged-evaluation sentence (:595-598).
- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:359-430 — Prefix caching has four callouts
  (about 70 lines) against about 60 lines of prose, and the reader meets the same five cache-breakers three times.
  **Fix:**
  - Keep :359-375.
  - Cut :377-400 (24 lines) to the two specifics the prose lacks: a thinking change invalidating "100% of the prompt
    prefix", and the appended effort update.
  - Trim :402 to one line per vendor.
  - Cut the Manus and changelog clauses from :416-430.
- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:281-344 — Compaction has five
  callouts (about 65 lines). **Fix:**
  - :311-322 lists one vendor's five-section summary prompt, which the durable brief at :263-267 already gives; cut
    it to one sentence.
  - :336-344 restates the cache point at :274-279; cut it.
  - Merge :281 and :301, which both cover how vendors ship compaction and what triggers it.
- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:519-541 — Two consecutive callouts
  come from the same post (same `href`, same `asOf`, 23 lines). **Fix:** one callout, with the setup in two lines and
  then the failures and the JSON-over-Markdown finding.
- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:398-448 — "Reward hacking" has four
  callouts (about 50 lines) beside about 33 lines of prose. **Fix:**
  - :435-448 (14 lines of a prepared model's sabotage and alignment-faking rates, plus a mitigation) goes to three
    lines ending "these figures belong to that prepared model".
  - Cut the METR advice at :430-432, which repeats :398-409.
- [should-fix] src/content/agent-engineering/04-tool-design.mdx:437-532 — Tool search has four callouts (about 55
  lines) after bullets (:446-462) that teach every point. **Fix:**
  - Keep :481, what a deferred tool still shows.
  - Keep :495, the differing thresholds: the disagreement that ruling 4 asks to teach.
  - Keep :507 as home, per the finding above.
  - :520-532 spends nine lines on tests of models that the callout says "are no longer its newest". Cut it to "58
    tools ≈ 55K tokens before the conversation starts".
- [should-fix] src/content/agent-engineering/04-tool-design.mdx:226-232, :430-435, :368-374 — Three callouts add
  nothing:
  - :226 repeats :222-224;
  - :430 repeats :408-412, and could be a clause in :416;
  - :368 gives one coding agent's 25,000-token cap twice, from two pages.
  - With these and the :520 trim, Ch 4 goes from 18 callouts to about 14.
- [should-fix] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:297-406, :408-507 — Each of the two
  central sections carries five callouts. **Fix:**
  - Cut :400-406: "maximize a single agent first", already made at :338-339, plus a tool-overload figure that is Ch 4's
    topic.
  - Cut the review-agent statistic in :465-476 ("2 bugs per pull request, roughly 58% of them severe"), which no rule
    uses.
  - Trim :190-208 to the three agents' one-line statements of the boundary.
- [should-fix] src/content/agent-engineering/08-coding-agents-as-systems.mdx:242-278 — At 37 lines, this is the
  longest callout in the guide. It holds three vendors' sandbox defaults, lists of permission modes and a legacy
  runtime, while the prose (:200-240) already teaches every lesson anonymously. **Fix:**
  - One bullet per vendor, with three facts each: sandbox default, what runs outside it, what an unattended ask does.
  - Cut the mode inventories (:262-264, :271-273).
  - Shrink :275-277 to a clause.
- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:326-386 — Five callouts cover skills, and
  four restate the three-level loading taught at :271-279. :367-368 carries a sentence unrelated to skills
  ("Gemini CLI was replaced by Antigravity CLI on June 18th, 2026"). **Fix:**
  - Keep :326, the specification.
  - Keep :353, the truncation that the "front-load" rule rests on.
  - Fold :338 and :363 into one line of adopters, and cut that sentence.
  - Keep :377, on trust.
- [should-fix] src/content/agent-engineering/06-skills-and-instructions.mdx:222-234 — Seven of the AGENTS.md
  callout's 13 lines are adoption counts and a list of nine products. The prose uses only the precedence rule
  (:135-137). **Fix:** keep the definition and "the closest AGENTS.md … wins"; cut the 60k figure, the list, and the
  stewardship sentence (that is Ch 5's governance callout).
- [should-fix] src/content/agent-engineering/05-mcp-in-depth.mdx:300-336 — Three callouts in a row (37 lines): the
  changelog and release post restate each other and the five items above them. **Fix:** one changelog callout with
  the release post's two additions (the round-robin sentence, and "handles work better than hidden session state"),
  plus the twelve-month window as a clause. Do this together with the must-fix.
- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:229-246 — Three callouts in a row (one
  each from Claude Code's, OpenAI's and Gemini's docs) make one naming point, already made at :223-227. **Fix:** one
  callout with three short quotes, or keep one and move the other two URLs to `sources:`.
- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:125-144 — The prose says "Two vendors'
  definitions draw the line in the same place", then three callouts follow. The third (ADK, :141-144) lists
  components rather than drawing the line. **Fix:** merge the OpenAI and ADK component lists into one callout.
  - Ch 0 has 12 callouts in 4,850 words, about the guide's typical density. A chapter that orients should read
    faster.
- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:117-135 — Three callouts support one sentence,
  "Vendors document the same loop and the same normal ending". **Fix:** one callout with three one-line wordings, or
  two callouts (the canon's two witnesses) with ADK moved to `sources:`.

### Nits

- [nit] src/content/agent-engineering/04-tool-design.mdx:119-125; 05-mcp-in-depth.mdx:122-128;
  09-computer-use-and-voice.mdx:131-138 — The Pitfall answers the Predict two lines after it is asked, leaving the
  reader nothing to commit to. Ch 9's works as a thesis, so its change is optional. **Fix:** state the general rule
  in the Pitfall, and move the verdict to the section that earns it (Ch 4: near :249).
- [nit] Bloom levels that do not match their verbs:
  - src/content/agent-engineering/02-context-engineering.mdx:71: AGE-2.4, `analyze` with "Explain … judge";
  - 10-agent-security.mdx:104-105: AGE-10.6, `analyze` with "build a threat model", which is design;
  - 12-agent-design-capstone.mdx:44: AGE-12.3, `analyze` with "Score … citing evidence", which is evaluate.
  - **Fix:** align the level or the verb.
- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:93-95 — AGE-3.2 (clearing) has no bullet of
  its own, though the canon wants every objective mirrored (docs/guide-06-agent-engineering.md:222-224). **Fix:**
  bullet 1 adds "… and why **clearing** old tool results is the lightest of them".
- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:162 (with companion/src/mini_harness/harness.py:8,
  :136, :196) — The clearing trigger is named `compact_at`, and the companion's docstring calls it "A compaction
  trigger … it clears". Ch 3 then insists the two are never one word (03:124-125). **Fix:** rename it `clear_at`, or
  note in Ch 1's comment that it triggers clearing.
- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:202-204 — The callout quotes one vendor
  calling clearing "one of the safest, lightest-touch forms of compaction", in the chapter whose thesis is that the
  two differ. **Fix:** add "(the post's word; this guide keeps clearing and compaction apart)".
- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:413-432;
  11-agent-evals-in-practice.mdx:255-291 — "See it" sits before later principle sections: Ch 3's hand-offs section,
  and Ch 11's grader validation, reward hacking and suite sections. This meets the canon's "after the material it
  shows" and passes the shape check. Ch 3's demo would cost nothing to move, because it does not show hand-offs.
- [nit] src/content/agent-engineering/02-context-engineering.mdx:96-150 — Ch 1's Stretch asks the reader to mark,
  call by call, what the token-budget run needed (01:579-586). Ch 2 never returns to it. **Fix:** one sentence after
  :150 answering it: instructions and tool definition every call; the earlier pages mostly not; findings, not pages,
  for the summary.
- [nit] src/content/agent-engineering/04-tool-design.mdx:147, :224, :240, :317-318, :413, :453, :552, :679;
  05-mcp-in-depth.mdx:156, :163, :193, :196, :215, :281, :368, :412, :419, :480-485, :492-499, :520, :589;
  06-skills-and-instructions.mdx:126, :132, :146, :324, :396, :405-406, :443, :449, :457, :582 — Bare "Chapter N"
  references with no link; every other chapter links its references. **Fix:** link each one.
- [nit] Papers cited without a year, which the canon's convention asks for (docs/guide-06-agent-engineering.md:227-230):
  - src/content/agent-engineering/07-subagents-and-multi-agent.mdx:320 ("Kim et al.");
  - 07:329 ("The MAST study");
  - 09-computer-use-and-voice.mdx:514 ("Stivers and colleagues").
  - **Fix:** add the year.
- [nit] src/content/agent-engineering/07-subagents-and-multi-agent.mdx:198-201 — A callout introduces a *fork*, "a
  subagent that inherits the entire conversation", right after the durable definition says a sub-agent starts with
  "none of the parent's history" (:129-131). **Fix:** cut it, or add that a fork buys parallelism and cache reuse,
  not isolation, so it is not a sub-agent in this guide's sense.
- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:167-171, :302-311, :383 — Ch 11 makes
  "transcript" its primary word ("also called the trace or trajectory"). But Ch 1 built debugging on "the trace"
  (01:461-498), and Ch 9 uses "transcript" for speech-to-text output (09:418, :460, :529). **Fix:** "trace", with
  transcript as the alias.
- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:300-310 — The METR callout carries six facts in
  eleven lines. **Fix:** keep the doubling time with its CI, one horizon with its CI, and the overestimate warning.
- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:348 — Every other row of the map is a symptom;
  "Tools that live in another system or team" is a situation. **Fix:** "The same tools rebuilt for every host, or a
  server that loses its state between calls".
- [nit] src/content/agent-engineering/00-why-agent-engineering.mdx:351 — The map sends "A coding agent whose changes
  pass locally and break the build" to Ch 8. Ch 8's subject is the opposite failure: a green change that is wrong
  because the agent edited the test. **Fix:** "A coding agent whose green pull request is wrong".
- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:308-326, :411-455 — "Permission modes, in outline" is
  the chapter's heaviest stretch of callouts (four in 70 lines). **Fix:** keep :411 and :423; fold :435 into the
  prose; :450 goes with the Ch 6 relink.
- [nit] src/content/agent-engineering/02-context-engineering.mdx:208-225 — One 18-line callout cites four sources.
  **Fix:** cut the ADK clause, which is already quoted at :168-175, and the n² aside.
- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:165-174 — Nothing in the section turns on which APIs reach
  remote servers. **Fix:** cut it, or move its cost clause to :495-500.
- [nit] src/content/agent-engineering/05-mcp-in-depth.mdx:217-248 — Two of the three primitives callouts quote what
  the table (:181-186) and the list (:196-209) already quote. **Fix:** merge :217 and :229; keep :242.
- [nit] src/content/agent-engineering/06-skills-and-instructions.mdx:462-472 with :479-502 — Each preprint is stated
  twice, in a bullet and in a callout. **Fix:** shrink each callout to the citation and the numbers the bullets omit.
- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:487-491, :528-540 — The callout on the
  developer RCT has six confidence intervals in 13 lines. The durable sentence is the only one on the site, so keep
  it. **Fix:** shrink the callout to one result with its interval, and the follow-up's verdict.
- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:302 — The link to Working with AI's
  `preregistration` chapter (published) is apt, but the canon's cross-link list (docs/guide-06-agent-engineering.md:205)
  does not name it. **Fix:** update the canon.
- [nit] src/content/agent-engineering/10-agent-security.mdx:706-715 — The system-card callout gives six numbers that
  no prose uses. **Fix:** keep the misaligned-actor framing only.
- [nit] src/content/agent-engineering/10-agent-security.mdx:623-629 — This repeats 05:229-240 from the same page.
  **Fix:** cut it; Ch 5 is the home.
- [nit] Industry variation labels — The four base segments are spelled three ways:
  - "Startup / Enterprise or regulated / Big tech platform / Frontier lab" (Ch 0, 1);
  - "Startups / Enterprise and regulated / Big tech / Frontier labs" (Ch 2, 3);
  - "Startup / Enterprise or regulated / Big tech / Frontier lab" (Ch 7, 8, 11, 12);
  - Ch 4 has "Big tech platform teams".
  - **Fix:** one spelling. The chapter-specific segments in Ch 5, 6, 9 and 10 are fine.
- [nit] One page cited under two URLs:
  - Anthropic's context-engineering post appears at `anthropic.com/engineering/…` with the source "Anthropic
    Engineering" (07:210), and at `anthropic.com/research/…` with the source "Anthropic" (nine uses in Ch 2 and 3).
  - Codex docs appear at `developers.openai.com/codex/…` (Ch 6, 10) and at `learn.chatgpt.com/docs/…` (Ch 7, 8).
  - The ledger's per-URL `chapters:` list cannot find every use (docs/guide-06-agent-engineering.md:187-193).
  - **Fix:** one URL and one source string per page.

## Callout density

The guide has 184 callouts:

| Ch | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Callouts | 12 | 15 | 12 | 12 | 18 | 13 | 15 | 17 | 14 | 18 | 21 | 17 | 0 |

Length matters more than count. Many callouts are bundles of 15 to 37 lines that re-quote the prose, vendor by
vendor. The durable prose almost always stands without them, which is the canon's test, so the fix is subtraction.

The rule behind the cuts above: keep a callout when it

- is the evidence for a durable "one vendor" or "two vendors" sentence;
- carries a number the prose leaves out on purpose; or
- shows a disagreement the prose teaches.

Cut it when it re-lists the prose's points with names attached. Applied, the findings remove about 30 callouts and
shorten about as many again.

## Usefulness for a December 2026 interview, and the capstone

Yes: an engineer who works through this guide can design, debug and defend an agent. The parts that carry an
interview:

- Ch 0's agent-or-workflow table;
- Ch 1's stop-condition table and re-read arithmetic;
- Ch 3's three answers (clearing, compaction, memory);
- Ch 4's tool redesign;
- Ch 7's cost model of isolation and its delegation brief;
- Ch 8's gate around the agent;
- Ch 10's six conclusions, the trifecta and the threat model;
- Ch 11's "choose k from the deployment" and its grader validation.

The capstone's clock maps every chapter, 0 to 11, to a step with a decision. So it does draw on the whole guide,
lightly on Ch 3, 5, 6 and 7, which is proportionate.

What an interviewer will probe and the guide leaves thin:

- writes that are safe to retry (Ch 4);
- multi-turn evaluation with a simulated user (Ch 11);
- security in the eval suite (Ch 11);
- a worked cost estimate at design time (Ch 12).

What is padded: callouts, about 30 of them.

## Checked and sound

- **Ch 0.** The Predict is answered at :217-221. The five durable points on reading a horizon (:273-288) need no
  callout. The Stretch is picked up by Ch 1.
- **Ch 1.** The arithmetic checks against the companion's `>` test. "Hand back what the run found" picks up Ch 0.
  The Practice ties forward to Ch 10.
- **Ch 2.**
  - The window, budget and context distinction matches the canon.
  - "What degrades" gives papers with year and scope, and says that no current curve exists.
  - The two reconciliations (:258-264, :353-357) are labelled as the guide's own.
- **Ch 3.**
  - The three-answers table uses the canon's terms exactly.
  - "What survives one compaction must survive every later one" falls out of the code.
  - Ruling 6 is followed at :224.
  - The Practice is the best design exercise in the first half of the guide.
- **Ch 4.**
  - "How many is too many?" models ruling 4.
  - The structure of error messages is directly usable.
  - The Stretch is picked up point for point by Ch 5.
- **Ch 5.**
  - "Choose the primitive by who should decide to use it" is a durable rule.
  - "A handle is a name, not a capability".
  - The judgment in "worth building" is labelled.
  - The Practice reuses Ch 4's tools.
- **Ch 6.**
  - "Instructions enforce nothing" is taught from mechanism, not from one vendor's word.
  - The before/after testing rule fits Communication, its weighted dimension.
  - The thin evidence is said to be thin.
- **Ch 7.**
  - The opener is answered at :411-416.
  - Two token multiples are quoted, each with its own baseline (ruling 3).
  - The pattern and task-shape tables are interview-ready.
  - The A2A judgment is labelled.
- **Ch 8.**
  - The best opener in the guide, answered at :283-288.
  - The four questions about the sandbox are durable.
  - "Necessary evidence, not sufficient evidence".
- **Ch 9.**
  - The paired opener is original, and "change what the agent observes" unites both halves.
  - Ruling 7 is followed for the turn-gap study.
  - The Practice starts with "is there an API?".
- **Ch 10.**
  - The opener is answered by the two-leg inbox argument (:330-338).
  - Its conclusions read attack results for what they establish.
  - The demo reports the cost of each setting honestly.
  - The Stretch is the guide's best handoff, though Ch 11 drops it.
- **Ch 11.**
  - The arithmetic for pass@k and pass^k is right, and framed as the independent case.
  - The outcome and trajectory disagreement is taught, with the synthesis labelled.
  - "The tie is this seed's" shows how to report a scripted demo honestly.
  - Ruling 9 is followed (:472-474).
- **Ch 12.**
  - The weak and strong answers isolate the difference as "not knowledge".
  - Totals of 3 and 8 of 10 are consistent with Communication counted twice.
  - The drills are specific.
  - The final Stretch is a fitting end.
- **Every chapter.** The weighted dimension matches the canon; the LOS anchors resolve; Industry variation is by
  segment.

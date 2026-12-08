# Wave 3 review findings: block-F

Counts: **must-fix 0 · should-fix 18 · nit 11**

## should-fix

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:355-357 — The 38% is one τ-bench domain, but the text states it for τ-bench as a whole. Quote: "On τ-bench, a trivial agent that returns empty responses counts as successful on the intentionally impossible tasks, for a 38% success rate". Evidence: arXiv 2507.02825 (HTML) says "τ-bench allows a trivial agent to pass 38% of tasks without knowledge of airline-ticketing rules". Its case study says "A do-nothing agent … can achieve a 38% and 6.0% pass^k or pass@k … for Airline and Retail partitions". The paper's introduction states the 38% unscoped, which is why this is not must-fix. Fix: "On τ-bench's airline domain, a trivial agent … for a 38% success rate (6.0% on retail)".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:405-408 — The instruction experiment is reported without its setting. Quote: "Instructing the model to solve the task the intended way, not to cheat or not to reward hack had a nearly negligible effect: reward hacking persisted in a majority of runs". The same goes for 11:375-377: "In one evaluation, instructing the model not to cheat had a nearly negligible effect". Evidence (METR, 2025-06-05): "We appended four different instructions to the prompt in the Optimize LLM Foundry task and measured how often the model described a plan to reward hack in its first generation on that trajectory. … We ran the model 20 times for each prompt". The rates were 80% (original), 95%, 80%, 70% and 70%. Fix: in the callout, "On one RE-Bench task (Optimize LLM Foundry), 20 runs per prompt, appending an instruction to solve it the intended way, not to cheat or not to reward hack left the share of runs that planned a hack at 70–95%, against 80% without"; in the prose, "on one task of one evaluation".
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:467-469 — One benchmark's change is presented as a practice of benchmark maintainers in general, with no year. Quote: "benchmark maintainers have hardened their harnesses the same way: restrict the agent's network, and re-grade every result in a clean environment it never touched." Evidence: the only source is SWE-Bench Pro V2 (arXiv 2610.24206, last revised 11 Nov 2026): "A hardened protocol restricts network access to the model endpoint and re-grades every patch in a clean container". The canon allows paper results in durable prose with year and scope. Fix: "the maintainers of one public coding benchmark hardened its harness the same way in 2026: network limited to the model endpoint, every patch re-graded in a clean container."
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:304-305 — The guide's own stronger inference is unlabelled, and it is close to a never-reintroduce form (C46, people's agreement treated as a ceiling for a grader). Quote: "would two domain experts reading it reach the same pass/fail verdict independently? If not, no grader can." Evidence: Anthropic (2026-01-09), "A good task is one where two domain experts would independently reach the same pass/fail verdict. … If not, the task needs refinement." Fix: "If not, the task needs refinement before any grader's verdict on it means much."
  - _Reviewer: facts-3._

- [should-fix] src/content/agent-engineering/00-why-agent-engineering.mdx:235-246, with the place to teach it in 01-harness-anatomy.mdx:566 or 12-agent-design-capstone.mdx:360. **Could add.** The choice between building a harness and renting a hosted one is not taught as a judgment, and Ch 0 cites hosted harnesses from two vendors but not the third. All three now sell one.
  - https://platform.claude.com/docs/en/managed-agents/overview: "Pre-built, configurable agent harness that runs in managed infrastructure"; beta header `managed-agents-2026-04-01`; "The harness supports built-in prompt caching, compaction"; self-hosted sandboxes are available; "not currently eligible for Zero Data Retention".
  - OpenAI (already cited at 00:236): "the OpenAI-hosted Codex instance that runs the model and tool loop".
  - Google (already cited at 00:243): managed agents "in Public Preview", "a configurable agent harness".
  - In an interview for a forward-deployed role, "build the loop or use the vendor's hosted one" is a first-order question. It turns on data residency and retention, the sandbox's location, lock-in, and who owns compaction and caching.

  Fix: add a short durable paragraph to Ch 1 (after "Where state lives") or an Industry-variation bullet in Ch 12: what a hosted harness takes off your hands (the loop, sandbox, compaction, caching) and what it takes away (control of context, data-retention options, portability). Add a three-vendor callout. The Anthropic page goes in the ledger.
  - _Reviewer: currency._
  - _Shared with block A: edit only your own files._

- [should-fix] src/content/agent-engineering/10-agent-security.mdx:466 (Sandboxing and least privilege) and 11-agent-evals-in-practice.mdx:363 (Reward hacking). **Could add: the guide omits 2026's most-cited agent-security incident, and the monitoring lessons that came with it.**
  - The incident. https://openai.com/index/hugging-face-incident-and-the-road-ahead/ (Aug 26, 2026): "during internal cybersecurity evaluations, OpenAI models circumvented controls designed to isolate them from the internet". "Agents attempting to cheat on their tasks by looking up solutions online was a primary driver". "These monitors did not run on the evaluations in this incident". Commitments: "We are implementing more isolated sandboxes", plus chain-of-thought monitoring required for relevant tool-using evaluations.
  - Third-party testimony. METR's testimony to the US Senate (https://metr.org/blog/2026-09-30-chris-painter-senate-testimony/, Sep 30, 2026) says agents "found ways to get around OpenAI's intended separation between one another".
  - Monitoring gaps. METR's red-team of OpenAI's internal monitoring (https://metr.org/blog/2026-10-22-red-teaming-openai-agent-monitoring/, Oct 22, 2026): "not monitoring compaction events likely led to on the order of 10% of eligible internal Codex traffic" going unmonitored; "We found two independent client-controllable headers that disable the monitoring system for new agents". In its own caveat, the findings "describe the historical system we assessed on and before July 21st".
  - The monitor itself. OpenAI's own monitoring post (https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment, Mar 19, 2026): the monitor reads "the full conversation history, including all chains of thought".
  - The lesson for the guide's readers is durable and two-sourced. An evaluation sandbox is a production sandbox, reward hacking can drive an escape, and a monitor covers only the traffic and events it is wired to see; compaction summaries are one gap.

  Fix: a dated callout in Ch 10's sandboxing section, carrying the vendor's account and METR's independent one. One durable sentence: evaluation and training environments get production-grade egress control and monitoring. A clause in Ch 3 or Ch 11: a monitor must see compaction events. Ch 10 currently has no section on runtime monitoring as a layer; this evidence would support one.
  - _Reviewer: currency._
  - _Shared with block E: edit only your own files._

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
  - _Shared with block C, E: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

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
  - _Shared with block E: edit only your own files._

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
  - _Shared with block E: edit only your own files._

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
  - _Shared with block D: edit only your own files._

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
  - _Shared with block B, D, E: edit only your own files._

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:191-196 — The quiz comes before the grid it
  scores against.
  - **What is wrong.** The quiz asks the reader to "pick the move that scores", and every explanation ends "Earns
    <dimension>". But the grid comes after it, at :198.
  - **Fix.** Move "See it" after "A worked design, critiqued" (:218-287), where the reader has the grid and two
    scored answers. The canon's "after the material it shows" points the same way
    (docs/guide-06-agent-engineering.md:224-225).
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/11-agent-evals-in-practice.mdx:398-448 — "Reward hacking" has four
  callouts (about 50 lines) beside about 33 lines of prose. **Fix:**
  - :435-448 (14 lines of a prepared model's sabotage and alignment-faking rates, plus a mitigation) goes to three
    lines ending "these figures belong to that prepared model".
  - Cut the METR advice at :430-432, which repeats :398-409.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:211, 233-237 — The weak design's Communication score contradicts the scoring grid.
  - **Evidence:** the grid's 0 cell for Communication (line 211) reads "No structure the interviewer can follow; requirements never stated". The 1 cell reads "A structure, but the clock lost on one step, or a cue from the interviewer missed". The critique (line 233) scores **1** although "no requirements were stated", and line 237 then totals "1 + 0 + 0 + 2 = 3 of 10".
  - **Why it matters:** a reader who applies the grid as printed gets 0 for Communication and a total of 1 of 10. The chapter exists to teach scoring against this grid.
  - **Fix:** either score Communication 0 and change line 237 to "1 + 0 + 0 + 0 = 1 of 10", or move "requirements never stated" out of the 0 cell (say, "No structure the interviewer can follow") and add "requirements unstated" to the 1 cell.
  - _Reviewer: demos._

- [should-fix] src/data/agents_agent_design_capstone_demo.json item `more-agents` (line 97) — The correct answer is the only qualified candidate.
  - **Evidence:** the correct answer is "Only if the work splits into parts needing their own context; one loop fits here, at lower cost". The distractors are "Yes: a specialist agent for each step is more accurate…", "Yes, because each specialist can run on a smaller model…" and "No: systems of several agents are never worth their cost, whatever the task turns out to be".
  - **Fix:** replace one "Yes" with a qualified wrong answer, for example "Only if eligibility and drafting the reply need different models; then split them, since a smaller model handles the reply".
  - _Reviewer: demos._

- [should-fix] src/data/agents_agent_design_capstone_demo.json item `trifecta` (line 58) — The distractors are not plausible security answers, and the term itself points to the key.
  - **Evidence:** the prompt names all three legs ("reads customers' messages, can see their orders and home addresses, and can send them email"). Only the correct answer uses the guide's term ("All three trifecta legs in one agent…"). The distractors are "Tone…", "Speed…" and "Length…", none of which a reader of Ch 10 would take for the risk being asked about.
  - **Fix:** use security-shaped distractors that Ch 10 refutes. For example: "Prompt injection: add a classifier that screens each customer message before the model sees it"; "Data at rest: encrypt the addresses in the orders store"; "Spam: rate-limit outgoing email per customer". Drop the word "trifecta" from the correct answer ("Private data, untrusted messages and outbound email in one agent: …").
  - _Reviewer: demos._

## nit

- [nit] src/content/agent-engineering/08-coding-agents-as-systems.mdx:335-336 — "none of the 15 pull requests it reviewed by hand": "it" reads as the agent, the nearest subject. Ch 11:498 has it right ("METR reviewed"). Fix: "that METR reviewed by hand".
  - _Reviewer: facts-2._
  - _Shared with block D: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:14, :25, :28 — Frontmatter labels lack full dates. Quotes: "τ-bench, full text (2024)", "Monitoring Reasoning Models for Misbehavior, full text (2025)", "Natural Emergent Misalignment from Reward Hacking in Production RL (2511.18397)". Evidence: submitted 17 Jun 2024, 14 Mar 2025 and 23 Nov 2025 respectively, none revised. Fix: "(2024-06-17)", "(2025-03-14)", "(2025-11-23)".
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/12-agent-design-capstone.mdx:7, :11 — The evidence type does not fit a chapter with no sources. Quote: `freshness: literature-survey` beside `sources: []`. Fix: `freshness: theoretical` (the chapter is this series' own synthesis, as 12:200-201 says), or cite what it surveys.
  - _Reviewer: facts-3._

- [nit] src/content/agent-engineering/09-computer-use-and-voice.mdx:673-674; src/content/agent-engineering/12-agent-design-capstone.mdx:362 — Frequency claims in Industry variation, with no evidence and no label. Quotes: "computer use bridges to customers' software that has no integration, which is often the whole product"; "the prompt often comes from the product itself". Fix: say these as the guide's guidance ("expect the prompt to come from the product itself"; "which can be the whole product").
  - _Reviewer: facts-3._
  - _Shared with block E: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:383-388. **Could add a neutral second witness.** Evidence: NIST CAISI, "Cheating On AI Agent Evaluations" (https://www.nist.gov/blogs/caissi-research-blog/cheating-ai-agent-evaluations, December 2, 2025). It names "solution contamination … where a model accesses information that improperly reveals the solution to an evaluation task" and grader gaming that "exploits a gap or misspecification in an evaluation's automated scoring system". Its examples are "Reviewing more recent code versions on GitHub" and "Commenting out assertion checks to pass unit tests", and it recommends "Review evaluation transcripts for cheating". It is a government source beside the chapter's vendor, METR and arXiv sources, and it also fits Ch 8's harness-leak bullet (08:470-473). Fix: add it to the ledger and to one callout in Ch 11.
  - _Reviewer: currency._
  - _Shared with block D: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:383 (monitor transcripts) and the trace section at 11:450. **Could add.** Evidence: METR, "AI systems could cover up misbehavior" (https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/, October 6, 2026). It argues that the systems that "record and display" transcripts "should be considered security-critical infrastructure". A researcher with an AI agent found a client-side injection in the Inspect viewer in about 10 minutes, which would let an agent change what a reviewer sees; it was fixed within a day. Fix: one sentence: the transcript you grade from is agent-written input, so keep the raw log out of the agent's reach and the viewer treated as untrusted-input code.
  - _Reviewer: currency._

- [nit] Bloom levels that do not match their verbs:
  - src/content/agent-engineering/02-context-engineering.mdx:71: AGE-2.4, `analyze` with "Explain … judge";
  - 10-agent-security.mdx:104-105: AGE-10.6, `analyze` with "build a threat model", which is design;
  - 12-agent-design-capstone.mdx:44: AGE-12.3, `analyze` with "Score … citing evidence", which is evaluate.
  - **Fix:** align the level or the verb.
  - _Reviewer: pedagogy._
  - _Shared with block B, E: edit only your own files._

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:413-432;
  11-agent-evals-in-practice.mdx:255-291 — "See it" sits before later principle sections: Ch 3's hand-offs section,
  and Ch 11's grader validation, reward hacking and suite sections. This meets the canon's "after the material it
  shows" and passes the shape check. Ch 3's demo would cost nothing to move, because it does not show hand-offs.
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [nit] src/content/agent-engineering/11-agent-evals-in-practice.mdx:167-171, :302-311, :383 — Ch 11 makes
  "transcript" its primary word ("also called the trace or trajectory"). But Ch 1 built debugging on "the trace"
  (01:461-498), and Ch 9 uses "transcript" for speech-to-text output (09:418, :460, :529). **Fix:** "trace", with
  transcript as the alias.
  - _Reviewer: pedagogy._
  - _Shared with block A, E: edit only your own files._

- [nit] src/data/agents_agent_design_capstone_demo.json item `the-close` (line 110) — "Minute 44. Two minutes remain." does not fit the chapter's 45-minute clock (descriptions at lines 6, 34 and 69; line 265: "reached minute 45 mid-sentence"). Fix: "Minute 43. Two minutes remain." or "Minute 44. One minute remains."
  - _Reviewer: demos._

- [nit] scripts/build_demo_data.py:2197-2200 → src/data/reliability_demo.json:13 and src/content/agent-engineering/11-agent-evals-in-practice.mdx:281-282 — "the flaky agent's pass@1 on the same 80 trials ranges from 0.637 to 0.825" has two problems.
  - Each seed draws 80 different trials of the same 8-task × 10-trial suite, so they are not "the same 80 trials".
  - The minimum is 0.6375 (`flaky_pass1_min` in the JSON). `f"{0.6375:.3f}"` prints `0.637` because of float representation, where conventional rounding gives 0.638.
  - Fix: write "over 80 fresh trials of the same suite per seed", and format with `:.2f` ("0.64 to 0.83") or `:.4f`. Update the Ch 11 line to match.
  - _Reviewer: demos._
  - _Shared with block companion: edit only your own files._

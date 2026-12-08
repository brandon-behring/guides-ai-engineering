# Wave 3 review findings: block-B

Counts: **must-fix 2 · should-fix 15 · nit 9**

## must-fix

- [must-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:115-116 and :219-220 —
  **One vendor's warning is presented as what "the vendors" say (rule 4).**
  - The chapter says "The vendors who ship compaction warn about this themselves" (Pitfall). It also says
    "By the vendors' own account: subtle details whose importance shows only later, and detailed instructions
    from early in the conversation."
  - Evidence: both losses are Anthropic's words only.
    - `effective-context-engineering-for-ai-agents`: "overly aggressive compaction can result in the loss of
      subtle but critical context whose importance only becomes apparent later".
    - `code.claude.com/docs/en/agent-sdk/agent-loop.md`: "specific instructions from early in the
      conversation may not be preserved".
  - The other two vendors' cached compaction pages contain no such warning. I searched
    `developers.openai.com/api/docs/guides/compaction.md` and `adk.dev/context/compaction/index.md` for
    lose/loss/lost/detail/fidelity/risk and found none in this sense.
  - The chapter teaches what a summary drops as a general mechanism on one vendor's word.
  - Fix:
    - Pitfall: "One vendor that ships compaction warns about this in its own docs."
    - Line 219: "By one vendor's own account (its engineering post and its agent SDK docs): …".
    - The following sentence ("No controlled study … measures what compaction loses") then carries the rest
      of the point, as ruling 6 asks.
  - _Reviewer: facts-1._

- [must-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:498-501 — **One vendor's
  report is attributed to "the vendors".**
  - The chapter says "The failure modes the vendors report make the case: an agent that saw progress and
    declared the whole job done, and an agent that changed code, even tested it, and still missed that a
    feature did not work end to end".
  - Evidence: both failure modes come from one post, Anthropic's "Effective harnesses for long-running
    agents" (Nov 26, 2025). The callouts at :519 and :531 cite only that post, and no other vendor's page in
    the ledger reports them.
  - Fix: "The failure modes one vendor reports from its own long-running harness make the case: …".
  - _Reviewer: facts-1._

## should-fix

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:389-391 (callout) and :335-336
  (durable) — **The cache effect of a reasoning setting is overstated.**
  - The callout says that for Anthropic "changing effort invalidates them too".
  - Evidence (cached `prompt-caching.md`): "Changing the `output_config.effort` value can invalidate message
    blocks, and on some models tool and system caches too … Setting effort explicitly to the model's default
    is equivalent to omitting it and does not invalidate. On models that support per-message effort, an
    effort change carried in a `role: "system"` message inside `messages` leaves the cached prefix intact."
  - The durable rule "Choose it per session, not per call" ignores that two of the three vendors document a
    way to change effort mid-session without losing the prefix:
    - OpenAI's appended configuration update, which this same callout mentions;
    - Anthropic's per-message effort.
  - Fix:
    - Callout: "…and changing effort can invalidate them too, except when the change is sent as a
      per-message system message on models that support it".
    - Durable: "Three vendors say changing it mid-session can cost cache hits. Choose it per session, or use
      a documented append route where the API offers one."
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:115-116, :245, :263 — **The middle
  effect is stated as a current, general fact.**
  - The chapter says "Use falls as the context grows, worst for what sits in the middle" (Pitfall), and "the
    middle is the worst place for anything the model must not miss" (:245). It also says a rule buried in
    bulk material "sits in the middle" (:263).
  - Evidence: the only measurement is Lost in the Middle (2023). The chapter itself reports it as "often
    highest … at the beginning or the end … significantly lower when it sat in the middle" (:186-187).
  - The research gap note (`staging/hc_report.md`) says "The measured evidence (two papers, Chroma) predates
    the current models."
  - The chapter's own "Three lessons survive the age of those models" (:194-199) deliberately leaves the
    middle effect out, and the later lines put it back unhedged.
  - Fix:
    - Pitfall: "Use falls as the context grows, and in the published measurements it was often worst for
      what sat in the middle".
    - :245: "…add a measured caution from older models: the middle was often the worst place…".
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:199-201 (callout) and :362-363
  (durable) — **The warning's scope is dropped.**
  - The callout says "as the context approaches the clearing threshold, Claude receives an automatic warning
    to preserve important information". The durable text says "one vendor's clearing feature does this".
  - Evidence (cached `context-editing.md`): the sentence is under "Using with the memory tool". It reads:
    "Context editing can be combined with the memory tool. When your conversation context approaches the
    configured clearing threshold, Claude receives an automatic warning to preserve important information.
    This allows Claude to save tool results or context to its memory files before they're cleared".
  - Fix:
    - Callout: "…and say that when context editing is combined with its memory tool, Claude receives an
      automatic warning as the context nears the clearing threshold".
    - :363: "one vendor's clearing feature does this when paired with its memory tool."
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:288-289 — **The callout hardens
  the 30 percent figure and drops its scope.**
  - The callout says queries at the end "improved response quality by up to 30 percent in its tests".
  - Evidence (claims.yml:654 excerpt, the cached page): "Queries at the end can improve response quality by
    up to 30 percent in tests, especially with complex, multidocument inputs."
  - `claims.yml:645` has the same hardened text.
  - Fix: "…and that queries at the end can improve response quality by up to 30 percent in its tests,
    especially with complex, multidocument inputs; the page does not describe the tests." Update the claim.
  - _Reviewer: facts-1._

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:519-528, with the durable prose at 03:510-516. **Could add; the callout now says less than the vendor knows.** The callout reports the Nov 2025 finding that "compaction isn't sufficient on its own". The same vendor's later post finds that this depended on the model and dropped context resets for a later one. The durable judgment, a fresh session versus compaction by where state lives, survives.
  - https://www.anthropic.com/engineering/harness-design-long-running-apps (Mar 24, 2026): "we found Claude Sonnet 4.5 exhibited context anxiety strongly enough that compaction alone wasn't sufficient", so "context resets became essential to the harness design". Then: "Opus 4.5 largely removed that behavior on its own, so I was able to drop context resets from this harness entirely", relying on "the Claude Agent SDK's automatic compaction". Also: "While compaction preserves continuity, it doesn't give the agent a clean slate". And the advice is to re-examine a harness by "stripping away pieces that are no longer load-bearing to performance".

  Fix: add a callout after 03:528, in the vendor's own scope. It should say that a March 2026 post from the same vendor found the insufficiency tied to one model's tendency to wrap up early near its context limit, and that with a later model it dropped resets for automatic compaction. The durable paragraph can gain one clause: re-test the choice when the model changes, because the reason for a reset can disappear. This also feeds Ch 12's "design for a model you have not met".
  - _Reviewer: currency._

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:310-316. **Inconsistent with canon ruling 9.** The callout describes Anthropic's client-side SDK compaction in the present tense, as an available option, but the vendor has deprecated it and one SDK has removed it. Its five-section summary prompt is still a fair example of what a summary should keep. Evidence (https://platform.claude.com/docs/en/build-with-claude/context-editing.md, the callout's own `href`): "**Anthropic recommends server-side compaction over SDK compaction.**" and "The `compaction_control` parameter is deprecated in the TypeScript and Ruby SDKs and will be removed in a future version. … The Python SDK removed it in v1.0." Fix: add "which Anthropic now deprecates in favour of server-side compaction (removed from its Python SDK in v1.0)". Keep the five sections as the content of a summary prompt, not as a feature to adopt.
  - _Reviewer: currency._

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
  - _Reviewer: pedagogy._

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
  - _Shared with block A, C, D: edit only your own files._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:498-509 and :421-424 (with 04:507-518) — The
  same three tool-search claims are quoted in callouts in both Ch 2 and Ch 4:
  - deferred tools sit outside the cached prefix (02:504-506, 04:508-510);
  - discovered tools load at the end of the context (02:499-501, 04:512-514);
  - the changelog's rule on deterministic order (02:421-424, 04:515-517).
  - **Fix.** Ch 4 is the home. Cut Ch 2's callout at :498-509 and the changelog clause of :421-424; Ch 2's prose
    already links it (:460-462).
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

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
  - _Shared with block D, E, F: edit only your own files._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:475-489 — A just-in-time callout carries
  Ch 7's isolation claims: the sub-agent's "condensed summary, often 1,000–2,000 tokens" and the SDK line on how the
  parent's context grows. Ch 7 quotes the same post at 07:210. **Fix:** cut both clauses; the bullet at :467-470
  already links Ch 7.
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [should-fix] src/content/agent-engineering/01-harness-anatomy.mdx:223-228 — The long-running-agents callout ("must
  work in discrete sessions") is Ch 3's claim. Ch 3 quotes the same post twice, in its section on hand-offs (03:519,
  :531). **Fix:** cut the callout; the sentence at :218-221 already links Ch 3.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [should-fix] src/content/agent-engineering/02-context-engineering.mdx:359-430 — Prefix caching has four callouts
  (about 70 lines) against about 60 lines of prose, and the reader meets the same five cache-breakers three times.
  **Fix:**
  - Keep :359-375.
  - Cut :377-400 (24 lines) to the two specifics the prose lacks: a thinking change invalidating "100% of the prompt
    prefix", and the appended effort update.
  - Trim :402 to one line per vendor.
  - Cut the Manus and changelog clauses from :416-430.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:281-344 — Compaction has five
  callouts (about 65 lines). **Fix:**
  - :311-322 lists one vendor's five-section summary prompt, which the durable brief at :263-267 already gives; cut
    it to one sentence.
  - :336-344 restates the cache point at :274-279; cut it.
  - Merge :281 and :301, which both cover how vendors ship compaction and what triggers it.
  - _Reviewer: pedagogy._

- [should-fix] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:519-541 — Two consecutive callouts
  come from the same post (same `href`, same `asOf`, 23 lines). **Fix:** one callout, with the setup in two lines and
  then the failures and the JSON-over-Markdown finding.
  - _Reviewer: pedagogy._

## nit

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:243 and :302 — **"Triggers on a
  token count" is not the whole story for ADK.**
  - The chapter says "Vendors' compaction triggers on a token count" and "triggers on a token threshold at
    all three vendors".
  - ADK also offers a turn-based mode. Cached `adk.dev/context/compaction/index.md`: "Token-Based (Primary) …
    Sliding Window (Turn-Based): Triggers cleanup after a fixed number of conversational turns."
  - Fix: at :243, "Vendors' compaction triggers mainly on a token count (one also offers a turn count)"; in
    the callout, add "and also offers a turn-based sliding window".
  - _Reviewer: facts-1._

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:370-376. **Could add.** The staleness rule ("treat an old note as a lead to verify") now has a vendor account of offline consolidation. Evidence: https://www.anthropic.com/engineering/components-of-agent-memory (Nov 6, 2026) defines memory as "knowledge that Claude gains from experience" and excludes compaction, "summaries written by Claude that replace its older turns". It warns that a wrong note "can be read, and trusted, by Claude in a later session". It describes an offline "dreaming" pass that "gives Claude a way to test its notes against the original transcripts", with gains it measured on its own tasks. Fix: an optional callout under Staleness, labelled as one vendor's own measurement.
  - _Reviewer: currency._

- [nit] Bloom levels that do not match their verbs:
  - src/content/agent-engineering/02-context-engineering.mdx:71: AGE-2.4, `analyze` with "Explain … judge";
  - 10-agent-security.mdx:104-105: AGE-10.6, `analyze` with "build a threat model", which is design;
  - 12-agent-design-capstone.mdx:44: AGE-12.3, `analyze` with "Score … citing evidence", which is evaluate.
  - **Fix:** align the level or the verb.
  - _Reviewer: pedagogy._
  - _Shared with block E, F: edit only your own files._

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:93-95 — AGE-3.2 (clearing) has no bullet of
  its own, though the canon wants every objective mirrored (docs/guide-06-agent-engineering.md:222-224). **Fix:**
  bullet 1 adds "… and why **clearing** old tool results is the lightest of them".
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/01-harness-anatomy.mdx:162 (with companion/src/mini_harness/harness.py:8,
  :136, :196) — The clearing trigger is named `compact_at`, and the companion's docstring calls it "A compaction
  trigger … it clears". Ch 3 then insists the two are never one word (03:124-125). **Fix:** rename it `clear_at`, or
  note in Ch 1's comment that it triggers clearing.
  - _Reviewer: pedagogy._
  - _Shared with block A, companion: edit only your own files._

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:202-204 — The callout quotes one vendor
  calling clearing "one of the safest, lightest-touch forms of compaction", in the chapter whose thesis is that the
  two differ. **Fix:** add "(the post's word; this guide keeps clearing and compaction apart)".
  - _Reviewer: pedagogy._

- [nit] src/content/agent-engineering/03-compaction-memory-handoffs.mdx:413-432;
  11-agent-evals-in-practice.mdx:255-291 — "See it" sits before later principle sections: Ch 3's hand-offs section,
  and Ch 11's grader validation, reward hacking and suite sections. This meets the canon's "after the material it
  shows" and passes the shape check. Ch 3's demo would cost nothing to move, because it does not show hand-offs.
  - _Reviewer: pedagogy._
  - _Shared with block F: edit only your own files._

- [nit] src/content/agent-engineering/02-context-engineering.mdx:96-150 — Ch 1's Stretch asks the reader to mark,
  call by call, what the token-budget run needed (01:579-586). Ch 2 never returns to it. **Fix:** one sentence after
  :150 answering it: instructions and tool definition every call; the earlier pages mostly not; findings, not pages,
  for the summary.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [nit] src/content/agent-engineering/02-context-engineering.mdx:208-225 — One 18-line callout cites four sources.
  **Fix:** cut the ADK clause, which is already quoted at :168-175, and the n² aside.
  - _Reviewer: pedagogy._

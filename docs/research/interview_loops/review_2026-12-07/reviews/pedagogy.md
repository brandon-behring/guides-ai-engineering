# Wave 2 acceptance gate: pedagogy

I read `CLAUDE.md`, the canon (`docs/guide-05-interview-loops.md`), `CORRECTIONS.md` § "Never
reintroduce" and the `role` researcher's report. Then I read the 13 chapters in order as one book,
along with the 13 quizzes (each dumped with its candidates' lengths), the four worksheets and the
companion README. I checked every link in the guide: all 32 distinct targets resolve to a frontmatter
`slug`. Three claims about other guides also hold: LLM App Engineering Ch 11's "depth on request
beats coverage on rails" and its "senior sentence", and the "ratification" trap in Working with AI
Ch 3. I recomputed the worked arithmetic: Ch 1's two allocations, the Ch 4 trace and the Ch 12 grid
total of 34/50 are all correct. I counted callouts and their words per chapter with a script. I did
not check callout text against the cached pages; that is the evidence dimension. Every inconsistency
below comes from the chapters' own words.

The verdict on usefulness: a candidate preparing for an AI-engineering loop in December 2026 would
come away better prepared. The method chapters (3, 4, 7, 8, 9) teach judgment that survives any
callout. Every Stretch hands off to the next chapter, and the next chapter picks it up. Every
chapter's weighted dimension matches the canon. Every Practice has a defensible, checkable answer.

The weaknesses are four:
- **Bulk.** There are 117 callouts holding about 7,700 words. Twenty-two of them are near-verbatim
  repeats of a callout in another chapter: one passage is quoted five times. Ch 6 is 37% callout by
  word count.
- **Overlapping ownership.** Two topics are taught twice: the disclosure note (Ch 2 and Ch 5) and
  headline-first delivery (Ch 6 and Ch 11).
- **Three statements that are false or too broad.**
- **Gaps a candidate will meet.** These include a timed online assessment with no interviewer to
  ask, a design round that allows an assistant, and the core-expertise or fundamentals round.

Severity counts: **must-fix 3 · should-fix 26 · nit 12**

## Findings, most severe first

- [must-fix] src/content/interview-loops/02-rules-of-the-round.mdx:182-185 — **The chapter
  misstates the defaults it quotes.**
  - **What is wrong.** The text says: "The defaults quoted in this chapter treat silence as no AI
    unless the company says otherwise." Two of the chapter's own callouts contradict it for
    take-homes. A reader who trusts the summary misreads a rule they will face.
  - **Evidence.**
    - The New Relic callout (:234-235) "allows AI on take-homes as on the job unless the assignment
      prohibits it".
    - The GitLab callout (:380) says "take-home research may use AI if it is cited".
  - **Fix.** "Published defaults differ about silence: one quoted below treats it as no AI in
    every round; another, quoted later, treats a silent take-home as AI-allowed. Do not carry
    either reading to a company whose page you have not read; ask." This keeps company names out of
    the durable prose.

- [must-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:182 and
  companion/interview-loops/mock-loop-scripts.md:62 — **Both files misdescribe how the transcript
  self-review sheet is weighted, and the grid's units do not match it.**
  - **What is wrong.** Ch 12 says "Both sheets give a total, with Communication counted twice". The
    scripts say "Count Communication twice in any total, as both sheets do". Both statements are
    false for the transcript sheet.
  - **Evidence.**
    - companion/interview-loops/transcript-self-review.md:49-50 counts "the **round's weighted
      dimension twice**: Evaluation Rigor for an agentic coding round (Ch 3), Communication for a
      take-home defense (Ch 5)".
    - Ch 12:166-167 also says "Score each cell 0 to 2, as the companion sheets do". The transcript
      sheet scores three lines per dimension (0–6 per dimension, :49), so its numbers do not drop
      into a 0–2 grid cell.
    - The mock grid (scripts:481-491) doubles Communication in every row. That contradicts the
      canon's weighted-dimension table for Ch 3, 4, 7, 8, 9 and 10.
  - **Fix.**
    1. Correct both sentences: "Working with AI's review rubric doubles Communication; the
       transcript self-review doubles the round's own weighted dimension."
    2. Either have the grid double each row's chapter-weighted dimension, or state once in Ch 12
       that the capstone doubles Communication because Communication is the capstone's own weighted
       dimension.
    3. Say how to turn a transcript-sheet dimension (0–6) into a grid cell (0–2), for example its
       lowest line.

- [must-fix] src/content/interview-loops/05-take-home-and-defense.mdx:107-109 and :31-33 —
  **Widened scope** (CLAUDE.md rule 2: "Never widen … a sample to a population").
  - **Evidence.**
    - :107-109 reads: "Companies that publish rules for an AI-allowed take-home say, in different
      words, that you will be questioned on it live (two are quoted below)".
    - `research_debt_addressed` (:31-33) reads: "the companies that publish their rules say the
      same thing in different words".
    - The evidence is the two callouts at :129-139 (Datadog, Sonar), plus GitLab and Mercury later.
  - **Fix.** "Several companies that allow AI on a take-home say, in different words, that you will
    be questioned on it live (two are quoted below)". Make the same change in
    `research_debt_addressed`.

- [should-fix] Callouts repeated across chapters — **one quote, several homes.**
  - **What is wrong.** A reader going straight through meets the same quote two to five times.
    Twenty-two callouts restate one in another chapter almost word for word.
  - **Evidence.**
    - **Applied Intuition** (screen kept AI-free; build-then-demo onsite; "code elegance"):
      02:157-163, 04:131-139, 05:286-291, 07:216-222, 08:187-192.
    - **Sonar** per-stage rules: 00:109-115 and 04:153-160.
    - **Perplexity hands-on rule:** 02:129-135 and 04:141-151.
    - **Codility candidates page:** 00:207-212 and 04:221-223.
    - **Meta** FAQ sentence: 02:144-149 and 03:213-216.
    - **Datadog:** 02:387-394 and 03:134-139.
    - **GitLab:** 02:379-385 and 05:209-215.
    - **Codility's November update**, twice in one chapter: 03:146-150 and 03:268-274.
    - **Sierra:**
      - debugging pilot: 04:256-260 and 09:106-111;
      - phone screen replaced: 04:256-258 and 07:268-272.
    - **Cerebras:**
      - "verification … one of the strongest signals": 03:280-281 and 08:138-141;
      - "what a coding assistant cannot substitute for": 07:263-265 and 11:196-198.
    - **OpenAI FDE posting:** 01:153-158 and 10:246-252, verbatim.
    - **Palantir:** 01:160-165 and 10:204-209.
    - **Anthropic Applied AI (Startups):** 01:138-143 and 10:262-267.
    - **Mistral:** 01:278-284, 10:214-217 and 11:248-253.
    - **Perplexity "non-technical round":** 01:118-119 and 11:261-264.
    - **First Round / Ironclad:** 10:365-369 and 11:182-186.
  - **Fix.**
    - Give each quote one home: the chapter that owns the topic in the canon's "Who owns what" table.
      Elsewhere, use one durable sentence and a link.
    - Homes:
      - Applied Intuition: the AI-free screen goes to Ch 4, the build and demo to Ch 5, and one
        short "any tool" example stays in Ch 2.
      - The posting callouts stay in Ch 1.
      - The Sierra and Cerebras facts each go to their topic's chapter: the debugging pilot to Ch 9,
        system design to Ch 7, the onsite to Ch 5, the pairing to Ch 8, and behavioral to Ch 11.
      - First Round goes to Ch 11.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:131-202, 260-272,
  301-416 — **Ch 6 is the most callout-heavy chapter: 20 callouts, 1,609 words, 37% of the
  chapter.**
  - **What is wrong.**
    - The six legal callouts alone run 855 words: 330-342 (171 words), 344-352 (115), 354-360 (67),
      362-376 (200), 389-402 (142) and 404-416 (160).
    - Two of them end by saying the text may not apply: 351 "who that covers … not quoted here";
      409 "not settled by this text"; 415 "does not say from when". A candidate cannot act on these.
    - The durable prose already teaches the skill: read each law for where, what tool, what duty and
      from when (323-328), and the summary at 418-421.
  - **Fix.**
    - **Product callouts.** Keep one per shape: CodeSignal (conversational), CoderPad Qualify
      (one-way) and HackerRank Chakra (canvas).
      - Cut HireVue at 138-142. It repeats CodeSignal's parts.
      - Cut TechCrunch at 160-168, or reduce it to one sentence.
      - Merge HackerRank 268-272 into 152-158.
      - Merge the two Greenhouse prevalence callouts at 191-202 into one of about 50 words.
    - **Legal callouts.**
      - Shorten Illinois AIVI to about 70 words: who is covered, notice, explanation, consent,
        deletion on request, effective date.
      - Cut the Illinois HRA callout at 344-352.
      - Merge the NYC page and FAQ at 354-376 into about 90 words: AEDT, audit within a year,
        notice 10 business days ahead to NYC residents, accommodation instructions, the employer is
        responsible.
      - Cut the HackerRank audit callout at 382-387.
      - Shorten the EU Annex III callout to about 60 words: high-risk, deployer informs the person,
        applies from 2027-12-02.
      - Cut, or reduce to about 40 words, the Article 5 and Article 86 callout at 404-416.
    - **Result.** About 12 callouts and about 800 words.

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:252-297, 304-329, 379-394 —
  **Ch 2 has 15 callouts and 1,003 words (27%), with runs of callouts back to back.**
  - **What is wrong.**
    - 277-297 is the Codility callout (162 words, the longest in the guide outside Ch 6) followed
      directly by HackerRank.
    - 317-329 is Perplexity followed directly by Wayfair.
    - 379-394 is GitLab followed directly by Datadog. They close the Disclosure section, and no
      prose uses them.
  - **Fix.**
    - Shorten Codility to about 60 words: ID match, proctoring, behavioral signals, a risk rating, no
      automatic rejection, a reviewer weighs the evidence against the rules shown before the start.
    - Cut the CoderPad prep-guide callout at 252-256. It is a product detail, and its "consult the
      interviewer" point is already in the prose at 246-250.
    - Cut Datadog at 387-394; Ch 3 holds it.
    - Put one sentence of durable prose between each remaining pair.

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:134-162, 209-232,
  268-298, 367-386 — **Ch 3 has 12 callouts and 945 words (28%).**
  - **What is wrong.**
    - Four callouts run back to back at 268-298.
    - The 150-word Codility callout at 141-154 quotes the November update. The callout at 268-274
      quotes the same update again.
    - Two long callouts at 367-386 sit after "Industry variation" and before the Stretch, outside
      any section.
  - **Fix.**
    - Merge 268-274 into 141-154, and drop the December-update sentence (151-152).
    - Cut the Meta FAQ sentence at 213-216, which repeats Ch 2.
    - Cut the "Enterprise plans" clause at 160-161.
    - Shorten Cerebras (276-284, 108 words) to about 60 words.
    - Shorten Tekedia (376-386, 99 words) to two sentences: the May pilot, and "still a pilot" in
      October.
    - **Result.** About 650 words.

- [should-fix] src/content/interview-loops/04-the-ai-free-round.mdx:131-167, 217-224, 256-260,
  366-391 — **Ch 4 has 11 callouts (820 words); four restate earlier chapters.**
  - **What is wrong.**
    - These four restate earlier chapters: Applied Intuition, Perplexity, Sonar and the Codility
      candidates page.
    - The Anthropic callout at 162-167 supports the prose at 126-129 ("'AI-free' is a rule about the
      round, not a property of the problem"), but it sits 33 lines below that paragraph, after three
      unrelated callouts.
    - Three callouts (366-391, 241 words) follow "Industry variation".
  - **Fix.**
    - Keep only what each restated callout adds:
      - Applied Intuition: the "code elegance and design" sentence (136-138);
      - Perplexity: the calibration-panel sentence (145-147);
      - Sonar: "a very simple problem and no AI" (158-159).
    - Each of these links back to its first appearance.
    - Move the Anthropic callout up to follow 129.
    - Cut Sierra at 256-260; Ch 9 owns the debugging pilot.
    - Shorten Karat at 366-375 (105 words) to one figure: the three US cohorts, or the 62%, not both.

- [should-fix] src/content/interview-loops/05-take-home-and-defense.mdx:141-150, 209-226,
  276-298 — **Ch 5 has 11 callouts (776 words), three over 100 words.**
  - **Evidence.** The three: Anthropic at 141-150 (113 words), Perplexity Spike at 217-226 (112) and
    Sierra at 276-284 (110).
  - **Fix.**
    - Cut GitLab at 209-215 (Ch 2 holds it).
    - Keep the Applied Intuition build-and-demo callout here, and cut it from Ch 7.
    - Shorten each of the three long ones to about 60 words, keeping the fact the prose uses:
      - Anthropic: the window was halved; top candidates became indistinguishable from the model;
        AI is allowed by exception;
      - Perplexity Spike: no AI restrictions; ineffective AI use is assessed negatively; the README
        and recap are graded;
      - Sierra: build, then a review of data model, abstractions and extensibility.

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:204-217,
  246-285 — **Ch 10 has 10 callouts; four repeat Ch 1 verbatim or nearly so.**
  - **What is wrong.**
    - The four repeats are Palantir (204-209), Mistral (214-217), OpenAI (246-252) and Anthropic
      Applied AI (262-267).
    - The section "What a forward-deployed engineer owns" ends in five consecutive callouts
      (246-285).
    - The Fortune callout on posting growth (281-285) teaches nothing about the round.
  - **Fix.**
    - Cut the four repeats and Fortune. Point back to Ch 1's role-family callouts in one sentence.
    - Keep OpenAI's "trade-offs between scope, speed and quality" (150-155) and the Anthropic FDE
      posting (254-260). Their content is new.

- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:234-264 — **Five
  callouts in a row (237-264) only list which companies hold a values or manager conversation.**
  - **What is wrong.** The prose before them (234-235) already says this durably. The Anthropic
    callout (243-246, 15 words) says only that interviewers ask about experience and motivation. The
    Perplexity callout (261-264) repeats Ch 1.
  - **Fix.** Keep at most one: Mistral's final values conversation, without the reference-check
    sentence, which Ch 1 has. Cut the other four.

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:103-112 — **The first callout
  does not support the claim it is introduced to support.**
  - **What is wrong.** The prose says the two callouts "show why a title alone is thin evidence:
    employers name their AI roles in different ways". The CoderPad callout lists the roles
    recruiters are hiring for and the ones they "expect to struggle to recruit for". Neither shows
    different names for the same work, and the struggle figure means nothing to a candidate.
  - **Fix.** Cut 107-112, and reword 103-105 to rest on the Perplexity single-title callout alone.
    Cut the Palantir callout at 160-165 as well: the OpenAI callout already makes the point, and Ch
    10 is the FDE chapter.

- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:204-210;
  08-eval-design-round.mdx:135-141; 09-debug-the-llm-app-round.mdx:260-265 — **Three callouts are
  off-topic for where they sit.**
  - **Evidence.**
    - **Ch 7:204-210.** The Databricks back-end "Architecture interview … from database to UI"
      callout sits beside the premise-move paragraph and adds nothing to it.
    - **Ch 8:135-141.** "One company … puts checking work near the top" introduces Cerebras on code
      verification. That is not evaluation design, and it repeats Ch 3.
    - **Ch 9:260-265.** OpenAI's generic engineering criteria ("well-designed solutions, high-quality
      code…") close the model-swap section, and nothing in that section uses them.
  - **Fix.** Cut all three, and the lead-in sentence at Ch 8:135-136.

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:334-377 and
  05-take-home-and-defense.mdx:181-188 — **The disclosure note is taught twice, and its owner is
  unclear.**
  - **What is wrong.** The canon's "Who owns what" gives "the disclosure note" to Ch 5. Ch 2 teaches
    it in full instead: LOS 2.4, a worked note at 354-372, "Three rules" at 374-377, and Practice
    (c). Ch 5:181-188 then re-teaches the same content in a shorter form, with the same example.
  - **Evidence.**
    - Ch 2:367-368 "caught the loader dropping rows that contain quoted commas".
    - Ch 5:186-187 "my property test found it dropped quoted commas".
    - The canon also contradicts itself. Its companion line (canon:129-130) says "AI-use disclosure
      note template (Ch 2, 6)", and the README (:9-11) says Ch 2, 5 and 6.
  - **Fix.** Decide one of two ways:
    - **Ch 2 owns disclosing in a live round** (when, out loud, quote the rule) and **Ch 5 owns the
      written note.** Move the worked note, "Three rules" and LOS 2.4's written-note half to Ch 5.
    - **Or amend the canon's table to give Ch 2 the note.** Then cut Ch 5:181-188 to one sentence
      and a link.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:204-249 and
  11-deep-dive-and-behavioral.mdx:89-116 — **Two chapters teach one delivery habit, and neither
  links the other.**
  - **What is wrong.**
    - Ch 6 teaches the headline first, checkable specifics, the boundary between your part and the
      team's, and answering the gap a follow-up names. LOS 6.2 matches.
    - Ch 11 owns "concise two-way delivery" in the canon and teaches the same headline and the same
      line between "I" and "we" (LOS 11.1).
    - Both open with a thin claim of "made it faster".
  - **Fix.**
    - Present Ch 6's section as the special case, a reader who cannot steer you, and link Ch 11 for
      the general habit.
    - In Ch 11's two-way delivery section, add that a one-way AI round is the case with no steering
      (Ch 6).
    - Narrow LOS 6.2 to what is specific to the record: answer at the gap, fit the habit to the
      shape.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:2, 53, 68, 204-205; and
  src/data/loops_ai_conducted_interviews_demo.json (`name`) — **"Transcript" is used against the
  canon's definition.**
  - **What is wrong.** The canon (lines 59-63) defines "Transcript" as "the record of a session with
    an assistant". Ch 6 itself draws the distinction at 104-106: "In this chapter the record means
    the interview's own recording or transcript … It is not the assistant transcript". Yet the
    title, LOS 6.2, the anchor, the YouWillLearn bullet and the quiz name all say "answering for a
    transcript".
  - **Fix.** Use "the record":
    - title "AI-conducted interviews: answering for the record";
    - heading "Answering for the record", with anchor `answering-for-the-record` (update LOS 6.2);
    - quiz `name` "Answering for the record".

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:286-296 and
  companion/interview-loops/ai-use-disclosure.md:46-57 — **The checklist for an AI-conducted round
  sits in the wrong worksheet, and the two lists differ.**
  - **What is wrong.**
    - Ch 6 says the disclosure note "carries them as a checklist". The canon defines the disclosure
      note as "the candidate's written account of AI use". An employer's notice is not the
      candidate's account.
    - The worksheet has 4 items. Ch 6 lists 5: the worksheet lacks item 5, "Whether your own AI use
      is allowed". Their item 2 also differs: "whether you may ask for one" against "who makes the
      decision".
  - **Fix.** Move the block into `round-rules-checklist.md`, which already has an "AI-conducted"
    format column. Make it match Ch 6's five items, and point Ch 6:287-289 at that checklist.

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:290-341 and
  12-mock-loop-capstone.mdx:212-252 — **The guide gives two methods for planning preparation, and
  they never meet.**
  - **What is wrong.**
    - Ch 1 allocates hours by weight × gap, with gap scored 0–3 from "one cold, timed attempt"
      (:300-302).
    - Ch 12 lays out a fixed four-week plan, scored 0–2 per dimension and steered by the "lowest
      line". It never mentions weight, gap or Ch 1's formula.
    - Week 3 (:224, :239-242) packs up to six rounds into one week. That includes Ch 7 and 8, which
      Ch 1's map marks **core** for AI engineers. Week 2 holds three rounds.
  - **Fix.**
    - In Ch 12 week 1, say that the baseline scores set Ch 1's gaps; give a conversion, for example
      gap = 8 − the round's grid total.
    - Size weeks 2 and 3 with Ch 1's formula.
    - Let the lowest line steer only from week 3 on.
    - Alternatively, move the formula into Ch 12, which the canon makes the owner of "a four-week
      plan", and leave Ch 1 the map.

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:89-90 and
  10-fde-decomposition-and-customer-sim.mdx:75-76 — **Two openers ask a question that their
  chapters never answer.**
  - **What is wrong.**
    - Ch 1 asks "which of the two unrehearsed rounds costs you more?". Nothing in Ch 1 answers it.
    - Ch 10 asks "of the four dimensions … which did you just lose". The Pitfall (78-84) never names
      a dimension.
  - **Fix.**
    - **Ch 1, at the end of the Pitfall.** Say that the costlier round is the one the posting's work
      centres on and in which you have the larger gap. That is the weight × gap rule the chapter goes
      on to teach.
    - **Ch 10, in its Pitfall.** Say that the round marks down Trade-off Awareness: you chose a
      design before you had chosen a problem. Communication suffers too, because no discovery came
      before the proposal.

- [should-fix] Durable prose that leans on a callout's position or content — **These sentences
  break or lose their support if the callout is cut or goes stale.**
  - **Evidence.**
    - 00:117 "One page, four stages, and the rule changes twice."
    - 02:165 "The same company, two rounds, two kinds of rule".
    - 05:111-113 "the last two callouts in this section give one team's redesign and one author's
      case".
    - 05:272-274 "The three callouts below describe it in the companies' own words".
    - 06:378-380 "under the rule quoted above, the duty … sits with the employer".
    - 08:178-179 and 194-196 "two companies' published fixes look familiar … Read as evaluation
      design".
    - 09:184-185 "one published take-home says so in as many words".
    - 10:107-108 "Notice what that recollection asks for".
  - **Fix.** State each point as the guide's own and let the callout illustrate it. For example:
    - 05:111-113: "A take-home designed one year can be solved outright by a model released the
      next, so some teams redesign or drop it (see the callouts)".
    - 06:378-380: "Where a law puts the audit duty on the employer, a vendor's statement about its
      own audits does not discharge it."
    - 08:178: "Interview loops calibrate human judges the same way: a rubric fixed in advance, raters
      paired, a weak instrument replaced for the property it measures badly".

- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:212-214 — **The chapter
  never says what to do when the design round allows an assistant.**
  - **What is wrong.** Ch 2's Meta callout (02:145-147) says "design interviews are held in CoderPad
    with Mermaid Markdown and the same assistant". Ch 12's sample order runs design AI-free
    (12:149). Ch 7 mentions AI only in the build that may follow, so a candidate whose design round
    allows the assistant gets no guidance.
  - **Fix.** Add a paragraph after 214: when the round allows an assistant, use it for what you
    would look up or draft (a diagram's syntax, a cost formula's arithmetic, a list of failure
    modes to check against). Say aloud what you take from it. Keep the requirements, the feared
    failure and the deep-dive choice as your own, because they are what is graded.

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:244-250 and
  04-the-ai-free-round.mdx (whole chapter) — **The guide has no guidance for a timed online
  assessment that no interviewer runs.**
  - **What is wrong.**
    - Ch 2's fallback for the day is "Ask the interviewer in the first minute", and an online
      assessment has no interviewer. Ch 2's own Practice puts one in round 1 (:402).
    - The canon gives Ch 4 "AI-free live coding, code reading and assessments". Ch 4 teaches only
      live rounds.
  - **Fix.**
    - **In Ch 2**, after 250: with no interviewer, the platform's intro page is the rule. If it is
      silent, follow the stricter reading and email the recruiter what you assumed, before the
      deadline if you can.
    - **In Ch 4**, add a short "Timed assessments" subsection. There is no one to ask, so write the
      edge-case list in a comment. Tests may be hidden, so test boundaries yourself. Read the intro
      page's AI and documentation rule before the timer starts.

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:224-234 and
  11-deep-dive-and-behavioral.mdx:134-141 — **The map has no row for core-expertise questions or
  for ML design.**
  - **What is wrong.**
    - Ch 1's Perplexity callout names a "Core Expertise" round type (:116-117). Ch 11 quotes it
      testing "technical depth in a discipline of their choosing".
    - Ch 1's ML-engineer family points at "design (of a learning system…)" (:175).
    - The map has no row for either, and no chapter prepares the exchange about a discipline, as
      opposed to a project. For ML and research engineers this is a real gap.
  - **Fix.**
    - Add a map row "Core expertise / fundamentals", marked "ask" for most families. Link it to Ch
      11 and to the depth guides (LLM Foundations, Agent Engineering).
    - Add a paragraph in Ch 11 on the discipline variant: how to choose the discipline, and how to
      answer at three depths.
    - Note in Ch 7 that a learning-system design round shares its clock, and link LLM App
      Engineering for depth.

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:183-207, 331 — **Steering
  advice assumes your own setup.**
  - **What is wrong.** The chapter assumes git ("commit it or snapshot it", :197; "Commit after each
    green step", :331). It never says to rehearse in the environment the round provides. Its own
    callouts describe provided agents in a shared VS Code (141-145) and a built-in assistant
    (209-216), and the round-rules checklist asks "Can I try it before the day?".
  - **Fix.** Add a step 0: practise in the round's own environment or its nearest equivalent. Learn
    how it shows a diff, reverts a change and runs the tests. If it has no version control, decide
    on your checkpoint (a copied file, the agent's undo) before the clock starts.

- [should-fix] src/data/loops_*_demo.json — **Answer length is a cue across the quizzes**
  (CLAUDE.md: "Keep the correct answer about as long as the others … or length becomes the cue").
  - **What is wrong.** In 48 of 76 items the correct answer is strictly the longest; 52 if ties
    count. With four candidates, chance is 25%.
  - **Evidence.**
    - **Worst files.** `loops_llm_system_design_round` is 5 of 5, with margins up to 16 characters
      (`last-five`: 86 against 70). These are 5 of 6: `rules_of_the_round`, `the_ai_free_round`,
      `eval_design_round` and `deep_dive_and_behavioral`.
    - **Margins of 6 or more characters (18 items).**
      - `agentic_coding_round`: `fix-on-fix`.
      - `eval_design_round`: `first-sentence`, `first-set`, `after-launch`.
      - `fde_…`: `automate-decision`, `half-time`.
      - `llm_system_design_round`: `before-the-boxes`, `choose-the-dive`, `premise-moves`,
        `last-five`.
      - `loop_map_by_role`: `unaided-gate`.
      - `rules_of_the_round`: `provided-tool-only`, `silent-schedule`, `any-tool-readme`,
        `disclose-small-use`.
      - `take_home_and_defense`: `where-does-it-go`.
      - `the_ai_free_round`: `wrong-totals`, `explain-this-function`.
  - **Fix.** Trim the correct candidate, or lengthen one distractor with its own (mistaken)
    reasoning, until no item's correct answer is the longest by more than a few characters. Aim for
    the correct answer being longest in about a quarter of items.

- [should-fix] src/data/loops_mock_loop_capstone_demo.json (`partner-disagrees`) — **The correct
  answer skips the chapter's own rule.**
  - **What is wrong.** The correct candidate is "Your partner's, since a check nobody could see or
    hear cannot be graded". Ch 12:176 says "Where the two of you differ by two points, the recording
    decides". The answer reaches the right score but teaches the wrong procedure.
  - **Fix.** Make the correct candidate "What the recording shows: no check is visible, so 0".
    Change the distractor "Neither, until a third person has watched the recording" so it is
    clearly different, for example "Neither: leave the cell blank until you agree".

- [should-fix] companion/interview-loops/mock-loop-scripts.md:281-287, 318-320, 359-386 — **Several
  mock prompts are the chapters' own worked examples.**
  - **What is wrong.** A candidate who read the guide has already seen the answers, so a mock that
    uses these prompts is not a fresh test.
  - **Evidence.**
    - Script 5's prompt 1 ("Policy assistant") is the Ch 7 opener and its Stretch (07:73, 07:356),
      and the worked capstone of Production AI Systems Ch 11 ("a bank's internal policy-Q&A bot").
    - Script 5's prompt 2 and script 6's prompt 1 (reply drafter) mirror the Ch 7 Practice (07:285)
      and the Ch 8 Practice (08:238).
    - Script 7's cases 1–3 are Ch 9's three sections and the Ch 8 Stretch (08:296-302).
  - **Fix.** Replace those prompts with new systems, or add a line telling the partner to choose a
    prompt the candidate has not worked in the guide. Keep the chapter-matching cases for the
    single-round practice of weeks 2–3.

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:154-159 — **The swap advice
  breaks the alternation it requires.**
  - **What is wrong.** The chapter offers "the eval-design round (Ch 8) or the decomposition case …
    (Ch 10) for slot 3 or 4", then says "Keep the alternation when you swap". Slot 4 is AI-allowed,
    and scripts 6 and 8 are AI-free (mock-loop-scripts.md:92-93 puts eval design in slot 3 only).
  - **Fix.** Use slot 3 for both. Alternatively, have the partner read script 6 or 8 under an
    AI-allowed rule when it fills slot 4.

- [should-fix] companion/interview-loops/round-rules-checklist.md:22 — **The checklist does not
  use Ch 2's vocabulary.**
  - **What is wrong.** Its AI question offers "(Allowed · not allowed · only the tools provided)".
    Ch 2 teaches five kinds and opens "Name the kind first" (02:113-114), and LOS 2.1 is to
    classify among the five.
  - **Fix.** Make the options "AI-free · provided tool only · any tool · allowed with disclosure ·
    no written rule (ask)". Add the follow-up question for each kind from the table at 02:116-122.

- [nit] **Typography varies across chapters.**
  - **"How this is graded" comes in three formats.**
    - Ch 0–2 open with a bold sentence, "X is this chapter's weighted dimension", followed by
      colon-style bullets in series order.
    - Ch 3, 4, 5, 7, 8 and 9 put the weighted bullet first, use em dashes and have no lead sentence.
    - Ch 6, 10, 11 and 12 open with an intro sentence.
  - **Industry variation** uses colons in Ch 0–2, 6, 10 and 11, and em dashes elsewhere.
  - **Fix.** Pick one format: the series order (TC · TA · ER · Comm) with the weighted one marked,
    and colons.

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:355-357 and
  04-the-ai-free-round.mdx:357-358 — **Consecutive chapters point startups opposite ways.** Ch 3:
  "the agentic round may replace the classic coding screen". Ch 4: "a short unaided screen may stay
  as the baseline check". Add a half-sentence to each saying that startups vary most here, so ask.

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:256-257 — **The Practice answer
  disagrees with Ch 2 and Ch 11.** For the hiring manager it says "Question: none needed; prepare
  two project stories". Ch 2 asks about every round, including the values conversation (02:417),
  and Ch 11 recommends a bank of about six stories (11:213). Change it to "confirm no AI in one line
  of the rules message; prepare your deep-dive project and a few stories (Ch 11)".

- [nit] src/content/interview-loops/07-llm-system-design-round.mdx:51 and
  06-ai-conducted-interviews.mdx:54 — **Two LOS do not match their sections or practice.**
  - LOS 7.3 is `bloom: explain`, but its statement asks you to *raise* each concern "tied to a
    requirement as a choice with a price". The section and its quiz practise doing that, so `design`
    fits.
  - LOS 6.3's "judge whether a given notice, consent or audit rule applies to you from its
    jurisdiction…" is never practised: no Practice step or quiz item asks it. Add one quiz item, for
    example a job based in one city with a candidate living in another.

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:449-452 — **The Practice
  answer drops one of the section's items.** The section lists five things to confirm (291-296).
  The answer lists four, omitting "what it evaluates".

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx — **The chapter never teaches
  the candidate's own questions to the interviewer.** Mock script 9 grades them ("Note whether they
  show the candidate has thought about this role", mock-loop-scripts.md:467-468). Add two sentences
  under "Make motivation specific".

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx — **Ch 12 does not take up one task
  the Ch 11 Stretch hands it.** That Stretch (11:376-378) asks you to assign stories to rounds so no
  two interviewers hear the same one. Ch 12 never does this. Add it to "Choose the rounds from your
  map".

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:99-107 — **The Predict's comparison
  is never made.** It asks "which cost is harder to recover from in the room?". The Pitfall gives
  each cost but does not compare them. Add one sentence.

- [nit] src/content/interview-loops/09-debug-the-llm-app-round.mdx:120-144 — **Ch 9 does not link
  back to Ch 4's matching method.** Ch 9's five steps extend Ch 4's "Debug by hypothesis" (04:243-246)
  but never link back. Add a clause such as "the same method as Chapter 4's, applied to a pipeline".

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:349-372 — **Ch 2 omits one section
  of the template it describes.** Both the description of the template and its worked example leave
  out the template's "What I would do with more time" section (ai-use-disclosure.md:32). Mention it,
  or drop it from the template.

- [nit] companion/interview-loops/mock-loop-scripts.md:189-191 and 208-211 — **Script 3's parts
  do not match its timing.** The read-aloud announces "three parts", but the timing lists four
  segments, including "10 of explaining lines". Fold the line explanations into part one in the
  timing.

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 against
  04-the-ai-free-round.mdx:277-280 — **The two chapters prescribe different unaided practice.** Ch
  12 says "a daily twenty-minute AI-free session". Ch 4 says "Two or three short unaided sessions a
  week. Twenty-five minutes". Pick one, or have Ch 12 say "Chapter 4's routine, daily in the last
  four weeks".

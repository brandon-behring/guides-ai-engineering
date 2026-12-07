# Wave 2 review findings: block-B

Counts: **must-fix 2 · should-fix 21 · nit 19**

## must-fix

- [must-fix] src/content/interview-loops/05-take-home-and-defense.mdx:117,127 — "When AI is allowed, the reviewer reads the submission as a set of prompts for the conversation … None of it is graded alone. Each is something you will be asked to talk about." This states, with no source, how every AI-allowed take-home is graded. The chapter's own callout contradicts it.
  - Evidence: the Perplexity Spike Round callout (:217) cites instructions that score the artifacts directly. The cached page reads: "Code quality and legibility: how's your code quality? how well-organized is the codebase? How's the documentation? If time permits, did you write tests?" and "how effective was your README.md file and recap presentation at explaining what you did".
  - Evidence: the Karat callout (04:366) counts US organizations using "online code tests and take home projects that do not include human interviewers", that is, no conversation at all.
  - This is the mirror image of the canon's ban on "the transcript is graded" as a general fact.
  - Fix: at :117, "a reviewer who will question you reads the submission as…". At :127, "Where a defense round follows, each of these is something you can be asked about, and some rounds also score them directly (code quality, documentation, tests)."
  - _Reviewer: facts._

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
  - _Reviewer: pedagogy._

## should-fix

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:209-212 — The Meta callout keeps "many" but drops "technical" and the software-engineer framing.
  - Evidence: the FAQ answers "Does Meta use AI in its technical interviews?" and says the skills evaluated are "essential for SWEs at Meta" (cached). `pol_report.md` §4 asks writers to keep that framing.
  - Fix: "many of Meta's technical interviews … skills it calls essential for SWEs at Meta".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:194-196; companion/interview-loops/transcript-self-review.md:60-62 — Both say the interviewer can watch an AI-allowed session, for every such round. The chapter says "In an AI-allowed round, your session with the assistant leaves a record … An interviewer can watch it as it happens"; the sheet says "When a round lets you drive a coding assistant or agent, the interviewer can watch the session". The sheet is also for Ch 5's take-homes.
  - Evidence: Ch 5's Sierra callout (05-take-home-and-defense.mdx:276) says "In one stage the interviewer steps out while the candidate builds for 2 hours".
  - Fix: "the interviewer may watch the session live, or a platform may save it for replay" in both places.
  - _Reviewer: facts._
  - _Shared with block A: edit only your own files._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:130-132 (also :344-345) — "A reviewer who replays the session can see … whether you read the diff before you ran it" overclaims what the record holds.
  - Evidence: Codility: "Replay the session with every prompt, terminal command and code change in order". CoderPad: "All pad users' prompts and AI output will be saved for review in playback mode". Neither says the record shows reading.
  - Fix: "whether the test came before the code and whether you ran the checks before you accepted the change". Change :345 the same way.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:156 (frontmatter :16) — The CoderPad Interview docs page carries its own date, but the callout uses the access date.
  - Evidence: the cached page reads "Last updated on <time datetime="2026-07-02T02:40:15">July 2, 2026</time>". The canon says `asOf` is the page's own date. claim_plat_coderpad_ai_assist_interview carries the same error.
  - Fix: `asOf="2026-07-02"`, drop `accessed`, and label the row ":16 … (updated 2026-07-02)".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:219 — The Karat NextGen callout uses `reminder="source"`, but it states rules that bind the candidate, from the platform running the interview, which is the canon's default case.
  - Evidence (cached): "Karat handles the interview; the company reviews your results and decides on next steps" and "You will not be permitted to use AI tools or assistants outside of the interview environment."
  - Fix: drop `reminder="source"`, or split the product description from the rule.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:205-206 — "You are also not obliged to finish" states a rule as universal in durable prose.
  - Evidence: only Karat ("You are not expected to complete every question") and Perplexity ("solving all parts of a problem is not required for a positive evaluation") say so, each for its own round.
  - Fix: "You may not be expected to finish (some platforms say so explicitly; ask)…".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/04-the-ai-free-round.mdx:123-124 — "The exercise is sized so that a strong candidate can finish it unaided" misstates its only source, and contradicts 03:205-206.
  - Evidence: the cached Perplexity page reads "We rigorously calibrate our exercises to ensure that strong candidates can succeed independently" and "Note that solving all parts of a problem is not required for a positive evaluation".
  - Fix: "…calibrated so that a strong candidate can succeed unaided, which need not mean finishing every part".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/04-the-ai-free-round.mdx:6 (`description`) — "live coding, code reading, debugging and some assessments are run without an assistant" states as general what is only sometimes true.
  - Evidence: the chapter's own :253-254 says "A debugging round's AI rule is not settled everywhere". The Sierra callout (:256) says the level of AI in its debugging pilot is "still TBD". Meta's live coding is AI-enabled (03:209).
  - Fix: "…can be run without an assistant."
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/05-take-home-and-defense.mdx:106-108 (also `research_debt_addressed` :31-33) — "Companies that publish rules for an AI-allowed take-home say, in different words, that you will be questioned on it live" widens two pages to all publishers.
  - Evidence: Datadog: "you should expect to answer questions live based on your work". Sonar: "we will discuss your work in depth", which does not say live.
  - Evidence: GitLab, whose take-home rule this chapter quotes (:209), requires citation and "answers in your own words" and says nothing about a defense.
  - Fix: "Several companies that publish rules for an AI-allowed take-home say…".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:376-386 — The Google callout
  gives only secondary reports of a pilot. It leaves out Google's own careers page, which still says
  no AI. The Anthropic callout just above pairs the secondary report with the company's published rule;
  this one should too, or a reader expects to use Gemini in any Google round.
  Evidence: [Google, How we hire](https://www.google.com/about/careers/applications/how-we-hire/),
  live today, raw HTML (the text is rendered by script; `curl` shows it): "We know how great AI can be,
  trust us. But we want you to engage with the interviewer and our teams authentically and honestly,
  so AI tools are not permitted to be used during your interviews." The ledger already holds this as
  `claim_pol_google_careers_no_ai`.
  Fix: end the callout with "Google's own How we hire page (accessed 2026-12-07) says 'AI tools are not
  permitted to be used during your interviews.'" Add the page to `sources:`.
  - _Reviewer: currency._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:209-232 (or
  00-why-the-loop-changed.mdx:287) — Amazon's own January 2026 page puts an AI assistant into its SDE
  technical assessments. The ledger holds it as `claim_pol_amazon_assessment_ai_assistant`, but no
  chapter uses it. The Big-tech guidance, then, rests on Meta, plus Google through secondary reports.
  Evidence: [About Amazon, 2026-01-22](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon):
  "we've reimagined our technical assessments to better reflect how SDEs are actually working. This new
  experience allows candidates to work with an interactive AI assistant on a real coding platform".
  The same page: "We require explicit consent from candidates before any interview recording begins"
  (an interview-transcription pilot).
  Fix: add a dated callout scoped to "SDE technical assessments". The page names no level and does not
  say AI is allowed in interviews. Optionally add the consent-before-recording line to Ch2's
  integrity section.
  - _Reviewer: currency._
  - _Shared with block A: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block A, C, D: edit only your own files._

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
  - _Reviewer: pedagogy._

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
  - _Reviewer: pedagogy._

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
  - _Reviewer: pedagogy._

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
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block A, C, D: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:183-207, 331 — **Steering
  advice assumes your own setup.**
  - **What is wrong.** The chapter assumes git ("commit it or snapshot it", :197; "Commit after each
    green step", :331). It never says to rehearse in the environment the round provides. Its own
    callouts describe provided agents in a shared VS Code (141-145) and a built-in assistant
    (209-216), and the round-rules checklist asks "Can I try it before the day?".
  - **Fix.** Add a step 0: practise in the round's own environment or its nearest equivalent. Learn
    how it shows a diff, reverts a change and runs the tests. If it has no version control, decide
    on your checkpoint (a copied file, the agent's undo) before the clock starts.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 and :326 — "Start a
  daily twenty-minute AI-free session ([Chapter 4]) … through all four weeks" contradicts the chapter
  it cites, which owns the routine: src/content/interview-loops/04-the-ai-free-round.mdx:277, "Two or
  three short unaided sessions a week. Twenty-five minutes, a timer, …". Fix: Ch 12 follows Ch 4: "keep
  Chapter 4's two or three twenty-five-minute unaided sessions a week through all four weeks".
  - _Reviewer: demos._
  - _Shared with block E: edit only your own files._

- [should-fix] src/data/loops_agentic_coding_round_demo.json:20 (item `agent-says-done`);
  src/data/loops_ai_conducted_interviews_demo.json:7, :59, :72 (items `thin-follow-up`, `canvas-accept`,
  `ambiguous-question`) — each prompt quotes words attributed to a model: the agent's report "Done. All
  tests pass.", and the AI interviewer's 'You said the migration went smoothly. …', 'Why did you keep
  the assistant's version …?' and 'Tell me about scaling.' The notes say "none contains model output"
  (agentic) and "no line is model output" (ai-conducted), and CLAUDE.md § House conventions rules out
  fabricated model output anywhere. Fix: report it rather than quote it: "The agent reports that it has
  finished and that all tests pass"; "The AI interviewer follows up by asking what 'smoothly' means and
  how you knew"; or keep the quotes and say in the note that the interviewer's questions were written
  for this guide.
  - _Reviewer: demos._
  - _Shared with block D: edit only your own files._

## nit

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:185 — "What did not change is what a round grades" is a general claim, while some published criteria are new.
  - Evidence: Elicit lists "a workflow that runs multiple agents concurrently with a method to track them" (claim_pol_elicit_agentic_criteria, 03:286).
  - Fix: "…how this series grades a round".
  - _Reviewer: facts._
  - _Shared with block A: edit only your own files._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:114-116 — "Interview platforms say they save…" generalizes from two vendors. `plat_report.md` §4: "never 'platforms now…'". Fix: "The platforms quoted below say…".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:266 — "on some platforms the interviewer can steer the agent" rests on Codility alone. Fix: "on at least one platform…".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:120-128 — The "no hidden right prompt" paragraph sits beside the Tekedia report (:376) that Google interviewers would evaluate "AI fluency, including prompt engineering". Fix: add a clause saying one secondary report says a pilot judges prompt engineering as a skill, which is not a score for the log.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:228-229 — The Canva post is one interviewer's view ("When I'm assessing candidates, I'm looking for three core areas"); "areas assessed in its AI-assisted interviews" reads as Canva's rubric (cf. C8). Fix: "one of three areas he looks for in Canva's AI-assisted interviews".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:34-37 (`research_debt_addressed`) — "name scoping" is attributed to no company in the claims, and the characterization of prep material has no source. Fix: "steering"; soften the prep-material line.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:376 — The Tekedia callout (a secondary press report on a pilot) keeps the default `recruiter` reminder, though it reports no rule an employer states. Fix: `reminder="source"`, or keep it and say why in the brief.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:141 vs 04-the-ai-free-round.mdx:217 (also 00:125, 01:107, 03:292) — The guide uses two conventions for pages whose only date is in metadata.
  - Codility (03:141) uses `accessed`, though its page metadata carries `dateModified` 2026-12-03.
  - The Codility Lab page (04:217) and the CoderPad survey (whose `dateModified` 2026-02-12 is not visible on the page) use the metadata date as `asOf`.
  - Fix: pick one convention and apply it everywhere.
  - _Reviewer: facts._
  - _Shared with block A: edit only your own files._

- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:162; 05-take-home-and-defense.mdx:152 — Both callouts report an author's anecdote (a live question beaten by Claude models; a take-home a model one-shot), not a binding rule, yet keep the default `recruiter` reminder. Fix: `reminder="source"`.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:374 — "The survey is Karat's own" leaves out that Karat sells interviews, unlike the CoderPad callout at 03:296-297. Fix: "…and Karat sells technical interviews".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:21 — The label "Interview tips and candidate code of conduct" does not match the cached title, "How we hire | Microsoft Careers".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/05-take-home-and-defense.mdx:336-338 — The Practice answer says to ask "is exactly 50% a rejection" when the task says "more than 50%". Ch 4's Practice (04:336-337) treats "more than" as settling the boundary. Fix: confirm aloud that exactly 50% is accepted.
  - _Reviewer: facts._

- [nit] The same URL is labelled differently across chapters:
  - Elicit: "Elicit engineering blog" (00:164) vs "Elicit blog" (03:286, 05:152).
  - Perplexity portal: "Perplexity, technical interviewing portal" (01:114, 02:317) vs "Perplexity interviewing resources" (11:261).
  - Perplexity hands-on page: three different labels at 02:129, 04:141 and 09:151.
  - OpenAI FDE posting: "OpenAI, job posting" (01:153) vs "OpenAI careers" (10:150, 10:246).
  - CoderPad cheating page: 02:304 vs 09:113.

  Fix: one `source` string per URL.
  - _Reviewer: facts._
  - _Shared with block A, C, D: edit only your own files._

- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:297 — `careers.microsoft.com/us/en/interviewtips`
  now redirects to `https://careers.microsoft.com/v2/global/en/hiring-tips`. The quoted Code of Conduct
  text is still there: "During assessments and interviews, candidates should demonstrate their own
  skills without outside assistance unless explicitly permitted."
  Fix: update the href, the `sources:` row and the ledger URL.
  - _Reviewer: currency._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:355-357 and
  04-the-ai-free-round.mdx:357-358 — **Consecutive chapters point startups opposite ways.** Ch 3:
  "the agentic round may replace the classic coding screen". Ch 4: "a short unaided screen may stay
  as the baseline check". Add a half-sentence to each saying that startups vary most here, so ask.
  - _Reviewer: pedagogy._

- [nit] src/content/interview-loops/09-debug-the-llm-app-round.mdx:120-144 — **Ch 9 does not link
  back to Ch 4's matching method.** Ch 9's five steps extend Ch 4's "Debug by hypothesis" (04:243-246)
  but never link back. Add a clause such as "the same method as Chapter 4's, applied to a pipeline".
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 against
  04-the-ai-free-round.mdx:277-280 — **The two chapters prescribe different unaided practice.** Ch
  12 says "a daily twenty-minute AI-free session". Ch 4 says "Two or three short unaided sessions a
  week. Twenty-five minutes". Pick one, or have Ch 12 say "Chapter 4's routine, daily in the last
  four weeks".
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/content/interview-loops/05-take-home-and-defense.mdx:336-338 — the change is a price that
  "moves more than 50%", but the tests named are both increases (10→16 rejected, 10→14 accepted), and
  "a product with no previous price is accepted" is decided in a test before the next sentence asks "do
  new products count?". Fix: add a decrease (10→4 rejected) and move the new-product case after the
  question ("if they count as unchanged, a product with no previous price is accepted").
  - _Reviewer: demos._

- [nit] src/data/loops_agentic_coding_round_demo.json:45-54 (item `fix-on-fix`) — the scenario has
  already sent two failed fix prompts, while Ch 3 teaches reverting once "one fix prompt has not cleared
  it" (03-agentic-coding-round.mdx:257) and its practice reverts "after one fix attempt" (:333-334). The
  explanation ("Two failed fixes suggest …") reads as if two were the threshold. Fix: "Step two failed,
  and your one fix prompt changed the failure without clearing it."
  - _Reviewer: demos._

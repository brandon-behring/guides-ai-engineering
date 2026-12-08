# Wave 2 review findings: block-A

Counts: **must-fix 3 · should-fix 27 · nit 16**

## must-fix

- [must-fix] src/content/interview-loops/02-rules-of-the-round.mdx:183-185 — "The defaults quoted in this chapter treat silence as no AI unless the company says otherwise" is false. Two callouts in the same chapter say the opposite for take-homes, so a reader carries the wrong default into one.
  - Evidence: the New Relic callout (:233-234) says the page "allows AI on take-homes as on the job unless the assignment prohibits it". The cached page reads: "Take-home assignments: You can use AI in the same way you would on the job (e.g., brainstorming, debugging, outlining), provided the specific assignment instructions do not prohibit it."
  - Evidence: the GitLab callout (:379-381) allows take-home research with AI if cited. The cached page reads: "You're welcome to research using AI, but you must cite them and provide answers in your own words".
  - Fix: "Published defaults differ on silence: several quoted here treat silence in a live round as no AI, and one allows AI on a take-home unless the assignment forbids it. Do not carry any reading to a company whose page you have not read; ask."
  - _Reviewer: facts._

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
  - _Reviewer: pedagogy._

- [must-fix] src/data/loops_*_demo.json (guide-wide; worst at loops_rules_of_the_round_demo.json,
  loops_llm_system_design_round_demo.json, loops_eval_design_round_demo.json) — the correct answer is
  the longest candidate in 52 of 76 items (68%; uniquely longest in 48, 63%), where chance is 25%, so
  "pick the longest" scores about two in three across the guide. Per quiz, correct is longest in:
  llm-system-design 5/5, rules 5/6, eval 5/6, ai-free 5/6, agentic 5/6, deep-dive 5/6, loop-map 4/5,
  debug 4/5, take-home 4/6, why 3/6, fde 3/6, ai-conducted 2/6, capstone 2/7. Items where it is
  uniquely longest by 15% or more over the mean of its distractors: rules `disclose-small-use` (69 vs
  51/52/59 characters), `any-tool-readme` (70 vs 62/54/49), `silent-schedule` (56 vs 46/40/48),
  `provided-tool-only` (64 vs 45/58/56), `flagged-paste` (56 vs 49/44/51); llm-system-design
  `last-five` (86 vs 69/70/68), `premise-moves` (84 vs 76/68/71); loop-map `unaided-gate` (81 vs
  70/64/64); ai-free `wrong-totals` (74 vs 62/59/62); eval `first-sentence` (82 vs 70/67/68),
  `after-launch` (79 vs 73/67/63). Evidence: CLAUDE.md § Demos, "Keep the correct answer about as long
  as the others. Its justification goes in `explanation`, or length becomes the cue." The
  ai-conducted and capstone quizzes show the rule can be met. Fix: per quiz, trim the correct option
  or lengthen a distractor until the correct answer is the longest in about one item in four and is
  never more than ~10% longer than its distractors' mean; e.g. `disclose-small-use` → "Mention it in
  one sentence, since the rule says any use" against "Skip it: recalling one function name is too small
  a use to count"; `last-five` → "Price a day at the stated volume, name a lever and your next step".
  Then add a check beside `src/lib/display-order.test.mjs` that reports, per file, how often the
  correct option is longest and fails above a threshold, so the next writer cannot reintroduce it.
  - _Reviewer: demos._
  - _Shared with block C: edit only your own files._

## should-fix

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:192 (also :66, LOS-0.3 at :49, `research_debt_addressed` at :28) — "Three kinds are new", and the evidence "now includes transcripts, defense rounds and AI interviewers", state a trend as fact. No claim dates when these kinds of evidence appeared.
  - Evidence: the guide's own ledger cites "Illinois's Artificial Intelligence Video Interview Act (820 ILCS 42, effective 2020-01-01)" (claim_plat_illinois_video_interview_consent, used in Ch 6), so AI-analysed interviews predate this loop by years.
  - No source shows that a defense round after a take-home is new.
  - Fix: drop "new" and "now", e.g. "Three kinds of evidence get chapters of their own in this guide."
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:109-117 — The Sonar callout lists four stages, and the prose says "One page, four stages, and the rule changes twice". The cached page has five stage rows.
  - Evidence: the cached page includes "Recruiter Interview — Feel free to use AI for prep, but no real-time voice assistance or scripted AI responses during the call", between the pre-screen and the hiring-manager interview. claim_pol_sonar_stages omits the same row.
  - Fix: add the recruiter-interview rule to the callout (and to the claim), and change "four stages" to "five". The rule still changes twice.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:164-169 — The Elicit callout drops two qualifiers.
  - Evidence: the cached page reads "We use toy coding problems early in the process for some of our roles—checking baseline language fluency" and "The interviews where we want you to use AI tend to be deeper technical sessions."
  - The callout says "some basic coding tasks" without "for some of our roles", and says "The interviews where it wants AI are its deeper technical sessions" without "tend to be".
  - Fix: restore "for some roles" and "tend to be", in the callout and in claim_pol_elicit_ai_free_rounds.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:132-133 — "Read that split for what it is: one answer per employer" widens the population.
  - Evidence: the callout (:125-129) says the survey "asked recruiters and hiring leaders", and 20% answered "case by case", which is not one answer per employer either.
  - Fix: "one answer per respondent, about their own interviews".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:103-112 — The CoderPad figures are offered as evidence that "employers name their AI roles in different ways". But respondents ticked labels from CoderPad's fixed list, and the callout also omits two of the listed categories.
  - Evidence: the cached page reads "AI platform engineer 40% Data/ML roles 38% LLM apps engineer 22% None 20% Prompt engineer 9% Evaluation engineer 7%". Data/ML roles (38%, second largest) and Prompt engineer (9%) are dropped.
  - Fix: give the full list, and reword :103-104 ("a survey's own role labels show how many kinds of AI role are being hired"), or rest the point on the Perplexity callout alone.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:179-183 — The GitLab callout lists the individual-contributor steps but omits the step every candidate takes first.
  - Evidence: the cached page reads "Qualified candidates will be invited to schedule a 30 minute screening call with one of our Global Recruiters", before the individual-contributor steps. `staging/role_report.md` §4 warns: "There is also an earlier global-recruiter screen."
  - Fix: add the recruiter screen to the callout (and to claim_role_gitlab_ml_engineer).
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:193 — The Anthropic careers-page callout uses the default `recruiter` reminder, but its content is not a rule that binds the candidate.
  - Evidence: the callout describes the staff ("about half its technical staff had no prior ML experience") and gives advice ("apply as engineers because they will perform better in the interviews").
  - The canon reserves `recruiter` for "a rule or a round that binds the candidate".
  - Fix: `reminder="source"`.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:144-148 — The Meta callout drops the page's scope, so it reads as if every Meta interview uses the built-in assistant.
  - Evidence: the cached FAQ says "many of Meta's interviews now include an AI assistant built into the interview environment". `staging/pol_report.md` §4: "'Many of Meta's interviews', not all, and framed for SWEs."
  - Fix: open the callout with "Meta's hiring-process page says many of Meta's technical interviews now include an AI assistant built into the interview environment; its FAQ says…".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:292-296 — The HackerRank Proctor Mode callout reads as if every HackerRank test is proctored.
  - Evidence: the cached page reads "This feature is part of the AI Add-on" and "you must enable it at both the Company level and the Test level."
  - Fix: "HackerRank's Proctor Mode, a feature an employer enables per test as part of an add-on, …".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:299-302 (also LOS-2.3 at :60; src/data/loops_rules_of_the_round_demo.json:67-68) — "A flag is a question, not a verdict" is stated as a durable fact. "The platform documentation quoted in this chapter describes flags that way" is true of two of the three platforms.
  - Evidence: Codility says "No single signal proves misconduct", and CoderPad tells interviewers to treat alerts as prompts for clarification.
  - Evidence: HackerRank, quoted in the same section, says only "Attempts to exit full-screen mode or switch browser tabs are automatically flagged and logged". In every case the employer decides what a flag means.
  - Fix: "Two of the platforms quoted here say a flag is for a person to review, not proof; the hiring team decides." Make the heading and the quiz principle advice ("Treat a flag as a question: answer it plainly").
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:457 — "the one most candidates have practised least" is an unsourced claim about candidates, the kind of rate C5/C17 removed.
  - Fix: "a round you may not have practised".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:194-196; companion/interview-loops/transcript-self-review.md:60-62 — Both say the interviewer can watch an AI-allowed session, for every such round. The chapter says "In an AI-allowed round, your session with the assistant leaves a record … An interviewer can watch it as it happens"; the sheet says "When a round lets you drive a coding assistant or agent, the interviewer can watch the session". The sheet is also for Ch 5's take-homes.
  - Evidence: Ch 5's Sierra callout (05-take-home-and-defense.mdx:276) says "In one stage the interviewer steps out while the candidate builds for 2 hours".
  - Fix: "the interviewer may watch the session live, or a platform may save it for replay" in both places.
  - _Reviewer: facts._
  - _Shared with block B: edit only your own files._

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:252-256 — The callout quotes
  CoderPad's candidate guide, which says the AI Assist tab gives access to ChatGPT. CoderPad's own
  current AI Assist documentation offers several model families, and Meta's FAQ (Ch2:145) lists four.
  A candidate who reads this callout expects one model.
  Evidence:
  - [Candidate guide](https://coderpad.io/resources/docs/for-candidates/interview-preparation-guide/)
    (`dateModified` 2026-10-16): "you'll have access to ChatGPT for use during the interview under the
    AI Assist tab".
  - [AI Assist docs](https://coderpad.io/resources/docs/interview/pads/interview-ai-assist/)
    (`dateModified` 2026-07-02): "You and your candidates now have access to current large language
    models to utilize as a tool in your interviews, including: GPT Claude Gemini Llama".

  Fix: keep the guide's sentence and add: "CoderPad's AI Assist documentation for interviewers lists
  GPT, Claude, Gemini and Llama models, so the candidate guide's 'ChatGPT' may not be the model you
  get; ask."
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
  - _Shared with block B: edit only your own files._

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
  - _Shared with block B, C, D: edit only your own files._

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
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:103-112 — **The first callout
  does not support the claim it is introduced to support.**
  - **What is wrong.** The prose says the two callouts "show why a title alone is thin evidence:
    employers name their AI roles in different ways". The CoderPad callout lists the roles
    recruiters are hiring for and the ones they "expect to struggle to recruit for". Neither shows
    different names for the same work, and the struggle figure means nothing to a candidate.
  - **Fix.** Cut 107-112, and reword 103-105 to rest on the Perplexity single-title callout alone.
    Cut the Palantir callout at 160-165 as well: the OpenAI callout already makes the point, and Ch
    10 is the FDE chapter.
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
  - _Shared with block B: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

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
  - _Shared with block B, C, D: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block C, E: edit only your own files._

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
  - _Shared with block B: edit only your own files._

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
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [should-fix] companion/interview-loops/round-rules-checklist.md:22 — **The checklist does not
  use Ch 2's vocabulary.**
  - **What is wrong.** Its AI question offers "(Allowed · not allowed · only the tools provided)".
    Ch 2 teaches five kinds and opens "Name the kind first" (02:113-114), and LOS 2.1 is to
    classify among the five.
  - **Fix.** Make the options "AI-free · provided tool only · any tool · allowed with disclosure ·
    no written rule (ask)". Add the follow-up question for each kind from the table at 02:116-122.
  - _Reviewer: pedagogy._

- [should-fix] src/data/loops_loop_map_by_role_demo.json:19-28 (item `unaided-gate`) — the correct
  answer funds a gap nobody has measured ("a year of delegating **can** widen the gap"), against Ch 1's
  rule that a gap is "measured, not felt" (01-loop-map-by-role.mdx:300-302) and against the same quiz's
  item `unmeasured-strength` ("a gap you have not measured is a guess"). It is also the only hedged
  option against two absolute distractors ("is decided by", "are wasted"). Fix: put a measurement in
  the prompt ("a cold, timed attempt at a screen problem last week ran out of time") and make the correct
  answer "The unaided screen: it gates the rest, and your timed attempt showed a gap".
  - _Reviewer: demos._

- [should-fix] src/data/loops_why_the_loop_changed_demo.json:51 (item `take-home-then-review`) — the
  distractor "Unaided coding: a fresh task unrelated to the take-home" is contradicted by the prompt
  ("change one component of it … explain one of your design choices"), so it is no real choice and the
  item becomes three options. Fix: a plausible distractor, e.g. "Code quality: how clean and idiomatic
  the submitted code is", or "Unaided coding: whether you can write a change without an assistant".
  - _Reviewer: demos._

## nit

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:26 (`research_debt_addressed`) — "underprepared for half the loop" is an invented fraction, and "Interview preparation still treats a company's AI policy as one rule" has no source. Fix: "…for the rounds whose rule differs".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:185 — "What did not change is what a round grades" is a general claim, while some published criteria are new.
  - Evidence: Elicit lists "a workflow that runs multiple agents concurrently with a method to track them" (claim_pol_elicit_agentic_criteria, 03:286).
  - Fix: "…how this series grades a round".
  - _Reviewer: facts._
  - _Shared with block B: edit only your own files._

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:167-168 — The callout presents Elicit's system-design round as stably AI-free. The post footnotes it: "It's increasingly questionable to conduct a conventional 'whiteboard an architecture for this problem' interview… let's exercise those skills at interview-time." Fix: add "and notes that this may change".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:245 — "written before anyone designed your loop" is an unsupported generalization about postings. Fix: cut the clause.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:118 — The table's AI-free row says the rule forbids "Any assistant", yet the Perplexity callout (:129-135) quotes an AI-free round that allows asking an AI tool about language libraries. Fix: "…except any narrow exception the rule states".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:320-321 — The page hedges the integrity agreement ("Part 1 is typically a setup part, in which you'll … sign an integrity agreement"); the callout drops "typically". Fix: "typically sign".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:449-450 — "Big tech: a testing platform may enforce the rule…" ties platform enforcement to one segment without evidence. Fix: attach it to high-volume hiring, or to every segment.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:141 vs 04-the-ai-free-round.mdx:217 (also 00:125, 01:107, 03:292) — The guide uses two conventions for pages whose only date is in metadata.
  - Codility (03:141) uses `accessed`, though its page metadata carries `dateModified` 2026-12-03.
  - The Codility Lab page (04:217) and the CoderPad survey (whose `dateModified` 2026-02-12 is not visible on the page) use the metadata date as `asOf`.
  - Fix: pick one convention and apply it everywhere.
  - _Reviewer: facts._
  - _Shared with block B: edit only your own files._

- [nit] The same URL is labelled differently across chapters:
  - Elicit: "Elicit engineering blog" (00:164) vs "Elicit blog" (03:286, 05:152).
  - Perplexity portal: "Perplexity, technical interviewing portal" (01:114, 02:317) vs "Perplexity interviewing resources" (11:261).
  - Perplexity hands-on page: three different labels at 02:129, 04:141 and 09:151.
  - OpenAI FDE posting: "OpenAI, job posting" (01:153) vs "OpenAI careers" (10:150, 10:246).
  - CoderPad cheating page: 02:304 vs 09:113.

  Fix: one `source` string per URL.
  - _Reviewer: facts._
  - _Shared with block B, C, D: edit only your own files._

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:178 — The GitLab handbook page has a date
  of its own, and its URL has moved.
  Evidence: the page shows "Last modified October 30, 2026", both live and in the cache. The URL
  `handbook.gitlab.com/job-families/…/machine-learning/` now redirects (HTTP 301→200) to
  `https://handbook.gitlab.com/job-description-library/engineering/development/data-science/machine-learning/`;
  its content is unchanged. The canon says `accessed` is for undated pages.
  Fix: `asOf="2026-10-30"` without `accessed`, and the new URL in the callout, `sources:` and ledger.
  - _Reviewer: currency._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:144-148 — Unlike Ch3:210, this Meta
  callout drops the FAQ's scope word, so it reads as if every Meta interview has the assistant.
  Evidence: [Meta hiring process](https://www.metacareers.com/hiring-process/), live: "Yes, many of
  Meta's interviews now include an AI assistant built into the interview environment."
  Fix: start with "Meta's hiring-process FAQ says many of its interviews now include a built-in AI
  assistant; candidates use it in CoderPad …".
  - _Reviewer: currency._

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:256-257 — **The Practice answer
  disagrees with Ch 2 and Ch 11.** For the hiring manager it says "Question: none needed; prepare
  two project stories". Ch 2 asks about every round, including the values conversation (02:417),
  and Ch 11 recommends a bank of about six stories (11:213). Change it to "confirm no AI in one line
  of the rules message; prepare your deep-dive project and a few stories (Ch 11)".
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:99-107 — **The Predict's comparison
  is never made.** It asks "which cost is harder to recover from in the room?". The Pitfall gives
  each cost but does not compare them. Add one sentence.
  - _Reviewer: pedagogy._

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:349-372 — **Ch 2 omits one section
  of the template it describes.** Both the description of the template and its worked example leave
  out the template's "What I would do with more time" section (ai-use-disclosure.md:32). Mention it,
  or drop it from the template.
  - _Reviewer: pedagogy._

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:322 — the worked example gives LLM system
  design weight 2 for an applied AI candidate, while the chapter's map marks that round **core** for the
  applied AI family (:230), and the weight rule gives 3 "to a round the posting's work centres on"
  (:297-299). The arithmetic is right; the reason is missing. Fix: add "(needed, but this posting
  centres on evaluation, not architecture)" to the row.
  - _Reviewer: demos._

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:108-111 — the CoderPad callout lists "AI
  platform engineer (40%), LLM apps engineer (22%) and evaluation engineer (7%)", skipping the page's
  second answer, "Data/ML roles" at 38% (cached CoderPad page, table "Which AI-oriented roles are you
  hiring for in 2026?"). Read in order, 22% looks like the runner-up. Fix: include "data and ML roles
  (38%)", or say "among the answers were …".
  - _Reviewer: demos._

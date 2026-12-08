# Wave 2 review findings: block-C

Counts: **must-fix 2 · should-fix 12 · nit 11**

## must-fix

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
  - _Shared with block A: edit only your own files._

- [must-fix] src/data/loops_eval_design_round_demo.json:28 (item `judge-agreement`), and the claim
  it rests on at src/content/interview-loops/08-eval-design-round.mdx:153-154 — the explanation says
  "Agreement between people is the ceiling for any judge … A larger judge cannot beat the ceiling".
  That is false, and the explanation may not state a misconception (CLAUDE.md § Demos). Evidence: the
  MT-Bench paper the Evaluation guide's Ch 7 cites as T1 (`src/content/evaluation/07-llm-as-judge.mdx:12`),
  cached at `~/Claude/research_cache/text/sha256/b0bc7e5198eca23061acf75c48584cdf58d8f57fffcded2950af35398d61a519.structured.txt:335`:
  "The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher
  than the agreement among humans (81%)." With two binary labellers who agree 72% of the time, a
  judge's mean agreement with them can reach 86%, not 72%. The prompt is also ambiguous: "agrees with
  the expert labels" when the two experts disagree on 28% of items. The correct answer ("fix the
  rubric") stays defensible. Fix: prompt, "your judge agrees with each expert about 70% of the time";
  explanation, "Agreement between people is the reference, not a hard ceiling. When experts agree only
  72% of the time, the labels themselves are unsettled, so a judge at 70% cannot be told apart from a
  third expert, and neither number says the judge is right. Tighten the rubric, re-label, and measure
  both agreements again. A larger judge is scored against the same unsettled labels; …"; Ch 8:154,
  "that is the reference" for "that is the ceiling". The cited paper is not in this guide's ledger;
  add it if the chapter keeps a sentence about it.
  - _Reviewer: demos._

## should-fix

- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:216-222 — The Applied Intuition callout reports a trial as the company's settled onsite ("its onsite now opens with…"), which contradicts Ch 8.
  - Evidence: the same post says "we ran over 30 real onsite interviews" and "we're working on scaling it to the whole company". `pol_report.md` §4: "A trial of 30+ onsite interviews". 08-eval-design-round.mdx:188 says "its trial of a new onsite".
  - Fix: add "It trialled the format in over 30 onsite interviews and says it is working on scaling it to the whole company."
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:260-266 — In the design chapter, the Cerebras "production discussion" reads as part of its system-design round. On the cached page it closes the new hands-on exercises.
  - Evidence: "A candidate might explore a small repository … The concrete task tests execution … The production discussion shows…". The next heading is "Candidates Are Expected to Use AI".
  - Fix: "the production discussion that closes its new hands-on exercises…", with the system-design sentence kept separate.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/08-eval-design-round.mdx:153-154 (also src/data/loops_eval_design_round_demo.json:28) — Agreement between two labellers is called "the ceiling", and the quiz explanation says "Agreement between people is the ceiling for any judge". The cited evidence treats human–human agreement as a reference level, not a bound, and it is not a bound in general.
  - Evidence: the cached MT-Bench abstract (arXiv 2306.05685) says "over 80% agreement, the same level of agreement between humans".
  - Two raters each right 85% of the time, independently, agree 0.85² + 0.15² = 74.5% of the time. A judge that always gives the true label agrees with each of them 85% of the time.
  - The quiz's correct answer (tighten the rubric) stays right.
  - Fix: "that is the reference: a judge near people's own agreement is as good as the labels can show". In the quiz, "no judge can be shown better than labels that disagree with each other".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/09-debug-the-llm-app-round.mdx:6, 92-94, 100-104 — The chapter presents a debugging round on an LLM application as an existing format ("The round hands you a broken LLM application and a clock"; "you are graded on method"; "The interviewer is watching whether…"). It does not say that no source describes one.
  - Evidence: the only debugging claims are Sierra's pilot ("a medium-sized codebase and a draft PR from a colleague"), Perplexity's hands-on coding round ("a methodical approach to problem solving and debugging") and Anthropic's performance-team take-home. `role_report.md` §2 lists no other.
  - Chapter 10 (:89-94) carries the "this guide's synthesis" disclosure that chapter 9 lacks.
  - Fix: add "No company in this guide's evidence publishes a debugging round on an LLM application; the closest published formats are in the callouts below, and the method is this guide's." Description: "you are likely to be judged on method".
  - _Reviewer: facts._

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
  - _Shared with block A, B, D: edit only your own files._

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
  - _Reviewer: pedagogy._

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
  - _Shared with block A, B, D: edit only your own files._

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
  - _Shared with block A, E: edit only your own files._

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
  - _Reviewer: pedagogy._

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
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [should-fix] companion/interview-loops/mock-loop-scripts.md:289-292 — Script 5's facts card says
  "the traffic or volume is as stated", but prompts 1 and 2 state none: prompt 1 gives a document count
  (three thousand documents), not a question volume; prompt 2 gives forty agents, not an email volume.
  A candidate who does what Ch 7 teaches ("Who uses it, how many", 07-llm-system-design-round.mdx:155;
  quiz `before-the-boxes`, "the volume and the wait") gets no answer, and the probe "Roughly what does
  one request cost" and the cost watch line ("at the stated volume", Ch 7:174) have nothing to rest on.
  Fix: add a volume per prompt to the card, e.g. "prompt 1: about two thousand questions a day;
  prompt 2: about fifteen hundred emails a day".
  - _Reviewer: demos._
  - _Shared with block E: edit only your own files._

- [should-fix] src/data/loops_debug_the_llm_app_round_demo.json:67 (item `cost-doubled`) — the
  explanation says "A price change would raise every term in proportion, which the same breakdown
  shows". The correct answer asks for "Tokens and tool calls per conversation by stage"; a price change
  leaves tokens and calls flat, so it would raise no term of that breakdown. The breakdown does expose
  a price change, but by the opposite signature. Fix: "A price change would leave tokens and calls flat
  while the bill doubled, which the same breakdown shows".
  - _Reviewer: demos._

## nit

- [nit] src/content/interview-loops/07-llm-system-design-round.mdx:15; 08-eval-design-round.mdx:12 — The Cerebras label uses the HTML `<title>`. The post's own headline is "Hiring Engineers for an AI-Native World" (Jul 09 2026).
  - _Reviewer: facts._

- [nit] src/content/interview-loops/08-eval-design-round.mdx:135-136 — "rewrote its interviews" overstates. Cerebras "added exercises", and "System design and behavioral interviews continue". Fix: "adapted".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/08-eval-design-round.mdx:187 — The callout's content is interviewer confidence ratings from Applied Intuition's own trial, a company finding rather than a rule that binds the candidate. Fix: `reminder="source"`.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/09-debug-the-llm-app-round.mdx:260-265 — The OpenAI callout gives general engineering-interview criteria with no lead-in, at the end of the post-swap section, so a reader can take it to mean OpenAI runs such a debugging round. Fix: "Published criteria for engineering rounds in general point the same way:", or drop the callout.
  - _Reviewer: facts._

- [nit] src/data/loops_debug_the_llm_app_round_demo.json:67 — "A price change would raise every term in proportion, which the same breakdown shows". The correct candidate asks for tokens and tool calls, which a price change leaves flat. Fix: "would leave tokens and calls flat while cost rose".
  - _Reviewer: facts._

- [nit] The same URL is labelled differently across chapters:
  - Elicit: "Elicit engineering blog" (00:164) vs "Elicit blog" (03:286, 05:152).
  - Perplexity portal: "Perplexity, technical interviewing portal" (01:114, 02:317) vs "Perplexity interviewing resources" (11:261).
  - Perplexity hands-on page: three different labels at 02:129, 04:141 and 09:151.
  - OpenAI FDE posting: "OpenAI, job posting" (01:153) vs "OpenAI careers" (10:150, 10:246).
  - CoderPad cheating page: 02:304 vs 09:113.

  Fix: one `source` string per URL.
  - _Reviewer: facts._
  - _Shared with block A, B, D: edit only your own files._

- [nit] src/content/interview-loops/07-llm-system-design-round.mdx:51 and
  06-ai-conducted-interviews.mdx:54 — **Two LOS do not match their sections or practice.**
  - LOS 7.3 is `bloom: explain`, but its statement asks you to *raise* each concern "tied to a
    requirement as a choice with a price". The section and its quiz practise doing that, so `design`
    fits.
  - LOS 6.3's "judge whether a given notice, consent or audit rule applies to you from its
    jurisdiction…" is never practised: no Practice step or quiz item asks it. Add one quiz item, for
    example a job based in one city with a candidate living in another.
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [nit] src/content/interview-loops/09-debug-the-llm-app-round.mdx:120-144 — **Ch 9 does not link
  back to Ch 4's matching method.** Ch 9's five steps extend Ch 4's "Debug by hypothesis" (04:243-246)
  but never link back. Add a clause such as "the same method as Chapter 4's, applied to a pipeline".
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [nit] src/data/loops_eval_design_round_demo.json:20 (item `judge-agreement`) — "On sixty labelled
  items … The two experts agree with each other 72% of the time": 72% of 60 is 43.2 items, so the figure
  is a rounding of 43/60 = 71.7%. Fix: fifty items (35/50 = 70%, 36/50 = 72%), or "43 of 60".
  - _Reviewer: demos._

- [nit] src/data/loops_llm_system_design_round_demo.json:61,66-67 (item `last-five`) — "Price a request
  at the stated volume": a per-request price does not depend on volume; Ch 7:173-174 says "Cost per
  request and per day at the stated volume". Fix: "Price a day at the stated volume, …" in the
  candidate and the explanation.
  - _Reviewer: demos._

- [nit] src/data/loops_eval_design_round_demo.json:58-66 (item `ship-or-not`) — the correct answer is
  the only hedged option ("three points **may** be noise") against distractors that say "a clear
  improvement" and "any change … is noise by default"; hedge-versus-absolute is a cue. Fix: give one
  distractor a hedge ("Ship it: a three-point gain is probably real on a hundred items").
  - _Reviewer: demos._

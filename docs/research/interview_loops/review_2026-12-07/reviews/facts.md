# Wave 2 acceptance gate: facts

I checked every perishable statement in the 13 chapters, the 13 `loops_*_demo.json` quizzes and the 4
companion worksheets (plus the companion README) against `claims.yml`, the cached pages it points to, the four
staging reports' scope warnings and `CORRECTIONS.md` § "Never reintroduce".

**Mechanical pass (scripted, whole guide):**
- All 117 `<DatedCallout>`s were extracted with their attributes.
- Every `href` is an evidence URL of at least one claim, and every one is cached.
- Every claim a callout cites lists that chapter.
- Every `accessed` callout carries the access date 2026-12-07, and every `asOf` of 2026-12-07 carries `accessed`.
- All seven callouts on a secondary source (Pragmatic Engineer, Tekedia, TechCrunch, First Round Review ×3, Fortune) say "secondary".
- Every cross-link slug and companion GitHub link resolves.
- No dated name appears in the quizzes or worksheets.
- Lints: `known_false.py` 0 matches of 64; `check_dated_names.py` 0 hits of 51 names; `check_chapter_sources.py` 0 problems.

**Reading pass:**
- Each chapter and quiz was read in full.
- Each callout was compared word by word with its claim text.
- The cached page was opened for every doubtful scope, date or quote, and is quoted below.
- Durable prose, quizzes, LOS, descriptions and Practice answers were read for uncalloused perishable facts, overclaims, rankings and rates.
- I checked for integrity problems, and checked each `sources:` label against the cached page's title and date.

Four parallel readers covered chapters 0–2, 3–5, 6–8 and 9–12. I re-checked every must-fix and a sample of
the rest against the cache myself.

Severity counts: **must-fix 5 · should-fix 39 · nit 31**

## Findings, most severe first

- [must-fix] src/content/interview-loops/02-rules-of-the-round.mdx:183-185 — "The defaults quoted in this chapter treat silence as no AI unless the company says otherwise" is false. Two callouts in the same chapter say the opposite for take-homes, so a reader carries the wrong default into one.
  - Evidence: the New Relic callout (:233-234) says the page "allows AI on take-homes as on the job unless the assignment prohibits it". The cached page reads: "Take-home assignments: You can use AI in the same way you would on the job (e.g., brainstorming, debugging, outlining), provided the specific assignment instructions do not prohibit it."
  - Evidence: the GitLab callout (:379-381) allows take-home research with AI if cited. The cached page reads: "You're welcome to research using AI, but you must cite them and provide answers in your own words".
  - Fix: "Published defaults differ on silence: several quoted here treat silence in a live round as no AI, and one allows AI on a take-home unless the assignment forbids it. Do not carry any reading to a company whose page you have not read; ask."
- [must-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:418-421 — The text says "Notice what the texts have in common, because that is the durable part: the candidate is told that AI is used, and what it assesses, before it is used rather than during the round." That is not what all four texts require.
  - Evidence: Illinois Human Rights Act 2-102(L) requires only failing "to notify an employee that the employer is using artificial intelligence". It leaves "the circumstances, timing and means of notice to rules the Department is to adopt" (claim_plat_illinois_ihra_ai_notice), and says nothing about what is assessed.
  - Evidence: EU Article 26 requires informing persons "that they are subject to the system". The chapter's own callout (:396-399) says those duties "do not yet apply to recruitment systems".
  - Only the Illinois AI Video Interview Act and NYC Local Law 144 require both the fact of AI use and what it assesses, before use.
  - Fix: "Two of these texts (Illinois's video-interview act and New York City's rule) require telling the candidate, before the tool is used, that AI is used and what it assesses. Illinois's Human Rights Act requires notice and leaves its timing to rules. The EU duties to inform do not yet apply to recruitment systems." Drop "in common" and "the durable part".
- [must-fix] src/content/interview-loops/05-take-home-and-defense.mdx:117,127 — "When AI is allowed, the reviewer reads the submission as a set of prompts for the conversation … None of it is graded alone. Each is something you will be asked to talk about." This states, with no source, how every AI-allowed take-home is graded. The chapter's own callout contradicts it.
  - Evidence: the Perplexity Spike Round callout (:217) cites instructions that score the artifacts directly. The cached page reads: "Code quality and legibility: how's your code quality? how well-organized is the codebase? How's the documentation? If time permits, did you write tests?" and "how effective was your README.md file and recap presentation at explaining what you did".
  - Evidence: the Karat callout (04:366) counts US organizations using "online code tests and take home projects that do not include human interviewers", that is, no conversation at all.
  - This is the mirror image of the canon's ban on "the transcript is graded" as a general fact.
  - Fix: at :117, "a reviewer who will question you reads the submission as…". At :127, "Where a defense round follows, each of these is something you can be asked about, and some rounds also score them directly (code quality, documentation, tests)."
- [must-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:276-279 — "What the postings share is the combination this chapter's rounds probe: discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed." The cited postings do not share it.
  - Evidence: the cached Palantir posting has zero matches for "evaluat", "scop", "measur" or "metric". Its duties are working "side by side with our customers, rapidly understanding their toughest issues" and "Engaging directly with customer stakeholders".
  - Evidence: the Sierra source (:269) is a 2024 blog post, not a posting, and has no "evaluat".
  - Only OpenAI's FDE posting ("eval-driven feedback") and Anthropic's two postings ("evaluation frameworks") carry evaluation.
  - Fix: "Three of these postings (OpenAI's and Anthropic's two) name discovery, scoping and evaluation together; Palantir's stresses working side by side with customers on their toughest issues." Or state the combination as this guide's synthesis.
- [must-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:6, 79, 165, 337 — Four places state as fact what forward-deployed loops and the customer role-play test, though no source describes such a round:
  - :6 (the `description`) "Loops for forward-deployed and other customer-facing engineering roles test whether you find the problem before you solve it".
  - :79 "The customer role-play is built to see whether you find the problem before you solve it".
  - :165 "It tests whether a customer would trust you in a room".
  - :337 "these rounds exist to see how you choose".

  Evidence: the chapter's own :89-94 says "No company in this guide's evidence publishes its loop for forward-deployed roles", and :211-212 says "for engineering roles, the evidence here is the emphasis postings place on customer discovery, not a published role-play round". `staging/role_report.md` §2 (fde) says no official page describes a decomposition round or an engineering role-play. The `description` is what card listings show, without the body's hedge.

  Fix: description "…are likely to probe whether you find the problem before you solve it (this guide's synthesis from role postings; no company publishes the loop)". Mark :79, :165 and :337 as the guide's reading ("A role-play, if your loop has one, is a chance to show…").
- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:192 (also :66, LOS-0.3 at :49, `research_debt_addressed` at :28) — "Three kinds are new", and the evidence "now includes transcripts, defense rounds and AI interviewers", state a trend as fact. No claim dates when these kinds of evidence appeared.
  - Evidence: the guide's own ledger cites "Illinois's Artificial Intelligence Video Interview Act (820 ILCS 42, effective 2020-01-01)" (claim_plat_illinois_video_interview_consent, used in Ch 6), so AI-analysed interviews predate this loop by years.
  - No source shows that a defense round after a take-home is new.
  - Fix: drop "new" and "now", e.g. "Three kinds of evidence get chapters of their own in this guide."
- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:109-117 — The Sonar callout lists four stages, and the prose says "One page, four stages, and the rule changes twice". The cached page has five stage rows.
  - Evidence: the cached page includes "Recruiter Interview — Feel free to use AI for prep, but no real-time voice assistance or scripted AI responses during the call", between the pre-screen and the hiring-manager interview. claim_pol_sonar_stages omits the same row.
  - Fix: add the recruiter-interview rule to the callout (and to the claim), and change "four stages" to "five". The rule still changes twice.
- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:164-169 — The Elicit callout drops two qualifiers.
  - Evidence: the cached page reads "We use toy coding problems early in the process for some of our roles—checking baseline language fluency" and "The interviews where we want you to use AI tend to be deeper technical sessions."
  - The callout says "some basic coding tasks" without "for some of our roles", and says "The interviews where it wants AI are its deeper technical sessions" without "tend to be".
  - Fix: restore "for some roles" and "tend to be", in the callout and in claim_pol_elicit_ai_free_rounds.
- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:132-133 — "Read that split for what it is: one answer per employer" widens the population.
  - Evidence: the callout (:125-129) says the survey "asked recruiters and hiring leaders", and 20% answered "case by case", which is not one answer per employer either.
  - Fix: "one answer per respondent, about their own interviews".
- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:103-112 — The CoderPad figures are offered as evidence that "employers name their AI roles in different ways". But respondents ticked labels from CoderPad's fixed list, and the callout also omits two of the listed categories.
  - Evidence: the cached page reads "AI platform engineer 40% Data/ML roles 38% LLM apps engineer 22% None 20% Prompt engineer 9% Evaluation engineer 7%". Data/ML roles (38%, second largest) and Prompt engineer (9%) are dropped.
  - Fix: give the full list, and reword :103-104 ("a survey's own role labels show how many kinds of AI role are being hired"), or rest the point on the Perplexity callout alone.
- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:179-183 — The GitLab callout lists the individual-contributor steps but omits the step every candidate takes first.
  - Evidence: the cached page reads "Qualified candidates will be invited to schedule a 30 minute screening call with one of our Global Recruiters", before the individual-contributor steps. `staging/role_report.md` §4 warns: "There is also an earlier global-recruiter screen."
  - Fix: add the recruiter screen to the callout (and to claim_role_gitlab_ml_engineer).
- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:193 — The Anthropic careers-page callout uses the default `recruiter` reminder, but its content is not a rule that binds the candidate.
  - Evidence: the callout describes the staff ("about half its technical staff had no prior ML experience") and gives advice ("apply as engineers because they will perform better in the interviews").
  - The canon reserves `recruiter` for "a rule or a round that binds the candidate".
  - Fix: `reminder="source"`.
- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:144-148 — The Meta callout drops the page's scope, so it reads as if every Meta interview uses the built-in assistant.
  - Evidence: the cached FAQ says "many of Meta's interviews now include an AI assistant built into the interview environment". `staging/pol_report.md` §4: "'Many of Meta's interviews', not all, and framed for SWEs."
  - Fix: open the callout with "Meta's hiring-process page says many of Meta's technical interviews now include an AI assistant built into the interview environment; its FAQ says…".
- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:209-212 — The Meta callout keeps "many" but drops "technical" and the software-engineer framing.
  - Evidence: the FAQ answers "Does Meta use AI in its technical interviews?" and says the skills evaluated are "essential for SWEs at Meta" (cached). `pol_report.md` §4 asks writers to keep that framing.
  - Fix: "many of Meta's technical interviews … skills it calls essential for SWEs at Meta".
- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:292-296 — The HackerRank Proctor Mode callout reads as if every HackerRank test is proctored.
  - Evidence: the cached page reads "This feature is part of the AI Add-on" and "you must enable it at both the Company level and the Test level."
  - Fix: "HackerRank's Proctor Mode, a feature an employer enables per test as part of an add-on, …".
- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:299-302 (also LOS-2.3 at :60; src/data/loops_rules_of_the_round_demo.json:67-68) — "A flag is a question, not a verdict" is stated as a durable fact. "The platform documentation quoted in this chapter describes flags that way" is true of two of the three platforms.
  - Evidence: Codility says "No single signal proves misconduct", and CoderPad tells interviewers to treat alerts as prompts for clarification.
  - Evidence: HackerRank, quoted in the same section, says only "Attempts to exit full-screen mode or switch browser tabs are automatically flagged and logged". In every case the employer decides what a flag means.
  - Fix: "Two of the platforms quoted here say a flag is for a person to review, not proof; the hiring team decides." Make the heading and the quiz principle advice ("Treat a flag as a question: answer it plainly").
- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:457 — "the one most candidates have practised least" is an unsourced claim about candidates, the kind of rate C5/C17 removed.
  - Fix: "a round you may not have practised".
- [should-fix] src/content/interview-loops/00-why-the-loop-changed.mdx:194-196; companion/interview-loops/transcript-self-review.md:60-62 — Both say the interviewer can watch an AI-allowed session, for every such round. The chapter says "In an AI-allowed round, your session with the assistant leaves a record … An interviewer can watch it as it happens"; the sheet says "When a round lets you drive a coding assistant or agent, the interviewer can watch the session". The sheet is also for Ch 5's take-homes.
  - Evidence: Ch 5's Sierra callout (05-take-home-and-defense.mdx:276) says "In one stage the interviewer steps out while the candidate builds for 2 hours".
  - Fix: "the interviewer may watch the session live, or a platform may save it for replay" in both places.
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:301 (frontmatter label :21) — The callout cites the Greenhouse blog page with `asOf="2026-05-01"`, which is the date of the separate newsroom release, not the page's own date. The label "2026 Candidate AI Interview Report (released 2026-05-01)" is not the page's title.
  - Evidence: the cached blog page shows the byline "April 29, 2026", `"datePublished": "Apr 29, 2026"` and `"dateModified": "Nov 11, 2026"`. Its `<title>` is "AI interviews in hiring: What candidates actually want – and how to get it right".
  - `staging/surv_report.md` §4 says 2026-04-29 "appears on no cached page", which is wrong. CORRECTIONS C12 cites "report of 2026-04-29".
  - Fix: either set `asOf="2026-04-29"` and relabel :21 with the page's title and date, or point the callout at the newsroom release. The release carries every figure quoted (70%, 21%, 46%, 38%, 12%, 33%).
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:241-242 (also :129, :480-481; src/data/loops_ai_conducted_interviews_demo.json:67) — "In a hands-on canvas, what you say is scored alongside the work" states one vendor's claim as a fact about a format, in durable prose and in the quiz.
  - Evidence: the only source is claim_plat_hackerrank_chakra_what: "HackerRank says it scores candidates on what they say and on the hands-on work". `staging/plat_report.md` §4: "Vendor claims are the vendor's … Write 'Codility says…', never 'platforms now…'."
  - Fix: "The one vendor quoted here that describes a canvas format says it scores what you say as well as the work, so narrate…". At :480 and in the quiz, "may be scored".
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:477-479 — "its score decides who reaches a person" is stated as fact against the chapter's own callouts:
  - CodeSignal: "Humans review and make the decision—always".
  - CoderPad: "No candidate in Screen out is rejected until a recruiter signs off".
  - HireVue: "recruiters decide next steps".
  - TechCrunch on HackerRank: Chakra "is designed to score candidates rather than make the final hiring decision".

  Fix: "its score may decide, or strongly shape, who reaches a person".
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:485-486 — "where a law applies, a written notice, and sometimes a consent step, is the employer's duty". "Written" is not in the laws quoted.
  - Evidence: the Illinois video act says "Notify each applicant", and the Human Rights Act leaves "the means for providing notice" to the Department's rules (claim_plat_illinois_ihra_ai_notice).
  - Fix: drop "written".
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:180-184, 260-266 — The micro1 and Mercor callouts leave out the scope warning in `staging/plat_report.md` §4: "Mercor and micro1 run AI interviews of the pools they hire for AI-training work. They are not examples of employers' engineering loops."
  - Evidence: the cached micro1 page says it exists to "vet human intelligence … into the highest-quality AI training data".
  - Fix: add the talent-marketplace scope to each callout, and tie both to the "Talent marketplaces" segment at :482.
- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:117-118 (also LOS-6.1 at :52) — "The vendors quoted here describe scoring each answer, or each skill, against criteria the hiring team set" is not true of all the vendors quoted.
  - Evidence: micro1 scores against "micro1's global certification criteria", and Codility says it is not an AI interviewer.
  - Fix: "most of the vendors quoted here…". In the LOS, "against set criteria".
- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:216-222 — The Applied Intuition callout reports a trial as the company's settled onsite ("its onsite now opens with…"), which contradicts Ch 8.
  - Evidence: the same post says "we ran over 30 real onsite interviews" and "we're working on scaling it to the whole company". `pol_report.md` §4: "A trial of 30+ onsite interviews". 08-eval-design-round.mdx:188 says "its trial of a new onsite".
  - Fix: add "It trialled the format in over 30 onsite interviews and says it is working on scaling it to the whole company."
- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:260-266 — In the design chapter, the Cerebras "production discussion" reads as part of its system-design round. On the cached page it closes the new hands-on exercises.
  - Evidence: "A candidate might explore a small repository … The concrete task tests execution … The production discussion shows…". The next heading is "Candidates Are Expected to Use AI".
  - Fix: "the production discussion that closes its new hands-on exercises…", with the system-design sentence kept separate.
- [should-fix] src/content/interview-loops/08-eval-design-round.mdx:153-154 (also src/data/loops_eval_design_round_demo.json:28) — Agreement between two labellers is called "the ceiling", and the quiz explanation says "Agreement between people is the ceiling for any judge". The cited evidence treats human–human agreement as a reference level, not a bound, and it is not a bound in general.
  - Evidence: the cached MT-Bench abstract (arXiv 2306.05685) says "over 80% agreement, the same level of agreement between humans".
  - Two raters each right 85% of the time, independently, agree 0.85² + 0.15² = 74.5% of the time. A judge that always gives the true label agrees with each of them 85% of the time.
  - The quiz's correct answer (tighten the rubric) stays right.
  - Fix: "that is the reference: a judge near people's own agreement is as good as the labels can show". In the quiz, "no judge can be shown better than labels that disagree with each other".
- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:130-132 (also :344-345) — "A reviewer who replays the session can see … whether you read the diff before you ran it" overclaims what the record holds.
  - Evidence: Codility: "Replay the session with every prompt, terminal command and code change in order". CoderPad: "All pad users' prompts and AI output will be saved for review in playback mode". Neither says the record shows reading.
  - Fix: "whether the test came before the code and whether you ran the checks before you accepted the change". Change :345 the same way.
- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:156 (frontmatter :16) — The CoderPad Interview docs page carries its own date, but the callout uses the access date.
  - Evidence: the cached page reads "Last updated on <time datetime="2026-07-02T02:40:15">July 2, 2026</time>". The canon says `asOf` is the page's own date. claim_plat_coderpad_ai_assist_interview carries the same error.
  - Fix: `asOf="2026-07-02"`, drop `accessed`, and label the row ":16 … (updated 2026-07-02)".
- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:219 — The Karat NextGen callout uses `reminder="source"`, but it states rules that bind the candidate, from the platform running the interview, which is the canon's default case.
  - Evidence (cached): "Karat handles the interview; the company reviews your results and decides on next steps" and "You will not be permitted to use AI tools or assistants outside of the interview environment."
  - Fix: drop `reminder="source"`, or split the product description from the rule.
- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:205-206 — "You are also not obliged to finish" states a rule as universal in durable prose.
  - Evidence: only Karat ("You are not expected to complete every question") and Perplexity ("solving all parts of a problem is not required for a positive evaluation") say so, each for its own round.
  - Fix: "You may not be expected to finish (some platforms say so explicitly; ask)…".
- [should-fix] src/content/interview-loops/04-the-ai-free-round.mdx:123-124 — "The exercise is sized so that a strong candidate can finish it unaided" misstates its only source, and contradicts 03:205-206.
  - Evidence: the cached Perplexity page reads "We rigorously calibrate our exercises to ensure that strong candidates can succeed independently" and "Note that solving all parts of a problem is not required for a positive evaluation".
  - Fix: "…calibrated so that a strong candidate can succeed unaided, which need not mean finishing every part".
- [should-fix] src/content/interview-loops/04-the-ai-free-round.mdx:6 (`description`) — "live coding, code reading, debugging and some assessments are run without an assistant" states as general what is only sometimes true.
  - Evidence: the chapter's own :253-254 says "A debugging round's AI rule is not settled everywhere". The Sierra callout (:256) says the level of AI in its debugging pilot is "still TBD". Meta's live coding is AI-enabled (03:209).
  - Fix: "…can be run without an assistant."
- [should-fix] src/content/interview-loops/05-take-home-and-defense.mdx:106-108 (also `research_debt_addressed` :31-33) — "Companies that publish rules for an AI-allowed take-home say, in different words, that you will be questioned on it live" widens two pages to all publishers.
  - Evidence: Datadog: "you should expect to answer questions live based on your work". Sonar: "we will discuss your work in depth", which does not say live.
  - Evidence: GitLab, whose take-home rule this chapter quotes (:209), requires citation and "answers in your own words" and says nothing about a defense.
  - Fix: "Several companies that publish rules for an AI-allowed take-home say…".
- [should-fix] src/content/interview-loops/09-debug-the-llm-app-round.mdx:6, 92-94, 100-104 — The chapter presents a debugging round on an LLM application as an existing format ("The round hands you a broken LLM application and a clock"; "you are graded on method"; "The interviewer is watching whether…"). It does not say that no source describes one.
  - Evidence: the only debugging claims are Sierra's pilot ("a medium-sized codebase and a draft PR from a colleague"), Perplexity's hands-on coding round ("a methodical approach to problem solving and debugging") and Anthropic's performance-team take-home. `role_report.md` §2 lists no other.
  - Chapter 10 (:89-94) carries the "this guide's synthesis" disclosure that chapter 9 lacks.
  - Fix: add "No company in this guide's evidence publishes a debugging round on an LLM application; the closest published formats are in the callouts below, and the method is this guide's." Description: "you are likely to be judged on method".
- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:43, 58, 224-241 — The heading "What a forward-deployed engineer owns", LOS-10.3 and the YouWillLearn bullet turn posting duties into what FDEs do across the industry. The handover and monitoring bullets appear in no cited posting.
  - Evidence: `role_report.md` §4: "Do not turn a posting's duties into what 'FDEs do' across the industry."
  - Fix: heading "Show ownership past the prototype". LOS and bullet: "what the cited postings say a forward-deployed engineer owns".
- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:96-101 — The callout widens the quote ("Palantir oriented FDE interviews around real problems its customers faced") and drops "design a solution". Line :107-108 ("Not an architecture") then contradicts the quote.
  - Evidence (cache): "lots of our questions at Palantir were oriented around really high-level problem solving … So the FDE hiring manager would say, 'Here's something that one of our customers is working on…'".
  - Evidence (cache): "We would explain insider trading to the candidate and ask them to design a solution: What data would they need, what questions would they ask the customer, what would they look for?"
  - claim_role_fde_palantir_customer_problem_interview carries the same widening.
  - Fix: "she recalls that many of Palantir's interview questions were oriented around high-level problem solving, with the FDE hiring manager describing something a customer was working on…". Keep "ask them to design a solution". At :107, "what that recollection asks for when it asks for a solution: data, questions for the customer, what to look for, before any architecture". Correct the claim text too.
- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:254-256 (label :14), 204-205 (label :16) — The Anthropic FDE posting is for Munich and the Palantir posting for Chicago, and neither callout says where. The OpenAI callouts name San Francisco.
  - Evidence (cache): "Forward Deployed Engineer Munich, Germany", with "Fluent in German and English" required. The Palantir posting's `addressLocality` is "Chicago, IL".
  - CLAUDE.md rule 2 says to keep "where". claim_role_anthropic_fde_posting omits Munich too.
  - Fix: add "in Munich" and "in Chicago" to the callouts and labels.
- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:96, 365; src/content/interview-loops/11-deep-dive-and-behavioral.mdx:182 — The three First Round Review callouts use the default `recruiter` reminder. They report one former recruiting lead's memory of Palantir "in the early days" and a former Ironclad team's tactic, which are not rules binding the reader's round.
  - Evidence: the canon reserves the default for "a rule or a round that binds the candidate, as an employer or the platform running the interview for it states it". The cache reads "why Palantir was so successful with their FDEs in the early days".
  - Fix: `reminder="source"` on all three.
- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:80-82, 123-124, 158-159 (also src/data/loops_fde_decomposition_and_customer_sim_demo.json:54) — Rates with no source, the pattern C17 removed:
  - "The customer's real problem is often a workflow…"
  - "rarely the first … usually has the most dependencies"
  - "This round rarely has time for it", about a round the chapter says is undocumented
  - "often set the first slice's timeline more than any model does"

  Fix: state the possibility, not the rate ("can be a workflow…", "may have the most dependencies").
- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:134-140 — The Perplexity callout drops who the experienced-candidate Core Expertise interview is for.
  - Evidence (cache): "Experienced candidates with specialized expertise: we administer Core Expertise interviews to assess candidates (including very senior candidates) for specialized roles that require particularly sharp mastery of a particular domain." The "no detailed study syllabi" line is only in that section.
  - Fix: "For experienced candidates applying to specialized roles, it adds a Core Expertise interview … and for these it provides no detailed study syllabus."
- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:363-364 — The Industry variation bullet "Frontier labs and research-heavy teams: … deep discussion of your own body of work (papers, systems, open-source contributions) in precise detail" turns one company's portal text into a segment claim.
  - Evidence: the parenthesis and "in precise detail" are copied from the Perplexity portal (callout :134). `role_report.md` §2 found no frontier-lab research-engineer loop.
  - Fix: "Research-heavy teams: expect to discuss your own body of work at depth", without the copied list.
- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:191-193 — "at least one employer describes these as the rounds that examine what an assistant cannot do for you": "these" are behavioral and values rounds, but the employer names system design and behavioral, not values.
  - Evidence (cache, Cerebras): "System design and behavioral interviews continue to examine dimensions that a coding assistant cannot substitute for".
  - Fix: "at least one employer describes its behavioral interviews (with system design) as…".
- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:182; companion/interview-loops/mock-loop-scripts.md:62 — "Both sheets give a total, with Communication counted twice" (Ch 12) and "Count Communication twice in any total, as both sheets do" (scripts) are false for one of the two sheets.
  - Evidence: companion/interview-loops/transcript-self-review.md:106-107 reads "Count the **round's weighted dimension twice**: Evaluation Rigor for an agentic coding round (Ch 3), Communication for a take-home defense (Ch 5)". Only Working with AI's review-rubric.md:35 always doubles Communication.
  - Ch 12:166 ("Score each cell 0 to 2, as the companion sheets do") is correct.
  - Fix: name which sheet doubles what, e.g. "The grid counts Communication twice, the capstone's weighted dimension; the transcript self-review sheet doubles each round's own weighted dimension instead." Correct mock-loop-scripts.md:62 to match.
- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:26 (`research_debt_addressed`) — "underprepared for half the loop" is an invented fraction, and "Interview preparation still treats a company's AI policy as one rule" has no source. Fix: "…for the rounds whose rule differs".
- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:185 — "What did not change is what a round grades" is a general claim, while some published criteria are new.
  - Evidence: Elicit lists "a workflow that runs multiple agents concurrently with a method to track them" (claim_pol_elicit_agentic_criteria, 03:286).
  - Fix: "…how this series grades a round".
- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:167-168 — The callout presents Elicit's system-design round as stably AI-free. The post footnotes it: "It's increasingly questionable to conduct a conventional 'whiteboard an architecture for this problem' interview… let's exercise those skills at interview-time." Fix: add "and notes that this may change".
- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:245 — "written before anyone designed your loop" is an unsupported generalization about postings. Fix: cut the clause.
- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:118 — The table's AI-free row says the rule forbids "Any assistant", yet the Perplexity callout (:129-135) quotes an AI-free round that allows asking an AI tool about language libraries. Fix: "…except any narrow exception the rule states".
- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:320-321 — The page hedges the integrity agreement ("Part 1 is typically a setup part, in which you'll … sign an integrity agreement"); the callout drops "typically". Fix: "typically sign".
- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:449-450 — "Big tech: a testing platform may enforce the rule…" ties platform enforcement to one segment without evidence. Fix: attach it to high-volume hiring, or to every segment.
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:114-116 — "Interview platforms say they save…" generalizes from two vendors. `plat_report.md` §4: "never 'platforms now…'". Fix: "The platforms quoted below say…".
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:266 — "on some platforms the interviewer can steer the agent" rests on Codility alone. Fix: "on at least one platform…".
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:120-128 — The "no hidden right prompt" paragraph sits beside the Tekedia report (:376) that Google interviewers would evaluate "AI fluency, including prompt engineering". Fix: add a clause saying one secondary report says a pilot judges prompt engineering as a skill, which is not a score for the log.
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:228-229 — The Canva post is one interviewer's view ("When I'm assessing candidates, I'm looking for three core areas"); "areas assessed in its AI-assisted interviews" reads as Canva's rubric (cf. C8). Fix: "one of three areas he looks for in Canva's AI-assisted interviews".
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:34-37 (`research_debt_addressed`) — "name scoping" is attributed to no company in the claims, and the characterization of prep material has no source. Fix: "steering"; soften the prep-material line.
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:376 — The Tekedia callout (a secondary press report on a pilot) keeps the default `recruiter` reminder, though it reports no rule an employer states. Fix: `reminder="source"`, or keep it and say why in the brief.
- [nit] src/content/interview-loops/03-agentic-coding-round.mdx:141 vs 04-the-ai-free-round.mdx:217 (also 00:125, 01:107, 03:292) — The guide uses two conventions for pages whose only date is in metadata.
  - Codility (03:141) uses `accessed`, though its page metadata carries `dateModified` 2026-12-03.
  - The Codility Lab page (04:217) and the CoderPad survey (whose `dateModified` 2026-02-12 is not visible on the page) use the metadata date as `asOf`.
  - Fix: pick one convention and apply it everywhere.
- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:162; 05-take-home-and-defense.mdx:152 — Both callouts report an author's anecdote (a live question beaten by Claude models; a take-home a model one-shot), not a binding rule, yet keep the default `recruiter` reminder. Fix: `reminder="source"`.
- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:374 — "The survey is Karat's own" leaves out that Karat sells interviews, unlike the CoderPad callout at 03:296-297. Fix: "…and Karat sells technical interviews".
- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:21 — The label "Interview tips and candidate code of conduct" does not match the cached title, "How we hire | Microsoft Careers".
- [nit] src/content/interview-loops/05-take-home-and-defense.mdx:336-338 — The Practice answer says to ask "is exactly 50% a rejection" when the task says "more than 50%". Ch 4's Practice (04:336-337) treats "more than" as settling the boundary. Fix: confirm aloud that exactly 50% is accepted.
- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:18 — The Codility label says "AI information"; the cached title is "Codility: information for AI assistants and LLMs".
- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:260 — The Mercor callout states rules of the platform running the interview (up to three retakes; no LLM-written responses), which the canon's default `recruiter` reminder covers, but it is set to `source`. Fix: split the rule from the product description, or switch.
- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:2, 53, 204 — The title, LOS-6.2 and a heading use "transcript" for the AI interview's record. The canon defines **Transcript** as the record of a session with an assistant. :104-106 draws the distinction, but the canon word is used in the other sense. Fix: "record" or "interview transcript".
- [nit] src/content/interview-loops/07-llm-system-design-round.mdx:15; 08-eval-design-round.mdx:12 — The Cerebras label uses the HTML `<title>`. The post's own headline is "Hiring Engineers for an AI-Native World" (Jul 09 2026).
- [nit] src/content/interview-loops/08-eval-design-round.mdx:135-136 — "rewrote its interviews" overstates. Cerebras "added exercises", and "System design and behavioral interviews continue". Fix: "adapted".
- [nit] src/content/interview-loops/08-eval-design-round.mdx:187 — The callout's content is interviewer confidence ratings from Applied Intuition's own trial, a company finding rather than a rule that binds the candidate. Fix: `reminder="source"`.
- [nit] src/content/interview-loops/09-debug-the-llm-app-round.mdx:260-265 — The OpenAI callout gives general engineering-interview criteria with no lead-in, at the end of the post-swap section, so a reader can take it to mean OpenAI runs such a debugging round. Fix: "Published criteria for engineering rounds in general point the same way:", or drop the callout.
- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:19 — The Fortune label is not the article's title. The cached title is "One of the fastest-growing jobs in Silicon Valley sends engineers straight to customers' offices to get AI up and running—and pays more than $188,000". Fix: the title cut short with an ellipsis, which keeps the pay figure out of the label.
- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:27; 11-deep-dive-and-behavioral.mdx:35 (`research_debt_addressed`) — Undated trends.
  - Ch 10: "customer-facing engineering roles are hiring fast". The only evidence is Fortune's secondary report on FDE postings.
  - Ch 11: "the question these rounds now ask". The body at :268 correctly says "You may be asked".
  - The field is not rendered (src/content.config.ts:32), hence nit.
- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:13, 21 — The Perplexity labels do not match the page titles, which are "Perplexity Core Expertise Interview: Candidate Guide" and "Perplexity Technical Interviewing Portal".
- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:269-270 — "'I barely use it' is either untrue or a sign that you have not tried" ignores a case the chapter names itself at :276-277: work whose rules forbid it. Fix: "…or a rule you work under, which you should then say".
- [nit] src/data/loops_debug_the_llm_app_round_demo.json:67 — "A price change would raise every term in proportion, which the same breakdown shows". The correct candidate asks for tokens and tool calls, which a price change leaves flat. Fix: "would leave tokens and calls flat while cost rose".
- [nit] The same URL is labelled differently across chapters:
  - Elicit: "Elicit engineering blog" (00:164) vs "Elicit blog" (03:286, 05:152).
  - Perplexity portal: "Perplexity, technical interviewing portal" (01:114, 02:317) vs "Perplexity interviewing resources" (11:261).
  - Perplexity hands-on page: three different labels at 02:129, 04:141 and 09:151.
  - OpenAI FDE posting: "OpenAI, job posting" (01:153) vs "OpenAI careers" (10:150, 10:246).
  - CoderPad cheating page: 02:304 vs 09:113.

  Fix: one `source` string per URL.

## Coverage, clean results and limits

- **Callouts.** All 117 were compared with their claims. Those not named above matched their claim and the cached page on scope, numbers, dates, href, secondary label and reminder.
  - Ch 12 has no callouts and `sources: []`. Apart from the sheet sentence above, it has no perishable prose.
  - Clean callouts include the law callouts 06:330, 344, 354, 362, 382, 389 and 404 (scope, dates and the "workplace" caveat are right).
  - Also clean: the C9 and C10 callouts (03:367-386: one team, labelled secondary, with Anthropic's guidance "last updated 2025-07-10"; Google's round called a "pilot programme"), and the Greenhouse 63% scoped to US job seekers (C12).
- **Never reintroduce (C5–C12, C16, C17).** No chapter, quiz or worksheet restates a corrected claim in any wording I found. No ranking of failure reasons, no "rely solely on prompting", no "documented rubrics" (the four dimensions are called the series' synthesis at 03, 12:164-165 and in both worksheets), no Gartner 72%. Nothing says "the transcript is graded" as a general fact; 00:198-199 and 03:35 state the canon's narrower form.
- **Integrity.** No passage advises on evading proctoring, identity checks or AI-use detection, or frames what gets through.
  - Proctoring and flag features appear only as what vendors say they check.
  - The quiz candidate "Open a search tab quietly" (loops_the_ai_free_round_demo.json:23) is a misconception that the explanation corrects.
  - Codility's "slip in a bug" (03:268) is described as an interviewer-side vendor feature.
  - The checklist's "If you slip, say so" and 02:258 teach disclosure.
- **Quizzes.** Every correct answer is defensible. The exceptions are explanation wording, noted above at 02 (flag principle), 06 (canvas), 08 (ceiling), 10 (rate) and the 09 candidate text.
- **Worksheets.** round-rules-checklist.md, ai-use-disclosure.md and the README name no company and state no uncalloused perishable fact. ai-use-disclosure.md:56 ("notice, consent and bias audits") matches the laws Ch 6 quotes.
  - The companion code that mock-loop-scripts.md describes matches the code: `TfidfIndex` takes plain strings (companion/src/mini_rag/search.py:85-99), and loop detection compares exact `(tool, args)` signatures (companion/src/mini_agent/loop.py:85-86, 121-122).
  - The grid arithmetic (/50, /40) is right.
- **Not checked.** Whether EU Article 86 applies to recruitment systems before 2027-12-02 (the chapter rightly says its source does not settle it). Whether First Round Review's update of 2026-10-02 changed the quoted passages (only the current capture exists). Any page beyond its cached capture.
- **Ledger errors found in passing** (these are not chapter findings, but they seeded chapter errors):
  - claim_pol_sonar_stages omits the recruiter stage.
  - claim_role_fde_palantir_customer_problem_interview widens the quote.
  - claim_role_anthropic_fde_posting omits Munich.
  - claim_plat_coderpad_ai_assist_interview gives an access date for a dated page.
  - `staging/surv_report.md` §4 says 2026-04-29 is on no cached page, but the Greenhouse blog capture shows it.

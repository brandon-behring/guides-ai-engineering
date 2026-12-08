# Research cluster `pol` — report (Wave 2, AI Interview Loops)

Families: `policy`, `agentic-round`, `ai-free`, `take-home`, and the company side of `integrity`.
Every page was fetched and cached on 2026-12-07. **55 claims staged, 247 evidence entries, 40 sources
cached**, and every cached source is cited by at least one claim. Files: `staging/pol_claims.yml` and
`staging/pol_cache_manifest.yml`.

Tiers:
- **T1:** the company's own careers page, candidate guide or engineering blog, which is primary for
  its own process. Felix Rieseberg's personal blog is primary for his own hiring.
- **T2:** press and newsletters (Tekedia, ITPro, AOL syndicating Business Insider, The Pragmatic
  Engineer). Each is used only for what the article reports, and the claim text labels it secondary.

Undated pages are cited "as of 2026-12-07 (accessed)".

Eight captures carry the cache tool's `extraction_status: stub` warning ("JS-shell stub detected",
from a `<noscript>` marker): Datadog, Sonar, Mercury, both Tekedia articles, ITPro, Felix Rieseberg
and The Pragmatic Engineer. Each still holds the full article text, and every excerpt from them
matches. Google's and Meta's pages render with JavaScript, but their text sits in embedded JSON, and
`find_excerpt.py` matches it there.

## 1. Claims staged

Anthropic
- `claim_pol_anthropic_candidate_guidance`: take-homes and live interviews without AI unless
  indicated; Anthropic will say when AI is allowed. Candidate AI guidance (last updated 2025-07-10). T1
- `claim_pol_anthropic_perf_take_home_allows_ai`: the performance-engineering take-home explicitly
  allows AI, as an exception to the general guidance. Anthropic engineering blog (2026-01-21). T1
- `claim_pol_anthropic_perf_take_home_redesign`: the window went from 4 h to 2 h; top candidates'
  output became indistinguishable from the model's; AI was not banned; the typical process now uses
  a "Claude-resistant" take-home. Anthropic engineering blog (2026-01-21). T1
- `claim_pol_anthropic_live_question_not_ai_resistant`: a 2023 live question was beaten in parts by
  successive models, and is still used because the other live questions are not AI-resistant either.
  Anthropic engineering blog (2026-01-21). T1
- `claim_pol_anthropic_one_hiring_manager`: one hiring manager laid the traditional coding interview
  to rest for their own hiring. Felix Rieseberg's blog (2026-10-27). T1 (personal, first-person)
- `claim_pol_anthropic_one_team_agent_interviews`: on one engineer's team the coding interview was
  phased out; the team is experimenting with interviews alongside coding agents. The Pragmatic
  Engineer (2026-11-25). T2

OpenAI, Google, Meta, Amazon, Microsoft, LinkedIn
- `claim_pol_openai_varies_by_interview`: AI rules vary by format; the prep materials say what is
  allowed; ask the recruiter. OpenAI interview guide (accessed). T1
- `claim_pol_google_careers_no_ai`: AI tools are not permitted during interviews. Google how-we-hire
  page (accessed). T1
- `claim_pol_google_pilot_may_secondary`: an approved AI assistant in the code-comprehension round
  for junior to mid-level roles, in a pilot with select US teams; AI fluency evaluated. Tekedia,
  citing Business Insider (2026-05-08). T2
- `claim_pol_google_pilot_oct_secondary`: a code-comprehension interview with Gemini as assistant,
  still a pilot; a spokesperson says AI fluency is required for SWE roles. Tekedia, citing Business
  Insider (2026-10-20). T2
- `claim_pol_meta_ai_assistant_expected`: many interviews include a built-in AI assistant that
  candidates are expected to use; the skills evaluated. Meta hiring-process FAQ (accessed). T1
- `claim_pol_meta_tools_inside_environment`: the assistant in CoderPad, with four model families;
  design interviews use the same assistant; no outside AI tools. Meta hiring-process FAQ (accessed). T1
- `claim_pol_amazon_assessment_ai_assistant`: SDE technical assessments reimagined with an
  interactive AI assistant. Amazon newsroom (2026-01-22). T1
- `claim_pol_amazon_2025_guidelines_secondary`: no GenAI in interviews unless permitted;
  disqualification. ITPro, citing Business Insider (2025-03-14). T2
- `claim_pol_microsoft_code_of_conduct`: AI encouraged for preparation; own skills, no outside
  assistance, in assessments and interviews unless permitted. Microsoft interview tips (accessed). T1
- `claim_pol_linkedin_live_and_assessments`: some moments are AI-free; no AI in live interviews
  unless announced; assessments only if the interviewer or module allows it; follow-up questions.
  LinkedIn AI-usage page (accessed). T1

Datadog
- `claim_pol_datadog_ai_coding_interview`: AI-assisted coding interviews for certain roles,
  announced in advance; how the candidate leverages AI is evaluated; explain how and why AI was used.
  Datadog guidelines (last updated 2026-05-13). T1
- `claim_pol_datadog_ai_free_rounds`: no AI in live coding or technical assessments unless stated;
  disqualification for AI in non-technical interviews. Datadog (2026-05-13). T1
- `claim_pol_datadog_take_home_defense`: take-homes sit under "where you may use AI support";
  expect live questions about the work. Datadog (2026-05-13). T1
- `claim_pol_datadog_consequence`: taking part means agreeing to the policy; misuse or
  non-disclosure may disqualify. Datadog (2026-05-13). T1

Perplexity (technical interviewing portal, all accessed)
- `claim_pol_perplexity_hands_on_no_ai`: no AI in hands-on coding, with two narrow exceptions; a
  breach is an integrity violation. T1
- `claim_pol_perplexity_practical_no_ai`: no AI in the at-home practical assessment. T1
- `claim_pol_perplexity_ai_free_calibration`: the reason given is calibration so that strong
  candidates succeed unaided, by a panel that no longer codes by hand. T1
- `claim_pol_perplexity_agentic_coding`: Agentic Coding requires frontier agents; asynchronous
  versions run about 3 h, live versions 60–120 min with higher expectations. T1
- `claim_pol_perplexity_mixed_loop`: the round menu mixes an agent-required round and an AI-banned
  round; each role uses a subset. T1
- `claim_pol_perplexity_spike_round_rules`: up to 9 h; no AI restrictions; ineffective AI use is
  assessed negatively; up to $750 reimbursed. T1
- `claim_pol_perplexity_spike_round_recorded_graded`: Zoom so the session can be recorded; webcam
  and full screen; criteria cover tool use, over-reliance on AI, and the README and recap. T1
- `claim_pol_perplexity_integrity`: cheating "will almost certainly be caught"; candidacy or
  employment ended, legal liability; integrity and CodeSignal agreements; full-screen share. T1

Sierra (blog, 2026-04-22)
- `claim_pol_sierra_ai_native_onsite`: coding and algorithms interviews replaced by an AI-native
  onsite; a 2 h build with tools of the candidate's choice; code review and how AI was used. T1
- `claim_pol_sierra_screen_and_debugging`: the no-AI coding phone screen was replaced by system
  design; a debugging interview is a pilot and its AI level is TBD. T1
- `claim_pol_sierra_calibration`: criteria shared ahead of time, agnostic to what is built;
  interviews run in pairs. T1

Careers-page policies, per stage (all accessed, undated)
- `claim_pol_gitlab_stages`: take-home: AI for research if cited; technical assessments:
  transparent AI welcome; interviews: no reading AI answers; disclose; misrepresentation may
  disqualify. GitLab. T1
- `claim_pol_newrelic_stages`: take-home: AI as on the job; live assessments: only if permitted for
  that exercise, notified in the invite or the session; no AI note-takers. New Relic. T1
- `claim_pol_redhat_stages`: no AI in business or panel interviews; some teams allow AI tooling in
  technical interviews: check and disclose. Red Hat. T1
- `claim_pol_sonar_stages`: pre-screen coding tests: AI prohibited; hiring-manager interview: no
  AI; technical interview: use AI, judged on validating its output; cross-functional and final
  interviews: no AI. Sonar. T1
- `claim_pol_sonar_ai_free_reason_and_take_home`: a simple no-AI coding problem tests basic coding;
  take-home AI as a thought partner, discussed in depth; no voice tools or earpieces. Sonar. T1
- `claim_pol_mercury_stages`: no AI unless the recruiter confirms; a few select interviews allow
  it; take-home polish only, live review; removal. Mercury. T1
- `claim_pol_coderpad_employer_policy`: CoderPad as an employer allows AI in all its interviews,
  with transparency; accepting every answer is a negative signal. CoderPad careers page. T1
- `claim_pol_snowflake_no_ai`: no AI on take-homes, written assessments or coding interviews; one
  coding interview in person, to verify. Snowflake careers blog (2026-01-20). T1
- `claim_pol_wayfair_stages`: no AI in live interviews unless permitted; live coding assessments
  may include AI for certain roles; disclose; no AI recording. Wayfair. T1
- `claim_pol_wayfair_consequence`: disqualification and/or contacting references. Wayfair. T1
- `claim_pol_blackrock_stages`: no AI in any live part, including technical and video-recorded
  assessments; certain technical roles may require AI, announced in advance; may impact candidacy.
  BlackRock. T1
- `claim_pol_wtw_detection_consequence`: detection measures (plagiarism tools, verification);
  disqualification and reporting to authorities. WTW. T1

Engineering blogs: mixed loops, agentic rounds, AI-free reasons
- `claim_pol_cerebras_designated_rounds`: designated AI rounds announced in advance; verification
  is a top signal; system design and behavioral rounds continue. Cerebras blog (2026-07-09). T1
- `claim_pol_cerebras_question_design`: a problem solvable by paste-and-accept measures the wrong
  thing. Cerebras (2026-07-09). T1
- `claim_pol_elicit_ai_free_rounds`: no AI in values, product sense, system design and basic coding,
  with reasons; AI wanted in deeper technical sessions. Elicit blog (2026-03-30). T1
- `claim_pol_elicit_agentic_criteria`: steering, concurrent agents, unreviewed code as a red flag.
  Elicit (2026-03-30). T1
- `claim_pol_elicit_take_home_treadmill`: a new take-home was one-shot by a newly released model.
  Elicit (2026-03-30). T1
- `claim_pol_applied_intuition_loop`: 45-min no-AI phone screen kept; onsite of system design plus
  a 2 h AI build and a demo; trialled in 30+ onsites. Applied Intuition blog (2026-07-22). T1
- `claim_pol_applied_intuition_signal_split`: code elegance scored lower in the new onsite and stays
  with the phone screen. Applied Intuition (2026-07-22). T1
- `claim_pol_assembled_mixed`: AI encouraged in certain technical interviews; fundamentals sessions
  without AI; higher expectations. Assembled blog (2025-04-08). T1
- `claim_pol_canva_replaces_screen`: a piloted AI-Assisted Coding competency replaces the CS
  Fundamentals screen for backend and frontend roles; candidates are told in advance. Canva blog
  (2025-06-11). T1
- `claim_pol_canva_interviewer_guide`: one interviewer's three areas include AI collaboration; think
  before asking the AI; discuss the solution holistically. Canva blog (2025-10-20). T1
- `claim_pol_jane_street_campus_trial`: trial rounds in campus onsites; most rounds stay without
  LLMs; a heads-up is given. Jane Street blog (2026-11-02). T1
- `claim_pol_cursor_screen_secondary`: the CEO says first technical screens stay AI-free except
  autocomplete; the process ends with two days on site. Business Insider via AOL (2025-06-12). T2

## 2. Per family

**`policy`** (35 claims). The evidence supports a clear and widespread pattern: a default of no AI,
with exceptions the company announces in advance, per round. Pages giving that default, with
announced or recruiter-confirmed exceptions:
- Anthropic, OpenAI, Microsoft, LinkedIn, Datadog, New Relic, Red Hat, Mercury, Wayfair and
  BlackRock.

Pages that require or expect AI in at least one round:
- Meta ("many" interviews), Amazon (SDE assessments), Perplexity (Agentic Coding, Spike Round),
  Sierra (onsite), Sonar (technical interview), CoderPad (all interviews), Cerebras (designated
  rounds), Elicit, Applied Intuition, Assembled, Canva, and Jane Street (a campus trial).

Google's official page says no AI, and only secondary reports describe its pilot.

What the evidence does not support:
- Any count or share of companies.
- Any claim about companies without a primary page (see section 3).
- Which of OpenAI's or Meta's formats allow AI: neither page names them.
- Whether Amazon's AI-assistant assessment applies to every SDE candidate or level.

**`agentic-round`** (23 claims). What is watched or graded is stated, in each company's own words,
by:
- Datadog: how the candidate leverages AI, reasons and decides; explaining how and why AI was used.
- Perplexity: tool use, over-reliance, the README and recap.
- Sierra: technical judgment in the code; how AI was used.
- Sonar: validating and controlling AI output.
- Cerebras: inspecting generated code; explain, change and debug.
- Elicit: steering, concurrent agents, unreviewed code.
- Canva: AI collaboration effectiveness.
- Wayfair: explaining prompts and choices.
- CoderPad: not accepting every answer.
- Google, secondary only: prompt engineering, output validation, debugging.

**Not supported:**
- **The transcript.** No company says the AI transcript or chat log is itself scored.
  - Perplexity records the Spike Round session, but does not say the recording is scored.
  - Meta's assistant is built into the environment, but Meta does not say it reviews the prompts.
  - Sierra and Datadog "dig into" or ask about AI use, but in conversation.
  - A writer must not state that prompts are graded. The platform cluster (`plat`) covers what the
    tools record.
- **Rubrics.** No page publishes a scored rubric with weights.

**`ai-free`** (22 claims). AI-free rounds with a stated reason:
- Perplexity: exercises calibrated so that strong candidates succeed independently.
- Sonar: a simple problem tests basic coding on one's own.
- Applied Intuition: engineers are responsible for every line; code elegance is checked in the
  screen.
- Elicit:
  - values and product sense are human conversations;
  - system design draws on past experience;
  - basic coding checks fluency.
- Google: authentic and honest engagement.
- Snowflake: fairness, and an in-person round to verify the work is the candidate's own.
- Cursor, secondary: a time-boxed test of skill.

AI-free rounds stated without a reason:
- Anthropic's live interviews by default.
- Jane Street: most rounds.
- Assembled: fundamentals sessions.
- Datadog: non-technical interviews.

**Not supported:** how common AI-free rounds are, and any claim that they are being phased out
industry-wide. The Anthropic items are one team and one hiring manager, and the company's guidance
still says no AI unless indicated (C9).

**`take-home`** (14 claims). Take-homes that allow AI and have a defense or follow-up:
- Datadog: live questions about the work.
- Mercury: polish only; a live review.
- Sonar: discussed in depth.
- GitLab: cite, and use your own words.
- New Relic: AI as on the job.
- CoderPad: a model of your choice.
- LinkedIn: follow-up questions.
- Perplexity: the Spike Round, with a presentation, and the asynchronous Agentic Coding round.
- Anthropic: the performance take-home allows AI.

Take-homes that ban AI:
- Anthropic, by default.
- Perplexity's practical assessment.
- Snowflake.

Two posts describe take-homes beaten by new models: Anthropic, and Elicit.

**Not supported:** how a defense round is scored, how long it runs, or what fails it beyond "can't
explain".

**`integrity`** (15 claims, company side). Consequences stated:
- Disqualification: Datadog, GitLab, Wayfair; Amazon 2025, secondary.
- Removal from the process: Mercury.
- "May impact your candidacy": BlackRock.
- Integrity violation; candidacy or future employment terminated; legal liability: Perplexity.
- Reporting to relevant authorities: WTW.
- Contacting references: Wayfair.

What is checked or required:
- Signed integrity and CodeSignal agreements, full-screen share, a recorded Spike Round: Perplexity.
- An in-person coding round: Snowflake.
- Plagiarism detection and verification of candidate-provided information: WTW.
- No outside AI tools, only the environment's own: Meta.
- No AI note-takers or recorders: New Relic, Wayfair.

**Not supported, and deliberately not staged:** how detection works, and any rate of cheating or
detection.

## 3. Leads not used

Pages that could not be fetched:
- **Coinbase**, engineering blog, "Interviewing Engineers in the AI Era: Lessons from a Year of
  Rebuilding": HTTP 403. Uncached; not quoted. Retry with a browser fetch.
- **Perplexity**, `perplexity.ai/hub/careers/interview-guide`: HTTP 403. The cached
  `interviewresources.perplexity.ai` portal covers the same ground.
- **Persona**, `withpersona.com/careers/ai-policy`: HTTP 403. Uncached.
- **Google DeepMind**, `deepmind.google/discover/blog/applying-for-technical-roles`: HTTP 404.
  Otherwise only prep sites. No primary page.
- **Business Insider originals** on Google (2026-05, 2026-10), Amazon (2025-03) and Cursor
  (2025-06): not reachable by the fetcher. They are cited through Tekedia, ITPro and AOL's
  syndication, and labelled so.

Companies with no primary page:
- **Stripe:** only a Google Doc FAQ of unconfirmed origin, plus prep sites. Not used.
- **Shopify:** the official candidate AI page carries only the CEO's memo on AI as an expectation
  of employees, with no rule for interview rounds. Not staged.
- **Netflix:** press only.
- **Goldman Sachs:** press only.
- **Cognition:** only secondary reports of CEO quotes.
- **xAI, Mistral, Cohere, Hugging Face, Scale:** nothing found.
- **Quant firms other than Jane Street:** nothing found.

Considered and set aside:
- **404 Media's report on Meta's AI-enabled interview:** superseded by Meta's own FAQ, which is now
  cached and primary.
- **Fidelity, Storyblok, Nitro** candidate AI pages: surfaced in search, not cached in this pass.
  Leads for a later pass.
- **Microsoft's newer interview-tips page:** no AI text. The cached `/us/en/interviewtips` page
  holds the Code of Conduct.
- **ITPro's list of interviewer "telltale signs" of AI use:** deliberately not staged. The brief's
  integrity rule excludes detection tells.
- **Assembled's aside** that "many well known AI companies" ban AI in assessments: a third party's
  2025 characterization of other companies, not staged.
- **Snowflake's sentence "This ensures that we're fairly assessing…"** could not be matched (escaped
  JSON), so it was dropped. The neighbouring sentences carry the claim.
- **Karat, HackerRank, CodeSignal and Codility as platforms, and hiring surveys:** left to the
  `plat` and `surv` clusters.

## 4. Scope warnings

**Anthropic (C9).**
- The candidate guidance is dated 2025-07-10 and says no AI unless indicated.
- The engineering post concerns one team's take-home: the performance engineering team.
- Felix Rieseberg is one hiring manager, writing about his own hiring.
- The Pragmatic Engineer describes one engineer's team, and is secondary.
- Never write that Anthropic replaced or dropped its coding interview.

**Google (C10).**
- The official page, undated and accessed 2026-12-07, says AI is not permitted.
- The Gemini code-comprehension round is known only from secondary reports.
- It is a pilot: junior to mid-level roles, starting with select US teams.
- Never call it company-wide.
- The "AI fluency is a requirement" line is a spokesperson's words, reported second-hand.

**Meta.**
- "Many of Meta's interviews", not all, and framed for SWEs.
- The list of models is a dated fact; it belongs in a callout.
- **C7 still stands.** The page names the skills evaluated, but not a rubric, and not the
  "rely solely on prompting" line.
- **C8 still stands.** No page publishes the four dimensions.

**Amazon.**
- The 2026-01-22 newsroom post is about SDE technical assessments only.
- The 2025-03-14 no-GenAI guideline is secondary and older, so do not present it as current.
- Keep both claims dated.

**Scope limits in the pages' own words.** Keep each qualifier:

| Company | Scope as written |
| --- | --- |
| Datadog | "certain roles" |
| Wayfair | "certain roles" |
| BlackRock | "certain technical roles" |
| Assembled | "certain technical interviews" |
| Mercury | "a few select interviews" |
| Red Hat | "some teams" |
| Cerebras | "designated" rounds |
| LinkedIn | candidates for employee roles at LinkedIn |
| Canva (2025-06) | "piloted"; backend and frontend roles |
| Canva (2025-10) | one interviewer's view |
| Jane Street | campus candidates only; a trial; "most rounds" still without LLMs; not every onsite |

**Perplexity.**
- Each role uses a different subset of rounds.
- The 9 hours, $750 and the Zoom recording apply to the Spike Round only.
- The 3-hour figure is for asynchronous Agentic Coding.

**Sierra.**
- The debugging interview is a pilot, and its AI level is "still TBD".

**Applied Intuition.**
- A trial of 30+ onsite interviews; the signal comparison is the company's own report.

**Elicit.**
- One author's account. The values round staying AI-free "the longest" is an expectation, not a
  rule.

**CoderPad.**
- This cluster's claim is CoderPad's policy as an employer.
- The `plat` cluster's CoderPad claims describe the product. Keep them apart.

**Cursor.**
- Secondary (Business Insider, 2025-06-12): a CEO's podcast remark. Old; dated callout only.

**Undated pages.**
- OpenAI, Google, Meta, Microsoft, LinkedIn, Perplexity, GitLab, New Relic, Red Hat, Sonar,
  Mercury, CoderPad, Wayfair, BlackRock and WTW.
- Each is cited "as of 2026-12-07 (accessed)".

## 5. Dated names

Every company, product and model name the claims use, for `scripts/freshness/dated_names.tsv`.
Names a test run showed are **not yet matched by any row** are marked with an asterisk (*).

**Companies:**
- Already matched: Amazon, Anthropic, Canva, CoderPad (row `hiring-platforms`), Datadog, Google,
  Jane Street, LinkedIn, Meta, Microsoft, OpenAI, Sierra.
- Not yet matched: Anysphere*, Applied Intuition*, Assembled*, BlackRock*, Cerebras*, Elicit*,
  GitLab*, Mercury*, New Relic*, Perplexity*, Red Hat*, Snowflake*, Sonar*, Wayfair*, WTW*,
  Y Combinator*.

**Products:**
- Already matched: ChatGPT, Cursor and GitHub Copilot (row `coding-products`), Gemini; Claude and
  Claude Code (row `claude`); Google Meet only through the `google` company row.
- Not yet matched: CodeSignal*, HireVue*, Mermaid*, Zoom*.

**Models (in excerpts):** Claude 3 Opus, Claude 3.5 Sonnet, Opus 4.5. These are matched by the
`claude` and `anthropic-tiers` rows.

**Publishers:**
- Already matched: Business Insider, Tekedia.
- Not yet matched: AOL*, ITPro*, The Pragmatic Engineer*.

**Regex caution.** "Assembled", "Elicit", "Mercury", "Sonar" and "Zoom" are also ordinary English
words. A case-sensitive pattern will still hit an "Assembled" or "Elicit" that starts a sentence,
so anchor those patterns or add a `names-ok` reason.

## 6. `--check` output (verbatim)

```
$ python3 scripts/research/build_ledger.py docs/research/interview_loops --check docs/research/interview_loops/staging/pol_claims.yml --extra-manifest docs/research/interview_loops/staging/pol_cache_manifest.yml --content-root src/content
check: 55 claims, 247 evidence entries, 248 anchored links in pol_claims.yml
```

Exit code 0. The command prints one line, so that line is all of the last 5.

I also ran the claim texts and excerpts against `scripts/freshness/known_false.tsv` (65 patterns).
The repository lints `scripts/check_dated_names.py` and `scripts/freshness/known_false.py` both exit
0; they scan content, not staging files.
There are no hits. Two early wordings did match `anthropic-replaced-coding` and
`google-company-wide`, and both were rewritten before staging.

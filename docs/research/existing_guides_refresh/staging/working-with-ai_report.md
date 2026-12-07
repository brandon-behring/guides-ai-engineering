# Wave 1 correction report: working-with-ai

Writer: Claude Opus 5.5, 2026-12-07, on `wave1/correct-and-cite`; no git command run.
Edited: the 13 chapters in `src/content/working-with-ai/`, the 13 authored demo files they import,
`companion/working-with-ai/{README,review-rubric,preregistration}.md` (the parent agent allowed
these), and the three staging files. Nothing else was touched.

## Checks (run 2026-12-07)

| Check | Result |
|---|---|
| `node scripts/research/check_mdx.mjs src/content/working-with-ai/*.mdx` | 13/13 compiled, exit 0 |
| `known_false.py --baseline …` | 0 new hits anywhere; 7 stale baseline rows, all this guide's (listed below); exit 1 because of them |
| `check_dated_names.py --baseline …` | 0 hits in this guide (0 without the baseline too); 12 stale baseline rows, all this guide's; exit 1 because of them |
| `build_ledger.py … --check staging/working-with-ai_claims.yml …` | 8 claims, 23 evidence entries, 23 anchored links; exit 0 |
| Every `<DatedCallout href>` and every `sources:` URL is in `claims.yml` or the staging claims | yes (script check) |
| Every ScenarioQuiz `correct` is one of its `candidates` | yes, all 13 demos |

Stale known-false baseline rows (fixed lines; delete them):
`00-why-working-with-ai.mdx number-one-documented-reason`; `01-what-interviewers-test.mdx`
`documented-rubrics`, `forty-five-demand-baseline`, `single-most-common-reason`;
`07-communication-while-you-delegate.mdx` `forty-five-demand-baseline`,
`number-one-documented-reason`, `single-most-common-reason`.

Stale name baseline rows: every `working-with-ai` row (W00 canva, claude, coding-products, google,
hiring-platforms, meta; W01 canva, google, meta; W04 canva; W05 google; W09 canva). The
`interview_craft_demo.json` rows belong to llm-app-engineering.

## Sources staged (8 claims)

| Claim | Source | Tier | Used in |
|---|---|---|---|
| `claim_wai_anthropic_ai_unless_indicated` | anthropic.com/candidate-ai-guidance (updated 2025-07-10; already cached) | T1 | W00 callout |
| `claim_wai_google_75_new_code` | blog.google, Cloud Next '26 post by Google's CEO (2026-04-22) | T1 | W00 callout (C6) |
| `claim_wai_canva_ai_expected` | canva.dev engineering blog (2025-06-11) | T1 | W01, W04 callouts |
| `claim_wai_canva_assesses` | same | T1 | W01, W05 callouts |
| `claim_wai_jane_street_campus_trial` | blog.janestreet.com (2026-11-02; already cached) | T1 | W01 callout |
| `claim_wai_google_code_comprehension_pilot` | Tekedia reporting Business Insider (2026-10-20; already cached) | T2 secondary | W01 callout |
| `claim_wai_preregistration_definition` | Nosek et al., PNAS 2018 (PMC5856500) | T1 paper | W03 prose |
| `claim_wai_ai_assistant_overconfidence` | Perry et al., CCS 2023 (arXiv 2211.03622) | T1 paper | W05 prose |

New captures in `staging/working-with-ai_cache_manifest.yml`: Canva post, the Google blog (a
`stub` capture, but the sentence is in the text), PMC5856500, arXiv 2211.03622.

## 1. Per chapter

States: **S** sourced · **D** dated (callout) · **G** generalized (durable) · **C** cut.
Inventory row numbers are in brackets.

| File | Rows | S | D | G | C |
|---|---|---|---|---|---|
| 00-why-working-with-ai | 1–18 | 0 | 2 [7, 17] | 10 | 6 [1, 3, 4, 8, 10, 13] |
| 01-what-interviewers-test | 19–33 | 0 | 2 [25, 30] | 11 | 2 [27, 28] |
| 02-clarify-before-you-code | 34–43 | 0 | 0 | 7 | 3 [36, 39, 41] |
| 03-preregistration | 44–49 | 1 [46] | 0 | 4 | 1 [45] |
| 04-strategic-prompting | 50–55 | 0 | 1 [53] | 5 | 0 |
| 05-reading-ai-code | 56–66 | 2 [56, 60] | 0 | 8 | 1 [59] |
| 06-verification-under-automation | 67–71 | 0 | 0 | 3 | 2 [68, 70] |
| 07-communication-while-you-delegate | 72–78 | 0 | 0 | 4 | 3 [73, 74, 75] |
| 08-anti-patterns | 79–81 | 0 | 0 | 3 | 0 |
| 09-agentic-workflows | 82–88 | 0 | 0 | 6 | 1 [85] |
| 10-evaluating-ai-output | 89 | 0 | 0 | 1 | 0 |
| 11-provenance-accountability | 90–95 | 0 | 0 | 4 | 2 [90, 91] |
| 12-interview-craft-transfer | 96–101 | 0 | 0 | 6 | 0 |
| demo JSON (13 files) | 102–117 | 0 | 0 | 16 | 0 |
| companion `.md` | 118–120 | 0 | 0 | 3 | 0 |
| **Total** | **120** | **3** | **5** | **91** | **21** |

Every row was acted on. Rows where the outcome differs from the inventory's action:

- **VERIFY rows that became G or C because no primary source turned up:**
  - [44, 48] "preregistration, not prompt theater" as the field's "design frontier": a web search
    found no use of the phrase anywhere. It is this guide's own slogan, now presented as the
    guide's thesis without the attribution.
  - [58, 79, 103] "failing while the code looks fine" as a "documented" failure: it is the
    guide's own name for it (it comes from the owner's research notes, which give no URL).
    Now "this guide's name for the characteristic AI-assisted failure".
  - [83] "agentic tools … now mainstream": reduced to the capability, with no adoption claim.
  - [90, 94, 95, 115] "regulated sectors increasingly require provenance" / "mandatory": no
    named regulator or standard was found in a short search. The research_debt sentence is cut;
    the rest is conditional ("where an audit applies, the … chain is what gets examined").
  - [17, 29, 100] "some rounds ban AI; others assume it": W00 keeps it as dated (Anthropic's
    guidance in a callout). W01 and W12 now use conditional wording ("where a round forbids the
    assistant …") and point to Chapter 0.
- **DATE rows that became G:** [15] Meta and Google are dropped from W00's industry variation;
  the Google pilot callout lives in W01. [50, 84, 86] W04's research_debt and W09 no longer name
  Canva; W09 points back to W04's callout. [57, 66] W05 no longer names Google; a Canva callout
  (official) on reading and comprehension replaces it.
- **C7 (Meta "rely solely on prompting → you fail"):** no Meta page and no quotable report
  turned up (only prep-site blogs, T3). The quote is removed at W00:21-22, W00:103-104 and
  W01:121-122. The durable point stays as the guide's judgment: prompt fluency alone is not
  what a round judges.
- **C6 (Google ~75%):** the primary page was found and cached, and the figure moved into a
  callout quoting it. "Major shops" is gone: it is one company's figure, for new code only.

Fixes beyond the inventory, in the same families:
- W00:68: "2026-style … expected" now says rules are set round by round, and that you ask.
- W02: "best cost asymmetry in all of engineering" now reads "one of the best"; "few
  operationalize" now reads "hard to operationalize".
- W02, made consistent (the parent's note): the description, research_debt, LOS WAI-2.1 and the
  Pitfall now all say "unless asked to question the request, often proceeds", which matches
  :136-137 ("Asked this way, a model will often surface …").
- W07: "highest-value sentence" now reads "among the most valuable"; "most separates" now
  reads "separates".
- W08:170: "not an acceptable audit answer" now reads "names no one who checked".
- W12: the YouWillLearn bullet, the Pitfall title and LOS WAI-12.1 now say "quiet stages" and
  "tend to". "The rubric is what's scored on any AI-assisted task" (W12:137-139 and
  `capstone_round_demo.json` transfer item) now reads "applies to".
- `capstone_round_demo.json:9,14,15`: the claim that the rubric weights three dimensions most
  is gone; the series weights only Communication.
- `interview_signal_demo.json:29` and `reading_ai_code_demo.json:3`: superlatives and "fluent by
  construction" softened.
- `companion/working-with-ai/README.md:11-12`: the rubric is no longer "the way an interviewer
  would" score you.
- **New callouts that add sourced evidence:**
  - W01 stakes-rise: Jane Street, campus onsites, a trial; most rounds unchanged.
  - W05 reading-is-hard: Canva on reading and comprehension.
  - W05 fluency-trap: a paragraph on the Perry et al. study, scoped to security.

Frontmatter, all 13 chapters:
- `last_verified: 2026-12-07`, a `volatility` key (it did not exist before), the authoring model
  appended to `ai_tools`, and a `corrected` entry in `audit_history`.
- `volatility` is `stable-principle` for all chapters except W02 and W09, which are
  `architectural-pattern` because they make hedged claims about assistant behaviour.
- `sources:` is filled in for W00, W01, W03, W04 and W05; the others stay `[]` because they no
  longer make a perishable claim.

## 2. Proposed CORRECTIONS.md changes

- **C5: more locations, all corrected in this wave.**
  - The C5 family as listed: W00:23 and :134, W01:127-128, W07:6, :18-19 and :94-96.
  - Not yet listed in C5: W00:180 ("the #1 documented failure mode") and W06:174-175 ("is where
    the most offers are actually lost").
  - Also the reworded rankings: W00:133 ("the stage candidates most often skip"), W00:167 ("a top
    failure mode"), W06:179-180 and W07:6 ("the one most strong candidates underweight").
- **New C17: clarification's ranking and its rate.**
  - **Was:** "The second-most-common documented interview failure mode is jumping in without
    understanding the problem" (W02:21-22); "skipping it is the second-most-common reason strong
    candidates are cut" (W02:102); "The restatement alone catches half of all misunderstandings"
    (W02:119).
  - **Now:** no ranking and no rate. Asking the question is itself signal; the restatement gives
    the other person a chance to say "no, that's not it" before anything is built.
  - **Evidence:** the same as C5. `_gather_new_topics_2026-06-03.md` and the review of
    2026-06-14 ("clarification = #2 failure") give no URL. No source was found.
- **C6: Now, with evidence (corrected in this wave).**
  - **Now:** Google's CEO wrote on 2026-04-22: "Today, 75% of all new code at Google is now
    AI-generated and approved by engineers, up from 50% last fall." The figure sits in a
    callout as one company's count, for new code only.
  - **Evidence:** the quote above, from
    [Google blog](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/).
- **C7: Now, and new locations.**
  - **Now:** "No source found. Neither a Meta page nor a quotable report carries the line; do not
    quote it. State the durable point (prompt fluency alone is not what is judged) as the guide's
    own."
  - **Corrected in this wave:** W00:21-22, W00:103-104, W01:121-122.
  - **Still carrying it** (the llm-app-engineering writer's): LAE `12-interview-craft-transfer.mdx:126-127`
    and `interview_craft_demo.json:28`.
- **C8: new locations, all corrected.**
  - Chapters: W00:19-20 and :214-215; W01:6, :38 (WAI-1.1), :62, :93 (company names
    removed, with a Canva callout that shows its list is its own); W06:18-19; W12:137-139.
  - Companion and demo: `review-rubric.md:3`, `README.md:11-12`, and `capstone_round_demo.json`
    (the transfer item).
- **C9: one more location.** W00:68 ("You're allowed — expected — to use an AI assistant")
  now says that rules are set round by round. **Evidence:** "This is all you–no AI assistance
  unless we indicate otherwise." —
  [Anthropic candidate AI guidance](https://www.anthropic.com/candidate-ai-guidance).
- **New C18: "preregistration, not prompt theater" is this guide's own phrase.**
  - **Was:** "The design frontier of AI-assisted-coding assessment is 'preregistration, not prompt
    theater'" (W03:18-19); "the chapter the interview frontier actually targets" (W03:130-132).
  - **Now:** the guide's own thesis, not the field's position.
  - **Evidence:** the phrase appears in the owner's research notes
    (`_gather_new_topics_2026-06-03.md`, with no URL). A web search for the exact phrase on
    2026-12-07 found no use of it. There is no page to quote, so record it as an absence.

## 3. Proposed lint rows

`scripts/freshness/known_false.tsv`. Columns: id · pattern · fixture · source · note.

| id | pattern | fixture | source | note |
|---|---|---|---|---|
| `number-one-documented-reason` (widen) | `#1 documented (rejection\|reason\|failure)` | `the #1 documented failure mode` | REVIEW_FINDINGS_2026-06-10.md | C5. Widened to catch W00:180. |
| `most-offers-lost` | `where the most offers are (actually )?lost` | `is where the most offers are actually lost` | REVIEW_FINDINGS_2026-06-08.md | C5. A ranking with no source. |
| `second-most-common-failure` | `second[- ]most[- ]common[^.]{0,60}(failure\|reason\|cut\|reject)` | `The second-most-common documented interview failure mode is jumping in without understanding the problem.` | REVIEW_FINDINGS_2026-06-14.md | C17. A ranking with no source. |
| `half-of-misunderstandings` | `half of all misunderstandings` | `The restatement alone catches half of all misunderstandings` | REVIEW_FINDINGS_2026-06-14.md | C17. A rate with no source. |
| `documented-ai-rubric` | `documented (ai-assisted \|assessment )+rubric` | `The documented AI-assisted rubric weights verification & debugging` | REVIEW_FINDINGS_2026-06-14.md | C8. Catches the form that names no company. |
| `rely-solely-prompting` | `rely solely on prompting` | `"Rely solely on prompting → you fail" is a reported quote` | REVIEW_FINDINGS_2026-06-14.md | C7. No source found. It will hit LAE 12:126-127 and `interview_craft_demo.json` until that guide is corrected. |
| `design-frontier-prompt-theater` | `frontier[^.]{0,60}prompt theater` | `The design frontier of AI-assisted-coding assessment is "preregistration, not prompt theater"` | CORRECTIONS C18 | C18. The guide's own phrase, not the field's. |

`scripts/freshness/dated_names.tsv`. Optional: the chapters now name these publishers only
inside callouts.

| id | pattern | kind | note |
|---|---|---|---|
| `business-insider` | `\bBusiness Insider\b` | company | A publisher. Cite it inside a callout and label it secondary. |
| `stack-overflow` | `\bStack Overflow\b` | company | The Q&A site and its developer survey. Removed from W04:72. |

## 4. Computed demos and companion code

- **Computed demos:** this guide has none, so nothing changes.
- **Companion files:** I edited `companion/working-with-ai/` directly, as the parent agent
  allowed: `review-rubric.md:3` and `:40-41`, `preregistration.md:31`, `README.md:11-12`.
  These are workflow markdown, not code.

## 5. `claims.yml` chapter lists

- `claim_google_pilot_not_rollout`: change `chapters` from `[working-with-ai/00-why-working-with-ai,
  working-with-ai/05-reading-ai-code]` to `[working-with-ai/01-what-interviewers-test]`. W00 and
  W05 no longer mention the pilot; W01's callout cites the same Tekedia URL.
- `claim_anthropic_team_level`: keep `working-with-ai/00-why-working-with-ai`. W00 cites only the
  candidate-guidance URL; the narrower staged claim `claim_wai_anthropic_ai_unless_indicated`
  carries the exact wording.
- `claim_greenhouse_us_63`: not used by this guide.

## 6. Open questions for the integrator

1. **The C5 source.** I removed the ~40–45% figure and every ranking. I did not search for the
   "~50-hire review": the guide's argument doesn't need it.
2. **Meta.** I found no T1 or T2 source fit to quote for Meta's AI-enabled round; secondary
   coverage exists (TechRadar, citing 404 Media), but the guide does not need it. The Interview
   Loops guide (Wave 2) may want it.
3. **`freshness:` for W05.** It now rests partly on an experimental result (Perry et al.). Should
   it become `experimental-result`? I left it as `literature-survey`.
4. **Callout dates.**
   - Anthropic's callout uses `asOf="2025-07-10"` (the page's "Last updated"), so it prints a 2025
     date for a page read on 2026-12-07.
   - Jane Street's post (2026-11-02) says "this summer"; the callout writes "summer 2026".
5. **Draft status.** All chapters remain `draft: false`, which the brief did not ask me to change.
   The edits are therefore live on the next merge.

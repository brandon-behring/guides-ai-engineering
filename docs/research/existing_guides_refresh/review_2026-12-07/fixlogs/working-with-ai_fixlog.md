# Review-fix log: working-with-ai

Fixer: Claude Opus 5.5, 2026-12-07, on `wave1/correct-and-cite`; no git command run, no build run.
Edited: the 13 chapters in `src/content/working-with-ai/`, five authored demos
(`communication_demo`, `capstone_round_demo`, `reading_ai_code_demo`, `prompting_demo`; no
other demo changed), and the three staging files. Line numbers below are the findings file's.

Totals: 4 must-fix and 22 should-fix. **26 fixed, 0 declined, 0 already fixed, 0 integrator**
(three of the fixes need an integrator follow-up, listed in § 3). 21 of 22 nits applied.

## 1. Must-fix and should-fix findings

- `05-reading-ai-code.mdx:122` (also :6, :24-25) (facts, must-fix) — fixed: :122 now reads "More confidence, less security: what the fluency trap predicts, though the study measured security and confidence, not the code's polish." The description and `research_debt_addressed` no longer use a colon to make the study the evidence for "polish invites trust". They now say polish "can invite trust it hasn't earned", then "One user study on security tasks found a related gap: …". The paragraph now opens "A related gap has been measured, for security."
- `02-clarify-before-you-code.mdx:83-84` (also :6, :20-22, :38, :140) (facts, must-fix) — fixed by rewriting, with no source staged: each sentence now states a capability, not a frequency. Description: "can pick an interpretation and proceed". `research_debt_addressed`: "the model can proceed on a vague or wrong one". WAI-2.1: "fast, without asking". Pitfall: "An assistant need not: it can infer a reasonable interpretation and execute it confidently, and unless you ask it to question the request, you can't count on the pushback." :140: "a model can surface the dedup-key ambiguity …". The chapter no longer asserts any rate, so `sources: []` stands.
- `12-interview-craft-transfer.mdx:190` (pedagogy, must-fix) — fixed: the heading is now `## Stretch: run the loop where the stakes are low`. The closing sentence was replaced with the finding's two sentences ("Pick one real task this week, run all six stages on it, and score yourself with `review-rubric.md`. The stage you dropped is your rehearsal target, and that is a problem this capstone could not solve for you."). There is no "Next:" line.
- `01-what-interviewers-test.mdx:67` (pedagogy, must-fix) — fixed: the prerequisites now end "This chapter is what an AI-assisted round can observe when you do, and how this series scores it." The title stays, so the bridge in the :99 finding below was added.
- `src/data/communication_demo.json:9,:14` (demos, should-fix) — fixed: "so I'm fuzzy-matching on name and email, not exact rows", matching `reading_ai_code_demo` ("fuzzy match on name + email"). `07-communication-while-you-delegate.mdx:106-107` had the same impossible key ("matching on normalized name+email") and now says the same.
- `05-reading-ai-code.mdx:118-121` (facts, should-fix) — fixed: "In a large-scale user study on security tasks, first reported in 2022 and run with an AI code assistant built on a model of that time, …". "Controlled" is gone. Staged claim `claim_wai_perry_study_scope` carries the scope, the model and the arXiv submission date.
- `00-why-working-with-ai.mdx:139-140` (facts, should-fix) — fixed, together with the pedagogy finding on the same line below: "because it is easily dropped under pressure, and because it is the stage that makes the other five visible: an observer sees your actions, but sees your reasoning only if you say it."
- `12-interview-craft-transfer.mdx:73-78` (also :6, :38, :62; `capstone_round_demo.json:9,:14-16`) (facts, should-fix) — fixed: the ranking is gone everywhere it appeared.
  - The description now says the two quiet stages "are the easy ones to drop".
  - The Pitfall title is now "Under pressure, the quiet stages are the easy ones to drop".
  - The opener's reveal paragraph ("The two most at risk are the quiet ones …") is cut. Its content (the stages the rest of the round depends on; code feels like progress, talking like a tax; hire versus "seemed to get lucky") now sits in the Pitfall. This also brings W12 into line with the guide-wide Predict fix below.
  - Demo: "the stages that are easy to drop under pressure" (twice), and "where pressure makes them easy to skip".
- `06-verification-under-automation.mdx:181-182` and `07-communication-while-you-delegate.mdx:6` (facts, should-fix) — fixed: W06 now says "one that is easy to underweight when the code is going well", and W07 says "easy to underweight when the code is going well".
- `11-provenance-accountability.mdx:110` (also :6, :20, :76-77) (facts, should-fix) — fixed: ":110" is now "\"The model decided\" names no one who checked; the record does."
  - The description now says "is not an explanation or an excuse, and in an audit it names no one who checked".
  - `research_debt_addressed` now says it "reads as deflection in a postmortem, collapses in code review, and in an audit names no one who checked".
  - The Pitfall uses the same wording.
- `09-agentic-workflows.mdx:169-170` and `08-anti-patterns.mdx:173` (facts, should-fix) — fixed: both now begin "where an audit applies, …".
- `01-what-interviewers-test.mdx:140-142` (facts, should-fix) — fixed: the callout now reads "as generating code has become \"arguably cheaper than ever\", …". The quote is carried by the staged claim `claim_wai_jane_street_arguably_cheaper`. Amending the text of `claim_wai_jane_street_campus_trial` in `claims.yml` is the integrator's job (§ 3).
- `04-strategic-prompting.mdx:98-99` (facts, should-fix) — fixed: "When a prompt underperforms, look first for a missing piece of spec, not a cleverer sentence."
- `08-anti-patterns.mdx:123` (facts, should-fix) — fixed: "the trusted model was right the last few times".
- `02-clarify-before-you-code.mdx:191-192` (facts, should-fix) — fixed: "it can be the binding requirement that reshapes the whole design."
- `12-interview-craft-transfer.mdx:185` (facts, should-fix) — fixed: "**Startups** — where the round is a pairing session or a take-home, the craft is making your loop legible: out loud in the pair, and in a PR or a short write-up for the take-home."
- `01-what-interviewers-test.mdx:99` (pedagogy, should-fix) — fixed, with one change to the proposed wording. The section now opens "Whatever rubric a given employer uses, the format fixes what any interviewer can observe: with the code supplied by the assistant, only four things differed between the two candidates. This series scores those four. …". The proposal opened "No employer publishes a shared rubric", which is an unsourced claim of absence (rule 1), so it was replaced.
- `00-why-working-with-ai.mdx:139` (pedagogy, should-fix) — fixed, merged with the facts finding above. The pedagogy wording kept "most easily dropped", a C5 ranking, so the merged sentence drops "most".
- `05-reading-ai-code.mdx:122` (pedagogy, should-fix) — fixed, merged with the first must-fix: the sentence now says the result is "what the fluency trap predicts", not that the trap was "measured".
- `00-why-working-with-ai.mdx:227` (pedagogy, should-fix) — fixed: "where the four things an observer can see you do in an AI-assisted round become the rubric every chapter grades against." The proposal's "— and nothing else —" was left out: Ch 1 claims only that four things differed between the two candidates, not that nothing else is observable.
- `12-interview-craft-transfer.mdx:172` (pedagogy, should-fix) — fixed: the lead-in is the finding's sentence, and the Communication bullet is tagged *(weighted)*. Checked against `companion/working-with-ai/review-rubric.md:35`: "count this dimension double when totaling".
- `12-interview-craft-transfer.mdx:39` (pedagogy, should-fix) — fixed: WAI-12.1 (anchor `mock-round`) now reads "Identify the decisions a deliberately ambiguous AI-assisted prompt hides, and plan the first five minutes (what to confirm, what to commit, what to say), so the quiet stages that are easy to drop under time pressure come first." YouWillLearn bullet 1 matches it. The proposal's "drop first" was replaced, as in the facts finding at :73-78.
- `01-what-interviewers-test.mdx:182` (pedagogy, should-fix) — fixed: "which is why it gets its own chapter (Ch 3), right after clarify."
- `03-preregistration.mdx:101` (pedagogy, should-fix) — fixed: "This is the habit the rest of the loop leans on, because it's what makes the *next* two stages …". Ch 2 keeps "highest-ROI".
- `10-evaluating-ai-output.mdx:122` (pedagogy, should-fix) — fixed.
  - New text: "A judge has biases of its own (position, verbosity, and a tendency to score its own outputs above others' that humans rate as equal), so debias it as the Evaluation guide's LLM-as-judge chapter shows, and don't let the model that generated the output grade it."
  - The self-preference wording is the "Now" form of C23, not the proposal's "a preference for its own model's output".
  - `sources:` now cites the ledger URLs behind `claim_eval_judge_biases` (arXiv 2306.05685) and `claim_eval_self_preference` (arXiv 2404.13076).
- `02-clarify-before-you-code.mdx:79` and 04, 05, 06, 07, 08, 09, 10, 11 (pedagogy, should-fix) — fixed: each opener now ends at its bolded Predict question.
  - Where the Pitfall did not already carry a piece of the deleted reveal, that piece moved into the Pitfall: W02 (decided at a question you didn't ask), W06 (the case everybody designed for), W08 (ungoverned speed, happy-path green, standard-less talk; the follow-up question tells them apart), W09 (the code mostly works) and W11 (the sentence moves responsibility to the tool; "I approved it").
  - W10's "you'd have to read nearly all of them to be sure" moved into its Pitfall.
  - W12 was not listed in the finding but got the same treatment (see :73-78 above).

Nits applied (21 of 22):
- **W10:** "biased toward fine" / "infeasible and biased"; the guide names (in the description and at the first body mention, and in W09's "Next:" line); the demo-policy note.
- **W03:** :6 "before you know the outcome"; :94-95 "limits"; :141 "the after-the-fact test".
- **W00:** :216 the company states the exception; :100 *approved by engineers*, completed as "the step that stays with a person, and the one this guide is about" (the source's own words carry it); the Stretch title.
- **W01:** :144-145 "Most rounds, it says, will remain"; the :6 description.
- **W05:** :66 "can lower your scrutiny"; :65 LOS 5.1 and the description now say "harder than writing it"; the Big-tech segment, worded "reading AI output is that same review, applied to code no one on the team typed" in place of the proposal's unsourced "at a volume no one used to face".
- **W06:** :177 the observer sees your actions but not your reasoning; the :6 stage list.
- **W07:** :111 the summary line; :183 "the costume the next chapter's anti-patterns wear".
- **W11:** :86 "fails in all three places".
- **W02:** :141 the duplicate sentence deleted.
- **W12:** :61 the chapter ranges; :114 the stray space.

Not applied: the Canva URL redirect. Changing the cited URL would need a ledger change.

Same family, beyond the findings:
- `prompting_demo.json:15`: "often a reasonable one, rarely the one you actually meant" is now "possibly a reasonable one, but not necessarily the one you actually meant". It was an unsourced rate of model behaviour, the same family as the W02 must-fix.
- `communication_demo.json:22,27`: the correct answer's "usually hides" is now "can hide".
- `reading_ai_code_demo.json:15`: "polish invites trust" is now "polish can invite trust", in step with WAI-5.2 and the W05 description.

## 2. Blind-check passages changed

- **B05** (W00, the Google 75% callout): only the closing sentence changed ("Note the three words before the comparison: *approved by engineers* — the step that stays with a person, and the one this guide is about."). The quote and the figure are unchanged.
- **B06** (W00, Anthropic's candidate guidance callout): only the closing sentence changed ("The company sets the default and says when a round is an exception."). The quotes are unchanged.
- **B07** (W01, the Gemini-assisted round callout): not changed.

## 3. Requests for the integrator

1. **`claims.yml`, the `chapters:` lists.** Add `working-with-ai/10-evaluating-ai-output` to `claim_eval_judge_biases` and to `claim_eval_self_preference`. W10 now cites both URLs.
2. **`claims.yml`, the text of `claim_wai_jane_street_campus_trial`.** "as generating code got cheaper" should become "as generating code has become arguably cheaper than ever". The staged claim `claim_wai_jane_street_arguably_cheaper` carries the excerpt; you can instead merge its evidence into the existing claim and drop the staged one.
3. **Staging manifest header.** `build_ledger.py --check … --extra-manifest staging/<guide>_cache_manifest.yml` failed with "manifests disagree on cache_root: ['None', '~/Claude/research_cache']", because the staging header has no `cache_root`. I added `cache_root: ~/Claude/research_cache` to `staging/working-with-ai_cache_manifest.yml`, after which the check exited 0. The other three staging manifests have the same header, so their checks will fail the same way.
4. **`CORRECTIONS.md`** (Was / Now / Evidence; quotes are word for word).
   - **C5, more corrected locations (reworded rankings the lint missed):**
     - `working-with-ai/00-why-working-with-ai.mdx:141`: "it is the stage most easily dropped under pressure".
     - `06-verification-under-automation.mdx:185`: "the easiest one to underweight".
     - `07-communication-while-you-delegate.mdx:6`: "the easiest to underweight".
     - `12-interview-craft-transfer.mdx:73`: "The two most at risk are the quiet ones"; :78 "Under observation, the quiet stages drop first"; :6 and :38 "the first to drop" / "the first stages to drop".
     - `03-preregistration.mdx:102`: "the single highest-leverage habit in the guide".
     - `04-strategic-prompting.mdx:99`: "the durable fix is almost never a cleverer sentence".
     - `08-anti-patterns.mdx:126`: "the trusted model is usually right".
     - `02-clarify-before-you-code.mdx:195`: "it's frequently the binding requirement".
     - `src/data/capstone_round_demo.json:15`: "exactly where pressure makes people skip them".
   - **C17, a third form (how often an assistant asks clarifying questions):**
     - **Was:** "An assistant, unless you ask it to question the request, often doesn't. It infers a reasonable interpretation and executes it confidently." (`working-with-ai/02-clarify-before-you-code.mdx:83-84`). Also "a model will often surface the dedup-key ambiguity" (:143) and "often picks an interpretation and proceeds" (:6).
     - **Now:** a capability, not a rate: an assistant can pick an interpretation and proceed without asking, so you can't count on it pushing back unless you ask it to question the request.
     - **Evidence:** an absence. The chapter had `sources: []` and no ledger claim covers the rate. This pass searched for no source, because the chapter's argument needs only the capability.
   - **New entry: Perry et al. measured security and confidence, not polish.**
     - **Was:** "In a controlled user study, participants with access to an AI code assistant wrote significantly less secure code … More confidence, less security: the fluency trap, measured." (`working-with-ai/05-reading-ai-code.mdx:120-124`). The description gave the study as evidence that "polish invites trust it hasn't earned".
     - **Now:** a large-scale user study on security tasks, first reported in 2022 with an assistant built on a model of that time. Its result is consistent with the fluency trap; it did not measure polish.
     - **Evidence:** "We conduct the first large-scale user study examining how users interact with an AI Code assistant to solve a variety of security related tasks across different programming languages. Overall, we find that participants who had access to an AI assistant based on OpenAI's codex-davinci-002 model wrote significantly less secure code than those without access." — [Perry et al., arXiv 2211.03622](https://arxiv.org/abs/2211.03622) ("Submitted on 7 Nov 2022").
   - **C8, one more location:** `working-with-ai/01-what-interviewers-test.mdx:67`, the prerequisites "This chapter is what an interview scores when you do.", is now "what an AI-assisted round can observe when you do, and how this series scores it."
5. **`scripts/freshness/known_false.tsv` rows** (id · pattern · fixture · source · note). Each pattern matches nothing in `src/content`, `src/data` or `companion` today (grep, 2026-12-07).

   | id | pattern | fixture | source | note |
   |---|---|---|---|---|
   | `most-easily-dropped` | `(stage\|one) most easily dropped` | `it is the stage most easily dropped under pressure` | REVIEW_FINDINGS (Wave 1 review) | C5. A ranking with no source. |
   | `easiest-to-underweight` | `the easiest (one )?to underweight` | `the easiest one to underweight when the code is going well` | REVIEW_FINDINGS (Wave 1 review) | C5. Reworded from "the one most strong candidates underweight". |
   | `quiet-stages-drop-first` | `quiet (stages\|ones)[^.]{0,40}(drop first\|first to drop\|most at risk)\|most at risk are the quiet` | `The two most at risk are the quiet ones` | REVIEW_FINDINGS (Wave 1 review) | C5. A ranking of candidate behaviour with no source. |
   | `fluency-trap-measured` | `fluency trap, measured` | `More confidence, less security: the fluency trap, measured.` | https://arxiv.org/abs/2211.03622 | Perry et al. measured security and confidence, not polish. |
   | `not-an-audit-answer` | `(is )?not an? (acceptable )?audit answer` | `"The model decided" is not an audit answer; the record is.` | REVIEW_FINDINGS (Wave 1 review) | No source for what audits accept; say it names no one who checked. |

6. **Nothing for computed demos, components or companion code.**

## 4. Staged claims and caches

- `claim_wai_perry_study_scope` (W05): the study's scope (the first large-scale user study, on security-related tasks), the model behind its assistant, and the arXiv submission date (7 Nov 2022). Three excerpts from `https://arxiv.org/abs/2211.03622`, which was already cached.
- `claim_wai_jane_street_arguably_cheaper` (W01): "As generating code has become arguably cheaper than ever", from `https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/`, which was already cached.
- No new pages were cached. The staging manifest has no entries; its header gained `cache_root` (§ 3, item 3).

## 5. Checks (run 2026-12-07, after the last edit)

| Check | Result |
|---|---|
| `node scripts/research/check_mdx.mjs src/content/working-with-ai/*.mdx` | 13/13 compiled |
| `python3 scripts/freshness/known_false.py` | 0 matches of 51 phrases; 0 stale baseline rows |
| `python3 scripts/check_dated_names.py` | 0 hits of 48 names |
| `python3 scripts/research/check_chapter_sources.py --guide working-with-ai` | 0 citations outside the ledger |
| `build_ledger.py … --check staging/working-with-ai_claims.yml --extra-manifest staging/working-with-ai_cache_manifest.yml --content-root src/content` | 2 claims, 4 evidence entries, 4 anchored links; exit 0 |
| Every edited ScenarioQuiz parses as JSON, and its `correct` is one of its `candidates` | yes |

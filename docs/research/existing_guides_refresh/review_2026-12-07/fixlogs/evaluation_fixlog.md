# Fix log: evaluation (Wave 1 review-fix pass, 2026-12-07)

Findings file: 6 must-fix, 36 should-fix, 37 nit. Line numbers below are the findings file's.

## 1. Must-fix and should-fix findings, in findings order

- src/content/evaluation/02-threshold-tradeoff.mdx:71 and :132 (math, must-fix) — fixed: the opener now reports **93% accuracy** and the Pitfall reads "If 92% of transactions are legitimate, a model that flags nothing … is 92% accurate … so your 93% is about a point above doing nothing". That matches `threshold_demo.json` (prevalence 0.0835, flag-nothing accuracy 0.9165, best accuracy 0.9305 at t = 0.75), so ":132 the same … classifier from the opener" now holds.
- src/data/benchmark_demo.json:15 (demos, must-fix) — fixed: "(LiveBench is built from recent sources and updated monthly)" is now "(sets built from questions newer than the model's training data, as the LiveBench paper describes)"; no cadence in durable text. The Ch 8 table's LiveBench cell no longer says "updated monthly" either ("frequently updated questions from recent sources", the paper's own words).
- src/content/evaluation/08-benchmark-literacy.mdx:127 (facts, must-fix) — fixed with the reviewer's wording: "The Chatbot Arena paper does not rank by online Elo: it fits Bradley–Terry coefficients to the votes, and says they replaced the Elo scores of its earlier interface …". (B09)
- src/content/evaluation/00-why-evaluation.mdx:52 (pedagogy, must-fix) — fixed: all §5 elements added in order, current content kept. `<YouWillLearn>` with the three suggested bullets; the "I built a RAG bot" opener (heading now "is not an answer") with a Predict prompt; `<Pitfall title="Naming a tool is not an evaluation">`; the three anchors now sit on the line below `##` headings (the intro paragraphs became "## Judgment is the part you can't rent", which carries `eval-why-scarce`); a new authored `ScenarioQuiz` (`src/data/why_evaluation_demo.json`, three candidate answers to "How did you know it was good?", correct answer first); `<Practice id="why-eval-answer">` with "One defensible answer"; `## How this is graded` naming Evaluation Rigor as the weighted dimension; a three-segment `### Industry variation`; `## Stretch: grade your own last project`, handing off to Chapter 1. The Stretch is not titled "the metric that looked fine" as suggested, because Chapter 1's Stretch already has that title.
- src/content/evaluation/12-eval-strategy-capstone.mdx:204 (pedagogy, must-fix) — fixed: `## Stretch: evaluate the system before you build it` inserted before "Where to go next". It hands off to `/ai-engineering/chapters/llm-app-engineering/rag-end-to-end/` (`draft: false`). The hint differs from the suggested one: steps 1, 3 and 5 and the metric half of step 2 need no system (choosing a grading method, step 3, needs none either); the operating point in step 2 needs a model's scores, so it waits.
- all chapters with anchored headings, e.g. 10-agentic-task-eval.mdx (render, must-fix) — already fixed. One leftover of the same bug that the anchor regex could not catch: `12-eval-strategy-capstone.mdx:110` had `## A worked mock {/* the synthesis */}`, a non-anchor comment on a heading line, which would print in both tables of contents. I removed the comment.
- src/content/evaluation/02-threshold-tradeoff.mdx:126 (math, should-fix) — fixed: "Recall falls to 1/3 — and here precision falls too, to 1/2, because the example you dropped was a true positive. … Precision is not monotone in the threshold, which is why you sweep it." (checked: at t = 0.7, TP = 1, FP = 1, FN = 2).
- src/content/evaluation/02-threshold-tradeoff.mdx:147 (math, should-fix) — fixed: the NoteBox now quotes the demo's values, "AUC 0.88" and "average precision 0.50". Recomputed from the generator's seed: rank AUC 0.883 (trapezoid over the JSON sweep also 0.883), `mini_eval.average_precision` 0.505.
- src/content/evaluation/09-rag-evaluation.mdx:102 and :224 (math, should-fix) — fixed: both now say "hit@5 is 0.6, so 40% of answerable questions never get a relevant chunk", and `hit_at_k` (in `mini_eval.retrieval`) is added to the chapter's code block so the term is defined.
- scripts/build_demo_data.py:275 and 04-calibration-reliability.mdx:138, :147 (demos, should-fix) — fixed in the chapter: "nearly the same ranking" and "both models rank nearly the same way". The generator note is the integrator's (section 3).
- src/data/benchmark_demo.json:32-40 (demos, should-fix) — fixed: kept the plausible distractor and added to the explanation that contamination is a real worry for an old public set too, but that even a clean HumanEval score says little about your codebase, so construct validity is the sharper reason. The note asks for "the single sharpest reason", and the component labels a wrong pick "The sharper catch:", so the item now marks the pick as weaker rather than false.
- src/content/evaluation/06-reference-based-vs-free.mdx:119-121, 08-benchmark-literacy.mdx:172-173, claims.yml claim_swebv_flawed_tests (facts, should-fix) — fixed in both chapters: Ch 8's callout now says OpenAI "audited a 27.6% subset of the dataset, problems that models often failed to solve, and found that at least 59.4% of the audited problems had flawed test cases"; Ch 6 no longer gives the number (see the pedagogy finding below). Staged `claim_eval_swebv_audit_subset`. The claim text in claims.yml is the integrator's (section 3). (B01, B26, B11)
- src/content/evaluation/12-eval-strategy-capstone.mdx:6, :152-153 (facts, should-fix) — fixed: description "with this series' four-dimension rubric as the scorecard you self-assess against"; body "because this series grades every eval-design answer on them".
- src/content/evaluation/07-llm-as-judge.mdx:82-83 (facts, should-fix) — fixed: cut "which slot it favors depends on the judge"; the Pitfall now says only "(position bias)". (B13)
- src/content/evaluation/12-eval-strategy-capstone.mdx:164-166 (facts, should-fix) — fixed: "one weak pattern is high on Technical Correctness …".
- src/content/evaluation/08-benchmark-literacy.mdx:177 and :117 (facts, should-fix) — fixed: "Another repository-level benchmark churned in turn: **SWE-Bench Pro V2** …"; the table row is "SWE-bench and later repository-level sets".
- src/content/evaluation/08-benchmark-literacy.mdx:186-188 (facts, should-fix) — fixed: "Goodhart's law, as originally formulated (quoted by Manheim and Garrabrant, 2018), says …". (B14)
- src/data/benchmark_demo.json:15 (facts, should-fix) — fixed by the same edit as the must-fix above: the LiveBench design is attributed to its paper and the monthly cadence is gone.
- src/content/evaluation/08-benchmark-literacy.mdx:118 (currency, should-fix) — fixed: the Terminal-Bench 2.0 row says "later versions changed the tasks (below)", and a new dated callout (href `https://www.tbench.ai/news`, accessed 2026-12-07) gives 2.1 (May 2026: fixed issues in 28 of the 89 tasks), 3.0 (July 2026: harder, 74 tasks in its first release), 4.0 (August 2026: recalibrated resources, fixed tasks, removed saturated ones) and the 4.1 listing (November 2026). Staged `claim_eval_terminal_bench_versions`.
- src/content/evaluation/08-benchmark-literacy.mdx:119 (currency, should-fix) — fixed: the τ²-bench row says "later releases changed the tasks (below)", and a dated callout (the repository README, accessed 2026-12-07) gives τ³-bench (v1.0) with "75+ task fixes", then τ-bench 2.0, whose scores "are not comparable with the 1.x leaderboard". Staged `claim_eval_tau_bench_versions`.
- src/content/evaluation/08-benchmark-literacy.mdx:120 (currency, should-fix) — fixed: the OSWorld row says "a longer-horizon successor exists (below)", and a dated callout (arXiv 2606.29537, asOf 2026-07-13, its v2) describes OSWorld 2.0 as 108 long-horizon workflows. Staged `claim_eval_osworld_2`. I left out "OSWorld-Verified": the reviewer had only a search lead, and I opened no primary page for it.
- src/content/evaluation/08-benchmark-literacy.mdx:29, :133 (currency, should-fix) — fixed: the callout `href` and the `sources:` row now point at `https://arena.ai/about` (cached; it still holds "Arena (formerly LMArena)" and "The platform, previously known as Chatbot Arena"). Staged `claim_eval_arena_about_arena_ai`. Retiring the old lmarena.ai claim and fixing C19's link are the integrator's (section 3).
- src/content/evaluation/07-llm-as-judge.mdx:168 (pedagogy, should-fix) — fixed: "**Evaluation Rigor** — the weighted dimension here: …".
- src/content/evaluation/08-benchmark-literacy.mdx:165 (pedagogy, should-fix) — fixed with the reviewer's wording: broken test checks are now named as a construct-validity failure, so "went through all three" matches the chapter's three threats.
- src/content/evaluation/08-benchmark-literacy.mdx:111 (pedagogy, should-fix) — fixed: the Family column now uses the five LOS families (Knowledge, Reasoning, Code, Agentic, Preference) plus "Cross-cutting", with the sub-type in parentheses in the Benchmark cell. LOS EVAL-8.1's statement and the YouWillLearn bullet add "plus cross-cutting batteries" (the id and anchor are unchanged). One change from the suggestion: GDPval is under Cross-cutting, not Agentic. Its paper describes work activities across 44 occupations ("GDPval covers the majority of U.S. Bureau of Labor Statistics Work Activities for 44 occupations"), not an agent acting in an environment.
- src/content/evaluation/09-rag-evaluation.mdx:184 (pedagogy, should-fix) — fixed: "Turning down sampling randomness is not the fix: an unsupported claim can be the model's single most likely output, so grounding has to be checked, not sampled away." With that, nothing in the chapter cites the three vendor sampling pages, so I removed their three `sources:` rows. Taking `evaluation/09` out of `claim_sampling_params_effort` is the integrator's (section 3).
- src/content/evaluation/09-rag-evaluation.mdx:191 (pedagogy, should-fix) — fixed with the reviewer's wording: raising *k* cures Type-II misses but brings in distractors, which the generator may faithfully summarize instead of the right chunk or splice into claims no chunk supports (Type-I).
- src/content/evaluation/10-agentic-task-eval.mdx:90 (pedagogy, should-fix) — fixed: the success rate is now reported "with a **confidence interval** (Chapter 3)". The matching changes are made at 10:191 (Practice: "the pass rate with a bootstrap CI"), 10:207 (graded: "n-roll with a CI on the success rate") and 12:185 ("report the pass rate with a CI, and compare models paired"). 03:202 has its own finding below.
- src/content/evaluation/05-data-integrity.mdx:148 (pedagogy, should-fix) — fixed: "report the mean over n runs with its confidence interval (Chapter 3), not one run."
- src/content/evaluation/03-confidence-statistical-rigor.mdx:202 (pedagogy, should-fix) — fixed with the reviewer's wording ("run each task several times, report the pass rate with its bootstrap CI, and only then compare models — paired, per task").
- src/content/evaluation/06-reference-based-vs-free.mdx:186 (pedagogy, should-fix) — fixed: "Use a judge from a *different* model family …; if you must use the same model, swap-and-aggregate and length control (Chapter 7) still **reduce** position and verbosity bias, but neither touches self-preference: only a different judge or human labels do …". The suggested text said they "remove" those biases, which is wider than the sources. Length control "improves the robustness of the metric" (`claim_eval_length_control`), and Chapter 7's NoteBox says that after swap-and-aggregate "the judge keeps its preference".
- src/content/evaluation/06-reference-based-vs-free.mdx:119 (pedagogy, should-fix) — fixed: "A verifier inherits every gap in its tests: Chapter 8 dates an audit of a widely used coding benchmark that found flawed test cases in most of the problems it checked, a subset that models often failed to solve." The NoteBox no longer carries an undated number. (B11)
- src/content/evaluation/00-why-evaluation.mdx:129 (pedagogy, should-fix) — fixed with the reviewer's wording: the capstone (Chapter 12) points to production libraries such as `eval-toolkit`.
- src/content/evaluation/12-eval-strategy-capstone.mdx:207 (pedagogy, should-fix) — fixed with the reviewer's wording: names `eval-toolkit` (linked), then "any metric suite, retrieval scorer or RAG-eval framework".
- src/content/evaluation/11-production-eval-monitoring.mdx:171 (pedagogy, should-fix) — fixed with the reviewer's wording.
- src/content/evaluation/02-threshold-tradeoff.mdx:179 (pedagogy, should-fix) — fixed: "Trade-off Awareness — this chapter's weighted dimension: …".
- src/content/evaluation/04-calibration-reliability.mdx:185 (pedagogy, should-fix) — fixed: "Technical Correctness — the weighted dimension here: …".
- src/content/evaluation/06-reference-based-vs-free.mdx:161 (pedagogy, should-fix) — fixed: "Trade-off Awareness — the weighted dimension here: …".
- src/content/evaluation/08-benchmark-literacy.mdx:231 (pedagogy, should-fix) — fixed: "Evaluation Rigor — the weighted dimension here: …".
- src/content/evaluation/12-eval-strategy-capstone.mdx:195 (pedagogy, should-fix) — fixed: "Evaluation Rigor — the weighted dimension, here as across the guide: …".
- src/content/evaluation/12-eval-strategy-capstone.mdx:174 (pedagogy, should-fix) — fixed: `<summary>One defensible answer</summary>`.
- src/content/evaluation/11-production-eval-monitoring.mdx:149 (pedagogy, should-fix) — fixed with the reviewer's wording, in both places. Practice item 3 now separates the slow drift caught by the live judged sample, trended week over week, from the release regression a canary catches. The Communication line reads "a rolling live sample catch the drift offline can't see, and a canary catches the regression a release brings".

Nits applied, one line each, with no log entry required: 02:182 (precision ≥ 0.2, the best at recall ≥ 0.9 is 0.204); 03:172 (71.0% → 73.0%, a 2-point move); 07:103 (`position_bias=0.10`; I ran the snippet and it prints `A B tie`, which the comments now say); mindset_demo.json:15 (+ the echo at 01:107: "at a ~1% fraud rate"); 08:113, :116, :121, :107 (table cells and lead-in); 06:175-178 (WMT22 sentence ends at learned metrics; multi-reference advice is the guide's own); 05:111-113 (canary probe wording, B15); 05:92; 05:144; 05:81; 12:141; 01:148-149; 00:63; 00:98; 10:211, 06:171, 11:169 ("lean on"); leakage_demo.json:22, :27; benchmark_demo.json:41; 03:68; 02:126-127; 06:64; 07:71; 07:157; 09:134; 09:98; 09:6; 10:148; 11:128; 11:126; 03:166; 01:163 and 11:108; 11:89 (the cross-guide reference reworded generically, since I did not read another guide's chapter); 00 render nit (Ch 0 has an island now). Not applied: 08:170-174 (optional; it would need a new excerpt).

## 2. Blind-check passages changed

B01, B26 (SWE-bench Verified callout: audit scope), B09 (Arena: "The Chatbot Arena paper does not rank …"), B11 (verifier NoteBox: the number replaced by a pointer to Chapter 8, with scope), B13 (judge biases: parenthetical cut), B14 (Goodhart: "quoted by Manheim and Garrabrant, 2018"), B15 (canary: "the probability a model assigns to the marker lets you probe whether it trained on the set"). Unchanged: B10, B12.

## 3. Requests for the integrator

**Do first**

- **ScenarioQuiz does not shuffle.** `src/components/ScenarioQuiz.tsx` on disk (70 lines) has no `displayOrder` or any shuffle. The brief says it shuffles, and `scratchpad/fix/order_check.mjs` ports a `displayOrder`, but the component itself does not have it yet. Until it does, every ScenarioQuiz, including the new `why_evaluation_demo.json`, shows the correct answer first.
- **Staging header.** `staging/evaluation_claims.yml` arrived with `schema_version: 3` and no `topic`, and `build_ledger.py --check` rejected it ("needs schema_version: 1, a topic and a claims list"). I changed my file to `schema_version: 1` and `topic: existing_guides_refresh`. The other guides' staging files probably have the same header.

**CORRECTIONS.md**

- New entry, C37 (or an amendment to C1): the 59.4% is of an audited subset.
  - Was: "one audit of a widely used coding benchmark found that at least 59.4% of the problems it audited had flawed test cases (Chapter 8)" (`evaluation/06-reference-based-vs-free.mdx:122-123`) and "Its audit found that at least 59.4% of the audited problems had flawed test cases" (`evaluation/08-benchmark-literacy.mdx:174`).
  - Now: OpenAI audited a 27.6% subset of SWE-bench Verified, problems that models often failed to solve, and found that at least 59.4% of the audited problems had flawed test cases. Chapter 6 points to Chapter 8 without the number.
  - Evidence: "We audited a 27.6% subset of the dataset that models often failed to solve and found that at least 59.4% of the audited problems have flawed test cases" — [OpenAI, Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).
  - C1's "Now" line ("because at least 59.4% of the problems it audited had flawed tests") needs the same scope.
  - Lint: none proposed. Every word of the old sentence is still true; the error was the missing scope, which a regex cannot see.
- C19: the Arena evidence link `https://lmarena.ai/about` now redirects (301 to arena.ai, per the review). The same quotes are cached at `https://arena.ai/about`.
- C25: "Now" says a model with an unusually high probability for the marker "has probably trained on the set". The chapter now follows the source: the marker's probability "makes it possible to probe whether a language model was trained on BIG-bench tasks". Suggested Now: "… and the probability a model assigns to the marker lets you probe whether it trained on the set."

**claims.yml**

- `claim_swebv_flawed_tests`: add the scope to `text` (or supersede it with the staged `claim_eval_swebv_audit_subset`, which carries both excerpts).
- `claim_eval_arena_renamed` (lmarena.ai): retire it, or drop `evaluation/08-benchmark-literacy` from its `chapters:`. The chapter now cites `claim_eval_arena_about_arena_ai` (arena.ai).
- `claim_sampling_params_effort`: drop `evaluation/09-rag-evaluation` from `chapters:`. The chapter no longer makes the claim or cites the three pages. `evaluation/05` still does, and keeps them.

**Computed demo**

- `scripts/build_demo_data.py:276` (`calibration_demo` note): "Both models rank risk the same way" → "Both models rank risk nearly the same way". The docstring at :244 needs the same change. The alternative is to make the calibrated model a deterministic function of `true_p`; the prose already reads correctly either way.

**Other**

- `src/data/labels.json` is stale. It still carries `--anchor-…-` heading ids, and these headings are renamed: Ch 0 "is not an answer", Ch 3 "Six points better", Ch 7 "The judge gives it 4.6 out of 5", Ch 10 "Grade the path, and keep two suites", Ch 11 "The production plan: cost, latency and alerting". I assume the build regenerates it.
- No `known_false.tsv` or `dated_names.tsv` rows are needed. The one dated name I added (Sierra) sits on a `<DatedCallout>` line; benchmark names are papers' own systems.

## 4. Staged claims and cached URLs

Claims in `staging/evaluation_claims.yml` (the check exits 0: 5 claims, 16 evidence entries):

- `claim_eval_swebv_audit_subset` — evaluation/08, evaluation/06; URL already in the ledger's cache.
- `claim_eval_arena_about_arena_ai` — evaluation/08.
- `claim_eval_terminal_bench_versions` — evaluation/08.
- `claim_eval_tau_bench_versions` — evaluation/08.
- `claim_eval_osworld_2` — evaluation/08.

Cached 2026-12-07, appended to `staging/evaluation_cache_manifest.yml` (seven captures, all `extraction_status: ok`):

- https://www.tbench.ai/news/terminal-bench-2-1
- https://www.tbench.ai/news/terminal-bench-3-0
- https://www.tbench.ai/news/terminal-bench-4-0
- https://www.tbench.ai/news
- https://raw.githubusercontent.com/sierra-research/tau2-bench/main/README.md
- https://arxiv.org/abs/2606.29537
- https://arena.ai/about

`check_chapter_sources.py --guide evaluation` lists 11 citations "in no ledger". They are exactly these staged URLs, in Ch 8's `sources:` (7) and its callouts (4).

## Checks run (2026-12-07)

- `node scripts/research/check_mdx.mjs src/content/evaluation/*.mdx` — 13/13 compiled
- `python3 scripts/freshness/known_false.py` — 0 matches of 56 phrases
- `python3 scripts/check_dated_names.py` — 0 hits of 48 names
- `python3 scripts/research/check_chapter_sources.py --guide evaluation` — 11 outside the ledger, all staged (above)
- `python3 scripts/research/build_ledger.py docs/research/existing_guides_refresh --check …/staging/evaluation_claims.yml --extra-manifest …/staging/evaluation_cache_manifest.yml --content-root src/content` — exit 0

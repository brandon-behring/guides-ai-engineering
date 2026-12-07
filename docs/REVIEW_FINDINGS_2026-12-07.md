# Review findings — Wave 1 (correct and cite), 2026-12-07

Step 5 of the acceptance gate in `docs/plans/active/2026-12-07_late-2026-rebuild.md`: a fresh
review of the Wave 1 branch (`wave1/correct-and-cite`) on six dimensions, before the pull request
is merged. Every must-fix and should-fix finding was applied or answered; none was declined.

## How the review ran

1. **Six reviewers, one dimension each.** Each read all 52 chapters, the demos, the companion code
   and the ledger for its own dimension only:
   - math: derivations, arithmetic, and agreement between prose and computed demos;
   - demo honesty: what each island shows against what produced it (rule 9);
   - facts: every perishable claim against its ledger excerpt and cached page;
   - currency: the live web, for anything that changed after the ledger's captures;
   - pedagogy: the §5 chapter shape, learning objectives and cross-guide consistency;
   - render: the built site, islands and MDX in a browser.
2. **Merged by guide.** `review_2026-12-07/merge_findings.py` sorted each finding by the first
   chapter it names; findings about scripts, components, companion code, computed demos, the
   ledger or `CORRECTIONS.md` went to a shared list.
3. **One fixer per guide**, working in parallel under `existing_guides_refresh/REVIEW_FIX_BRIEF.md`.
   Each checked every finding against the file, the source and the arithmetic before acting,
   staged any new evidence, and wrote a fix log with one line per finding.
4. **The integrator** applied the shared findings, merged the staged evidence into the ledger, and
   acted on each fix log's requests.

The reviews, the merged findings and the fix logs are kept in
`docs/research/existing_guides_refresh/review_2026-12-07/`.

## Findings

| Reviewer | Must-fix | Should-fix | Nit |
|---|---|---|---|
| math | 3 | 12 | 13 |
| demo honesty | 6 | 15 | 10 |
| facts | 9 | 55 | 47 |
| currency | 2 | 13 | 7 |
| pedagogy | 9 | 68 | 64 |
| render | 2 | 5 | 5 |
| **Total** | **31** | **168** | **146** |

| Guide | Must-fix | Should-fix | Fixed | Already fixed¹ | Declined |
|---|---|---|---|---|---|
| Evaluation | 6 | 36 | 41 | 1 | 0 |
| LLM App Engineering | 10 | 46 | 53 | 3 | 0 |
| Production AI Systems | 6 | 49 | 45 | 9 | 0 |
| Working with AI | 4 | 22 | 26 | 0 | 0 |
| Shared files | 5 | 15 | 20 | 0 | 0 |

¹ Fixed by the integrator before the fixers started (tables, anchor comments, the price range,
cascade billing). One Production finding was the integrator's (the break-even tie) and is counted
under shared files. Nits were applied where they took one line and the fixer agreed; each fix log
lists them.

## What the review found that changed the record

- **New corrections** (`CORRECTIONS.md`, each with a known-false row where a pattern can catch it):
  - C36, the 80× price ratio holds within each vendor's current lineup, not its whole price list;
  - C37, Perry et al. measured security and confidence, not polish;
  - C38, below capacity is not "no queue", and over capacity p99 does not "triple";
  - C39, a rank-sum test does not detect a symmetric fattening tail;
  - C40, a week-over-week change is not a paired comparison;
  - C41, Distilling Step-by-Step depended on the rationales;
  - C42, retrieval beat *unsupervised* fine-tuning, in one comparison.
- **Amended corrections:** C1 (the 59.4% is of an audited 27.6% subset), C3 and C9 (their
  "Never reintroduce" rows were wider than their entries), C5, C8 and C17 (more locations), C19
  (the evidence page moved), C25 (the canary's probability lets you probe; it does not show).
- **Lint:** 14 new `known_false.tsv` rows since the last commit, 62 in all: 3 for echoes the
  blind check found (C22, C32, C36) and 11 from this review. Each fixture matches its pattern,
  and no row matches current text.
- **Ledger:** 141 claims. Eleven claim texts were narrowed to what their excerpts say, and every
  staged claim was checked byte for byte against its cached page.
- **Islands:**
  - quizzes show their candidates in a seeded order;
  - every computed demo's note renders, and says what is computed, authored or assumed;
  - captions read their numbers from the JSON;
  - the break-even island reports a tie as a tie;
  - context size now moves the budget demo's latency;
  - the RAG-evaluation answer is labelled as hand-written.
- **Sources are visible.** `src/lib/remark-chapter-sources.mjs` closes each chapter with its
  `sources:` list; before it, no reader could see what a chapter's claims rest on.
- **Scaffold issues filed:** brandon-behring/book-scaffold-astro#241 (tables render as text
  without the deprecated `markdown.gfm`) and #242 (research-portfolio inline sources are never
  rendered; `/references/` stays empty).

## Shared findings and what was done

| Finding | Done |
|---|---|
| RAG-eval faithfulness answer shown as generated (must-fix) | Labelled hand-written in the island, the JSON note and Evaluation Ch 9; the note now renders |
| Golden-set note says the paraphrase shares no token with the corpus (must-fix) | Now: no token with the chunk that answers it (checked with `mini_rag.search.tokenize`) |
| Junk-retrieval scenario misdescribes its trace (must-fix) | Predict and verdict name the computed shared words (can, money, back) and the answering chunk retrieval missed |
| Demo notes and builder comment: "most expensive" and "cheapest" models (must-fix) | C36: the top and low-cost model of each vendor's current lineup |
| `claim_price_tier_ratio_80x` wider than its excerpts (must-fix) | C36: rescoped, four excerpts added |
| Break-even tie shown as a win (two reviewers) | The generator emits `tie`; the island prints "the same bill: the non-cost factors decide" |
| Budget demo latency ignores context size | Time to first token = overhead + input ÷ an assumed prefill rate, per tier |
| Drift caption wrong for one dataset; fixed y scale | The dataset's own note renders; the scale follows the data |
| Trace note hides hand-set span times | The note says the durations are set by hand, not measured |
| Quizzes solvable by position and length | Seeded per-item order in `ScenarioQuiz`; the length cue is handled in a separate pass across the quiz files (see below) |
| Hard-coded captions in three islands | Read from `data.defaults`, `data.sla_ms`, `data.levers` and the verdicts |
| Five claim texts wider than their excerpts | Narrowed, with new excerpts (sampling parameters, forced tool choice, METR, length control, Greenhouse) |
| C3 and C9 "Never reintroduce" rows | Narrowed; the newsletter's one-team report is now a ledger claim |
| Citations not visible; `/references/` empty | Chapter sources render (remark plugin); the References page is #242 |

**Quiz length cue.** Before the pass, the correct answer was the longest candidate in all 99
quiz items, because it carried its own justification. Each answer now states the decision, and
its reasoning moved into the explanation; in 11 items a wrong candidate gained a plausible wrong
reason instead. The correct answer is now the longest in 24 of 99 items, at most one per file and
by at most 1.23×, so that "never the longest" does not become a cue of its own.

**Self-grading candidates** (found by the integrator in the browser check, not by a reviewer). In
ten items across seven quiz files, a candidate carried its own verdict after a dash: wrong ones
such as "— irrelevant to the design" or "— defers to the tool", right ones such as "— a testable
spec" or "— owns it, names the gap, fixes the process". A reader could pick the answer from the
verdicts. The verdicts are gone; where a deleted verdict held the only refutation of a wrong
candidate, that refutation moved into the explanation. Dash-tails that give the option's own
reasoning, true or mistaken, stay: a wrong candidate may state a misconception.

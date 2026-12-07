# Wave 1 review-fix brief: one guide per fixer

The Wave 1 pull request went through the six-dimension review of the acceptance gate (math, demo
honesty, facts against the ledger, currency on the live web, pedagogy and chapter shape, islands and
rendering). Its findings are merged by guide. Each fixer applies one guide's findings. Fixers work
in parallel and do not read each other's chapters, findings or staging files. The integrator applies
the shared findings, merges staging into the ledger, builds the site and commits.

## Read first

1. `CLAUDE.md`, the writing constitution. Rules 1 to 3 (evidence, scope, volatile vs durable)
   govern every edit, as do the §5 chapter shape and the `<DatedCallout>` section.
2. `CORRECTIONS.md` § "Never reintroduce". Where a correction applies, use its "Now" wording.
3. Your findings file (the path is in your task). Each finding is one bullet:
   `- [severity] (reviewer) path:line — what is wrong. Evidence: … Fix: …`.
4. `docs/research/existing_guides_refresh/CORRECTION_BRIEF.md` § "Evidence staging" and § "Edits
   that apply to every chapter": how to cache a page, find a byte-exact excerpt and stage a claim.
   Its other sections describe the earlier pass; this brief replaces them.

## The goal

Every **must-fix** and **should-fix** finding in your file ends in one of two states:

- **Fixed.** The text is changed so the finding no longer holds, and any new perishable claim is
  sourced (an existing ledger claim, or one you stage), dated (inside a `<DatedCallout>` whose
  `href` is a ledger URL) or rewritten to be durable.
- **Declined, with evidence.** Reviewers can be wrong. Check each finding against the file, the
  source and the arithmetic before you act. Decline it only when it is wrong, and say why, with
  the quote, source or derivation that shows it.

Apply a **nit** when it takes one line and you agree with it. Otherwise leave it, without a log
entry.

## Already done by the integrator

These were fixed before you started. Do not redo them, and log any finding about them as
"already fixed":

- **Tables** render: `astro.config.mjs` now sets `markdown: { gfm: true }`. No chapter edit is
  needed for a table that printed as text.
- **Anchor comments** sit on the line below each `##` heading, so the table of contents no longer
  prints them. Keep them there.
- **Price range (C36).** `production-ai-systems/04` and `llm-app-engineering/07` callouts now give
  the 80× ratio within each vendor's current lineup; `claims.yml` and the demo notes match.
- **Cascade billing.** `mini_rag.budget.cascade_cost_usd` has `small_answers_first`; the cascade
  demo bills the cheap model on every query. `production-ai-systems/04` (code sketch, the "70%"
  paragraph, "often the largest lever", "every threshold pays more for less") and
  `llm-app-engineering/07` (the cascade formula) are updated.
- **Echoes found by the blind check:** `evaluation/05` (post-cutoff "could not have memorized",
  canary strings), `llm-app-engineering/10` (the funnel's "format violations" step),
  `production-ai-systems/02` and `llm-app-engineering/07` (decode also reads the KV cache),
  `production-ai-systems/03` (PagedAttention's pages), `llm-app-engineering/02` (hnswlib) and
  `llm-app-engineering/03` (chunking versus the embedding model).
- **Shared files.** Findings about `scripts/`, `src/components/`, `companion/`, computed demo JSON,
  `claims.yml` text and `CORRECTIONS.md` are the integrator's. Log them as "integrator".

## What you may edit

- Your guide's chapters, `src/content/<guide>/*.mdx`.
- The **authored** demo JSON files your chapters import (listed in your task). Never a computed
  demo: `scripts/build_demo_data.py` writes those, and a hand edit is overwritten.
- Your staging files: `staging/<guide>_claims.yml`, `staging/<guide>_cache_manifest.yml` (both
  have their headers) and `staging/<guide>_fixlog.md`.

Not `CORRECTIONS.md`, `scripts/`, `companion/`, `src/components/`, `claims.yml`,
`cache_manifest.yml`, `evidence_ledger.yml`, `CLAUDE.md`, `astro.config.mjs`, or another guide's
files. Ask for what they need in your fix log.

## Rules that bind this pass

- **No new perishable claim without evidence.** A fix that adds a date, number, policy, product
  behaviour, price, name or benchmark result needs a ledger claim. Fixing an over-wide sentence
  by narrowing it to what the source says needs none.
- **Do not change** LOS ids, slugs, chapter numbers, `draft:`, the §5 section order, or anchor
  slugs. You may change an LOS `statement` so it matches what its section teaches, and you may
  add a missing §5 element. A new `## ` section needs its own anchor and LOS entry, or none.
- **A new authored demo** (a chapter that has no island) is a `ScenarioQuiz` JSON in
  `src/data/<name>_demo.json`, in the shape CLAUDE.md gives. Write the correct answer first in
  `candidates`; the component shuffles the display order.
- **Blind-check passages.** The acceptance gate's blind check found the passages listed in your
  task on the built pages. If a finding makes you change one, change it, and list its id (for
  example `B13`) in your fix log; the integrator re-runs the check for it.
- **No fabrication, no excluded material, no git.** As `CORRECTION_BRIEF.md` § "Do not" says.
- **Do not run `npm run build`.** Fixers share one working tree; the integrator builds.

## Checks before you finish

```bash
node scripts/research/check_mdx.mjs src/content/<guide>/*.mdx      # every file compiles
python3 scripts/freshness/known_false.py                           # no hit
python3 scripts/check_dated_names.py                               # no hit
python3 scripts/research/check_chapter_sources.py --guide <guide>  # citations in the ledger
# Only if you staged claims; it must exit 0:
python3 scripts/research/build_ledger.py docs/research/existing_guides_refresh \
  --check docs/research/existing_guides_refresh/staging/<guide>_claims.yml \
  --extra-manifest docs/research/existing_guides_refresh/staging/<guide>_cache_manifest.yml \
  --content-root src/content
```

A citation you add that is in your staging manifest but not yet in the ledger shows in
`check_chapter_sources.py` as "in no ledger". That is expected for staged sources; list them in
your fix log.

## Your fix log

Write `docs/research/existing_guides_refresh/staging/<guide>_fixlog.md`:

1. **One line per must-fix and should-fix finding,** in the order of your findings file:
   `- <path:line> (<reviewer>, <severity>) — fixed: <what you changed>` or
   `— declined: <why, with the evidence>` or `— already fixed` or `— integrator`.
2. **Blind-check passages changed:** their ids.
3. **Requests for the integrator:** `CORRECTIONS.md` entries (Was / Now / Evidence, quoted word for
   word), `known_false.tsv` or `dated_names.tsv` rows, computed-demo or component changes, and
   `claims.yml` claims whose `chapters:` list should gain one of your chapters.
4. **Staged claims,** by id, and the URLs you cached.

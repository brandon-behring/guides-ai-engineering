# guides-ai-engineering — writing constitution

This file is the single set of rules for anyone who writes or changes a chapter here, human or agent.
Writers working in parallel read this file, the evidence ledger of their guide, and the
never-reintroduce list; they do not read each other's drafts. The plan of record is
`docs/plans/active/2026-12-07_late-2026-rebuild.md`.

## What this repository is

- A multi-guide Astro site built on `@brandon_m_behring/book-scaffold-astro`, served at
  `guides.brandon-behring.dev/ai-engineering/`. Each guide is a folder under `src/content/<guide>/`
  and a part number. Chapters are served at `/ai-engineering/chapters/<guide>/<slug>/`.
- Guides, in part order: 1 `evaluation`, 2 `llm-app-engineering`, 3 `production-ai-systems`,
  4 `working-with-ai`, 5 `interview-loops`, 6 `agent-engineering`, 7 `llm-foundations`.
- `companion/` holds the stdlib-only teaching libraries (`mini_eval`, `mini_rag`, `mini_agent`,
  `mini_prod`, and later `mini_harness`, `mini_lm`) and the workflow artifacts of guides 4 and 5.
- **A push to `main` deploys.** Workers Builds rebuilds the live site on every push. All work goes on
  a wave branch and reaches `main` only through a pull request that the owner merges.

## Governing rules

1. **Evidence before prose.** A perishable claim (a date, a number, a policy, a product behaviour, a
   price, a name, a benchmark result, anything that can stop being true) may be written only if the
   guide's evidence ledger holds it: URL, retrieval date, verbatim excerpt, cached copy. Each
   chapter's `sources:` lists the ledger entries it relies on, by URL. A research lead is not a
   source: open the primary page, cache it, and quote it.
2. **Quote scope exactly.** Say who, where and when as the source does: "two Anthropic hiring
   teams", "campus onsites", "US job seekers", "OpenAI stopped reporting". Never widen a team to a
   company, a pilot to a rollout, a sample to a population, or "stopped reporting" to "retired".
3. **Volatile vs durable.**
   - Round formats, company policies, tool names, model names and prices appear only inside a
     `<DatedCallout>` block. The Interview Loops guide is where most of them live, and its chapters
     are `volatility: feature-surface`.
   - Durable prose names no model, no product version and no price. It states the mechanism and the
     judgment, which survive the next release.
   - The line between a durable name and a dated one: long-lived open infrastructure that the
     reader already runs or builds on (a database, its vector extension, an index library, a
     protocol, a paper's own system) may be named in durable prose. A vendor, a hosted product, a
     fast-moving framework or a model is dated, and goes in a callout.
   - `scripts/check_dated_names.py` enforces this for the listed company and model names.
4. **Vendor balance.** A claim about how something works, made in a vendor-neutral chapter, cites at
   least two vendors or a primary paper. Claude-specific depth is linked to `claude-books`
   (`claude-books.brandon-behring.dev`), not restated here.
5. **Vendor facts are read, not remembered.** Before stating a price, limit, default, parameter or
   capability, read the vendor's current page and cache it. Training memory is not evidence; the
   authoring model's knowledge stops before many of the facts these guides cover.
6. **Corrections are recorded and enforced.** Every correction gets an entry in `CORRECTIONS.md`
   (Was / Now / Evidence, quoting the page word for word). Where the old form could plausibly come
   back, it also gets a row in `scripts/freshness/known_false.tsv`, which CI checks on every pull
   request. Living chapters carry the corrected text only, with no erratum notes.
7. **Private evidence shapes emphasis only.** Nothing from `career_search/`, `job_applications/` or
   any interview the owner sat appears in public content: no company, date, outcome or feedback.
8. **Transform, never port.**
   - Manning text, DeepLearning.AI transcripts and Stanford CS336 code are cited as reading, never
     copied or closely paraphrased.
   - Never used at all: the "Super Study Guide" copy; anything Mathpix-internal (NDA); and the seed
     volumes vol08, vol09 and `vol_ai_eng_interview`, whose September review found 71, 28 and 24
     critical findings that nobody has checked.
   - The owner's own CC BY repositories (`transformers-systems`, `mathematical-guides-transformers`,
     reviewed chapters of `geometry-of-reading`) may be distilled, with every claim re-checked
     against the primary paper.
9. **House conventions stay**: the §5 chapter shape below, the LOS↔anchor rule (scaffold `validate`
   check #9), `ScenarioQuiz` for authored demos, computed demos from companion code, no fabricated
   model output anywhere, and the four-dimension rubric.
10. **Nothing unaccepted is public.** A new chapter carries `draft: true` until its guide passes the
    acceptance gate; the scaffold builds no page for a draft. Only the owner flips `draft` to `false`,
    and adds the guide to `ACCEPTED` in `scripts/research/check_chapter_shape.py` in the same pull
    request: CI fails any non-draft chapter of a guide not listed there.

## Never reintroduce

Read `CORRECTIONS.md` § "Never reintroduce" before writing. It lists the claims this series has
already got wrong, with the corrected wording and the evidence. `known_false.tsv` holds the same
list as patterns; a match fails CI.

## Chapter shape (§5)

Every chapter, in this order:

1. `<YouWillLearn prerequisites="…">` with three bullets that mirror the learning objectives.
2. A productive-failure opener: a concrete scenario and a "Predict:" prompt.
3. `<Pitfall title="…">`.
4. Principle sections, each a `##` heading with an anchor comment `{/* anchor: <slug> */}` on the
   line below it (on the heading line itself, the comment prints in the table of contents). Code
   or KaTeX only where it carries load; companion code is shown as Python.
5. One island demo with `client:visible` and frozen data: computed from companion code, or a
   hand-authored `ScenarioQuiz`.
6. `<Practice id="…" difficulty={n}>` with a `<details><summary>One defensible answer</summary>`.
7. `## How this is graded`: four bullets, Technical Correctness · Trade-off Awareness · Evaluation
   Rigor · Communication, naming the chapter's weighted dimension.
8. `### Industry variation`: three or four segments (startup, enterprise or regulated, big tech,
   frontier lab, ...). Segments, not companies; a company specific goes in a `<DatedCallout>`.
9. `## Stretch: …`: a related problem the chapter did not solve, handing off to the next chapter.

Voice: second person, concrete, failure-first. No fabricated model output: quiz items are
hand-authored claims and scenarios, and computed demos come from companion code.

## Frontmatter

```yaml
title: "…"
slug: kebab-case            # unique within the guide; part of the URL
part: 1                      # guide's part number (see the list above)
chapter: 0                   # from the NN- filename prefix
description: "…"
freshness: literature-survey # evidence TYPE: experimental-result | literature-survey | theoretical | reference
volatility: architectural-pattern  # stable-principle (365 d) | architectural-pattern (180 d) | feature-surface (90 d)
last_verified: 2026-12-07    # the day every perishable claim in the chapter was checked against the ledger
tags: […]
sources:                     # one row per ledger entry the chapter relies on
  - { tier: T1, url: "https://…", label: "Publisher — title (date)" }
draft: true                  # new chapters stay drafts until the guide is accepted
mode: tutorial               # explanation for a guide's Ch 0
target: transfer
ordering: problem-first
commitment: long-lived
paradigms: [default]
research_debt_addressed: |
  …
task_classes: […]
provenance:
  ai_tools: ["<authoring model> (Anthropic)"]
  audit_history:
    - { date: 2026-12-07, type: authored, file: src/content/<guide>/<NN>-<slug>.mdx }
  citation_backstop: manual
los:
  - { id: EVAL-8.1, bloom: explain, statement: "…", anchor: <slug>, threshold: true }
```

- **Source tiers:** T1 official primary (vendor docs, the paper, the company's own page), T2
  reputable secondary (major press, a survey's own report), T3 practitioner or community, T4
  conjecture. A T3 or T4 source never carries a claim alone.
- **Sources render.** `src/lib/remark-chapter-sources.mjs` closes every chapter with its `sources:`
  list, and fails the build on a row without an https `url` or a `label`. Write the `label` for a
  reader: publisher or authors, title, date.
- **LOS id prefixes:** `EVAL-`, `LAE-`, `PAS-`, `WAI-`, `LOOP-` (interview-loops), `AGE-`
  (agent-engineering), `LLMF-` (llm-foundations), then `<chapter>.<n>`.
- **Volatility:** a chapter is as volatile as its most volatile durable claim. Chapters whose
  perishable material is all inside dated callouts can be `architectural-pattern` or
  `stable-principle`; the Interview Loops guide is `feature-surface` throughout.

## `<DatedCallout>`

```mdx
import DatedCallout from '../../components/DatedCallout.astro';

<DatedCallout asOf="2026-11-02" source="Jane Street blog" href="https://blog.janestreet.com/…">
Jane Street began trial rounds with LLMs in **campus** onsites in summer 2026; the rest of its
process is unchanged.
</DatedCallout>
```

- **Props.**
  - `asOf` is the source's own date, `YYYY-MM-DD`. For an undated page it is the day the page was
    read, and you add `accessed`, so the callout prints "Accessed" instead of "As of".
  - `source` names the publisher.
  - `href` is an https URL that is in the guide's evidence ledger.
  - `reminder` is `recruiter` (the default) for a company's hiring rules, or `source` for any other
    perishable fact, such as a benchmark, a product or a price. It chooses the closing line.
- **Fails the build:** a malformed or impossible date, a date later than the build, a blank source,
  or a non-https link.
- **Prints:** the date, the source, and the closing line `reminder` chooses.
- **Names.** Company, product and model names, and the names of statutes on AI in hiring (whose
  duties and dates change), are allowed inside it and nowhere else in chapter prose, chapter
  titles, descriptions, learning objectives or demo JSON. `scripts/check_dated_names.py` enforces
  the names listed in `scripts/freshness/dated_names.tsv` (kinds `company`, `product`, `model`,
  `law`); add a name there when a chapter starts naming it.
  - Not checked: the frontmatter keys `sources` and `provenance`, `import` lines, and URLs.
  - A durable use, such as a paper title ("DeepSeek-V2 introduced MLA"), carries
    `{/* names-ok: <reason> */}` on the same line. The reason is required.

## Demos

- **Computed:** add a `<name>_demo()` to `scripts/build_demo_data.py` (seeded, floats rounded,
  imports from the companion), register it in `main()`, run the script and commit the JSON.
- **Authored:** hand-write `src/data/<name>_demo.json` in `ScenarioQuiz`'s shape
  (`{name, note, items:[{id, prompt, candidates[], correct, explanation, principle}]}`). A wrong
  candidate may state a misconception; the explanation, principle and correct answer may not.
  - Write the correct answer first; `ScenarioQuiz` shows the candidates in a seeded order per
    item, so position gives nothing away.
  - Keep the correct answer about as long as the others. Its justification goes in
    `explanation`, or length becomes the cue. Across a quiz, the correct answer is the longest
    candidate about as often as chance gives (one item in four, with four candidates);
    `check_chapter_shape.py` fails a quiz where that many or more would happen by chance less than
    one time in twenty.
  - No candidate carries its own verdict ("— irrelevant", "— a testable spec"). A candidate
    may give its own reasoning, true or mistaken; the verdict belongs to the explanation.
  - A computed demo's `note` says what is computed, what is authored and what is assumed, and
    the island renders it.

## Commands

```bash
npm ci && npm run build                          # astro build + validate (LOS↔anchor) + pagefind
python3 companion/tests/test_mini_eval.py        # and test_mini_rag / test_mini_agent / test_mini_prod
python3 scripts/build_demo_data.py               # regenerate computed demo JSON
python3 -m unittest discover -s scripts/freshness -v   # tests of both lints
python3 scripts/freshness/known_false.py         # a statement already found false
python3 scripts/check_dated_names.py             # a dated name outside <DatedCallout>
python3 -m unittest discover -s scripts/research -v   # evidence-ledger and shape tools
python3 scripts/research/check_chapter_sources.py     # every cited URL is in its guide's ledger
python3 scripts/research/check_chapter_shape.py src/content/<guide>/NN-x.mdx --require-draft
python3 scripts/research/check_chapter_shape.py --all # every shaped chapter; unaccepted = drafts
```

CI (`.github/workflows/fact-lint.yml`) runs both lints, the ledger-tool tests, the citation check
and the shape check (`--all`) on every pull request, with no baseline: since Wave 1 corrected the
June chapters, any hit fails. When you add a known-false row or a name row, run the two lints over
the whole repository first: a new row can match old text in a guide you are not editing. A new
guide needs its dossier in `GUIDE_DOSSIERS` (`check_chapter_sources.py`) before its citations can
pass.

## Branches, commits, pull requests

- One branch and one pull request per wave (`wave0/…`, `wave1/…`, …). Commit per chapter block, in
  the format of `~/Claude/lever_of_archimedes/patterns/git.md`.
- Never push to `main`, never merge a pull request, never flip `draft: false`: those are the owner's.
- Every gate in the plan's acceptance gate runs on the pull request, before merge.

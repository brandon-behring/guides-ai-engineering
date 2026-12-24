# Islands, MDX and rendering integrity — Wave 1 review

Reviewed: `wave1/correct-and-cite` at **deb4c2c** (my copy matched HEAD byte for byte on every file I
compared). While I worked, someone else modified 8 tracked files in the live working tree
(`CORRECTIONS.md`, `02-latency-anatomy.mdx`, `07-rag-in-production.mdx`, `05-data-integrity.mdx`,
`10-finetune-vs-rag-vs-prompt.mdx`, `leakage_demo.json`, `known_false.tsv`, `build_ledger.py`) and
added 3 untracked files. Those edits are not covered here. Some findings below touch two of those
files (`02-latency-anatomy.mdx`, `07-rag-in-production.mdx`), so recheck those after the edits land.

Counts: **2 must-fix · 5 should-fix · 5 nit.** Both must-fix items are older than this branch: the
live site (main) shows the same defects. They are still the two largest render failures on the
site, and one of them hides the Wave 1 benchmark table.

## 1. Findings

- [must-fix] src/content/llm-app-engineering/02-retrieval-101.mdx:199 (and 18 other tables) — **No
  GFM table on the site renders. Each one is printed as a paragraph of raw pipes.** That includes the
  benchmark table that Wave 1 rewrote (evaluation/08-benchmark-literacy.mdx:111).
  - Evidence:
    - Built HTML: `<p>| Family | Benchmark | What it measures | Watch out for | | --- | --- | …`
      (dist/chapters/evaluation/benchmark-literacy/index.html). Across `dist/chapters` the only two
      `<table>` elements come from island SSR (JudgeBiasExplorer and ThresholdExplorer), not from
      markdown.
    - In a browser, the benchmark "table" is a 716 px tall paragraph.
    - The live site is the same (`curl …/chapters/llm-app-engineering/retrieval-101/` returns
      `<p>| | Sparse (TF-IDF / BM25) |…`, with 0 tables).
  - Root cause:
    - Astro 6.4.4 now leaves `markdown.gfm` undefined
      (node_modules/astro/dist/core/config/schemas/base.js:246-250).
    - @astrojs/mdx 5.0.6 resolves `gfm: options.gfm ?? defaults.gfm` (dist/index.js:91) and adds
      remark-gfm only `if (mdxOptions.gfm)` (dist/plugins.js:36).
    - The scaffold calls `mdx()` with no options (book-scaffold-astro dist/index.mjs:2787).
    - So MDX gets remark-math but no remark-gfm.
    - `scripts/research/check_mdx.mjs:3` says it uses "the same remark-math / remark-gfm plugins the
      site does". That is untrue, and it is why the compile check passes.
  - All 19 tables: evaluation/02:92, 06:92, 07:112, 08:111; llm-app-engineering/00:120, 02:199,
    03:147, 04:185, 05:163, 06:184, 08:200, 09:160, 10:120; production-ai-systems/00:118, 05:100,
    07:140; working-with-ai/00:122, 01:103, 08:106.
  - Fix:
    - In `astro.config.mjs`, add `markdown: { gfm: true },` to the `defineBookConfig({...})` object.
    - I verified this in a second scratch copy. All 19 tables render (21 `<table>` in total). The
      KaTeX output is byte-identical (diff of every TeX annotation). No `<del>` or other GFM side
      effect appears. The only cost is one new deprecation warning (`markdown.gfm is deprecated`).
    - Correct the comment in check_mdx.mjs.
    - Add a dist check that fails on any `<p>` whose text starts with `| `.
    - File a scaffold issue so it passes `mdx({ gfm: true })` or moves to the unified processor.

- [must-fix] all chapters with anchored headings (147 headings on 50 of 52 chapter pages), e.g.
  src/content/evaluation/10-agentic-task-eval.mdx (`## What single-turn eval doesn't have {/* anchor:
  agent-what */}`) — **The MDX anchor comment is printed as text in both tables of contents.** These
  are the "On this page" `<details>` and the SectionMap sidebar.
  - Evidence:
    - `<li class="toc-h2"><a href="#what-single-turn-eval-doesnt-have--anchor-agent-what-">What
      single-turn eval doesn’t have /* anchor: agent-what */</a>`.
    - In the browser, on working-with-ai/what-interviewers-test, all three entries in "On this page"
      show it: "The mapping /* anchor: the-mapping */".
    - Heading ids also carry a `--anchor-…-` suffix.
    - The live site is the same.
  - Fix:
    - Move each comment to its own line under its heading:
      `^(#{2,4} .*?)\s*\{/\* anchor: ([\w-]+) \*/\}$` → `\1\n\n{/* anchor: \2 */}`.
    - I verified this in the scratch copy. 147 lines move; `validate` still passes (LOS↔anchor
      check #9 accepts a comment that is not on the heading line, as evaluation/03:105 already
      shows); 0 `anchor:` strings remain in dist; every internal link and anchor still resolves.
    - Heading ids lose their `--anchor-…-` suffix. No internal link uses them; check whether any
      external deep link does.
    - Update CLAUDE.md §5 item 4 ("a `##` heading carrying an anchor comment") to say "followed by".
    - The alternative is a scaffold fix that strips MDX expressions from heading text.

- [should-fix] src/data/break_even_demo.json (combo `gpu 6000 · api_rate 0.02 · vol 10000`) +
  src/components/BreakEvenExplorer.tsx:39,100-108 — **A tie is shown as a win.**
  - Evidence:
    - The data has `api_month 6000, self_month 6000, cheaper "api"`.
    - In the browser, after Reveal → $6,000/mo, it renders "break-even at 10,000 queries/day ·
      you're at 10,000 → API is cheaper", with a ✓ on "API (per-query) $6,000/mo" next to
      "Self-host $6,000/mo".
    - Wave 1 introduced this with the new volume grid. Main's grid has no tie.
  - Fix: have `scripts/build_demo_data.py` emit `"tie"` when the two bills are equal, and render
    "same bill: the non-cost factors decide" (no ✓) in the component. Or pick a grid with no exact
    tie.

- [should-fix] src/content/llm-app-engineering/12-interview-craft-transfer.mdx:278-283 — **One
  callout prints one date and one source but carries a second, newer claim from a different source.**
  - Evidence:
    - It renders "As of 10 Jul 2025 · Anthropic, candidate AI guidance", but the body adds "in
      October 2026 one Anthropic hiring manager wrote that they had stopped asking candidates to do
      coding interviews".
    - That sentence comes from felixrieseberg.com (2026-10-27; frontmatter line 15; ledger cache
      `cache_12bc536b2448f9c9`), which is neither the callout's href nor linked inside it.
    - The printed date is 15 months older than the claim.
  - Fix: split it into a second `<DatedCallout asOf="2026-10-27" source="Felix Rieseberg (personal
    blog)" href="https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/">`, with
    the default recruiter reminder.

- [should-fix] src/content/llm-app-engineering/04-rag-end-to-end.mdx:206-213;
  10-finetune-vs-rag-vs-prompt.mdx:150-156; 07-rag-in-production.mdx:187-196 — **These multi-vendor
  callouts link only one vendor.**
  - Evidence:
    - 04:206 shows "Accessed 7 Dec 2026 · Anthropic, API versioning", yet the body also states
      OpenAI's and Google's rules, with no link to either.
    - 10:150's source line names "OpenAI and Google Cloud fine-tuning guides", but only the OpenAI
      page is linked.
    - 07:187's source line names "Anthropic and OpenAI pricing pages", but only Anthropic is linked.
    - The missing URLs are already in each chapter's `sources:`:
      - `developers.openai.com/api/docs/guides/latest-model` and
        `aistudio.google.com/docs/whats-new-gemini-3.6`;
      - `docs.cloud.google.com/vertex-ai/…/gemini-supervised-tuning-prepare`;
      - `developers.openai.com/api/docs/pricing.md`.
  - Fix: add inline links in the body. production-ai-systems/01-deploying-ai-safely.mdx:126-130 and
    04-cost-engineering.mdx:130 already do this.

- [should-fix] src/content/production-ai-systems/02-latency-anatomy.mdx:180 — **A display formula
  renders inline.** `$$\text{capacity (req/s)} = \frac{…}{…}$$` sits on one line, so remark-math
  parses it as inline math.
  - Evidence: `<p><span class="katex"><span class="katex-mathml">…<mtext>capacity` with no
    `katex-display` wrapper, so the fraction is set in text style. Every other `$$` block in the
    guides is display mode.
  - Fix: put each `$$` on its own line.

- [should-fix] dist/references/index.html; every chapter's frontmatter `sources:` — **The citations
  Wave 1 added are not visible anywhere.** The References page says "This book has no references
  yet."
  - Evidence: of 169 `sources:` rows, only 29 URLs appear anywhere on their built chapter page, and
    those 29 are callout links. The scaffold's Chapter layout does not render `sources`.
    `/references/` renders the empty-bib placeholder.
  - Fix: render a "Sources" list from frontmatter at the foot of each chapter (one small component,
    or a scaffold option), or drop the `/references/` route until it has content.

- [nit] src/data/deploy_rollout_demo.json items[2].explanation (`*often*`, `*long*`);
  throughput_levers_demo.json items[0] (`*steps*`); guardrails_demo.json items[2] (`*request*`);
  incident_demo.json items[0] (`*quality*`); capstone_production_demo.json items[1] (`*and*`) —
  **Literal asterisks show after a pick.** ScenarioQuiz renders strings as plain text. These are
  older than this branch (identical on main).
  - Fix: delete the asterisks.

- [nit] src/components/CascadeExplorer.tsx:128 with cascade_demo.json; BudgetExplorer.tsx:112 —
  **Odd values in edge states.**
  - "escalations warranted 100.0%" shows in green when nothing is escalated (calibrated thresholds
    0.0–0.2, miscalibrated 0.0). Browser: miscalibrated, 0.0 shows "routed cheap 100.0% …
    escalations warranted 100.0%".
  - Budget shows "vs default −0%" at the default.
  - Fix: show "—" when the escalated count is 0, and hide the delta at the default.

- [nit] src/content/production-ai-systems/10-self-host-vs-api.mdx:185 — "The lesson the sliders
  teach", but BreakEvenExplorer has buttons, not sliders. This sentence was edited in Wave 1.
  - Fix: "the levers".

- [nit] build log, `build-labels` — **6 warnings: `duplicate id "heading:chapters/system-design-capstone#…"`
  and `…interview-craft-transfer#…`.**
  - Slugs shared across guides collide in `src/data/labels.json`, which is keyed
    `chapters/<slug>` with no guide.
  - No chapter uses a label cross-reference, so nothing renders wrongly today. These warnings are
    older than this branch.
  - Fix: a scaffold multi-guide issue. Note it, or file it.

- [nit] src/content/evaluation/00-why-evaluation.mdx — **The only chapter with no island.** This is
  older than this branch and is a shape question for the pedagogy reviewer.

Outside my dimension, for the right reviewer:
- `src/pages/index.astro:18` still says "the scarce skill of 2025–26 as model training
  commoditizes". Wave 1 removed that framing from E00.
- `src/content/frontmatter/authors.mdx:19` names only Opus 4.8, while the chapter provenance now
  lists Opus 5.5 as well.

## 2. What I built and checked

Build, in a copy (`/tmp/claude-1000/s/812751752464/scratchpad/review/render-copy`, rsync of the
working tree at deb4c2c, real `node_modules` copy):
```
npm run build          # exit 0; 58 pages; validate: 53 checked, no errors; log in /tmp/claude-1000/s/812751752464/scratchpad/review/build.log
```
- **Warnings.** Six `build-labels` duplicate-id warnings (nit above). The Astro deprecation notice
  for `markdown.remarkPlugins` (the root of the gfm finding). No KaTeX warnings: rehype-katex runs
  with `strict: "error"`. No `katex-error` spans. No `<img>` and no image references.

**Math vs currency.**
- Scanned all 86 MDX lines that contain `$`.
- Extracted every KaTeX `<annotation>` from dist: 9 pages, all intended formulas, none currency or
  prose.
- Every `\$` renders as `$`. Checked in cost-engineering, rag-in-production and agents-tool-use.
- The single-`$` lines in evaluation/09 ("$10 credit") are in separate paragraphs and render
  literally.
- `$` inside code and inside a SQL backtick (`$1`) is untouched.
- The only formula that renders wrongly is latency-anatomy:180.

**DatedCallout.**
- 26 uses across 17 chapters. All have `asOf`, `source` and an https `href`.
- `accessed` is set on the 13 undated docs pages. For the 13 dated callouts, I found the `asOf` date
  in the cached page (`~/Claude/research_cache` text).
- `reminder`: the default (recruiter) on all 9 hiring-rule callouts (Canva ×4, Tekedia ×2,
  Anthropic guidance ×2, Jane Street) and `source` on the 17 others. All correct.
- dist renders 26/26 with date, source link and closing line.
- Every href, and every link inside a callout, is in the evidence ledger and in that chapter's
  `sources:`.

**Islands.**
- 51 `client:visible` islands, one per chapter except E00. Each bundle exists in dist.
- Every Explorer's TypeScript types read against its JSON (field names, arrays, enums).
- Every default exists in its combo grid: Budget 81/81, BreakEven 18/18, Cascade 11+11, Latency
  36/36, Chunking 12/12, RAG/Retrieval k-sweeps.
- RetrievalExplorer's empty-hits query is guarded.
- The agent trace's unknown tool is the intended "hallucinated tool" scenario.
- 30 ScenarioQuiz JSONs: correct ∈ candidates, unique ids and candidate strings, no literal
  markup except the asterisks listed above.

**Links.**
- Every internal `<a href>` in all 58 pages resolves to a built page, and every `#fragment` exists.
- 0 `http://` links. 29 distinct external https links.
- Chapter prose has no inter-chapter links.

**Frontmatter (52 chapters).**
- Schema-valid: the Astro content sync would fail otherwise.
- `last_verified: 2026-12-07` everywhere, and `volatility` set everywhere.
- Every `sources` row is `{tier T1|T2, https url, label}`, with no duplicates.
- `chapter` and `part` match the filename and the guide.
- `draft: false` everywhere and unchanged (`git diff main...HEAD -- src/content | grep '^[+-]draft'`
  is empty).

**Browser (Playwright, `npx astro preview --port 4391` in the copy).** One chapter per guide, each
island hydrated and clicked through:
- self-host-vs-api: Reveal, then $6,000/mo (this is where I saw the tie).
- rag-in-production: every Budget lever.
- benchmark-literacy: all 3 quiz items.
- what-interviewers-test: all 3 quiz items, plus the 3 callouts.
- Also cost-engineering: the Cascade signal and threshold.
- **0 console errors or warnings.** No `undefined` or `NaN` in island text.

**Fix experiments** (`/tmp/claude-1000/s/812751752464/scratchpad/review/render-fix`):
- `markdown: { gfm: true }` gives 21 tables, with the KaTeX annotation diff empty.
- Moving the 147 heading anchors gives validate ✓, 0 leaks and all links resolving.

Re-run the main checks:
```
cd /tmp/claude-1000/s/812751752464/scratchpad/review/render-copy && npm run build
python3 ../katex_extract.py                  # TeX of every KaTeX span
python3 ../callouts.py; python3 ../callouts_dist.py
python3 ../check_quiz.py src/data/*_demo.json   # ScenarioQuiz shape (Explorer files will report missing keys; ignore those)
python3 ../links.py                          # internal links + anchors
grep -c '<table' -r dist/chapters            # tables (0 from markdown before the gfm fix)
```

Side effects on the repository:
- The Playwright MCP wrote page-snapshot YAMLs into the repo's gitignored `.playwright-mcp/`. I
  deleted them.
- My first build attempt used a symlinked `node_modules` and failed on path resolution.
- I wrote or changed no tracked file.

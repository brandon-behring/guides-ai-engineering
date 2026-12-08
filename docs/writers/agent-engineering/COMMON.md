# Wave 3 writers: common brief (Agent Engineering)

You write chapters of Guide 6, "Agent Engineering". Several writers work at once, each on its own
chapters, and none sees another's drafts. Everything you share with them is in the files under
"Read first"; if something you need is not there, report it, and do not invent it.

## Read first, in this order

1. `CLAUDE.md`, in full: the writing constitution. Every rule binds you.
2. This file.
3. Your packet, `docs/writers/agent-engineering/packet-<X>.md`: your chapters, their scope and
   boundaries, and the evidence you may cite.
4. `docs/guide-06-agent-engineering.md`: the guide's canon (terms, who owns what, the weighted
   dimension of each chapter, demos, cross-link URLs). Your chapters must agree with it.
5. Exemplars of the house shape. Read them for shape and voice, not content:
   - `src/content/working-with-ai/03-preregistration.mdx` (the §5 shape, anchors, a quiz island);
   - `src/content/llm-app-engineering/08-agents-tool-use.mdx` (a computed island from companion
     code, companion code shown as Python);
   - `src/content/llm-app-engineering/12-interview-craft-transfer.mdx` (`<DatedCallout>` in use);
   - `src/data/preregistration_demo.json` (an authored quiz).
6. `CORRECTIONS.md`, the section "Never reintroduce" only.
7. The evidence: `docs/research/agent_engineering/claims.yml`, the claims your packet names, and
   `docs/research/agent_engineering/staging/*_report.md`, the researchers' notes on what the
   evidence does and does not support (their "Durable statements" sections are written for you).
8. The companion: `companion/src/mini_harness/` (the modules your packet names) and, for a computed
   demo, its JSON in `src/data/` and its generator in `scripts/build_demo_data.py`. The code is the
   source of truth for every computed number you quote.

## Do not read

- Any other file in `src/content/agent-engineering/` or any other `src/data/agents_*` file, and
  any other writer's packet. They are being written now; reading them defeats the blind review.
- `docs/REVIEW_FINDINGS_*.md`, `docs/ADVERSARIAL_REVIEW_*.md`, the blind-check records and
  review folders under `docs/research/` (the review history of other guides), and
  `src/content/interview-loops/` (a draft guide).
- `career_search/`, `job_applications/`, `~/.claude/plans/`, any interview the owner sat, and the seed
  volumes vol08, vol09 and `vol_ai_eng_interview`.

## What you write

- **Your chapter files**, `src/content/agent-engineering/<NN>-<slug>.mdx`, with the slugs in the
  canon's outline. Front matter as in `CLAUDE.md`, with: `part: 6`,
  `volatility: architectural-pattern`, `freshness: literature-survey`, `draft: true`,
  `last_verified: 2026-12-07`, `mode: tutorial` (`explanation` for Ch 0), LOS ids
  `AGE-<chapter>.<n>`, `companion_modules` as your packet says, and
  `provenance.ai_tools: ["Claude Opus 5.5 (Anthropic)"]` with one `authored` audit row dated
  2026-12-07.
- **The demo your packet names.** A computed demo: import its JSON from `src/data/` and its island
  from `src/components/`, as the exemplar does; do not edit the JSON, the generator or the island
  (report a problem instead), and describe the demo only as its `note` and the code allow. An
  authored demo: write `src/data/agents_<slug_with_underscores>_demo.json` in `ScenarioQuiz`'s shape
  and under `CLAUDE.md`'s rules for authored demos; items are design scenarios and judgment calls,
  and none is model output.
- Only these files. Do not edit any other file, even to fix something you find: report it.

## Evidence and names

- **Every perishable statement has a claim.** A vendor's feature or default, a protocol's revision,
  a benchmark result, a measured cost or gain, a date: each must be supported by a claim in
  `claims.yml` that your packet grants, and say no more than that claim's `text`, with its scope
  (which vendor, which setup, which benchmark split, when).
- **A mechanism taught as general has two witnesses** (CLAUDE.md rule 4): two vendors' claims or a
  primary paper's. With only one vendor's page, say "one vendor's docs" and keep the specifics in
  the callout.
- **Dated material goes in a callout.** Use
  `<DatedCallout asOf="YYYY-MM-DD" source="Publisher" href="https://...">`, with `href` the claim's
  evidence URL. Add `accessed` when the claim says the page is undated ("as of 2026-12-07
  (accessed)"). Every callout in this guide uses `reminder="source"`.
- **Durable prose names nothing dated.** No company, hosted product, fast-moving framework, model,
  price, benchmark score or protocol revision date outside a callout, and none in a title,
  description, learning objective or quiz file. Protocols (MCP, A2A), file conventions (AGENTS.md,
  SKILL.md), papers and a paper's own system (a benchmark, a method) may be named. The prose
  teaches the mechanism and the judgment; the callout shows one dated instance of it.
- **Claude-specific depth is a link** to the `claude-books` design chapter the canon lists, with a
  phrase saying it is Claude-specific; never a restatement.
- **Secondary sources say so.** If a claim is a press report, the callout says "<Outlet>
  reported that ...".
- **Frontmatter `sources:`** lists one row per evidence URL your chapter cites, with its tier and
  a reader-facing label (`Publisher — title (date)`).
- **A gap stays a gap.** If your chapter needs a fact no claim supports, write the durable point
  without it and list the gap in your report. Never fill it from memory or a search result.
- **Security.** Describe attack classes, published results and defenses. No working exploit,
  payload or step-by-step attack, and no prompt written to be injected.

## Voice

Second person, concrete, failure-first, as in the exemplars. Short paragraphs. Each `##` principle
section teaches one judgment and earns its place. No fabricated model output: a tool definition, a
harness configuration or an instruction file you show is your own illustration and the chapter says
so; a trace or a number comes from the companion or from a claim. Code is Python from the
companion, shown only where it carries load.

## Checks you run before you finish (paste the output in your report)

```bash
F=src/content/agent-engineering/<NN>-<slug>.mdx
python3 scripts/research/check_chapter_shape.py $F --require-draft
node scripts/research/check_mdx.mjs $F
python3 scripts/freshness/known_false.py
python3 scripts/check_dated_names.py
python3 scripts/research/check_chapter_sources.py --guide agent-engineering
```

- Every one must pass on your files. A hit in a file that is not yours: report it, do not fix it.
- `check_dated_names.py` checks only the names listed in `scripts/freshness/dated_names.tsv`.
  Check your own prose for any other company, product or model name, and list every such name
  you used inside callouts in your report.
- Do not run `npm run build` and run no git command that writes; the integrator builds and
  commits.

## Your report (your final reply)

For each chapter:

1. File, sections (`##` headings), LOS ids with their anchors, and the demo (the computed JSON
   it imports, or the quiz file with its item count).
2. The claims you cited, by id, and where (which callout or section).
3. Gaps: facts the chapter needed that no claim supports.
4. Names used inside callouts (for `dated_names.tsv`).
5. Ambiguities in the canon or `CLAUDE.md` that you hit, and how you left them. Report them; do
   not resolve them silently.
6. The output of each check above, verbatim (last lines). If you could not run one, write "not
   run" and why.

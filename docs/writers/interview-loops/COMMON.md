# Wave 2 writers: common brief (AI Interview Loops)

You write chapters of Guide 5, "AI Interview Loops". Several writers work at once, each on its own
chapters, and none sees another's drafts. Everything you share with them is in the files under
"Read first"; if something you need is not there, report it, and do not invent it.

## Read first, in this order

1. `CLAUDE.md`, in full: the writing constitution. Every rule binds you.
2. This file.
3. Your packet, `docs/writers/interview-loops/packet-<X>.md`: your chapters, their scope and
   boundaries, and the evidence you may cite.
4. `docs/guide-05-interview-loops.md`: the guide's canon (terms, who owns what, the weighted
   dimension of each chapter, cross-link URLs). Your chapters must agree with it.
5. Exemplars of the house shape. Read them for shape and voice, not content:
   - `src/content/working-with-ai/03-preregistration.mdx` (the §5 shape, anchors, a quiz island);
   - `src/content/llm-app-engineering/12-interview-craft-transfer.mdx` (`<DatedCallout>` in use);
   - `src/data/preregistration_demo.json` (an authored quiz).
6. `CORRECTIONS.md`, the section "Never reintroduce" only.
7. The evidence: `docs/research/interview_loops/claims.yml`, the claims your packet names, and
   `docs/research/interview_loops/staging/*_report.md`, the researchers' notes on what the evidence
   does and does not support.
8. The worksheets in `companion/interview-loops/`.

## Do not read

- Any other file in `src/content/interview-loops/` or any other `src/data/loops_*` file, and any
  other writer's packet. They are being written now; reading them defeats the blind review.
- `docs/REVIEW_FINDINGS_*.md`, `docs/ADVERSARIAL_REVIEW_*.md`, and the blind-check records under
  `docs/research/existing_guides_refresh/` (the review history of other guides).
- `career_search/`, `job_applications/`, `~/.claude/plans/`, any interview the owner sat, and the seed
  volumes vol08, vol09 and `vol_ai_eng_interview`.

## What you write

- **Your chapter files**, `src/content/interview-loops/<NN>-<slug>.mdx`, with the slugs in the
  canon's outline. Front matter as in `CLAUDE.md`, with: `part: 5`, `volatility: feature-surface`,
  `freshness: literature-survey`, `draft: true`, `last_verified: 2026-12-07`, `mode: tutorial`
  (`explanation` for Ch 0), LOS ids `LOOP-<chapter>.<n>`, and
  `provenance.ai_tools: ["Claude Opus 5.5 (Anthropic)"]` with one `authored` audit row dated
  2026-12-07.
- **One authored quiz per chapter**, `src/data/loops_<slug_with_underscores>_demo.json`, in `ScenarioQuiz`'s shape
  and under `CLAUDE.md`'s rules for authored demos. Items are round scenarios and judgment calls.
  No item quotes or paraphrases a real company's interview question, and none is model output.
- Only these files. Do not edit any other file, even to fix something you find: report it.

## Evidence and names

- **Every perishable statement has a claim.** A company's rule, a platform's feature, a survey
  number, a law, a date: each must be supported by a claim in `claims.yml` that your packet
  grants, and say no more than that claim's `text`, with its scope (who, where, when, which
  population).
- **Dated material goes in a callout.** Use
  `<DatedCallout asOf="YYYY-MM-DD" source="Publisher" href="https://...">`, with `href` the claim's
  evidence URL. Add `accessed` when the claim says the page is undated ("as of 2026-12-07
  (accessed)"). Use `reminder="source"` for anything other than a company's hiring rules: a
  platform feature, a survey, a law.
- **Durable prose names nothing dated.** No company, product, platform, model or price outside a
  callout, and none in a title, description, learning objective or quiz file. The prose teaches
  the round and the judgment it tests; the callout shows one dated instance of it.
- **Secondary sources say so.** If a claim is a press report, the callout says "<Outlet>
  reported that ...".
- **Frontmatter `sources:`** lists one row per evidence URL your chapter cites, with its tier and
  a reader-facing label (`Publisher — title (date)`).
- **A gap stays a gap.** If your chapter needs a fact no claim supports, write the durable point
  without it and list the gap in your report. Never fill it from memory or a search result.
- **Integrity.** Describe rules and consequences only. Nothing on evading proctoring, identity
  checks or AI-use detection, and no "what gets through" framing.

## Voice

Second person, concrete, failure-first, as in the exemplars. Short paragraphs. Each `##` principle
section teaches one judgment and earns its place. No fabricated transcripts or model replies: if
you show a candidate's prompt or a moment in a round, it is the candidate's words or the
interviewer's, written as an illustration, and the chapter says it is one.

## Checks you run before you finish (paste the output in your report)

```bash
F=src/content/interview-loops/<NN>-<slug>.mdx
python3 scripts/research/check_chapter_shape.py $F --require-draft
node scripts/research/check_mdx.mjs $F
python3 scripts/freshness/known_false.py
python3 scripts/check_dated_names.py
python3 scripts/research/check_chapter_sources.py --guide interview-loops
```

- Every one must pass on your files. A hit in a file that is not yours: report it, do not fix it.
- `check_dated_names.py` checks only the names listed in `scripts/freshness/dated_names.tsv`.
  Check your own prose for any other company, product or model name, and list every such name
  you used inside callouts in your report.
- Do not run `npm run build` and run no git command that writes; the integrator builds and
  commits.

## Your report (your final reply)

For each chapter:

1. File, sections (`##` headings), LOS ids with their anchors, and the quiz file with its item
   count.
2. The claims you cited, by id, and where (which callout or section).
3. Gaps: facts the chapter needed that no claim supports.
4. Names used inside callouts (for `dated_names.tsv`).
5. Ambiguities in the canon or `CLAUDE.md` that you hit, and how you left them. Report them; do
   not resolve them silently.
6. The output of each check above, verbatim (last lines). If you could not run one, write "not
   run" and why.

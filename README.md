# guides-ai-engineering

The **AI-native dimensions of AI engineering** — company-agnostic, interview-prep-led
guides for engineers moving into AI-native roles. **Read it live →
[guides.brandon-behring.dev/ai-engineering/](https://guides.brandon-behring.dev/ai-engineering/)**.
Part of the [guides](https://github.com/brandon-behring/guides) hub.

Multi-guide repo: each guide is a folder of chapters under `src/content/<guide>/`. Built with
[`@brandon_m_behring/book-scaffold-astro`](https://github.com/brandon-behring/book-scaffold-astro).

**Being rebuilt (December 2026).** The four guides below were written in June 2026 and are being
corrected, sourced and extended with three new guides (AI interview loops, agent engineering, LLM
foundations). Plan of record: [`docs/plans/active/2026-12-07_late-2026-rebuild.md`](docs/plans/active/2026-12-07_late-2026-rebuild.md);
writing rules: [`CLAUDE.md`](CLAUDE.md); corrections: [`CORRECTIONS.md`](CORRECTIONS.md).

## What makes these different

- **Organized by demand, not by topic-list.** Chapters are framed by what
  AI-engineering interviews actually test and the documented reasons strong
  candidates fail — and taught for *transfer* to novel problems (productive-failure
  openers, worked-example fading, interleaved retrieval, stretch problems).
- **A four-dimension rubric as the spine.** Every chapter grades against Technical
  Correctness · Trade-off Awareness · Evaluation Rigor · Communication.
- **Build-your-own companion.** You construct minimal libraries (`mini_eval`,
  `mini_rag`, `mini_agent`) chapter-by-chapter to learn the mechanism, then bridge
  to the production tool (`eval-toolkit`, RAGAS). They also power the interactive demos.
- **Static, client-side interactive demos.** The `dump → JSON → Preact island`
  pattern: all computation happens offline in the companion; the browser only
  reads JSON. No model, no server.

## Guides

| Guide | Status |
| --- | --- |
| **Evaluation & benchmarking** (`src/content/evaluation/`) | 13 chapters, AI-reviewed 2026-06-08; `mini_eval` companion |
| **LLM application engineering** (`src/content/llm-app-engineering/`) | 13 chapters, AI-reviewed 2026-06-10; `mini_rag` + `mini_agent` companions |
| **Production AI systems** (`src/content/production-ai-systems/`) | 13 chapters, AI-reviewed 2026-06-13; `mini_prod` companion |
| **Working with AI** (`src/content/working-with-ai/`) | 13 chapters, AI-reviewed 2026-06-14; workflow artifacts in `companion/working-with-ai/` |

"AI-reviewed" means the chapters were checked by AI reviewer agents that had no part in writing
them, against the research of the time (findings in `docs/REVIEW_FINDINGS_<date>.md`). It is not an
independent human review, and it did not check claims against cached primary sources; the December
rebuild adds that check.

## Layout

```
src/content/<guide>/       chapters (MDX), one folder per guide
src/components/            Preact island demos (ThresholdExplorer, JudgeBiasExplorer, …)
src/data/                  demo JSON — computed (see scripts/) or hand-authored (quizzes)
companion/                 build-your-own companion libs (mini_eval, mini_rag, mini_agent, mini_prod) + tests
scripts/build_demo_data.py generates the computed demo JSON from the companion libs
```

## Develop

```bash
npm install
npm run dev                      # local dev server
npm run build                    # production build
python3 companion/tests/test_mini_eval.py   # companion correctness tests
python3 companion/tests/test_mini_rag.py    # companion correctness tests
python3 companion/tests/test_mini_agent.py  # companion correctness tests
python3 companion/tests/test_mini_prod.py   # companion correctness tests
python3 scripts/freshness/known_false.py     # known-false lint
python3 scripts/check_dated_names.py        # dated names only inside <DatedCallout>
python3 scripts/research/check_chapter_sources.py  # every cited URL is in the evidence ledger
python3 scripts/build_demo_data.py          # regenerate computed demo data
```

## License

Content (chapter prose/MDX, figures): **CC BY 4.0** — see [`LICENSE`](LICENSE).
Code (`companion/`, `scripts/`, `src/` components + config): **MIT** — see
[`LICENSE-MIT`](LICENSE-MIT). AI-collaboration disclosure: see
`/ai-engineering/authors`.

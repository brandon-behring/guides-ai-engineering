# Guide #5 — AI Interview Loops (outline + status)

Plan of record: `docs/plans/active/2026-12-07_late-2026-rebuild.md`, Wave 2. Writing rules:
`CLAUDE.md`. Evidence: `docs/research/interview_loops/` (research plan, claims, ledger).

## Status: in progress (Wave 2, branch `wave2/interview-loops`)

Every chapter is `draft: true` until the guide passes the acceptance gate and the owner publishes it.

## What this guide is

- **The round, not the company.** Chapters are organized by round archetype: what the round is,
  what it lets you use, what it grades, how it fails. Company specifics (a company's AI rule for a
  round, a platform's feature, a survey number) appear only inside a `<DatedCallout>`, with the
  source's date and the "ask your recruiter" line.
- **Volatile by design.** Every chapter is `volatility: feature-surface` (90-day review). The
  durable part is the judgment each round tests; the perishable part is fenced in callouts so a
  refresh edits callouts, not prose.
- **It is the craft guide.** The open "craft-capstone guide" question (guide-04 doc, § Craft) is
  settled as **absorb**: interview craft lives here. Working with AI keeps the durable working loop
  (clarify, preregister, prompt, read, verify, communicate); this guide links to it rather than
  restating it. Wave 5 links the three `interview-craft-transfer` chapters (guides 2, 3, 4) here.
- **Integrity.** Chapter 2 and 6 describe rules and consequences: what a company or platform says it
  checks and what happens when a rule is broken. Nothing here advises on evading proctoring,
  identity checks or AI-use detection.

## Spine and outline (13 chapters, 0–12)

| Mvt | Ch | Slug | What it does | Families |
|---|---|---|---|---|
| **A — The new loop** | 0 | `why-the-loop-changed` | Loops now mix rounds with different AI rules; the rule is set per round | policy, survey |
| | 1 | `loop-map-by-role` | AI engineer, applied AI, FDE, MLE, research engineer, SWE with AI: which rounds each loop weights | role-map, survey |
| | 2 | `rules-of-the-round` | AI policy, disclosure, integrity and identity checks; how to ask before the round | policy, integrity |
| **B — Coding rounds** | 3 | `agentic-coding-round` | Steering a coding agent in a multi-file repo; the transcript is the evidence | agentic-round, platform |
| | 4 | `the-ai-free-round` | Live coding, code reading and assessments without AI, and why they stay | ai-free |
| | 5 | `take-home-and-defense` | AI-allowed build, then defend and extend it, then review without AI | take-home |
| | 6 | `ai-conducted-interviews` | An AI interviewer: adaptive follow-ups, transcript scoring, disclosure and consent | ai-interviewer, integrity |
| **C — AI-engineering rounds** | 7 | `llm-system-design-round` | The current prompt set; scoping, evals, cost and failure as first-class | design-eval-debug |
| | 8 | `eval-design-round` | Eval-first design; calibrated judges; what a strong answer measures | design-eval-debug |
| | 9 | `debug-the-llm-app-round` | A looping agent; right document, wrong answer; regression after a model swap | design-eval-debug |
| | 10 | `fde-decomposition-and-customer-sim` | The decomposition case and the customer role-play | fde |
| **D — The person** | 11 | `deep-dive-and-behavioral` | Concise two-way delivery; the project deep dive; values rounds | behavioral |
| **E — Capstone** | 12 | `mock-loop-capstone` | A full mock loop on the rubric; a four-week preparation plan | all |

Cross-links (durable depth lives elsewhere): Ch 3 → Working with AI Ch 2–6 and 9; Ch 7 → LLM App
Engineering Ch 11 and Production AI Systems Ch 11; Ch 8 → Evaluation Ch 12; Ch 9 → Production AI
Systems' incident and monitoring chapters.

## Conventions

- **Frontmatter:** `part: 5`; `volatility: feature-surface`; `freshness: literature-survey`;
  `draft: true`; LOS ids `LOOP-<chapter>.<n>`, each with an anchor that exists in the body.
- **Shape:** the §5 chapter shape in `CLAUDE.md`, unchanged.
- **Demos:** one hand-authored `ScenarioQuiz` per chapter (`src/data/loops_<slug>_demo.json`): round
  scenarios and judgment calls, never fabricated model output, never a company's real question.
- **Companion:** `companion/interview-loops/`: a round-rules checklist (Ch 2), an AI-use disclosure
  note template (Ch 2, 6), a transcript self-review rubric (Ch 3, 5), and mock-loop scripts (Ch 12).
  Workflow artifacts, no library.
- **Rubric:** the series' four dimensions (Technical Correctness · Trade-off Awareness · Evaluation
  Rigor · Communication); each chapter names its weighted dimension.

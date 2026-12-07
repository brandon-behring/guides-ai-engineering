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
| **B — Coding rounds** | 3 | `agentic-coding-round` | Steering a coding agent in a multi-file repo; the session can be watched and replayed | agentic-round, platform |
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

## Terms (use these words, with these meanings, in every chapter)

- **Loop:** the whole set of interviews for one application, from the first screen to the last
  round. **Round:** one interview in it, with its own format, interviewer and rules.
- **AI-allowed round:** a round whose rules let the candidate use an AI assistant, whether any tool
  or only the one the environment provides. **AI-free round:** a round whose rules forbid it.
- **Agentic coding round:** an AI-allowed coding round where the candidate drives a coding
  assistant or agent over a repository, and the session itself is evidence.
- **AI-conducted interview:** a round in which an AI system asks the questions or scores the
  answers. It is a format, not a rule: the candidate's own AI use can still be forbidden in it.
- **Transcript:** the record of a session with an assistant: the candidate's prompts, its replies,
  and what the candidate accepted, changed or rejected. Say only what the evidence says about it:
  platforms say they save it for review and replay, and some vendors say they score AI skills from
  it; no company page in the evidence says the company scores the prompt log. Never write that
  "the transcript is graded" as a general fact.
- **Disclosure note:** the candidate's written account of AI use (companion
  `ai-use-disclosure.md`).

## Who owns what

Each topic is taught in one chapter. Other chapters link to it and may add a dated callout for a
rule specific to their round, but do not re-teach it.

| Ch | Owns | Links out to, instead of re-teaching |
|---|---|---|
| 0 | Why rules are set per round; the mixed loop; the guide's map | Ch 1 (roles), Ch 2 (rules) |
| 1 | Which rounds each role's loop weights, and how to read a posting for it | Ch 3–11 per round |
| 2 | The kinds of AI rule, how to ask before the round, integrity and identity checks (rules and consequences), accommodations; the round-rules checklist | Ch 6 for AI-conducted notices |
| 3 | Steering an assistant or agent in a round; what the session shows and who can see it; the self-review sheet | Working with AI Ch 2–6 and 9 for the working loop |
| 4 | AI-free live coding, code reading and assessments; why they stay; keeping unaided skill when you work with AI daily | Working with AI Ch 5 for reading code |
| 5 | AI-allowed take-homes, the disclosure note, the defense and extension round, review without AI | Ch 3 for steering, Ch 2 for rules |
| 6 | AI-conducted interviews: format, follow-ups, scoring, notice, consent and the law, quoted with scope | Ch 2 for the candidate's own AI use |
| 7 | The LLM system-design round: what is asked, how to run the time, what a strong answer covers | LLM App Engineering Ch 11 and Production AI Systems Ch 11 for design depth |
| 8 | The eval-design round | Evaluation Ch 7 and 12 |
| 9 | The debugging round: a looping agent; the right document with a wrong answer; a regression after a model swap | Production AI Systems Ch 5 and 9, Evaluation Ch 10 |
| 10 | The forward-deployed decomposition case and the customer role-play | Ch 7 for design depth |
| 11 | The project deep dive, behavioral and values rounds, concise two-way delivery | Working with AI Ch 7 |
| 12 | A full mock loop; a four-week plan; `mock-loop-scripts.md` | every chapter |

## Weighted rubric dimension per chapter

Each chapter's `## How this is graded` names this dimension as weighted, so the guide does not
contradict itself: Ch 0 Trade-off Awareness · Ch 1 Trade-off Awareness · Ch 2 Communication · Ch 3
Evaluation Rigor · Ch 4 Technical Correctness · Ch 5 Communication · Ch 6 Communication · Ch 7
Trade-off Awareness · Ch 8 Evaluation Rigor · Ch 9 Technical Correctness · Ch 10 Trade-off
Awareness · Ch 11 Communication · Ch 12 Communication.

## Callout reminders

- **Default (`recruiter`):** a rule or a round that binds the candidate, as an employer or the
  platform running the interview for it states it. The closing line tells the reader to confirm
  with the recruiter.
- **`reminder="source"`:** anything else that can change: a job posting's description of the work, a
  platform's product features, a vendor's claims, a survey number, a law.
- **Dates:** `asOf` is the page's own date; an undated page, or one with only a month, uses the
  access date with `accessed`, and the body gives the month the page shows.

## Cross-link URLs (the frontmatter `slug`, not the file name)

- Working with AI: `/ai-engineering/chapters/working-with-ai/<slug>/`, with slugs
  `what-interviewers-test` (Ch 1), `clarify-before-you-code` (2), `preregistration` (3),
  `strategic-prompting` (4), `reading-ai-code` (5), `verification-under-automation` (6),
  `communication-while-you-delegate` (7), `anti-patterns` (8), `agentic-workflows` (9).
- LLM App Engineering Ch 11: `/ai-engineering/chapters/llm-app-engineering/system-design-capstone/`.
- Production AI Systems: `/ai-engineering/chapters/production-ai-systems/<slug>/`, with
  `observability-stack` (5), `evaluating-in-production` (6), `incidents-reliability` (9),
  `system-design-capstone` (11).
- Evaluation: `/ai-engineering/chapters/evaluation/<slug>/`, with `llm-as-judge` (7),
  `agentic-task-eval` (10), `eval-strategy-capstone` (12).
- This guide: `/ai-engineering/chapters/interview-loops/<slug>/`, with the slugs in the outline.
- Companion worksheets: link to the GitHub copy,
  `https://github.com/brandon-behring/guides-ai-engineering/blob/main/companion/interview-loops/<file>`.

## Conventions

- **Frontmatter:** `part: 5`; `volatility: feature-surface`; `freshness: literature-survey`;
  `draft: true`; LOS ids `LOOP-<chapter>.<n>`, each with an anchor that exists in the body.
- **Shape:** the §5 chapter shape in `CLAUDE.md`, unchanged.
- **Demos:** one hand-authored `ScenarioQuiz` per chapter (`src/data/loops_<slug_with_underscores>_demo.json`): round
  scenarios and judgment calls, never fabricated model output, never a company's real question.
- **Companion:** `companion/interview-loops/`: a round-rules checklist (Ch 2), an AI-use disclosure
  note template (Ch 2, 6), a transcript self-review rubric (Ch 3, 5), and mock-loop scripts (Ch 12).
  Workflow artifacts, no library.
- **Rubric:** the series' four dimensions (Technical Correctness · Trade-off Awareness · Evaluation
  Rigor · Communication); each chapter names its weighted dimension.

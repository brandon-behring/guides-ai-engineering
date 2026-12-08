# Guide #5 — AI Interview Loops (outline + status)

Plan of record: `docs/plans/active/2026-12-07_late-2026-rebuild.md`, Wave 2. Writing rules:
`CLAUDE.md`. Evidence: `docs/research/interview_loops/` (research plan, claims, ledger).

## Status: in progress (Wave 2, branch `wave2/interview-loops`)

Every chapter is `draft: true` until the guide passes the acceptance gate and the owner publishes it.

## What this guide is

- **The round, not the company.** Chapters are organized by round archetype: what the round is,
  what it lets you use, what it grades, how it fails. Company specifics (a company's AI rule for a
  round, a platform's feature, a survey number) appear only inside a `<DatedCallout>`, with the
  source's date and the closing line its kind calls for: "ask your recruiter" for a rule that binds
  the candidate, the source reminder for everything else (§ Callout reminders).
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
| | 6 | `ai-conducted-interviews` | An AI interviewer: adaptive follow-ups, scoring the record, disclosure and consent | ai-interviewer, integrity |
| **C — AI-engineering rounds** | 7 | `llm-system-design-round` | The current prompt set; scoping, evals, cost and failure as first-class | design-eval-debug |
| | 8 | `eval-design-round` | Eval-first design; calibrated judges; what a strong answer measures | design-eval-debug |
| | 9 | `debug-the-llm-app-round` | A looping agent; right document, wrong answer; regression after a model swap | design-eval-debug |
| | 10 | `fde-decomposition-and-customer-sim` | The decomposition case and the customer role-play | fde |
| **D — The person** | 11 | `deep-dive-and-behavioral` | Concise two-way delivery; the project deep dive; values rounds | behavioral |
| **E — Capstone** | 12 | `mock-loop-capstone` | A full mock loop on the rubric; a four-week preparation plan | all |

Cross-links to other guides, where the durable depth lives, are listed chapter by chapter in the
last column of § Who owns what; that table is the one list.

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
  it; no company page in the evidence says the company scores the prompt log. (Perplexity's Spike
  Round records the session and lists effective use of AI tools among its criteria, but does not say
  it scores the log.) Never write that "the transcript is graded" as a general fact.
- **Disclosure note:** the candidate's written account of AI use (companion
  `ai-use-disclosure.md`).
- **Record:** in an AI-conducted interview, the recording or transcript of the candidate's answers
  that the system keeps, scores or passes to a reviewer. It is not an assistant transcript; Ch 6
  says "the record", never "the transcript", for it.

## Who owns what

Each topic is taught in one chapter. Other chapters link to it and may add a dated callout for a
rule specific to their round, but do not re-teach it.

| Ch | Owns | Links out to, instead of re-teaching |
|---|---|---|
| 0 | Why rules are set per round; the mixed loop; the guide's map | Ch 1 (roles), Ch 2 (rules) |
| 1 | Which rounds each role's loop weights, and how to read a posting for it; splitting preparation hours by weight × gap | Ch 3–11 per round; Ch 12 sets the gaps |
| 2 | The kinds of AI rule, how to ask before the round (and what to do with no one to ask), integrity and identity checks (rules and consequences), accommodations; disclosure, including the written disclosure note; the round-rules checklist | Ch 6 for AI-conducted notices |
| 3 | Steering an assistant or agent in a round; what the session shows and who can see it; the self-review sheet | Working with AI Ch 2–6 and 9 for the working loop |
| 4 | AI-free live coding, code reading, and timed assessments with no interviewer; why they stay; the routine that keeps unaided skill | Working with AI Ch 5 for reading code |
| 5 | AI-allowed take-homes, where the disclosure note goes in one, the defense and extension round, review without AI | Ch 3 for steering, Ch 2 for rules and the note |
| 6 | AI-conducted interviews: format, follow-ups, scoring, notice, consent and the law, quoted with scope; answering for the record when no one can steer you | Ch 2 for the candidate's own AI use; Ch 11 for two-way delivery; the round-rules checklist for what to confirm |
| 7 | The LLM system-design round: what is asked, how to run the time, what a strong answer covers | LLM App Engineering Ch 11 and Production AI Systems Ch 11 for design depth |
| 8 | The eval-design round | Evaluation Ch 7 and 12 |
| 9 | The debugging round: a looping agent; the right document with a wrong answer; a regression after a model swap | Production AI Systems Ch 5 and 9, Evaluation Ch 10 |
| 10 | The forward-deployed decomposition case and the customer role-play | Ch 7 for design depth |
| 11 | The project deep dive, the core-expertise (discipline) conversation, behavioral and values rounds, concise two-way delivery, the candidate's own questions | Working with AI Ch 7 |
| 12 | A full mock loop; a four-week plan whose week-1 baseline sets Ch 1's gaps; `mock-loop-scripts.md` | every chapter |

## One home per callout

A quote appears once in the guide, in the chapter that owns its topic. Other chapters say the point
in one durable sentence and link to that chapter. Where two chapters quoted the same page, the
home is:

| Source | Home | Elsewhere |
|---|---|---|
| Applied Intuition: the AI-free screen and "code elegance" | Ch 4 | cut from Ch 7, Ch 8 |
| Applied Intuition: build then demo onsite | Ch 5 | cut from Ch 7, Ch 8 |
| Applied Intuition: "any tool" | Ch 2 (one short example) | — |
| Sonar's per-stage rules | Ch 0 | Ch 4 keeps only "a very simple problem and no AI" |
| Perplexity's hands-on rule | Ch 2 | Ch 4 keeps only the calibration-panel sentence |
| Perplexity's round list | Ch 1 | cut from Ch 11 |
| Codility's candidates page | Ch 0 | cut from Ch 4 |
| Codility's November update | Ch 3, one callout | — |
| Meta's FAQ | Ch 2 | cut from Ch 3 |
| Datadog: AI-assisted coding interviews for certain roles | Ch 3 | cut from Ch 2 |
| Datadog: questions live on a take-home | Ch 5 | — |
| Sonar: AI on a take-home, and output you can speak to | Ch 5 | — |
| GitLab | Ch 2 | cut from Ch 5 |
| Sierra's debugging pilot | Ch 9 | cut from Ch 4 |
| Sierra's onsite build | Ch 5 | — |
| Sierra's phone screen replaced | Ch 7 | cut from Ch 4 |
| Cerebras on verification | Ch 3 | cut from Ch 8 |
| Cerebras on what an assistant cannot replace | Ch 11 | cut from Ch 7 |
| Role postings (OpenAI FDE, Palantir, Anthropic Applied AI, Mistral) | Ch 1 | Ch 10 keeps only what is new: OpenAI's "trade-offs between scope, speed and quality" and the Anthropic FDE posting |
| First Round / Ironclad | Ch 11 | cut from Ch 10 |

Durable prose never leans on a callout's position or wording ("the callout below", "under the rule
quoted above"). It states the point as the guide's own; the callout illustrates it, so the prose
still stands when the callout is cut or goes stale.

## Weighted rubric dimension per chapter

Each chapter's `## How this is graded` names this dimension as weighted, so the guide does not
contradict itself: Ch 0 Trade-off Awareness · Ch 1 Trade-off Awareness · Ch 2 Communication · Ch 3
Evaluation Rigor · Ch 4 Technical Correctness · Ch 5 Communication · Ch 6 Communication · Ch 7
Trade-off Awareness · Ch 8 Evaluation Rigor · Ch 9 Technical Correctness · Ch 10 Trade-off
Awareness · Ch 11 Communication · Ch 12 Communication.

**Format** (the series' format, as in Guides 2 and 3). The four bullets in series order, Technical
Correctness · Trade-off Awareness · Evaluation Rigor · Communication, each `- **Dimension** — …`,
with the weighted one reading `- **Dimension** — this chapter's weighted dimension: …`; no lead
sentence. `### Industry variation` bullets read `- **Segment** — …`.

**Scoring sheets and the capstone grid.** A cell is scored 0–2. A score that doubles a dimension
doubles the round's own weighted dimension from the list above, never Communication by default:
the transcript self-review doubles Evaluation Rigor for Ch 3 and Communication for Ch 5, and each
row of the Ch 12 grid doubles its round's dimension (a row of four cells with the doubled one
counted again, 0–10). The partner scores a cell as the lowest of the script's Watch-for items. A
dimension of the transcript self-review (three lines, 0–6) enters a 0–2 grid cell as its lowest
line; Working with AI's review rubric scores each dimension 0–2, and its own total, which doubles
Communication, stays off the grid. Where two sources score one cell, the cell takes the lower.

**Planning.** Ch 1's allocation sets each round's gap `g` from 0 to 3. Ch 12's week-1 baseline,
one timed attempt at every round on the map (Ch 1's floor), supplies it: `g = 2 − (the round's
lowest cell)`, or 3 for a round you could not finish. A round on the map has no gap until it has
had that attempt. Weeks 2 and 3 are sized with Ch 1's formula. Ch 4 owns the unaided-practice
routine; Ch 12 refers to it.

## Callout reminders

- **Default (`recruiter`):** a rule or a round that binds the candidate, as an employer or the
  platform running the interview for it states it. The closing line tells the reader to confirm
  with the recruiter.
- **`reminder="source"`:** anything else that can change: a job posting's description of the work, a
  platform's product features, a vendor's claims, a survey number, a law.
- **Dates:** `asOf` is the page's own date; an undated page, or one with only a month, uses the
  access date with `accessed`, and the body gives the month the page shows. The page's own date is
  one a reader can see on it (a byline, "Published", "Last updated", "Last modified"), even when the
  page draws it with script from its own data; a date only in the page's metadata (JSON-LD,
  `<meta>` tags) does not count, and the callout uses `accessed`. Where a page shows both a
  published and a last-updated date, `asOf` is the last-updated one; a dated note inside the text
  ("EDIT: …") is not a last-updated date.
- **One source string per URL:** every callout citing the same `href` uses the same `source` text.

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
- **Links to guides not yet built** (Agent Engineering, LLM Foundations): none. Wave 5 adds them.
- **Demos:** one hand-authored `ScenarioQuiz` per chapter (`src/data/loops_<slug_with_underscores>_demo.json`): round
  scenarios and judgment calls, never fabricated model output, never a company's real question.
- **Companion:** `companion/interview-loops/`, workflow artifacts, no library. The files, with the
  chapters that teach them and (after the semicolon) others that link them:
  `round-rules-checklist.md` (Ch 2, and Ch 6 for what to confirm about an AI-conducted round;
  Ch 12), `ai-use-disclosure.md` (Ch 2, 5; Ch 11 rehearses it aloud), `transcript-self-review.md`
  (Ch 3, 5; Ch 9, 12) and `mock-loop-scripts.md` (Ch 12).
- **Rubric:** the series' four dimensions (Technical Correctness · Trade-off Awareness · Evaluation
  Rigor · Communication); each chapter names its weighted dimension.

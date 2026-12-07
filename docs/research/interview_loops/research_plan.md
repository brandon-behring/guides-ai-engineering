# Research plan — AI Interview Loops (Wave 2, guide 5)

Plan of record: `docs/plans/active/2026-12-07_late-2026-rebuild.md`, Wave 2. This folder holds the
guide's evidence: `claims.yml` → `scripts/research/build_ledger.py` → `evidence_ledger.yml`, cached
pages listed in `cache_manifest.yml`, checked by `/citation-audit`.

## Scope

- **In:** how technical interview loops for AI-heavy roles run in late 2026. That covers which rounds
  exist, what each allows (AI use, tools, disclosure), how each is graded, who runs it (a person, a
  platform, an AI interviewer), and the published numbers on how widespread each format is.
- **Out:** interview questions copied from any company's bank; anything from `career_search/`,
  `job_applications/` or an interview the owner sat; advice on evading proctoring, identity checks
  or AI-use detection; the seed volumes vol08, vol09 and `vol_ai_eng_interview`.
- **Durable versus dated.** Every company rule, platform feature, survey number and product name is
  dated and goes in a `<DatedCallout>`. The chapters' durable prose teaches the round archetype and
  the judgment it tests.

## Claim families and the chapters they feed

| Family | Questions the evidence must answer | Chapters |
|---|---|---|
| `policy` | Which companies publish per-round AI rules for candidates, and what each page says: allowed, banned, disclosed, "ask your recruiter". Which loops mix AI-allowed and AI-free rounds. | 0, 2, 3, 4, 5 |
| `agentic-round` | Published descriptions of rounds where the candidate drives an AI coding assistant or agent: what the interviewer watches, whether the transcript is graded, what skills the company names. | 3, 5 |
| `ai-free` | Published descriptions of rounds that stay without AI (live coding, code reading, debugging, assessments), and the stated reason. | 4 |
| `take-home` | Take-home formats that allow AI and a follow-up defense or extension round. | 5 |
| `ai-interviewer` | AI-conducted interviews: who uses them, what they do (adaptive follow-ups, transcript scoring), what candidates are told, and any rules on disclosure or consent. | 6 |
| `integrity` | What platforms and companies say they check (identity, AI use, plagiarism) and the stated consequences. Rules and consequences only. | 2, 6 |
| `platform` | What the assessment platforms (Codility, CoderPad, HackerRank, Karat and others) say their AI-era formats measure, in their own docs. | 3, 4, 6 |
| `survey` | Published survey numbers with their exact population, sample, dates and wording. | 0, 1 |
| `role-map` | How companies describe the AI-heavy roles (AI engineer, applied AI, forward-deployed engineer, ML engineer, research engineer) and their loops, from official pages. | 1, 10 |
| `fde` | Forward-deployed engineering loops: decomposition cases, customer role-play, what is graded. | 10 |
| `design-eval-debug` | Official descriptions of LLM system-design, evaluation-design and debugging rounds. | 7, 8, 9 |
| `behavioral` | Official descriptions of project deep dives and values rounds for these roles. | 11 |

## Seeds (from the plan; each is a lead until its page is opened, cached and quoted)

- Already cached in Wave 1 (`docs/research/existing_guides_refresh/cache_manifest.yml`):
  - Anthropic candidate AI guidance: `https://www.anthropic.com/candidate-ai-guidance`
  - Jane Street: `https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/`
  - Canva: `https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews`
  - Greenhouse 2026 candidate AI interview report:
    `https://www.greenhouse.com/blog/2026-candidate-ai-interview-report`
  - Two reports on Anthropic teams (`felixrieseberg.com`, `newsletter.pragmaticengineer.com`): each
    about one team (CORRECTIONS C9).
- Named in the plan, URLs to find: OpenAI's interview guide; Datadog, LinkedIn and Perplexity
  candidate pages (undated: cite the access date); Sierra (2026-04-22); Codility (2026-11-04);
  CoderPad AI-fluency docs; HackerRank Chakra (TechCrunch 2026-10-05); Karat (2026-01-07); CoderPad
  survey (2026-02); Fortune / Lightcast (2026-09-03); Business Insider on Google (2026-10-20, a
  secondary report: label it so).
- **Do not cite:** Gartner's "72%"; "Apple finals in person"; a dated "Zapier V2". Each failed
  verification in the plan's research.

## Rules for every claim

- A claim's `text` states no more than its excerpts, with the source's own scope: who, where, when
  ("two Anthropic hiring teams", "campus onsites", "US job seekers").
- A secondary report supports only what that report itself says, labelled as secondary. A T3 or T4
  source never carries a claim alone.
- A search result, a summary or memory is a lead, not a source.

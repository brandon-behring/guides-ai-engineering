# Wave 2 acceptance gate, step 5: review brief (AI Interview Loops)

You review Guide 5, "AI Interview Loops", on one dimension. The guide is 13 draft chapters, written
in parallel by five writers who could not see each other's drafts. Find what is wrong; do not fix
it. Your only output file is your report.

## What is under review

- `src/content/interview-loops/00-…12-*.mdx` (13 chapters, all `draft: true`).
- `src/data/loops_*_demo.json` (13 authored quizzes).
- `companion/interview-loops/*.md` (4 worksheets).

## What to read

- `CLAUDE.md`, in full: the rules the chapters must meet.
- `docs/guide-05-interview-loops.md`: the guide's canon (terms, who owns what, the weighted
  dimension per chapter, callout reminders, cross-links).
- `docs/research/interview_loops/claims.yml` and the cached pages it points to (the path is
  `~/Claude/research_cache/<text_path>`, with `text_path` from `cache_manifest.yml`).
- `docs/research/interview_loops/staging/*_report.md`: the researchers' notes, including the
  gaps the chapters must not fill from memory.
- `CORRECTIONS.md`, the section "Never reintroduce".
- The linked chapters of the other four guides, only to judge a cross-link.

Do not read `docs/writers/` (the writers' packets) or any `docs/*REVIEW*` or `ADVERSARIAL` file:
review what the chapters say, not what they were asked to say.

## Your report

Write `docs/research/interview_loops/review_2026-12-07/reviews/<dimension>.md`:

```markdown
# Wave 2 acceptance gate: <dimension>

<one paragraph: what you checked and how>

Severity counts: **must-fix N · should-fix N · nit N**

## Findings, most severe first

- [must-fix] src/content/interview-loops/NN-slug.mdx:LINE — <what is wrong>. Evidence: <the
  quote, the cached text, the rule>. Fix: <the change, as specific as you can make it>.
```

- One bullet per finding, opening with its severity in brackets, then `path:line`. A finding that
  repeats across files names each location.
- **must-fix:** a false or unsupported statement, a widened scope, a rule of `CLAUDE.md` broken,
  advice that helps evade proctoring or detection, a quiz whose correct answer is wrong, something
  that fails the build or misleads a reader about a rule they will face.
- **should-fix:** true but weaker than it should be: unclear, inconsistent with another chapter or
  the canon, a callout that says more or less than its claim, a teaching gap.
- **nit:** wording, typography, small polish.
- Quote the evidence; never assert from memory. If you cannot check something, say so in the
  report rather than guessing.

## Rules

- Edit nothing but your report. Run no git command that writes. Do not run `npm run build`.
- Do not read `career_search/`, `job_applications/`, `~/.claude/plans/`, or the seed volumes
  vol08, vol09 and `vol_ai_eng_interview`.
- Your final reply: the severity counts, the three most serious findings in one line each, and the
  report's path.

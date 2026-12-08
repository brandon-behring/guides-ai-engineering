# Wave 3 acceptance gate, step 5: review brief (Agent Engineering)

You review Guide 6, "Agent Engineering", on one dimension. The guide is 13 draft chapters, written
in parallel by six writers who could not see each other's drafts. Find what is wrong; do not fix
it. Your only output file is your report.

## What is under review

- `src/content/agent-engineering/00-…12-*.mdx` (13 chapters, all `draft: true`).
- `src/data/agents_*_demo.json` (7 authored quizzes) and the six computed demos the chapters import
  (`harness_demo.json`, `context_demo.json`, `compaction_demo.json`, `isolation_demo.json`,
  `gate_demo.json`, `reliability_demo.json`), with their generators in `scripts/build_demo_data.py`.
- `companion/src/mini_harness/` and `companion/tests/test_mini_harness.py`.
- The islands `src/components/ContextBudgetExplorer.tsx`, `AgentReliabilityExplorer.tsx` and the
  change to `AgentTraceExplorer.tsx` (`git diff da130ad cda59f6 -- src/components/AgentTraceExplorer.tsx`).

## What to read

- `CLAUDE.md`, in full: the rules the chapters must meet.
- `docs/guide-06-agent-engineering.md`: the guide's canon (terms, the rulings from the evidence,
  who owns what, the weighted dimension per chapter, callouts, cross-links).
- `docs/research/agent_engineering/claims.yml` and the cached pages it points to (the path is
  `~/Claude/research_cache/<text_path>`, with `text_path` from `cache_manifest.yml`).
- `docs/research/agent_engineering/staging/*_report.md`: the researchers' notes, including the
  gaps the chapters must not fill from memory.
- `docs/writers/agent-engineering/companion-spec.md`: the companion's contract (for the companion
  and demos dimensions only).
- `CORRECTIONS.md`, the section "Never reintroduce".
- The linked chapters of the other four guides, only to judge a cross-link.

Do not read the writers' brief and packets (`docs/writers/agent-engineering/COMMON.md`,
`packet-*.md`) or any `docs/*REVIEW*` or `ADVERSARIAL` file, or other guides' review folders:
review what the chapters say, not what they were asked to say.

## Your report

Write `docs/research/agent_engineering/review_2026-12-07/reviews/<dimension>.md`:

```markdown
# Wave 3 acceptance gate: <dimension>

<one paragraph: what you checked and how>

Severity counts: **must-fix N · should-fix N · nit N**

## Findings, most severe first

- [must-fix] src/content/agent-engineering/NN-slug.mdx:LINE — <what is wrong>. Evidence: <the
  quote, the cached text, the rule>. Fix: <the change, as specific as you can make it>.
```

- One bullet per finding, opening with its severity in brackets, then `path:line`. A finding that
  repeats across files names each location.
- **must-fix:** a false or unsupported statement, a widened scope, a rule of `CLAUDE.md` broken,
  a working exploit or payload, a quiz whose correct answer is wrong, a computed number the code
  does not produce, a companion bug that changes a demo's lesson, something that fails the build,
  or a mechanism taught as general on one vendor's word.
- **should-fix:** true but weaker than it should be: unclear, inconsistent with another chapter or
  the canon, a callout that says more or less than its claim, a teaching gap.
- **nit:** wording, typography, small polish.
- Quote the evidence; never assert from memory. If you cannot check something, say so in the
  report rather than guessing.

## Rules

- Edit nothing but your report. Run no git command that writes. Do not run `npm run build`.
- Do not read `career_search/`, `job_applications/`, `~/.claude/plans/`, or the seed volumes
  vol08, vol09 and `vol_ai_eng_interview`.
- You may run the companion tests, `python3 scripts/build_demo_data.py` (then check that
  `git status --short src/data` is empty) and the lints in `CLAUDE.md` § Commands.
- Your final reply: the severity counts, the three most serious findings in one line each, and the
  report's path.

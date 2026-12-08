# Wave 3 acceptance gate, step 5: fixer brief (Agent Engineering)

Seven reviewers (facts ×3, currency, pedagogy, demos, companion) read Guide 6 and wrote 218
findings. The integrator merged them into one file per writer block, ruled on the ones that cross
blocks, corrected the evidence ledger and fixed the companion. You fix one block. Your files are
the only files you edit.

## Read first, in this order

1. `CLAUDE.md`, in full.
2. `docs/guide-06-agent-engineering.md`, the canon, in full. It was amended for this review:
   - **Terms:** "hand-off" means a hand-off note and nothing else; **escalation** (to a person);
     **control hand-off** (agent to agent, one SDK's term, said so at first use); voice pipeline
     **stages** and **conversions**.
   - **Ruling 9** gained three cases: deprecated or legacy products, a product in transition (the
     command-line coding agent whose unpaid users moved to a successor on 2026-06-18) and versioned
     benchmarks.
   - **Ruling 11 (new):** a protocol's mechanisms are durable, its revision is dated (Ch 5).
   - **Who owns what:** rows 1, 2, 3, 4, 5, 7, 8, 10 and 11 now split the topics the review found
     taught twice: sandboxing (Ch 8 the vendors' defaults, Ch 10 what any sandbox must cover), MCP
     security (Ch 5 the audience check, token passthrough and annotations; Ch 10 scope
     minimisation, the confused deputy and local servers), instruction files (Ch 6; Ch 8 links),
     approval gates (Ch 1 the modes; Ch 10 what goes beyond them), tool search (Ch 4), what a
     sub-agent returns (Ch 7), long-running work across sessions (Ch 3), SWE-bench Verified and
     METR's tests-versus-mergeable result (Ch 8), the harness-engineering experiment (Ch 8; Ch 0
     keeps its one scoped callout).
   - **Conventions:** the Industry-variation segment spellings ("Startup", "Enterprise or
     regulated", "Big tech", "Frontier lab") and one `sources:` label per URL, from the page's own
     title.
3. `docs/writers/agent-engineering/COMMON.md` and your packet, `packet-<X>.md`. Their rules on
   evidence, names, voice and security still bind you. Your packet's grant still limits what you
   may cite, with two additions: any claim your findings file names, and any claim
   `ledger_fixes.md` assigns to your chapters.
4. Your findings file, `docs/research/agent_engineering/review_2026-12-07/findings/block-<X>.md`.
5. `review_2026-12-07/ledger_fixes.md`: the claims the integrator corrected (Was / Now / Evidence)
   and the new claims, each with the chapter and section that should cite it.
6. `review_2026-12-07/companion_changes.md`: what changed in `mini_harness` and the demo JSON, and
   the replacement text for every chapter sentence, code excerpt or number that no longer matches.
7. The reviews in `review_2026-12-07/reviews/*.md`, but only when a finding is unclear.

Do not read any other block's findings file. The MUST-NOT-read list in `COMMON.md` still applies.

## What to do

- **Apply every must-fix and should-fix,** and every nit unless it conflicts with the canon. Where a
  finding and the canon disagree, the canon wins: report the conflict.
- **Shared findings** (marked "Shared with block …"): change only your own files; the other block
  applies its part. A finding shared with `companion` has been applied to the code already: make
  the chapter match `companion_changes.md`.
- **Callouts:**
  - **Claims changed under you.** Make every callout that cites a corrected claim say what the
    claim now says, with its scope.
  - **Homes.** Cut or keep each callout as the canon's "Who owns what" and "One home per claim"
    say. Where you cut one, keep the point in one durable sentence and link the chapter that holds
    the quote. Keep the URL in `sources:` only if the chapter still relies on it.
  - **Density.** Cut, shorten or merge the callouts the pedagogy review names for your chapters.
    A callout that only repeats the durable sentence above it goes.
- **Durable prose does not lean on a callout.** Never write "the callout below" or "as quoted
  above". State the point as the guide's own.
- **One vendor is one witness** (rule 4). Where only one vendor or one post says something, write
  "one vendor's docs" or "one vendor reports", and keep the general point only if a second vendor
  or a paper supports it, or label it as this guide's judgment.
- **Accepted additions from the currency review** (cite only claims in `ledger_fixes.md`):
  - Ch 1 (block A): a short durable paragraph after "Where state lives" on building a harness or
    renting a hosted one (what a hosted harness takes off your hands: the loop, the sandbox,
    compaction, caching; what it takes away: control of context, data-retention options,
    portability), with one three-vendor callout.
  - Ch 3 (block B): the later post finding that compaction's insufficiency depended on the model
    (in the vendor's own scope), one clause in the durable prose (re-test the choice when the model
    changes), and the client-side SDK compaction callout rewritten as deprecated.
  - Ch 5 (block C): what a server's users pay on a host that defers tool definitions, and why the
    server's `instructions` then matter, with a pointer to Ch 4; the extensions list as the live
    page has it; the donation to the foundation as completed, if `ledger_fixes.md` supports it.
    Ch 6: Agent Skills' move to the foundation, if `ledger_fixes.md` supports it.
  - Ch 7 and Ch 8 (block D): the corrected Agent Card rule; the product-in-transition clause
    (ruling 9) at the first callout in each chapter that names that coding agent; Terminal-Bench
    as a versioned benchmark (ruling 9).
  - Ch 10 (block E): a callout on the 2026 sandbox escape during evaluations, carrying the vendor's
    account and the independent red-team's, and one durable sentence: evaluation and training
    environments get production-grade egress control and monitoring, and a monitor covers only the
    traffic and events it is wired to see.
  - Ch 11 (block F): one clause where the chapter discusses monitoring transcripts: a monitor must
    see compaction events, or the summarized part of a run goes unwatched (link Ch 10).
  - **Declined** (do not add): NIST's post on cheating in agent evaluations, METR on covering up
    misbehavior, infrastructure noise in benchmarks, a vendor's post on components of agent memory,
    the agent-plugins format, NIST's agent-identity initiative, and replacing the 25 redirected
    URLs (each still resolves, and the URL is the ledger's key).
- **Quizzes** must pass `check_chapter_shape.py`'s quiz-level length check. No item's correct
  answer may be longer than the longest other candidate by more than about six characters; trim
  it, or lengthen a distractor with its own (mistaken) reasoning. A distractor stays a real
  choice: no straw men, no verdict inside a candidate, and no absolutes ("always", "every",
  "never") that only the wrong answers carry.
- **New material** a finding asks for: in the chapter's voice, under an existing `##` as a `###` or
  as paragraphs (a new `##` needs its own objective and anchor). It may state no perishable fact
  without a claim you may cite; name the claim in your report.
- **`last_verified`** stays 2026-12-07. Add an audit row to `provenance.audit_history`:
  `{ date: 2026-12-07, type: revised, file: <path>, note: "Wave 3 review fixes" }`.

## Checks you run before you finish (paste the last lines in your report)

```bash
for F in <your chapter files>; do
  python3 scripts/research/check_chapter_shape.py $F --require-draft
  node scripts/research/check_mdx.mjs $F
done
python3 scripts/freshness/known_false.py
python3 scripts/check_dated_names.py
python3 scripts/research/check_chapter_sources.py --guide agent-engineering
```

- Every check must pass on your files. Report a hit in another block's file; do not fix it.
- Do not run `npm run build`. Run no git command that writes.

## Your report (your final reply)

1. **Findings.** One line per finding, by location: *fixed*, *partly fixed* (what is left and why)
   or *declined* (the reason: a canon ruling, a missing claim, or a reviewer error you can show).
2. **Claims.** For each chapter, the claim ids it now relies on that it did not before, and the ids
   it no longer relies on, so the integrator can update `chapters:` in `claims.yml`.
3. **Callouts.** For each chapter, the count before and after.
4. **Gaps.** The facts a finding needed that no claim supports.
5. **Ambiguities** in the canon or this brief, and how you left them.
6. **Checks.** The output of each check, verbatim (last lines).

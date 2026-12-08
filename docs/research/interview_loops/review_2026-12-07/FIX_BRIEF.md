# Wave 2 acceptance gate, step 5: fixer brief (AI Interview Loops)

Four reviewers (facts, currency, pedagogy, demos) read Guide 5 and wrote findings. The integrator
merged them into one file per writer block and ruled on the ones that cross blocks. You fix one
block. Your files are the only files you edit.

## Read first, in this order

1. `CLAUDE.md`, in full. Its Demos section has a new rule on answer length across a quiz.
2. `docs/guide-05-interview-loops.md`, the canon, in full. It was amended for this review. The new
   rulings are:
   - the **Record** term;
   - the **Who owns what** rows for Ch 1, 2, 4, 5, 6, 11 and 12;
   - **One home per callout**;
   - the **Format**, **Scoring sheets** and **Planning** paragraphs;
   - **Links to guides not yet built**.
3. `docs/writers/interview-loops/COMMON.md` and your packet, `packet-<X>.md`. The rules on evidence,
   names, voice and integrity still bind you. Your packet's evidence grant still limits what you may
   cite. The exception is a claim this brief or your findings file names.
4. Your findings file, `docs/research/interview_loops/review_2026-12-07/findings/block-<X>.md`.
5. The reviews it came from, `review_2026-12-07/reviews/*.md`, but only when a finding there is
   unclear.
6. The worksheets in `companion/interview-loops/`. The integrator has already revised them. Your
   chapters must agree with them.

Do not read any other block's findings file. The MUST-NOT-read list in `COMMON.md` still applies.

## What to do

- **Apply every must-fix and should-fix finding,** and every nit unless it conflicts with the canon.
  Where a finding and the canon disagree, the canon wins. Report the conflict.
- **Some findings are shared with another block** (marked "Shared with block …"). Change only your
  own files. The other block applies its part from its own copy.
- **Callouts:**
  - **Homes.** Cut or keep each callout as the canon's "One home per callout" table says. Where you
    cut one, keep the point in one durable sentence, and link to the chapter that holds the quote.
  - **Sources.** Where a cut leaves a `sources:` row that no callout or link in the chapter still
    cites, remove the row.
  - **Callouts you keep.** Make each say exactly what its claim says, with the claim's scope. The
    integrator has corrected six claims since you wrote:
    - `claim_pol_sonar_stages` now includes the recruiter interview;
    - `claim_plat_coderpad_ai_assist_interview` is dated 2026-07-02, "last updated";
    - `claim_role_fde_palantir_customer_problem_interview` now separates First Round's sentence from
      her recollection, and keeps "design a solution";
    - `claim_role_anthropic_fde_posting` now says Munich, Germany;
    - `claim_role_palantir_fdse_posting` now says Chicago, IL;
    - `claim_role_gitlab_ml_engineer` now includes the global recruiter screen.
- **Durable prose does not lean on a callout.** Never write "the callout below", "the rule quoted
  above" or "the last two callouts". State the point as the guide's own.
- **Quizzes** must pass `check_chapter_shape.py`'s quiz-level length check.
  - No item's correct answer may be longer than the longest other candidate by more than about six
    characters.
  - To get there, trim the correct answer, or lengthen a distractor with its own (mistaken)
    reasoning. A distractor stays a real choice: no straw men, and no candidate carries its own
    verdict.
  - Aim for the correct answer to be the longest in about one item in four.
- **New material a finding asks for** (a paragraph, a ### subsection, a quiz item):
  - Write it in the chapter's voice.
  - Put it under an existing `##` section as a `###`, or as paragraphs. A new `##` needs its own LOS
    and anchor, and the shape checker fails an anchor without one.
  - It may state no perishable fact unless the fact has a claim you may cite. Name the claim in your
    report.
  - It may not link to Agent Engineering or LLM Foundations, which do not exist yet.
- **Exact wording to share.** Where the guide says what to do with no one to ask (a timed
  assessment), use the checklist's rule. With no interviewer, the platform's instructions page is
  the rule. If it is silent, follow the stricter reading, and tell the recruiter in writing what you
  assumed, before the deadline if you can.
- **`last_verified`** stays 2026-12-07. Add an audit row to `provenance.audit_history`:
  `{ date: 2026-12-07, type: revised, file: <path>, note: "Wave 2 review fixes" }`.

## Checks you run before you finish (paste the last lines in your report)

```bash
for F in <your chapter files>; do
  python3 scripts/research/check_chapter_shape.py $F --require-draft
  node scripts/research/check_mdx.mjs $F
done
python3 scripts/freshness/known_false.py
python3 scripts/check_dated_names.py
python3 scripts/research/check_chapter_sources.py --guide interview-loops
```

- Every check must pass on your files. Report a hit in another block's file; do not fix it.
- Do not run `npm run build`. Run no git command that writes.

## Your report (your final reply)

1. **Findings.** Give one line per finding, by location: *fixed*, *partly fixed* (say what is left
   and why) or *declined* (give the reason: a canon ruling, a missing claim, or a reviewer error you
   can show).
2. **Claims.** For each chapter, list the claim ids its callouts now cite, and the ids it no longer
   cites, so the integrator can update `chapters:` in `claims.yml`.
3. **Gaps.** List the facts a finding needed that no claim supports.
4. **Ambiguities.** List the ones you hit in the canon or in this brief, and how you left them.
5. **Checks.** Give the output of each check, verbatim (last lines).

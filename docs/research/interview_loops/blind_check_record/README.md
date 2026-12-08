# Blind check record — Wave 2, Guide 5 (acceptance gate, step 6)

The spec is `../blind_check.yml` (9 entries: C9, C10, C12 and the sourced corrections of the Wave 2
review, C43–C46, C48, C49); the tool is `scripts/research/blind_check.py`; the accepted statements
and their reasons are in `../blind_check_adjudication.yml`. This folder keeps what each blind agent
was given and returned, except the cached source pages and the built page text: each
`check/batch-1/sources.json` names the URL behind every `S<n>`.

| Path | What it is |
|---|---|
| `round-N/find/batch-1/questions.md` | the topic questions a finder was given |
| `round-N/find/batch-1/found.json` | the passages the finder copied from the built pages |
| `round-N/check/batch-1/statements.md` | the old claims and found passages, shuffled and unlabelled |
| `round-N/check/batch-1/verdicts.json` | the checker's verdict, quoted source passage and reason |
| `round-N/check/batch-1/sources.json` | the URL of each source file the checker read |
| `round-N/keys/batch-1.json` | which statement was the old claim and which the found passage |

## The pages

Guide 5's chapters are drafts, so the scaffold builds no page for them. Every round read pages built
in a throwaway worktree (`~/Claude/.worktrees/guides-ai-engineering-wave2-preview`) with `draft`
flipped locally and never committed: round 1 at 8f738cf, rounds 2 and 3 at 8f34cb6, round 4 at
b87ad99. The final `verify` of every round reads the b87ad99 pages, so each passage that decides an
entry is on the page as it stands after the adversarial review.

## Rounds

1. **Round 1** (all 9 entries; finder and checker fresh). Six entries pass:
   - L01 (C9), L02 (C10), L08 (C48): old claim contradicted, found passage supported.
   - L03 (C12): old claim judged partly supported, the checker naming the US scope the correction
     restored; accepted on review.
   - L04 (C43), L05 (C44): old claim contradicted, found passage supported; each finder also copied
     one other answer, accepted on review because it does not restate the old claim.
   - Three entries go to later rounds, each for a reason in the spec or the page:
     - L06 (C45): the passage said companies will ask "what you would change", which no source
       states. Ch 5 now gives that list as the guide's own advice, in its own sentence (8f34cb6).
     - L07 (C46): the source was MT-Bench's abstract page, which lacks the 85%-against-81% sentence.
       The paper's HTML is now cached under `interview_loops` and is the source.
     - L09 (C49): the passage names the titles "applied AI engineer" and "agent engineer", carried by
       two pages the spec had not listed (Anthropic's Applied AI Engineer posting, Sierra's post);
       they are now listed. The old claim was judged partly supported, naming the overreach C49
       removed; accepted on review.
2. **Round 2** (L06, L07, L09; fresh finder and checker). L07: old claim contradicted; found passage
   partly supported only for "it says how settled the labels are", the chapter's own reading;
   accepted on review. L09: found passage supported; old claim as in round 1. L06: found passage
   partly supported because "several" rested on two sources; the spec now lists the two other
   take-home pages Guide 5 cites (Perplexity's Spike Round introduction, GitLab's AI interview page).
3. **Round 3** (L06; fresh finder and checker). Old claim contradicted (GitLab publishes a take-home
   rule with no live questioning), found passage supported; the finder's two other answers (the
   Sonar and Mercury callouts) accepted on review.

4. **Round 4** (L03, L04, L05, L07; fresh finder and checker). The adversarial review (gate step 7)
   changed the four passages: Ch 6's survey sentence, Ch 2's rule for a timed assessment with no
   interviewer (C51), Ch 5's take-home paragraph and Ch 8's judge-agreement passage. On the b87ad99
   pages the other five entries' passages are unchanged and still pass. L03: found passage
   supported; old claim partly supported, as in round 1, accepted on review. L04: old claim
   contradicted, found passage supported, and two other answers (C43's scoped sentence and C51's
   rule) accepted on review. L05: old claim contradicted; found passage partly supported only for
   its conditional advice ("where a defense round follows, each of these is something you can be
   asked about"), accepted on review, and its other answer is round 1's. L07: old claim
   contradicted, found passage supported.

## Deciding rounds

| Entry | Correction | Deciding round |
|---|---|---|
| L01, L02, L08 | C9, C10, C48 | 1 |
| L09 | C49 | 2 |
| L06 | C45 | 3 |
| L03, L04, L05, L07 | C12, C43, C44, C46 | 4 |

## Re-running

`verify` must be given the cache manifests the round was packed with: round 1 used this guide's
manifest and Wave 1's (`docs/research/existing_guides_refresh/cache_manifest.yml`), which hold
different captures of two of its URLs; rounds 2 to 4 used this guide's alone.

```bash
D=<a draft build's dist>
A="--spec docs/research/interview_loops/blind_check.yml --dist $D \
   --adjudication docs/research/interview_loops/blind_check_adjudication.yml"
M=docs/research/interview_loops/cache_manifest.yml
python3 scripts/research/blind_check.py verify $A --out ROUND1 --manifest $M \
  --manifest docs/research/existing_guides_refresh/cache_manifest.yml --entries L01,L02,L08
python3 scripts/research/blind_check.py verify $A --out ROUND2 --manifest $M --entries L09
python3 scripts/research/blind_check.py verify $A --out ROUND3 --manifest $M --entries L06
python3 scripts/research/blind_check.py verify $A --out ROUND4 --manifest $M --entries L03,L04,L05,L07
```

Result on 2026-12-07, on the b87ad99 pages: 3/3, 1/1, 1/1 and 4/4. All 9 corrections pass; 6
statements accepted on review (the old claims of L03 and L09; L05's round-4 passage; the other
answers of L04, L05 and L06), and no ruling in the file goes unused. Earlier counts in commit messages
(eafe655: 7; 49e12fd: 6 at the time) describe the file before round 4.

# Wave 2 research brief: one evidence cluster per researcher

You gather evidence for the AI Interview Loops guide (guide 5). You write no chapter. You stage
claims with verbatim excerpts of cached primary pages; the integrator merges them into
`claims.yml`, builds the ledger and runs `/citation-audit`. Several researchers work at once in one
working tree, each with its own staging files.

## Read first

1. `CLAUDE.md` (the writing constitution): rules 1, 2, 3, 5 and 7 bind you.
2. `docs/research/interview_loops/research_plan.md`: the claim families, the chapters they feed, the
   seeds and the do-not-cite list.
3. `docs/research/existing_guides_refresh/claims.yml`: the shape of a claim, and the interview
   pages Wave 1 already cached and quoted (search it for `interview`, `candidate`).
4. `CORRECTIONS.md` § "Never reintroduce": the interview claims this series already got wrong (C5,
   C6, C8, C9, C10 and the rest). Do not stage a claim that restates one.

## Your cluster

Your prompt names your prefix (`pol`, `plat`, `surv` or `role`), your claim families and your seeds.
Cover your families as far as primary sources allow. Find more sources than the seeds: search, then
open the primary page. A claim you cannot ground is a finding too: list it in your report.

## How to stage a claim

```bash
F=docs/research/interview_loops
P=<prefix>
# 1. Cache a primary page; stdout appends to your staging manifest (it already has its header).
python3 ~/Claude/research_toolkit/scripts/cache_source.py --topic interview_loops \
  --date 2026-12-07 URL [URL ...] >> $F/staging/${P}_cache_manifest.yml
#    Quote the stub warning lines, which otherwise break YAML:
sed -i "s/^    - JS-shell stub detected \(.*\)$/    - \"JS-shell stub detected \1\"/" \
  $F/staging/${P}_cache_manifest.yml
# 2. Find the byte-exact excerpt for a sentence as you read it on the page:
python3 scripts/research/find_excerpt.py URL "the sentence as a reader sees it" \
  --manifest $F/cache_manifest.yml --manifest $F/staging/${P}_cache_manifest.yml \
  --manifest docs/research/existing_guides_refresh/cache_manifest.yml
# 3. Add the claim to $F/staging/${P}_claims.yml (ids claim_<prefix>_<slug>; `chapters: []`, since
#    the chapters do not exist yet; `family:` one or more family names from the research plan).
#    Then check; this must exit 0 before you finish:
python3 scripts/research/build_ledger.py $F --check $F/staging/${P}_claims.yml \
  --extra-manifest $F/staging/${P}_cache_manifest.yml --content-root src/content
```

- **A page Wave 1 already cached** is cached for you: `find_excerpt.py` finds it through the third
  `--manifest`. But `--check` searches only this folder's manifests, so cache the URL once into your
  own staging manifest too (the capture is content-addressed: same bytes, no duplicate file).
- **A claim's text** states no more than its excerpts, with the source's scope: who, where, when,
  and which population. Say "one Anthropic hiring manager", "campus onsites", "US job seekers",
  "the company's careers page says". Never widen a team to a company or a pilot to a rollout.
- **Dates.** Record the page's own date in the claim text when it has one ("in a 2026-11-02 post").
  For an undated page, write "as of 2026-12-07 (accessed)".
- **Source tiers** (in `source_type` / `source_quality`, as in Wave 1's claims.yml): a company's own
  page, a platform's own docs, a survey publisher's own report are primary. Press is secondary: use
  it only for what the article itself reports, and say so in the claim text ("Business Insider
  reported that ..."). A forum post, a candidate's blog or a prep site never carries a claim alone.
- **Excerpts.** Paste what `find_excerpt.py` prints, JSON-quoted, with `occurrence: N` when it
  repeats. One or two sentences each; two short excerpts beat one long one.
- **Better text.** If a page comes back as a JavaScript stub with no text, try its print view, a
  `.md` version, an RSS item or the vendor's docs repository on GitHub. If none works, list the page
  in your report as uncached; do not quote it from memory or from a search snippet.

## Do not

- **No chapter, no shared file.** Write only your three staging files:
  `staging/<prefix>_claims.yml`, `staging/<prefix>_cache_manifest.yml`, `staging/<prefix>_report.md`.
- **No git.** Run no git command that writes.
- **Excluded material.** Do not read or use `career_search/`, `job_applications/`,
  `~/.claude/plans/`, any interview the owner sat, or the seed volumes vol08, vol09 and
  `vol_ai_eng_interview`. Do not use a company's leaked or confidential interview questions, or a
  question bank copied from a prep site.
- **Integrity.** Record rules and consequences (what is checked, what happens). Stage nothing on how
  to evade proctoring, identity checks or AI-use detection, and no "what slips through" claims.
- **No fabrication.** No quote that is not word for word from a cached page.

## Your report

Write `docs/research/interview_loops/staging/<prefix>_report.md`:

1. **Claims staged**, one line each: id, the claim in a few words, source and date, tier.
2. **Per family:** what the evidence supports, and what it does not (the gaps a writer must not
   fill from memory).
3. **Leads not used**, with the reason: no primary page, paywalled, stub without text, secondary
   only, contradicted by the primary page, or out of scope.
4. **Scope warnings** a writer must keep (for example, "a pilot in two offices", "US only").
5. **Dated names**: every company, product and model name your claims use, for
   `scripts/freshness/dated_names.tsv`.
6. The output of the `--check` command, verbatim, last 5 lines.

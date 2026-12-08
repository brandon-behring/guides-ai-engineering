# Wave 3 research brief: one evidence cluster per researcher

You gather evidence for the Agent Engineering guide (guide 6). You write no chapter. You stage
claims with verbatim excerpts of cached primary pages; the integrator merges them into
`claims.yml`, builds the ledger and runs `/citation-audit`. Several researchers work at once in one
working tree, each with its own staging files.

## Read first

1. `CLAUDE.md` (the writing constitution): rules 1, 2, 3, 4 and 5 bind you.
2. `docs/research/agent_engineering/research_plan.md`: the claim families, the chapters they feed,
   the seeds, the lead lists and the rules for every claim.
3. `docs/research/existing_guides_refresh/claims.yml`: the shape of a claim, and the agent, MCP,
   tool and benchmark pages Wave 1 already cached and quoted (search it for `mcp`, `tool`, `agent`,
   `pass`, `bench`, `inject`, `context`).
4. `CORRECTIONS.md` § "Never reintroduce": the claims this series already got wrong. Do not stage a
   claim that restates one.

## Your cluster

Your prompt names your prefix, your claim families and your leads. Cover your families as far as
primary sources allow. Find more sources than the leads: search, then open the primary page. For
each mechanism, look for at least two vendors (for example Anthropic, OpenAI and Google) or a
primary paper. A claim you cannot ground is a finding too: list it in your report.

**Today is 2026-12-07, and your training data stops months before it.** Agent products, protocols
and benchmarks changed during 2026. Do not assume a page says what you remember: open it. Prefer the
newest primary page (a current spec revision, a vendor's current docs page) and record its date.

## How to stage a claim

```bash
F=docs/research/agent_engineering
P=<prefix>
# 1. Cache a primary page; stdout appends to your staging manifest (it already has its header).
python3 ~/Claude/research_toolkit/scripts/cache_source.py --topic agent_engineering \
  --date 2026-12-07 URL [URL ...] >> $F/staging/${P}_cache_manifest.yml
#    Quote the stub warning lines, which otherwise break YAML:
sed -i "s/^    - JS-shell stub detected \(.*\)$/    - \"JS-shell stub detected \1\"/" \
  $F/staging/${P}_cache_manifest.yml
# 2. Find the byte-exact excerpt for a sentence as you read it on the page:
python3 scripts/research/find_excerpt.py URL "the sentence as a reader sees it" \
  --manifest $F/staging/${P}_cache_manifest.yml \
  --manifest docs/research/existing_guides_refresh/cache_manifest.yml
# 3. Add the claim to $F/staging/${P}_claims.yml (ids claim_<prefix>_<slug>; `chapters: []`, since
#    the chapters do not exist yet; `family:` one or more family names from the research plan).
#    Then check; this must exit 0 before you finish:
python3 scripts/research/build_ledger.py $F --check $F/staging/${P}_claims.yml \
  --extra-manifest $F/staging/${P}_cache_manifest.yml --content-root src/content
```

- **A page Wave 1 already cached** is cached for you: `find_excerpt.py` finds it through the second
  `--manifest`. But `--check` searches only this folder's manifests, so cache the URL once into your
  own staging manifest too (the capture is content-addressed: same bytes, no duplicate file).
- **arXiv papers:** cache the HTML version (`https://arxiv.org/html/<id>`) when it exists, or the
  abstract page (`https://arxiv.org/abs/<id>`) for what the abstract says. A PDF is cached with its
  extracted text; check that `find_excerpt.py` finds your sentence before you rely on it.
- **A claim's text** states no more than its excerpts, with the source's scope: who, which setup,
  when, which population or benchmark split. Say "Anthropic's engineering blog reports", "on
  OSWorld-Verified", "in one vendor's docs". Never widen one vendor to "the industry", a benchmark
  split to the benchmark, or an announcement to a shipped feature.
- **Dates.** Record the page's own date in the claim text when it has one ("in a 2026-07-28
  revision", "a 2025-06-13 post"). For an undated page, write "as of 2026-12-07 (accessed)".
- **Source tiers** (in `source_type` / `source_quality`, as in Wave 1's claims.yml): a vendor's own
  docs or engineering blog, a specification, a standards body's page and a paper are primary.
  Press is secondary: use it only for what the article itself reports, and say so. A practitioner's
  blog or a forum post never carries a claim alone; it may carry who coined a term, beside a primary
  source for the substance.
- **Excerpts.** Paste what `find_excerpt.py` prints, JSON-quoted, with `occurrence: N` when it
  repeats. One or two sentences each; two short excerpts beat one long one. Every number, date and
  scope word in the claim text must be inside an excerpt.
- **Better text.** If a page comes back as a JavaScript stub with no text, try its `.md` version
  (many docs sites serve one: append `.md`, or try `/llms.txt`), its print view, an RSS item or the
  vendor's docs repository on GitHub (raw.githubusercontent.com). If none works, list the page in
  your report as uncached; do not quote it from memory or from a search snippet.

## Do not

- **No chapter, no shared file.** Write only your three staging files:
  `staging/<prefix>_claims.yml`, `staging/<prefix>_cache_manifest.yml`, `staging/<prefix>_report.md`.
- **No git.** Run no git command that writes. Do not edit anything in `~/Claude/research-dossiers`.
- **Excluded material.** Do not read or use `career_search/`, `job_applications/`,
  `~/.claude/plans/`, any interview the owner sat, or the seed volumes vol08, vol09 and
  `vol_ai_eng_interview`. Manning text and DeepLearning.AI transcripts are not sources here.
- **Security content.** Record attack classes, published results and defenses. Stage no working
  exploit, payload or step-by-step attack.
- **No fabrication.** No quote that is not word for word from a cached page.

## Your report

Write `docs/research/agent_engineering/staging/<prefix>_report.md`:

1. **Claims staged**, one line each: id, the claim in a few words, source and date, tier.
2. **Per family:** what the evidence supports, and what it does not (the gaps a writer must not
   fill from memory). Say where two vendors agree, where they differ, and where only one vendor
   documents a mechanism.
3. **Leads not used**, with the reason: no primary page, stub without text, secondary only,
   contradicted by the primary page, superseded by a newer page, or out of scope.
4. **Scope warnings** a writer must keep (for example, "internal eval only", "one benchmark split",
   "announced, not shipped").
5. **Dated names**: every company, product, model and framework name your claims use, for
   `scripts/freshness/dated_names.tsv`.
6. **Durable statements**: up to ten one-sentence mechanisms your evidence supports without naming
   any vendor, model or version, each with the claim ids behind it. Writers build durable prose
   from these.
7. The output of the `--check` command, verbatim, last 5 lines.

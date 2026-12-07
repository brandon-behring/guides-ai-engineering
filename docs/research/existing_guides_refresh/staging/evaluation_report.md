# Wave 1 correction report: evaluation

Writer: evaluation guide (prefix `eval`), 2026-12-07. Inventory: 79 rows. Every row was acted on.

**Totals:** 22 sourced · 1 dated · 45 generalized · 11 cut (= 79).

**Staging:** `evaluation_claims.yml` holds 27 claims with 53 excerpts.
`build_ledger.py --check` exits 0 ("27 claims, 53 evidence entries, 53 anchored links").
`evaluation_cache_manifest.yml` holds 24 captures.

## Checks

| Check | Result |
|---|---|
| `check_mdx.mjs src/content/evaluation/*.mdx` | 13/13 compiled, exit 0 |
| `known_false.py --baseline …` | No hit in the guide. Exit 1, caused only by stale baseline rows. Two of them are mine, from lines I fixed: `evaluation/08-benchmark-literacy.mdx swebv-trust-target` and `evaluation/09-rag-evaluation.mdx temperature-as-fix`. The others belong to other guides. |
| `check_dated_names.py --baseline …` | The evaluation guide and its two demo files have 0 hits; the guide had no baseline rows. Exit 1, caused only by other guides' stale rows. |
| `build_ledger.py --check` | exit 0 |
| Cross-check | Every `sources:` URL and every `<DatedCallout href>` in the 13 chapters is an evidence URL in `claims.yml` or in my staging claims (0 missing). |

## 1. Per chapter

| Ch | Sourced | Dated | Generalized | Cut | Notes |
|---|---|---|---|---|---|
| 00 | 0 | 0 | 7 | 2 | Rows 6 and 7 got C5's and C8's "Now" wording. Row 9: `eval-toolkit` has no public package I could confirm, and RAGAS is a product, so both became "production evaluation libraries". |
| 01 | 0 | 0 | 2 | 0 | |
| 02 | — | — | — | — | No rows; frontmatter only. |
| 03 | 0 | 0 | 1 | 0 | |
| 04 | 1 | 0 | 1 | 0 | Row 13 is scoped to Guo et al. (logit classifiers, image and document datasets). Added that an LLM's stated confidence has no logits to rescale. |
| 05 | 1 | 0 | 4 | 0 | Row 17 (C2) is written as durable mechanism and cites three vendors. |
| 06 + `reference_demo.json` | 2 | 0 | 5 | 0 | Rows 72–73 are the demo. Row 21 now carries the 59.4% flawed-tests evidence (from C1), unnamed in prose. |
| 07 | 2 | 0 | 3 | 0 | Row 27: position bias is now "swapping the order can change the verdict; which slot is favoured depends on the judge". Row 28: "kills" became "neutralizes order-driven wins (they become ties)". |
| 08 + `benchmark_demo.json` | 13 | 1 | 11 | 1 | Row 37 (C1) is dated: two callouts. Row 38 (GAIA, WebArena) and MBPP are cut, replaced by sourced τ²-bench, OSWorld and Terminal-Bench 2.0 rows. The table is rebuilt by capability family, 13 rows, each from its paper. A churn passage was added. |
| 09 | 2 | 0 | 3 | 2 | Row 52: "(the core RAGAS metrics)" dropped (counted as cut). Row 53: the inventory was right, and the mapping is now corrected. |
| 10 | 1 | 0 | 3 | 0 | Row 59 is sourced to τ-bench's statement of both unbiased estimators (the HumanEval PDF text is too mangled to quote cleanly). Added pass^k and capability vs regression suites inside the existing `agent-passk` and `agent-design` sections: no new anchor, since an orphan anchor fails validate check #9. |
| 11 | 0 | 0 | 2 | 2 | Row 64 (DATE) was generalized: the Federal Reserve SR 11-7 URL returned 404, and I cached no regulation. |
| 12 | 0 | 0 | 3 | 4 | Rows 66 (C5) and 71 (tools) were generalized. |

**Rows where the inventory's expected action changed:**
- **Row 46 (Goodhart).** No cacheable primary source gives Strathern's wording: Cambridge Core is a stub, and the only full texts are third-party PDF copies. The chapter now quotes Goodhart's original formulation, "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes", via Manheim & Garrabrant (arXiv 1803.04585, tier T2). It gives the measure/target paraphrase unquoted and unattributed.
- **Row 40 (MT-Bench).** I could not check whether current releases still report MT-Bench. It is presented as coming from the judge-bias paper, with no claim about current use.
- **Row 35 (GPQA Diamond).** No question count for Diamond could be extracted from the PDF. Only the existence of the subset and its selection rule are stated.

**Perishable or wrong claims the inventory missed, now fixed:**
- **00:118.** "The same four dimensions that decide … rounds" became a fact about this series.
- **03:194 and 08:103.** "The classic miss" and "almost every misleading leaderboard reduces to" were made durable.
- **05:103.** The canary mechanism was **reversed**. The old text said canaries are planted in training data; they are embedded in the eval data, so a corpus builder can filter them and a model that completes one has probably seen the set. This line is unsourced: the BIG-bench PDF lost the section in extraction. Added a sourced line that string matching misses paraphrased items (Yang et al.).
- **06 stretch, 07 table, 07 Practice.** Self-preference was widened to "family". It is narrowed to the same model, since the paper concerns a judge's own generations.
- **08.** The plan's "LMArena" is already stale: the platform's own page reads "Arena (formerly LMArena)". This is now in a dated callout.
- **10:166.** The echo of "n ≥ 5" was generalized.

## 2. Proposed `CORRECTIONS.md` changes

**C1, update locations.**
- Corrected in Wave 1: `evaluation/08-benchmark-literacy.mdx` (old :89, :97, :146, :164) and `src/data/benchmark_demo.json` (old :41).
- Add old 08:89, 08:97 and `benchmark_demo.json:41` to the record, as the inventory notes.

**C2, update locations.** `evaluation/09-rag-evaluation.mdx:173` and `evaluation/05-data-integrity.mdx:133` are corrected.

**New: Chatbot Arena's rating is Bradley–Terry, not Elo; the platform renamed.**
- **Was:** "| **Chatbot Arena** | human preference, head-to-head | Elo from votes |".
- **Now:** The paper fits Bradley–Terry coefficients; earlier versions of its interface reported Elo. The platform now calls itself Arena (formerly LMArena).
- **Evidence:**
  - "A standard score function in this setting is the vector of Bradley-Terry (BT) coefficients" — https://arxiv.org/html/2403.04132
  - "previous evolutions of our online interface have reported different ranking scores, such as the Elo score" — same page
  - "We made this change because the BT coefficients are better for the purpose of statistical estimation." — same page
  - "Arena (formerly LMArena)" and "The platform, previously known as Chatbot Arena" — https://lmarena.ai/about (undated, accessed 2026-12-07)

**New: Type-I/II is not intrinsic/extrinsic.**
- **Was:** "(the hallucination literature calls these *intrinsic* vs *extrinsic*)".
- **Now:** Both intrinsic and extrinsic compare output with its source, so both are Type-I; Type-II is a retrieval failure.
- **Evidence:** "The generated output that contradicts the source content." and "The generated output that cannot be verified from the source content" — https://arxiv.org/html/2202.03629

**New: verifiers are not "unbiased" or "bias-free".**
- **Was:** "verifiers are free, deterministic, and bias-free"; "an executable verifier beats every other method: exact, free, and unbiased".
- **Now:** "cheap, deterministic and free of judge biases, but only as sound as their checks".
- **Evidence:** "at least 59.4% of the audited problems have flawed test cases" — OpenAI, the C1 page.

**New: post-cutoff sets are contamination-resistant, not contamination-proof.**
- **Was:** "which is contamination-proof by construction".
- **Evidence:** "designed to be resistant to both test set contamination and the pitfalls of LLM judging and human crowdsourcing" — https://arxiv.org/abs/2406.19314

**New: self-preference concerns a judge's own outputs.**
- **Was:** "the judge favors its own family's style".
- **Now:** A judge scores its own outputs above others' that humans rate as equal.
- **Evidence:** "where an LLM evaluator scores its own outputs higher than" … "while human annotators consider them of equal quality" — https://arxiv.org/abs/2404.13076

**New: Goodhart's wording.**
- **Was:** "When a measure becomes a target, it ceases to be a good measure." quoted as Goodhart's law.
- **Now:** Quote Goodhart's original formulation; give the paraphrase unquoted.
- **Evidence:** "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes." — https://arxiv.org/html/1803.04585 (Manheim & Garrabrant quoting Goodhart).
- **Lint:** none proposed.

## 3. Proposed lint rows

Each pattern below was tested: it matches its fixture, and it has 0 hits in the corrected repo except where noted.

`scripts/freshness/known_false.tsv` (id · regex · fixture · source · note):

```
arena-elo	\belo (from|ratings?|scores?)[^.]{0,30}\b(votes|arena)\b|\barena\b[^.]{0,20}\belo (ratings?|scores?|from)	| **Chatbot Arena** | human preference, head-to-head | Elo from votes | preference ≠ correctness |	https://arxiv.org/html/2403.04132	Arena fits Bradley–Terry coefficients; Elo was an earlier interface's score.
intrinsic-extrinsic-type	calls these \*?intrinsic\*? (vs\.?|versus|and) \*?extrinsic	(the hallucination literature calls these *intrinsic* vs *extrinsic*)	https://arxiv.org/html/2202.03629	Both are generator-vs-source failures (Type-I); Type-II is retrieval.
verifier-unbiased	(verifier|exact match)[^.]{0,80}(bias-free|unbiased)	verifiers are free, deterministic, and bias-free — but only exist when correctness is checkable.	https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/	A verifier is only as sound as its tests.
contamination-proof	contamination-proof by construction|\bis contamination-proof	(the LiveBench idea from Chapter 8), which is contamination-proof by construction.	https://arxiv.org/abs/2406.19314	Contamination-resistant while newer than the model.
self-preference-family	favou?rs? its own (model )?family|own family's style	**self-preference bias** — the judge favors its own family's style, so	https://arxiv.org/abs/2404.13076	The evidence is about a judge's own generations.
one-of-most-common-reasons	one of the most common reasons[^.]{0,60}(fail|reject)	is one of the most common reasons otherwise-strong candidates fail these rounds.	docs/REVIEW_FINDINGS_2026-06-08.md	C5 lint gap (inventory row 6).
single-most-common	single most common	This is the single most common "we had evals and still shipped a regression" story.	docs/REVIEW_FINDINGS_2026-06-08.md	C5 lint gap (row 62). NOTE: also hits llm-app-engineering/07-rag-in-production.mdx:109 today.
very-common-rejection	very common (interview )?rejection reason	A very common interview rejection reason is jumping straight to a solution	docs/REVIEW_FINDINGS_2026-06-08.md	C5 lint gap (row 66).
demand-research-converges	demand research[^.]{0,60}converges	Interview demand research across many companies converges on a small set of dimensions	docs/REVIEW_FINDINGS_2026-06-14.md	C8 lint gap (row 7).
```

`scripts/freshness/dated_names.tsv`:
- `gpt-bare	\bGPT(?:-class)?\b(?!-\d)	model	Bare "GPT" and "GPT-class"; GPT-4+ is the gpt row; GPT-2/3 untouched.` It matches `"GPT says"` and `GPT-class`, not `GPT-4` or `GPT-3`, and has 0 repo hits.
- `lmarena	\bLMArena\b	product`. It occurs only inside a callout today.

## 4. Changes a computed demo or companion code needs

- **`companion/src/mini_eval/agent.py`:** add `pass_hat_k(n, c, k) = C(c,k)/C(n,k)` with tests. Ch 10 shows pass^k as a formula only, because the function does not exist.
- **`agent_demo`** could then plot a pass^k curve beside pass@k.
- **`rag_demo()` in `scripts/build_demo_data.py`** writes "Type-I hallucination" (`rag_demo.json:148,152`). The chapter's NoteBox explains the mnemonic, so this is acceptable, but "unsupported claim (Type-I)" would match the new description.
- **No prose of mine quotes computed-demo numbers** that changed. The evaluation guide does not use `budget_demo` or `cascade_demo`.
- **Outside my scope:** `README.md:26` and `companion/README.md:6` name `eval-toolkit`. I could not confirm that a public package by that name exists.

## 5. `claims.yml` chapter lists

- `claim_swebv_flawed_tests` should gain `evaluation/06-reference-based-vs-free`.

All other existing claims my chapters cite already list them: `claim_swebv_stopped_reporting`, `claim_swebench_pro_v2_*`, `claim_sampling_params_effort` (05, 09) and `claim_pass_hat_k` (10).

## 6. Open questions for the integrator

1. **`DatedCallout` reminder text.** It always prints "Company rules change … Confirm the current rules with your recruiter." On the three evaluation callouts (SWE-bench Verified, SWE-Bench Pro V2, Arena) that sentence is off-topic. I propose a `reminder` prop, or a no-reminder variant for non-hiring facts.
2. **Plan §1.2 says "LMArena".** The platform's own page now says "Arena (formerly LMArena)", so the plan's wording is stale.
3. **The HumanEval size excerpt.** It is byte-exact but whitespace-collapsed by PDF extraction: `"164originalprogrammingproblems"` from `https://arxiv.org/pdf/2107.03374`. Is that acceptable, or should it be swapped for a cleaner source?
4. **Volatility choices.** Chapters 05, 08 and 09 are `architectural-pattern`: sourced statements about current reasoning-model settings and benchmark standing. The rest are `stable-principle`.
5. **Shared scratchpad.** Another writer overwrote my scratchpad helper `fm.py` mid-run, so two of my frontmatter updates silently did nothing until I re-ran them from a private folder. No chapter content was affected, but future fan-outs should give each writer its own scratch subfolder.
6. **SWE-Bench Pro V2 callout date.** `asOf` is 2026-11-11, the date of the cached v2 revision; v1 is dated 2026-10-16.

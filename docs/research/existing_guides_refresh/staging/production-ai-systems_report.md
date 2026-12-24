# Wave 1 report — production-ai-systems

Writer: Wave 1 correction writer, guide 3 (`production-ai-systems`). Branch `wave1/correct-and-cite`.
Inventory: `inventory/production-ai-systems.md` (137 rows, pinned to `7159c20`).
Staging: `staging/production-ai-systems_claims.yml` (16 claims, 34 evidence entries) and
`staging/production-ai-systems_cache_manifest.yml` (13 new cache entries).

Files edited: the 13 chapters in `src/content/production-ai-systems/` and seven authored demos:
`deploy_rollout_demo.json`, `throughput_levers_demo.json`, `eval_in_prod_demo.json`,
`guardrails_demo.json`, `capstone_production_demo.json`, `production_craft_demo.json` and
`production_myths_demo.json`. No computed demo, companion file or script was touched.

## Checks (run 2026-12-07, after the last edit)

| check | result |
|---|---|
| `node scripts/research/check_mdx.mjs src/content/production-ai-systems/*.mdx` | 13/13 compiled, exit 0 |
| `known_false.py --baseline …` | 0 hits not baselined. The guide has no new hit. Exit 1 comes only from stale baseline rows. Two are mine: `04-cost-engineering.mdx price-frontier-2024` and `price-mini-2024`. The other four belong to other guides. |
| `check_dated_names.py --baseline …` | 0 pairs over the baseline, exit 1 from stale rows. Mine: `05-observability-stack.mdx datadog` (allows 1, found 0). Without `--baseline` the guide has **0** hits in its chapters and in its 13 demos. |
| `build_ledger.py … --check staging/production-ai-systems_claims.yml` | "16 claims, 34 evidence entries, 34 anchored links", exit 0 |
| `python3 -m unittest discover -s scripts/freshness` | 57 of 58 pass. `test_repository_is_within_its_baseline` fails on two stale rows: `llm-app-engineering/06 cohere` (not mine) and `production-ai-systems/05 datadog` (mine). It passes once the integrator runs `--shrink-baseline`. |
| Frontmatter self-check (script) | In all 13 chapters: `last_verified: 2026-12-07`; volatility is set; the last `ai_tools` entry is "Claude Opus 5.5 (Anthropic)"; the last audit entry is `corrected`; the LOS anchors equal the body anchors; every callout `href` is in `sources:`; every URL of every claim the chapter relies on is in its `sources:`. `draft:` is untouched. |
| `npm run build` | Not run, as the brief requires. |

Every `<DatedCallout>` in the guide carries `reminder="source"`, as the coordinator asked. There are
four: ch01 model versions, ch04 prices, ch04 agent-loop dollars and ch08 OWASP. None of them is
about a company's hiring rules.

## 1. Per-chapter counts, and rows not acted on

States: **S** sourced (a ledger claim backs it), **D** dated (inside a callout), **G** generalized
(durable rewrite), **C** cut. Each row is counted once, in its final state.

| file | S | D | G | C | rows |
|---|---|---|---|---|---|
| 00-why-production-ai-systems | 0 | 0 | 2 | 3 | 1–5 |
| 01-deploying-ai-safely | 2 | 0 | 5 | 0 | 6–12 |
| 02-latency-anatomy | 2 | 0 | 6 | 0 | 13–20 |
| 03-throughput-levers | 7 | 0 | 4 | 0 | 21–31 |
| 04-cost-engineering | 2 | 2 | 9 | 0 | 32–44 |
| 05-observability-stack | 1 | 0 | 1 | 0 | 45–46 |
| 06-evaluating-in-production | 0 | 0 | 3 | 3 | 47–52 |
| 07-drift-and-decay | 0 | 0 | 1 | 1 | 53–54 |
| 08-guardrails | 5 | 2 | 3 | 0 | 55–64 |
| 09-incidents-reliability | 0 | 0 | 3 | 0 | 65–67 |
| 10-self-host-vs-api | 1 | 0 | 13 | 2 | 68–83 |
| 11-system-design-capstone | 0 | 0 | 4 | 1 | 84–88 |
| 12-interview-craft-transfer | 0 | 0 | 6 | 4 | 89–98 |
| authored demo JSON | 1 | 0 | 11 | 3 | 99–101, 103–108, 110–115 |
| **total acted on (113)** | **21** | **4** | **71** | **17** | |

How the rows were classified:

- **Sourced** (21): rows 7, 8, 15, 18, 21, 22, 23, 26, 27, 28, 29, 35, 38, 45, 55, 56, 58, 60, 62,
  77 and 104.
- **Dated** (4): rows 36, 37, 59 and 61.
- **Cut** (17): rows 1, 2, 5, 48, 49, 50, 53, 70, 79, 84, 89, 90, 94, 95, 113, 114 and 115.
- **Generalized** (71): every other row from 1 to 115, apart from 102, 109 and the
  computed-demo rows.

**Rows where my action departed from the inventory, with the reason:**

- **14 (VERIFY → G).** No primary source gives a "~1 ms per billion params per 1K input tokens"
  prefill rate. The constant is now labelled a rule of thumb, as the plan asks. See open question 4.
- **16 (VERIFY → G).** The arithmetic now applies the labelled rules of thumb, so it is an
  estimate, not a claim.
- **19 (VERIFY → G).** The KV ceiling is arithmetic. Ch 3 carries the code and its sources.
- **25 (VERIFY → G).** Bits-to-bytes arithmetic, recomputed for the GQA shape: 29 → 59.
- **26 (VERIFY → S).** The inventory's lead "vLLM's core trick" is false. Iteration-level
  scheduling is Orca's (OSDI 2022), and PagedAttention is the later paper. Both are now sourced.
- **27 (GENERALIZE → S).** Sourced instead: Leviathan for exact outputs, and Medusa for draft heads.
- **28, 29 (VERIFY → S).** Recomputed for the published 8B GQA shape:
  - at 6,144 tokens, 0.8 GB per request and a batch of 9;
  - with 8-bit weights, a 16 GB KV budget and a batch of about 19.
  - Row 29's "int8 frees ~16 GB" is fixed. 8-bit weights free 8 GB, which raises the budget
    from 8 GB to 16 GB.
- **61 (VERIFY → D).** I did not verify that the 2025 list *added* LLM08. The callout now says
  only that the list has a separate entry for vector and embedding weaknesses.
- **63, 75, 76 (VERIFY → G).** No primary source supports "frequently mandatory" or "frequently
  the actual reason". The frequency claims are gone and the mechanism stays.
- **72, 74 (DATE → G).** A GPU monthly price and a hosted-open-model per-query price have no
  ledger source. Ch 10 now teaches the formula and the proportionality instead of numbers.
- **88, 98 (DATE → G).** No source supports "increasingly the capstone includes…". Both became
  segment-free conditional sentences.
- **103, 105, 107, 108 (G).** The demo JSON cannot carry sources. The wording is durable, and
  the chapter carries the citations.

**Rows not acted on (24).** All of them are outside my edit scope, and the changes they need are in §4.

- **102** `latency_demo.json:3` is computed. Its note already says "stated estimate", so the
  chapter is consistent with it.
- **109** `cascade_demo.json:5-6` is computed and was already regenerated at the 80× rates. Every
  number ch04 quotes matches it:
  - 0.745 kept cheap, 0.98 against 0.977, \$1,586 against \$6,000;
  - miscalibrated: 0.387, \$3,709 and 0.885;
  - the agent-loop rows: 7,500 / 156,000 / 1,008,000 tokens; \$0.06 / \$1.25 / \$8.06;
    \$0.075 / \$0.26 / \$0.79; \$3.60 of \$4.75.
- **116** `break_even_demo.json` is computed. The chapter no longer quotes its numbers, and the
  island is framed as levers, not quotes.
- **117–133** are companion code.
- **134–137** are in `scripts/build_demo_data.py`.

**Perishable claims the inventory missed, fixed the same way:**

- **ch01.**
  - Added a callout with sourced vendor specifics: Gemini's hot-swapped `latest` alias with its
    2-week notice; Anthropic's dateless pinned IDs; Anthropic's 60-day notice; OpenAI's
    "usable until shutdown".
  - The provider-change list now names retirement on the provider's schedule
    (claim_pas_model_retirement_schedules) and a changed default
    (claim_reasoning_carryover_varies).
- **ch02.** Added the reasoning phase before the first visible token
  (claim_pas_reasoning_before_answer) and noted that some interfaces stream a reasoning summary.
- **ch03.**
  - Added MLA (claim_mla_kv_reduction, claim_pas_mla_latent_vector).
  - Added prefix caching (claim_pas_prefix_kv_reuse).
  - Added running prefill and decode on separate machines (claim_pas_prefill_decode_phases).
  - The Practice prompt's "fp16" is now "16-bit precision".
- **ch04.**
  - New section `## What an agent task costs {/* anchor: agent-task-cost */}` with LOS PAS-4.4
    (calculate). Its dollar figures sit in a second callout; the prose keeps the token counts
    and mechanisms.
  - `task_cost_usd` and `agent_loop_calls` are shown, condensed.
- **ch08.**
  - "No privileged marker" is now accurate: role priority is trained, not enforced
    (claim_pas_instruction_hierarchy).
  - Spotlighting's measured reduction is scoped to "in its authors' experiments on one model
    family" (claim_pas_single_stream_injection).
  - CaMeL-style control-flow isolation is described without naming the system
    (claim_pas_control_flow_isolation).
  - "Best-known attack" became "one attack … prompt injection".
- **ch09.** "Almost always the kill switch" became "usually".
- **ch10.**
  - "Rarely prices in" and "the one candidates forget" were frequency claims; both are now plain
    statements.
  - Added that a reasoning model's reasoning tokens belong in *r*
    (claim_reasoning_billed_as_output, which `claims.yml` already maps to ch10).
  - "The island's default puts the bot near the line" now reads "Start from the island's
    defaults", so the sentence survives a regenerated demo.
- **ch11.** "Forty minutes" appeared four times beyond row 85; every instance is now "a fixed
  clock" or "one time-boxed conversation".
- **ch12.** "Routinely under-signal" became "can under-signal".
- **production_myths_demo.json.** "The regression is weeks old" became "can be weeks old".

## 2. Proposed `CORRECTIONS.md` changes

**C4 — new locations.**

- **Move to "Corrected (Wave 1)":**
  - `production-ai-systems/04-cost-engineering.mdx:100-102`, `:169`, `:182`, `:198-200`. Prices
    now sit in one callout as the 80× tier ratio. The prose uses ratios ("cut the bill by about
    three-quarters", "a quarter of the frontier-only bill").
  - `production-ai-systems/12-interview-craft-transfer.mdx:136-138` ("about four times our cost
    ceiling … about a quarter of the cost").
- **Add as "Corrected (Wave 1)":**
  - `production-ai-systems/04-cost-engineering.mdx:72` ("cut the bill to a sliver of itself");
  - `production-ai-systems/10-self-host-vs-api.mdx:104-109` (the \$0.006/query, \$3,000 vs
    \$3,600 and \$0.0006/query figures, replaced by the formula and its proportionality);
  - `src/data/capstone_production_demo.json:15,27` ("\$500/month", "~\$1,700/month", replaced
    by "a quarter of what frontier-only would cost" and "four times over").
- **Keep as "Not yet corrected":**
  - `scripts/build_demo_data.py:1322-1323, 1346` and the `break_even_demo.json` they generate;
  - `src/components/BreakEvenExplorer.tsx` (the "frontier-class \$0.0060/q" label);
  - `companion/src/mini_rag/budget.py:46-49` (the cost formula has no cache or reasoning
    terms; `mini_prod.cost.task_cost_usd` supersedes it).

**C5 — new locations, all corrected in Wave 1** (same origin: the private demand research, rule 7):

- `production-ai-systems/00-why-production-ai-systems.mdx:21-23,132-133`: the "~18% of signal"
  figure and "two of the top documented failure modes" are cut.
- `production-ai-systems/12-interview-craft-transfer.mdx`:
  - `:6` (description), `:18-20`, `:35`: "documented failure modes" and "two most-cited
    rejection reasons" are cut;
  - `:74-76` and `:85-87`: the ranked reasons became conditional reads;
  - `:98-99`: "IC5-vs-IC4 tell" is cut;
  - `:181`: "most separates" became "separates".
- `production-ai-systems/06-evaluating-in-production.mdx:139-140`: "the single most common
  eval-in-prod mistake" became "the mistake this section exists to prevent".
- `production-ai-systems/07-drift-and-decay.mdx:18-20`: "most candidates conflate…" is cut.
- `production-ai-systems/11-system-design-capstone.mdx:18-19`: "where strong-on-paper candidates
  most visibly fail" is cut.
- `src/data/production_craft_demo.json:15,28,41`: "clearest IC5 signal", "a documented IC5 tell"
  and "Two of the most-cited reasons…" are cut.
- **Still open in another guide:** `src/data/capstone_design_demo.json:15` (llm-app-engineering
  ch11), "Jumping without clarifying is among the most-cited rejection reasons".

**New entry — continuous batching is Orca's, not vLLM's.**

- **Was:** "This is vLLM's core trick, with PagedAttention managing KV memory in pages to avoid
  fragmentation" (`03-throughput-levers.mdx:131-132`). Also "Continuous batching (vLLM's core
  trick, with PagedAttention managing the KV memory)" (`throughput_levers_demo.json:28`).
- **Now:** Continuous batching was introduced as iteration-level scheduling by Orca (OSDI 2022). A
  later paper, PagedAttention, keeps each request's KV cache in fixed-size pages and reports
  near-zero waste in KV cache memory.
- **Evidence:**
  - Orca: "we propose iteration-level scheduling, a new scheduling mechanism that schedules
    execution at the granularity of iteration (instead of request)" —
    [USENIX OSDI '22](https://www.usenix.org/conference/osdi22/presentation/yu)
    (claim_pas_orca_iteration_scheduling).
  - PagedAttention: "near-zero waste in KV cache memory" —
    [arXiv 2309.06180](https://arxiv.org/abs/2309.06180) (claim_pagedattention_waste).
- **Lint:** `vllm-continuous-batching` (§3).

**New entry — decode reads the weights, not only the KV cache.**

- **Was:** "memory-bandwidth-bound (reading the KV cache, not saturating the ALUs)"
  (`02-latency-anatomy.mdx:99-100`).
- **Now:** "each step reads the weights (and the KV cache) out of GPU memory".
- **Evidence:** Medusa, "each step necessitates moving the full model parameters from
  High-Bandwidth Memory (HBM) to the accelerator" — [arXiv 2401.10774](https://arxiv.org/abs/2401.10774)
  (claim_pas_prefill_decode_phases).
- **Still uncorrected:** `companion/src/mini_rag/budget.py:34-36` and
  `companion/src/mini_prod/latency.py:95-96`.
- **Lint:** `decode-reads-kv-not-weights` (§3).

**New entry — the 8B KV-cache example used a full-MHA shape, plus an int8 slip.**

- **Was:** "At a 2,048-token context (32 layers, hidden 4,096), one request's KV cache is
  ~1.07 GB" (`03-throughput-levers.mdx:107-109`), and "quantize the weights to int8 (~16 GB
  freed → batch back up)" (`:180`).
- **Now:**
  - The published 8B shape uses grouped-query attention, with 32 query heads and 8 KV heads. It
    needs ~0.27 GB per request at 2,048 tokens: a batch of 29 in 8 GB, against 1.07 GB and 7
    under full multi-head attention.
  - 8-bit weights take ~8 GB. That frees 8 GB, not 16, and raises the KV budget from 8 GB to
    16 GB.
- **Evidence:** claim_gqa_definition and claim_llama3_8b_shape (already in `claims.yml`); the
  arithmetic is `mini_prod.latency.kv_cache_gb`, whose doctests are 1.074 and 0.268.
- **Lint:** `int8-frees-16gb` (§3).

## 3. Proposed lint rows

I tested every pattern below against its fixtures, and every fixture matches. I also ran each
pattern over `src/content`, `src/data`, `src/pages` and `companion`. The repo hits are listed per
row.

`scripts/freshness/known_false.tsv` (id · pattern · fixture · source · note):

| id | pattern | fixture | source | note |
|---|---|---|---|---|
| `ranked-rejection-reasons` | `most[- ](cited\|common) (rejection reasons\|reasons (strong\|candidates\|otherwise))\|top documented failure modes` | map straight onto the two most-cited rejection reasons, 'no production experience' and 'ignoring ops/cost/eval.' | https://github.com/brandon-behring/guides-ai-engineering/blob/main/docs/REVIEW_FINDINGS_2026-06-08.md | C5. A ranked rejection reason with no cited source. **Current hit:** `src/data/capstone_design_demo.json:15` (llm-app-engineering). Baseline it, or land it after that guide's fix. |
| `ic-level-tell` | `\bIC\d\b[^.]{0,20}\b(tell\|signal)\b` | This is the single clearest IC5-vs-IC4 tell | same | C5. A company-specific level ladder stated as a documented tell. No current hit. |
| `single-most-common-mistake` | `single most common[^.]{0,40}mistake` | This is the single most common eval-in-prod mistake | same | C5 family. No current hit. |
| `vllm-continuous-batching` | `vllm's (core )?trick\|continuous batching[^.]{0,40}(from\|introduced by\|invented by) vllm\|vllm (introduced\|invented)[^.]{0,30}continuous batching` | This is vLLM's core trick, with PagedAttention managing KV memory in pages | https://www.usenix.org/conference/osdi22/presentation/yu | New entry (Orca). No current hit. |
| `int8-frees-16gb` | `(int8\|8-bit)[^.]{0,30}~?16 ?GB freed\|(int8\|8-bit)[^.]{0,30}frees? ~?16 ?GB` | quantize the weights to int8 (~16 GB freed → batch back up) | https://arxiv.org/html/2407.21783 | New entry (8B weights at 8 bits are ~8 GB). No current hit. |
| `decode-reads-kv-not-weights` | `(reading\|read\|reads) the kv cache, not (saturating )?the alus\|the kv cache is being read, not the alus` | memory-bandwidth-bound (reading the KV cache, not saturating the ALUs) | https://arxiv.org/abs/2401.10774 | New entry. Matches `companion/src/mini_rag/budget.py:35`, but known_false.py does not scan `.py`, so CI does not see that line. Fix the docstring anyway (§4). |
| `price-per-query-2024` | `\\?\$?0\.0060?\s*/\s*q(uery)?\b` | A \$3,000/month GPU against a frontier-class API at \$0.006/query | https://platform.claude.com/docs/en/about-claude/pricing.md | C4. No hit in scanned files. `BreakEvenExplorer.tsx` still carries "\$0.0060/q", but `.tsx` is not scanned. |
| `frontier-bill-2024` | `\\?\$1,7(00\|25)\s*(/\|per \|a )month` | Frontier-everything blows the cost SLO (~$1,700/month here) | https://platform.claude.com/docs/en/about-claude/pricing.md | C4. A monthly total derived from the 2024 rates. No current hit. |

Check the `source` column against the existing rows' convention. For the Llama 3 paper I used
`https://arxiv.org/html/2407.21783`, the URL `claim_llama3_8b_shape` relies on.

`scripts/freshness/dated_names.tsv` (id · pattern · kind · note):

| id | pattern | kind | note |
|---|---|---|---|
| `serving-engines` | `\bvLLM\b\|\bTGI\b\|\bTensorRT-LLM\b\|\bSGLang\b` | product | Ch 3 named vLLM in durable prose (rows 26, 30, 104). The guide now has no hit. |
| `owasp` | `\bOWASP\b` | company | Ch 8 named OWASP's ranking in its description, LOS and prose (rows 55, 59, 107, 108). It now appears only in a callout and in `sources`. |
| `claude-model-id` | `\bclaude-(?:opus\|sonnet\|haiku\|fable\|mythos\|instant\|\d)` | model | Lower-case API ids (`claude-haiku-4-5`, rows 9–10) slipped past the case-sensitive `claude` row. URLs are skipped, so `platform.claude.com` does not hit. |
| `gpt-bare` | `\bGPT\b(?!-)` | model | Ch 12 had "a vector database and GPT" (row 92). The `gpt` row needs a version number. |
| `observability-products` | `\bArize\b\|\bLangSmith\b\|\bBraintrust\b\|\bEvidently\b\|\bLangfuse\b` | product | Rows 128–130 (companion docstrings, which are not scanned). This keeps them out of chapters. |

For the record: the names-ok marker is used once in the guide, at
`03-throughput-levers.mdx:161`, "Orca serving system (OSDI 2022)", with the reason "research
system named in its paper's title". Orca is not on the name list. I marked the line in case it is
added.

## 4. Changes a computed demo or companion code needs

1. **`scripts/build_demo_data.py` `break_even_demo` (`:1322-1323`, `:1346`).**
   - `api_rates = [0.0006, 0.006]` echoes 2024 prices. Compute both entries with
     `mini_prod.task_cost_usd` at the rates `cascade_demo` already uses, for the bot's 1,500 in
     and 200 out: \$0.00025 (cheapest tier) and \$0.02 (frontier tier). The same values are
     `cascade_demo.json`'s `cost_easy` and `cost_hard`.
   - Label the GPU tiers `[1500, 3000, 6000]` in the demo `note` as illustrative assumptions.
     There is no ledger source for a GPU monthly price.
   - Re-pick `defaults` so the default point is meaningful: at \$0.02/query and \$3,000/month the
     crossover is 5,000/day.
   - The chapter no longer quotes any break-even number, so no chapter edit is needed after
     regenerating.
   - `src/components/BreakEvenExplorer.tsx` hard-codes the "frontier-class \$0.0060/q" label.
     Derive it from the JSON.
2. **`companion/src/mini_rag/budget.py`.**
   - `:10-13`, `:34-36`: call the two constants rules of thumb, and say that decode reads *the
     weights* (and the KV cache), not "the KV cache … not the ALUs". The chapter now says both.
   - `:41-42`: "The decode term usually dominates" holds only for short prompts. Name the regime.
   - `:99-100`: "The single biggest cost lever" should become "often the largest lever when tier
     prices differ by an order of magnitude".
3. **`companion/src/mini_prod/cascade.py:3-4`.** Same "single biggest cost lever" fix.
   - Modelling note, no change required: the routed cost charges escalated queries only the
     frontier call, not cheap plus frontier. `cascade_demo.json`'s note says so ("credits the
     cheap model on kept queries and the frontier on escalated ones"), and the chapter's ratios
     inherit it.
   - With 80× rates, the cheap call adds about 1% to an escalated query.
4. **`companion/src/mini_prod/latency.py`.**
   - `:21`: "a serving stack's own metrics (vLLM, TGI)" should become "an open-source serving
     engine's own metrics".
   - `:95-96`: the KV cache is not "the reason decode is memory-bandwidth-bound"; reading the
     weights is the larger term (Medusa excerpt, §2).
   - `:98-100`: "Most current open models use grouped-query attention" is an unsourced ranking.
     Suggested: "Many current open models use grouped-query attention (Llama 3 among them)",
     citing claim_llama3_8b_shape.
5. **`companion/src/mini_prod/trace.py:11-12`, `monitor.py:12-13`, `drift.py:15-16`.** Replace
   the product names (Arize Phoenix, LangSmith, Arize, Braintrust, Evidently) with categories:
   "an OpenTelemetry-compatible tracing backend", "an eval platform", "a monitoring stack".
6. **`companion/src/mini_prod/cost.py:6-10, 206-207` (rows 131–133).** No change. They match
   claim_reasoning_billed_as_output, claim_prompt_cache_pricing and
   claim_reasoning_carryover_varies.
7. **`companion/src/mini_prod/latency.py:34` (row 127).** No change. "The definition NumPy uses by
   default" describes a definitional fact about a stable library default.
8. **`scripts/build_demo_data.py:804-807` (rows 134–135).** If the `latency_demo` / `budget_demo`
   tier constants still carry `rate_in 0.15 / rate_out 0.60` or the `ttft_ms` / `tok_per_s`
   figures, either label them as assumptions in the demo note or read them from the cascade
   rates. No chapter of this guide quotes them now.

## 5. Claims in `claims.yml` whose `chapters:` should change

- **`claim_reasoning_carryover_varies`: add `production-ai-systems/01-deploying-ai-safely`.**
  Ch01's provider-change list cites "a new version that changes a default you relied on", and its
  `sources:` already holds the claim's URL.
- **`claim_reasoning_billed_as_output`: no change.** It already lists ch10, and ch10 now states
  the fact. Its three URLs were added to ch10's `sources:`.
- **`claim_prompt_cache_pricing`: no change needed.** Ch10's sources contain its URLs only
  because of the price-ratio claim, and ch10 states nothing about cache rates.
- **`claim_mla_kv_reduction`: change the text, not the chapters (see §6.1).**

## 6. Open questions for the integrator

1. **MLA over-attribution in `claims.yml`.** The text of `claim_mla_kv_reduction` reads
   "DeepSeek-V2's multi-head latent attention reduced the KV cache by 93.3% relative to
   DeepSeek 67B". The abstract credits the model, not MLA alone: the 93.3% compares DeepSeek-V2
   with DeepSeek 67B, and the two differ in more than attention.
   - The chapter is scoped to what the source says: "the model that introduced it reports a KV
     cache 93.3% smaller than its team's earlier 67B model".
   - Suggest rewording the claim text to match.
2. **Ch04's second callout.** The agent-loop dollar figures are in their own callout, with the
   same `href` as the price callout. The section's durable prose carries only token counts and
   mechanisms. Is one callout per price surface the intended pattern, or should the two merge?
3. **Single-`href` callouts covering two or three vendors.**
   - The ch01 callout: source Google; body links to the Anthropic and OpenAI pages.
   - The ch04 callouts: source "Anthropic pricing"; body link to OpenAI pricing.
   - Every linked URL is in the chapter's `sources:` and the ledger.
   - If the component should grow a multi-source form, these three are the first users.
4. **The prefill rule of thumb is optimistic.** This is my own arithmetic, not checked against a
   datasheet:
   - prefill ≈ 2 × 8e9 × 1,500 = 2.4e13 FLOP;
   - at roughly 1 PFLOP/s dense 16-bit peak and 50% utilisation, that is ~50 ms;
   - the rule gives 12 ms, so it is about 4× low.
   - The chapter labels it a rule of thumb and says to measure.
   - `budget.py` should either change the constant against a cached datasheet and benchmark, or
     say in its docstring that it is a lower bound.
5. **The `names-ok` use for Orca** (`03:161`) is my judgment that a research system named in its
   paper's title is a durable use. Confirm.
6. **Other guides' stale baseline rows and name hits seen while running the checks:**
   - stale rows: `llm-app-engineering/06 cohere`, plus four known-false rows in evaluation and
     working-with-ai;
   - name hits: `src/data/interview_craft_demo.json:28` (Google, Meta, Canva), imported by
     `llm-app-engineering/12`.
   - None of them is in this guide.
7. **OWASP LLM08 "added in 2025".** The original ch08 said the 2025 list "adds" vector and
   embedding weaknesses. I did not cache the 2023/24 list to confirm the entry is new, so the
   callout says only that the list has the entry. If a later wave wants the "new in 2025" point,
   cache the earlier list first.

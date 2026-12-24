# Wave 1 report — llm-app-engineering (staging prefix `lae`)

Writer: Wave 1 correction writer, 2026-12-07. Branch `wave1/correct-and-cite`; no git writes.

Files changed:
- `src/content/llm-app-engineering/00`–`12` (all 13 chapters)
- `src/data/llm_claims_demo.json`, `prompt_robustness_demo.json`, `adaptation_decision_demo.json`,
  `capstone_design_demo.json`, `interview_craft_demo.json`
- `staging/llm-app-engineering_cache_manifest.yml` (46 captures)
- `staging/llm-app-engineering_claims.yml` (41 claims, 79 evidence rows; `--check` exits 0)

Every chapter got `volatility`, `last_verified: 2026-12-07`, an `ai_tools` append and a `corrected`
audit row. LOS ids, anchors, slugs, chapter numbers and `draft:` are unchanged. Every callout
`href` and `sources:` URL is in a manifest (checked with a script against both manifests).

## 1. Rows by chapter

The state is the row's main fix. "Dated" means the perishable fact moved into a `<DatedCallout>`.

| Chapter / file | Rows | Sourced | Dated | Generalized | Cut | Not acted on |
|---|---|---|---|---|---|---|
| 00 why-llm-app-engineering | 1–9 | 1 (9) | 1 (5) | 6 (1, 2, 4, 6, 7, 8) | 1 (3) | 0 |
| 01 prompt-engineering-discipline | 10–13 | 3 (10, 11, 12) | 0 | 1 (13) | 0 | 0 |
| 02 retrieval-101 | 14–27 | 6 (15, 17, 19, 20, 21, 24) | 1 (14) | 6 (16, 18, 22, 23, 25, 26) | 1 (27) | 0 |
| 03 chunking | 28–33 | 1 (28) | 0 | 4 (29, 31, 32, 33) | 1 (30) | 0 |
| 04 rag-end-to-end | 34–38 | 3 (34, 35, 36) | 1 (37) | 1 (38) | 0 | 0 |
| 05 evaluating-rag | 39–41 | 1 (40) | 0 | 1 (39) | 1 (41) | 0 |
| 06 advanced-rag | 42–56 | 7 (42, 47–52) | 0 | 5 (43, 45, 53, 55, 56) | 3 (44, 46, 54) | 0 |
| 07 rag-in-production + budget_demo | 57–75 | 2 (63, 64) | 3 (69, 70, 71) | 11 (58–62, 65–68, 72, 73) | 1 (57) | 2 (74, 75) |
| 08 agents-tool-use | 76–82 | 5 (76–79, 81) | 1 (80) | 1 (82) | 0 | 0 |
| 09 multi-agent-orchestration | 83–88 | 1 (86) | 1 (88) | 3 (83, 85, 87) | 1 (84) | 0 |
| 10 finetune-vs-rag-vs-prompt | 89–101 | 4 (91, 95, 97, 101) | 2 (93, 99) | 5 (90, 92, 94, 98, 100) | 2 (89, 96) | 0 |
| llm_claims / prompt_robustness / adaptation_decision demos | 102–112 | 8 (102–108, 111) | 0 | 3 (109, 110, 112) | 0 | 0 |
| 11 system-design-capstone | 113–118 | 0 | 0 | 4 (113, 114, 117, 118) | 2 (115, 116) | 0 |
| capstone_design_demo | 119–121 | 0 | 0 | 2 (120, 121) | 1 (119) | 0 |
| 12 interview-craft-transfer | 122–138 | 0 | 4 (129, 130, 131, 138) | 9 (122–126, 132, 135–137) | 4 (127, 128, 133, 134) | 0 |
| interview_craft_demo | 139–142 | 0 | 0 | 2 (140, 141) | 2 (139, 142) | 0 |
| **Total** | **142** | **42** | **14** | **64** | **20** | **2** |

**Rows not acted on**
- **Row 74, `budget_demo.json:56`.** This is a computed demo, and the brief says not to edit it. It
  has already been regenerated at the 80× rates. The cheapest corner now reads $32/month with no
  cache and $13/month at a 60% cache rate; the default cell reads $5,760 (large), $72 (small) and
  $1,778 (cascade). The prose no longer quotes any dollar figure from it.
- **Row 75, `budget_demo.json:3`.** This is also computed. Its `note` already calls the TTFT and
  tokens-per-second constants representative and says to measure your own provider. The prose
  in Chapter 7 now calls the 40 tok/s "the 40 tokens/s the demo assumes".

**Edits beyond the inventory**
- **Ch 1 (C14).** A callout on forced `tool_choice`: rejected on Opus 5.5 and Sonnet 5.5, still
  accepted on Haiku 5.5. The docs point to strict tool use or structured outputs instead.
- **Ch 4 (C2).** A callout on sampling parameters (Anthropic, OpenAI, Google), plus a durable
  sentence: reasoning depth is set by an effort or thinking level.
- **Ch 8 (C3, C13).** The MCP callout gives the revision 2026-07-28 and says it is stateless.
  It says Roots, Sampling and Logging are deprecated, not removed, and covers the donation to AAIF.
  I checked the AAIF point against the MCP blog post of 2025-12-09. The post says Anthropic is
  "donating MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation." The
  chapter states that, not "hosted by".
- **`research_debt_addressed` superlatives softened.** Chapters 03 ("highest-leverage"), 04 ("most
  failures"), 05 ("almost always forgotten"), 06, 07 ("top documented interview failure modes" —
  this is row 57), 08, 09 and 10.
- **Ch 11.**
  - "The highest-signal moment" became "A high-signal moment".
  - The Stretch said AI-assisted coding rounds had "changed shape recently". It now says "at
    some employers".
- **Ch 12.** Three more claims about what interviewers do:
  - "following their cue is itself scored" was softened.
  - "interviews will too" was softened.
  - "the best interview preparation in this guide" was softened.
- **Ch 8, `\$` escapes (a rendering bug).** `remark-math` read `$100 … $1,000` as inline math.
  See open question 1.

## 2. Proposed CORRECTIONS.md changes

**New locations for existing entries (all corrected in this wave)**
- **C2:** `llm-app-engineering/04-rag-end-to-end.mdx:176`. It is now the generation row of the
  table, with a callout at about :206.
- **C3:** `llm-app-engineering/08-agents-tool-use.mdx:156`, now about :175, with a callout at
  about :185.
- **C4**, not previously listed:
  - `llm-app-engineering/07-rag-in-production.mdx:192-193` (the "$45/month" corner)
  - `:198-202`, `:207-208`, `:211-216` and `:219` (the Practice, now in ratio terms with a callout)
  - `:150-152` (the $864 GPU and $0.002/query, now the symbolic break-even G/(30c))
  - `src/data/adaptation_decision_demo.json:46` ("$0.008/query", dropped)
- **C5**, not previously listed:
  - `12-interview-craft-transfer.mdx:6` (description), `:19-20` (research_debt), `:61`
    (YouWillLearn) and `:242-244` (How this is graded)
  - `10-finetune-vs-rag-vs-prompt.mdx:6` ("The #1 judgment question in AI-engineering interviews")
  - `07-rag-in-production.mdx:22-23` and `:108-110` ("the single most common estimation error")
  - `11-system-design-capstone.mdx:79-82` ("rejects more candidates than any knowledge gap")
  - `09-multi-agent-orchestration.mdx:78`
  - `src/data/capstone_design_demo.json:15` ("among the most-cited rejection reasons")
  - Listed locations, now corrected: `12-interview-craft-transfer.mdx:36` and `:76-79`;
    `src/data/interview_craft_demo.json:15`
- **C7:** `12-interview-craft-transfer.mdx:126-127` and `interview_craft_demo.json:28`, both
  corrected.
- **C8:**
  - `12-interview-craft-transfer.mdx:124-126` is new; it now carries the C8 wording and says
    the synthesis is this series', not any one company's published rubric.
  - `interview_craft_demo.json:28` is corrected.
- **C9:** `12-interview-craft-transfer.mdx:255-256` is now a callout. See open question 3.
- **C10:** `12-interview-craft-transfer.mdx:121-122` is now a callout. It cites Tekedia
  (2026-10-20, secondary, from documents reviewed by Business Insider) and says "Google says the
  changes remain part of a pilot".
- **C14:** `01-prompt-engineering-discipline.mdx`, a new callout at about :194.

**New entries**

1. **HNSW memory overhead.**
   - *Was:* `\xrightarrow{\;\times 1.5 \text{ HNSW overhead}\;}\; \approx 28\,\text{GB}`
     (`02-retrieval-101.mdx:215`).
   - *Now:* HNSW links cost roughly M × 8–10 bytes per vector: about 0.6–0.7 GB for 4.5M
     vectors at M = 16. That is small next to the 18 GB of float32 vectors, so the total is about
     19 GB.
   - *Evidence:* "The parameter also determines the algorithm's memory consumption, which is
     roughly `M * 8-10` bytes per stored element." —
     [hnswlib ALGO_PARAMS](https://raw.githubusercontent.com/nmslib/hnswlib/master/ALGO_PARAMS.md)

2. **Fine-tuning data floor.**
   - *Was:*
     - "Data needed | 0–20 examples | documents | 1K–100K examples" (`10-…:110`)
     - "**1K–10K+ clean labeled examples and a *behavioral* failure**" (`:125`)
     - "**5K+ preference pairs**" (`:130`)
     - "50K labeled examples clears the 1K–10K bar" and "1K+ labeled examples → SFT; 5K+
       preference pairs → DPO" (`adaptation_decision_demo.json:41, 67`)
   - *Now:* Vendor guides start in the tens to about a hundred curated examples, scale with
     measured lift, and put quality above quantity. The numbers stay inside a callout.
   - *Evidence:*
     - "We see improvements from fine-tuning on 50–100 examples, but the right number for you
       varies greatly and depends on the use case" and "We recommend starting with 50
       well-crafted demonstrations" —
       [OpenAI, Supervised fine-tuning](https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md)
     - "For best results, we recommend that you start with 100 examples." and "The quality of the
       dataset is far more important than the quantity." —
       [Google Cloud, Prepare supervised fine-tuning data](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini-supervised-tuning-prepare)

3. **Retrieval is not "usually more accurate" than long context.**
   - *Was:* "Retrieval (RAG) fetches only the few relevant chunks per query — cheaper, faster, and
     usually more accurate." (`llm_claims_demo.json:15`)
   - *Now:* Long context is a trade-off. In one study, well-resourced long-context models beat
     RAG on average, and RAG was far cheaper.
   - *Evidence:* "Results reveal that when resourced sufficiently, LC consistently outperforms RAG
     in terms of average performance. However, RAG's significantly lower cost remains a distinct
     advantage." — [Li et al. 2024](https://arxiv.org/abs/2407.16833)

4. **Structured output is enforced first, validated second.**
   - *Was:* "This is the fine-tuning case … SFT the format in (after checking the provider's
     structured-output mode first, which may fix it for free)". This was the correct answer at
     `adaptation_decision_demo.json:35/40`. Chapter 1 taught prompt-then-validate only.
   - *Now:* For schema violations, the first fix is the API's structured-output mode
     (constrained decoding). Validation stays as defense in depth. Fine-tune only for behavior
     that survives inside valid output.
   - *Evidence:*
     - "Structured outputs guarantee schema-compliant responses through constrained decoding" —
       [Claude, Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md)
     - "Your application still needs to handle refusals, incomplete responses, and API errors,
       and validate any business rules that the schema does not express." —
       [OpenAI, Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs.md)

5. **Cascade savings are bounded.**
   - *Was:*
     - "**Model cascades** — the biggest single lever … typically cuts costs 3–5× with small
       quality loss" (`07-…:140-142`)
     - Companion docstring: "The single biggest cost lever in LLM serving"
   - *Now:* A cascade costs f/R + (1 − f) of the all-large bill. At f = 0.7 and R = 80 that is
     a 3.2× cut, and no cascade beats 1/(1 − f). Published systems report large cuts at matched
     quality, but within their own setups.
   - *Evidence:*
     - "FrugalGPT can match the performance of the best individual LLM (e.g. GPT-4) with up to 98%
       cost reduction" — [Chen et al. 2023](https://arxiv.org/abs/2305.05176)
     - "significantly reduces costs-by over 2 times in certain cases-without compromising the
       quality of responses" — [Ong et al. 2024](https://arxiv.org/abs/2406.18665)

6. **Unsourced advanced-RAG numbers (one entry).**
   - *Was:*
     - "+5–20 nDCG points"
     - "~98% of the quality at ~60% of the latency"
     - "+15–25% recall@5 for 50–100ms"
     - "10–50× ReAct's cost" (LATS)
     - "2–3× LLM calls" (Self-RAG) and "1.5–2×" (CRAG)
     - "quality retention around 97–98%"
   - *Now:* Cut, or replaced by what the papers state. GraphRAG builds an LLM-extracted entity
     graph and community summaries; it is not "a graph DB to build and operate".
   - *Evidence:*
     - "re-ranking and late-interaction-based models on average achieve the best zero-shot
       performances, however, at high computational costs" — [BEIR](https://arxiv.org/abs/2104.08663)
     - "first, to derive an entity knowledge graph from the source documents, then to pregenerate
       community summaries for all groups of closely related entities" — [Edge et al. 2024](https://arxiv.org/abs/2404.16130)

7. **Chunking versus embedding model.**
   - *Was:* "A better chunking strategy routinely beats a more expensive embedding model"
     (`03-…:86-87`).
   - *Now:* Chunking choices measurably move recall. The cited evaluation did not compare chunking
     against embedding models.
   - *Evidence:* "We demonstrate that the choice of chunking strategy can have a significant impact
     on retrieval performance, with some strategies outperforming others by up to 9% in recall." —
     [Chroma Research](https://research.trychroma.com/evaluating-chunking)

## 3. Proposed lint rows

### `known_false.tsv`

Columns are id, regex, fixture, source and note.

| id | regex | fixture | source | note |
|---|---|---|---|---|
| `number-one-judgment` | `#1 judgment question` | `The #1 judgment question in AI-engineering interviews` | `https://github.com/brandon-behring/guides-ai-engineering/blob/main/docs/REVIEW_FINDINGS_2026-06-10.md` | C5 class; `number-one-documented-reason` misses it. |
| `most-cited-rejection` | `most[- ]cited rejection reasons?` | `Jumping without clarifying is among the most-cited rejection reasons` | same | C5 class (`capstone_design_demo.json:15`, `interview_craft_demo.json:15`). |
| `hnsw-overhead-1-5x` | `1\.5 (\\text\{ )?HNSW overhead\|HNSW overhead[^.]{0,20}1\.5` | `\xrightarrow{\;\times 1.5 \text{ HNSW overhead}\;}\; \approx 28\,\text{GB}` | `https://raw.githubusercontent.com/nmslib/hnswlib/master/ALGO_PARAMS.md` | New entry 1. |
| `finetune-1k-floor` | `1K[–-]100K examples\|1K[–-]10K\+? (clean )?labeled examples\|1K[–-]10K bar\|1K-example minimum` | `Data needed \| 0–20 examples \| documents \| 1K–100K examples` | `https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md` | New entry 2. |
| `rag-usually-more-accurate` | `faster, and usually more accurate` | `Retrieval (RAG) fetches only the few relevant chunks per query — cheaper, faster, and usually more accurate.` | `https://arxiv.org/abs/2407.16833` | New entry 3. |
| `cascade-biggest-lever` | `(single )?biggest (single )?(cost )?lever` | `**Model cascades** — the biggest single lever.` | `https://arxiv.org/abs/2305.05176` | New entry 5. |
| `lats-cost-multiplier` | `10[–-]50× ReAct` | `tree-search over action sequences — 10–50× ReAct's cost` | `https://arxiv.org/abs/2310.04406` | New entry 6. |

**Stale baseline rows to delete**
- From `known_false_baseline.tsv`:
  - `04-rag-end-to-end.mdx temperature-as-fix`
  - `07-rag-in-production.mdx single-most-common`
  - `08-agents-tool-use.mdx mcp-being-standardized`
  - `12-interview-craft-transfer.mdx number-one-documented-reason`
- From `dated_names_baseline.tsv`:
  - `06-advanced-rag.mdx cohere`
  - `12-interview-craft-transfer.mdx` `canva`, `google` and `meta`
  - `src/data/interview_craft_demo.json` `canva`, `google` and `meta`

### `dated_names.tsv`

Names my chapters used, or now name only inside callouts:

| id | pattern | kind |
|---|---|---|
| `gpt-api-ids` | `\bgpt-\d` | model |
| `vector-db-vendors` | `\bPinecone\b\|\bWeaviate\b\|\bQdrant\b\|\bMilvus\b` | product |
| `llm-frameworks` | `\bLangChain\b\|\bLangGraph\b\|\bCrewAI\b\|\bLlamaIndex\b` | product |
| `serving-engines` | `\bvLLM\b\|\bTensorRT-LLM\b` | product |
| `press-secondary` | `\bTechRadar\b\|\bTekedia\b` | company |

Notes on these rows:
- The existing `gpt` row is case-sensitive, so lowercase API ids such as `gpt-6.2-astra` pass. In
  my chapters they appear only inside the Ch 7 callout.
- `vLLM` remains in `companion/src/mini_rag/budget.py`'s docstring, which the lint does not scan.

## 4. Changes needed in computed demos and companion code

- **`companion/src/mini_rag/budget.py`.**
  - `:97-100`: the `cascade_cost_usd` docstring says "The single biggest cost lever in LLM
    serving". Suggest: "a large cost lever, bounded by 1/(1 − f) however cheap the small model".
  - `:6`: "interviewers expect exactly that arithmetic" is an unsourced interview claim. Suggest
    dropping it.
- **Prefill and decode constants.** These are `prefill_ms` (1 ms per billion params per 1K
  tokens) and `decode_ms` (0.5 ms per token per billion params). Suggest documenting what they
  imply, as Chapter 7 now does: about 2 PFLOP/s sustained, and 1 byte per weight read at 2 TB/s.
- **`companion/tests/test_mini_rag.py:296-297`** (break-even, $864 at $0.002 gives 14,400/day)
  is fine as an arithmetic test. The chapter no longer quotes the figures. No change needed.
- **`scripts/build_demo_data.py` budget constants** (small 250 ms / 150 tok/s, large 550 ms /
  40 tok/s). Keep them labelled as assumptions. Nothing else is needed: `budget_demo.json` already
  uses the 80× rates and matches the prose (3.2× cascade cut at the default cell, 5,760 → 1,778).

## 5. `claims.yml` entries whose `chapters:` should gain one of mine

- `claim_anthropic_team_level` → `llm-app-engineering/12-interview-craft-transfer` (its list is
  empty now)
- `claim_wai_anthropic_ai_unless_indicated` → `llm-app-engineering/12-interview-craft-transfer`
- `claim_google_pilot_not_rollout` → `llm-app-engineering/12-interview-craft-transfer`
- `claim_wai_google_code_comprehension_pilot` → `llm-app-engineering/12-interview-craft-transfer`
- `claim_wai_canva_ai_expected` → `llm-app-engineering/12-interview-craft-transfer`. I dropped my
  duplicate claim and its `www.canva.dev` capture, and cite the ledger's
  `https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews`.

These already list my chapters: `claim_sampling_params_effort` (04), `claim_mcp_current_revision`
and `claim_mcp_deprecated_not_removed` (08), `claim_forced_tool_choice_opus` (01),
`claim_price_tier_ratio_80x` and `claim_prompt_cache_pricing` (07), and
`claim_lost_in_the_middle` and `claim_ruler_effective_context` (00, 02).

**Suggested evidence row** for `claim_prompt_cache_pricing`: the Claude pricing table row
"| Claude Opus 5.5 | 0.05x | $0.20 USD |". The claim text's "0.025x to 0.1x" covers it, but no
evidence row quotes the 0.05x tier. The models overview says the same ("5% on Claude Opus 5.5
and Claude Sonnet 5.5").

## 6. Open questions for the integrator

1. **Currency renders as math.** `remark-math` turns `$8 / $40` into inline math. I tested this
   by compiling the MDX.
   - The original Chapter 7 had the bug ("~$864/month GPU against a $0.002/query"), and so did
     Chapter 8's refund thresholds.
   - I escaped every currency `$` in my chapters as `\$`.
   - Other guides may have the same bug. A lint for unescaped `$<digit>` outside math would
     catch it.
2. **The Meta callout rests on one secondary source.** It is TechRadar, 2025-07-30, captured
   as a JS-shell stub. Following C7, I found no Meta page. Keep the callout or drop it: the
   chapter does not depend on it.
3. **C9 wording.** The digest says "at least two Anthropic hiring teams". My callout says one
   hiring manager, because the ledger's evidence quotes only Rieseberg. If a second team's source
   is cached, the callout can widen.
4. **Volatility choices.** Ch 12 is `feature-surface`: it is interview-format adjacent, and its
   synthesis rests on round reports. Ch 11 is `stable-principle`, with `sources: []`: it has no
   perishable claim left. All others are `architectural-pattern`.
5. **pgvector is named in durable prose** (Ch 2, 6, 11) as the open-source Postgres extension.
   The inventory kept the name. Decide whether open-source product names need the names lint.
6. **Ch 1's callout cites only Anthropic's tool-use page** for the C14 model list. The
   migration guide is in `sources:`.
7. **Shared scratch folder.** My helpers now live in
   `/tmp/claude-1000/s/812751752464/scratchpad/lae/`. I checked that `resolve_claims.py` was
   still my own version before reusing it.

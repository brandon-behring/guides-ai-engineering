# Fix log: llm-app-engineering, Wave 1 review-fix pass (2026-12-07)

Findings file: 10 must-fix, 46 should-fix, 33 nit. Result over the 56 must-fix and should-fix
findings:

- 53 fixed (7 must-fix, 46 should-fix);
- 0 declined;
- 3 already fixed (must-fix: the two C36 price findings and the GFM tables);
- 0 integrator-only.

Four "fixed" lines also carry an integrator follow-up: the data.note component, and the claims.yml
text of three claims (section 3). Line numbers are the findings file's (pre-edit).

## 1. Must-fix and should-fix findings, in file order

- 10-finetune-vs-rag-vs-prompt.mdx:137-139 vs adaptation_decision_demo.json:32-43 (demos, must-fix) — fixed: the integrator had already re-worded step 3's parenthetical ("a format the API's structured-output mode cannot enforce"); I added the explicit rule to step 3 ("A schema violation is a shape failure, not a behavioral one: turn on the API's structured-output mode first, where it has one (Chapter 1), and fine-tune only what survives inside valid output") and added the three structured-output URLs (Anthropic, OpenAI, Gemini at its new aistudio host) to `sources:`.
- adaptation_decision_demo.json:41 (demos, must-fix) — fixed: "several vendors' model APIs now enforce shape" is now "Where the API offers a structured-output mode, send the JSON Schema with the request and let constrained decoding hold the reply to it."
- 07-rag-in-production.mdx:187-191 (facts, must-fix) — already fixed (C36, integrator). I also re-scoped the callout to the ledger claim's own words: "Anthropic's latest-models lineup runs from Claude Fable 5.2 … down to Claude Haiku 5.5", and "the flagship and the cost-sensitive model that OpenAI's models page recommends", with both OpenAI pages linked.
- 12-interview-craft-transfer.mdx:278-283 (facts, must-fix) — fixed: split into two callouts. The first (asOf 2025-07-10, Anthropic candidate guidance) ends at "unless Anthropic indicates otherwise". The second has asOf 2026-10-27, source "Felix Rieseberg (personal blog)", href the post (a ledger URL). It quotes the post word for word: "This month, I laid the traditional coding interview to rest. As a hiring manager at Anthropic, I stopped asking candidates to do them." Staged `claim_lae_one_manager_dropped_coding_round` for the first sentence.
- 10-finetune-vs-rag-vs-prompt.mdx:162-163, adaptation_decision_demo.json:54 (facts, must-fix) — fixed: "Outputs alone may not be enough: in one study, a 770M-parameter model fine-tuned with a large model's *rationales* as extra supervision beat a few-shot-prompted 540B model on one benchmark, while standard fine-tuning of the same small model struggled to match it even on the full dataset." The JSON states the same rationale condition. Staged `claim_lae_distillation_needs_rationales`.
- 07-rag-in-production.mdx:188-191 (currency, must-fix) — already fixed (C36), as above.
- 06-advanced-rag.mdx:193-194 (pedagogy, must-fix) — fixed with the reviewer's wording: "a reranker costs one forward pass per candidate — about 350ms for 100 candidates at the practice problem's ~3.5ms per pair, about 105ms for 30".
- 07-rag-in-production.mdx:244, 264-268 (pedagogy, must-fix) — fixed: the prompt now states the GPU's cost as a parameter, "one 24GB GPU whose 24/7 running cost is about a third of today's bill ($G \approx 0.35B$)", and the tier ratio as "80× cheaper per token (the ratio in the callout above)". The answer concludes from them: the GPU would cost 35% of the bill against 1% for the API traffic it replaces, 35× more, and its break-even $G/(30\,c_{\text{cheap}})$ is about 280,000 cheap-tier queries a day against the 8,000 routed there. Derivation: $c_{\text{cheap}} = B/(30 \cdot 10{,}000 \cdot 80)$, so $0.35B/(30\,c_{\text{cheap}}) = 0.35 \times 800{,}000 = 280{,}000$.
- 00-why-llm-app-engineering.mdx:57, 135-137 (pedagogy, must-fix) — fixed: the LAE-0.3 statement and the section lead-in now use the reviewer's wording ("fail as defaults … and when long context is worth measuring against retrieval"; "As a default, each fails … though the first, you'll see, is a trade-off to measure rather than a pure mistake").
- 02-retrieval-101.mdx:199 and 18 other tables (render, must-fix) — already fixed (`markdown: { gfm: true }`, integrator).
- OrchestraExplorer.tsx / 09-multi-agent-orchestration.mdx:178 (demos, should-fix) — fixed in prose: "Both runs are real `run_supervisor` output, over a scripted router and scripted worker policies as in Chapter 8 — the "thoughts" you'll see are rules, not a model's words." Rendering `data.note` in OrchestraExplorer and the nine other components is the integrator's (section 3).
- adaptation_decision_demo.json:40 vs :41 (demos, should-fix) — fixed: the correct answer (and `correct`) now reads "constrained decoding holds every completed, non-refused reply to the schema, which removes nearly all of the violations and their re-prompt latency".
- interview_craft_demo.json:28 (demos, should-fix) — fixed: "This series grades AI-assisted work on four things — its own synthesis, not any employer's published rubric: …".
- 04-rag-end-to-end.mdx:201-203 and claim_lae_reasoning_models_no_cot_prompt (facts, should-fix) — fixed: the chapter now says "on such a model a prompt that spells out step-by-step reasoning is unnecessary: a general instruction to think thoroughly often does better than a hand-written plan". Staged `claim_lae_reasoning_prompt_general_not_prescriptive` (OpenAI "is unnecessary"; Anthropic "Prefer general instructions over prescriptive steps" and "A prompt such as “think thoroughly” often produces better reasoning than a hand-written step-by-step plan"). The old claim's text is the integrator's (section 3).
- 10-finetune-vs-rag-vs-prompt.mdx:91-92, adaptation_decision_demo.json:28, llm_claims_demo.json:28 (facts, should-fix) — fixed in all three: "In one controlled comparison, retrieval beat unsupervised fine-tuning at injecting knowledge, and in another study, [fine-]training on facts the model didn't already know made it more prone to hallucinate." The claim's "learned slowly" text is the integrator's (section 3).
- 12-interview-craft-transfer.mdx:127-129, interview_craft_demo.json:28 (facts, should-fix) — fixed: "This series scores that round on four things — its own synthesis, not any employer's published rubric"; no claim about what documented rounds assess.
- 04-rag-end-to-end.mdx:99 (facts, should-fix) — fixed: "A wrong answer is often manufactured upstream".
- 06-advanced-rag.mdx:91-92 (facts, should-fix) — fixed: "Many ranking problems can be fixed before you touch the embedding model."
- 08-agents-tool-use.mdx:214-218 (facts, should-fix) — fixed: "the **hybrid default**: a pipeline with agent decision points … Start there, and move toward either pure form only when the task demands it."
- 00-why-llm-app-engineering.mdx:117 (facts, should-fix) — fixed: "A production LLM feature can be read as four layers."
- 05-evaluating-rag.mdx:62 (facts, should-fix) — fixed: "the rows that are easy to forget".
- 07-rag-in-production.mdx:69 (facts, should-fix) — fixed: "the multiplier that's easy to forget".
- llm_claims_demo.json:41 (facts, should-fix) — fixed: "commercial RAG-based legal research tools".
- 10-finetune-vs-rag-vs-prompt.mdx:189-191 (facts, should-fix) — fixed: "at least one vendor retires a hosted tuned model with its base (see the callout)".
- 11-system-design-capstone.mdx:262-264 (facts, should-fix) — fixed: the Canva page (claim_wai_canva_ai_expected) is now in `sources:`, and the sentence points to "Chapter 12's callouts", which carry the dated details.
- 12-interview-craft-transfer.mdx:201-203, :270-272 (facts, should-fix) — fixed: both are advice now ("Where a loop is portfolio-first … it rewards"; "where a loop is portfolio-first, shipped artifacts and quantified outcomes can outweigh round performance").
- adaptation_decision_demo.json:35, :40 (facts, should-fix) — fixed: "holds every completed, non-refused reply to the schema" (same edit as the demos finding above).
- 11-system-design-capstone.mdx:119 (facts, should-fix) — fixed: "Narrating the framework lets the interviewer follow, and grade, your structure".
- 10-finetune-vs-rag-vs-prompt.mdx:195-200 and :150-156 (currency, should-fix) — fixed: the bill callout now gives both dates: training jobs until December 15, 2026, after which "no organization can create new self-serve fine-tuning jobs" (deprecations page, linked; a ledger URL), and January 14, 2027 for `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14` and their fine-tuned versions, the two base models the guide names. The sample-count callout says the OpenAI platform "stops taking new training jobs on December 15, 2026". Staged `claim_lae_openai_ft_wind_down_dates`. I did not write "every OpenAI-hosted fine-tune stops serving on 2027-01-14": the guide names only those two base models.
- 01-prompt-engineering-discipline.mdx:194 (:16), 08-agents-tool-use.mdx:15 (currency, should-fix) — fixed: `implement-tool-use.md` → `define-tools.md` (cached; the 400-error row, the "thinking on by default" clause and the "most important factor" sentence are all there). Callout source is now "Anthropic, Define tools". Staged `claim_lae_forced_tool_choice_define_tools` and `claim_lae_tool_descriptions_define_tools`. The production-ai-systems copies are not mine.
- 01-prompt-engineering-discipline.mdx:18, 04-rag-end-to-end.mdx:17 (currency, should-fix) — fixed: `extended-thinking-tips.md` → `claude-prompting-best-practices.md` (cached; both sentences present). Staged `claim_lae_role_sets_tone_best_practices` and the ch04 claim above.
- 02-retrieval-101.mdx:103 (:14), 01-prompt-engineering-discipline.mdx:14, plus production-ai-systems files (currency, should-fix) — fixed for this guide: `ai.google.dev/gemini-api/docs/{thinking,structured-output}` → `aistudio.google.com/docs/{thinking,structured-output}` (cached; both captures are JS-shell stubs, but every cited sentence is in them). Staged `claim_lae_gemini_structured_output_aistudio` and `claim_lae_context_window_1m_moved`. The production-ai-systems files are another fixer's.
- 00-why-llm-app-engineering.mdx:159 (:15) (currency, should-fix) — fixed: `about-claude/models/overview.md` → `models/overview.md` (cached; the four-model row and the "1M tokens" row are there). In `claim_lae_context_window_1m_moved`. production-ai-systems/01 is not mine.
- 08-agents-tool-use.mdx:185 (:18) (currency, should-fix) — fixed: href and source → `modelcontextprotocol.io/docs/2026-07-28/learn/versioning` (cached; "The current protocol version is 2026-07-28."). Staged `claim_lae_mcp_current_revision_moved`.
- 09-multi-agent-orchestration.mdx:246 (:12-13) (currency, should-fix) — fixed: both `anthropic.com/engineering/…` URLs → `anthropic.com/research/…` (cached; all three quotes intact). Staged `claim_lae_orchestrator_workers_moved`.
- 00-why-llm-app-engineering.mdx:83-86, llm_claims_demo.json:6-14 (pedagogy, should-fix) — fixed: the opener says the 5,000 documents are "millions of tokens, more than a million-token context window holds (a callout later in this chapter gives current sizes). Pasting the fraction that fits …". I did not write "more than the largest context windows hold", because no ledger entry covers every vendor's largest window. The quiz's correct candidate and `correct` now begin "Limits, cost, latency and recall — millions of tokens overflow a million-token window, every call re-reads whatever fits …". The reviewer's "(see the callout below)" trips the `phantom-callout` lint, so it was re-worded.
- 07-rag-in-production.mdx:280-282 (pedagogy, should-fix) — fixed: "(a response cache helps the bill more than the p95; a prompt cache cuts price and TTFT only on a repeated prefix; cascades need calibration; …)". "More than" instead of "not" follows the math nit on the same claim.
- 06-advanced-rag.mdx:213-216, 225-228 (pedagogy, should-fix) — fixed: appended "If it keeps less than 95% of full reranking's recall@10, widen the first cut: 100 → 40 costs 100 + 140ms, a 290ms total that still fits the budget." Check: 30 + 20 + 100×1 + 40×3.5 = 290 < 300.
- 04-rag-end-to-end.mdx:201-204 (pedagogy, should-fix) — fixed: the paragraph now names the cut knob ("no "lower the temperature" fix in it, on purpose: sampling parameters are leaving the reasoning-model APIs (see the callout)") and puts the effort/thinking level at row 3 ("row 3's lever, not a grounding fix"). The known-false lint passes.
- 08-agents-tool-use.mdx:177-179 (pedagogy, should-fix) — fixed: "a revision can remove features outright as well as deprecate others for a stated window (the callout has the current one), so pin the revision you build against."
- 08-agents-tool-use.mdx:220-222 (pedagogy, should-fix) — fixed: "pass@k vs pass@1 vs pass^k (the one that matters when, as with a refund, every attempt has to succeed)".
- 07-rag-in-production.mdx:121, 129-131 (pedagogy, should-fix) — fixed: TTFT is now "stages + prefill, plus the reasoning phase on a reasoning model". Decode dominance is conditioned, but on "Unless the prompt is enormous" rather than the suggested "a short prompt and a short answer": the next clause is a 500-token answer, and at the companion's constants prefill matches 200 decoded tokens only at about 100K input tokens (8B: 1 ms/B/1K input vs 4 ms/token).
- 07-rag-in-production.mdx:70 (pedagogy, should-fix) — fixed: "the levers in the order a team pulls them — caches, cascades, right-sized defaults — and the self-host break-even."
- 05-evaluating-rag.mdx:115-117 (pedagogy, should-fix) — fixed: "the Evaluation guide's Chapter 9 stretch names these shortcuts and warns that each brings biases of its own."
- 01-prompt-engineering-discipline.mdx:241-242 (pedagogy, should-fix) — fixed with the reviewer's wording: the Contract is a JSON Schema with an enum, sent as the output schema where the API offers one, and the validator still rejects anything outside the enum.
- 02-retrieval-101.mdx:228-231 (pedagogy, should-fix) — fixed: "**recall@k against exact search** — the fraction of the exact top-k your index actually returns — measured by running a sample of real queries through both exact search and the index (it needs no labels, and it is a different number from the relevance recall@k your golden set scores)".
- 06-advanced-rag.mdx:132-136 (pedagogy, should-fix) — fixed with the reviewer's wording ("the best-value retrieval upgrade … (then it isn't cheap) … (then there is little left to gain)").
- 12-interview-craft-transfer.mdx:278-283 (pedagogy, should-fix) — fixed by the split above.
- 00-why-llm-app-engineering.mdx:192-193 (pedagogy, should-fix) — fixed: "**Trade-off Awareness** — this chapter's weighted dimension: …".
- 11-system-design-capstone.mdx:209 (pedagogy, should-fix) — fixed: `<summary>One defensible answer</summary>`.
- 01-prompt-engineering-discipline.mdx:268-269, 08-agents-tool-use.mdx:287-290 (pedagogy, should-fix) — fixed with the reviewer's segment wording ("Developer-tools and AI-product teams"; "Developer-tools teams").
- 04-rag-end-to-end.mdx:109 (pedagogy, should-fix) — fixed: "four stages (the similarity floor rides on retrieval)". This matches the code comments (retrieve (+ floor), assemble, ground, generate).
- 12-interview-craft-transfer.mdx:127 (pedagogy, should-fix) — fixed (same sentence as the facts finding above).
- 12-interview-craft-transfer.mdx:155 (pedagogy, should-fix) — fixed: step 3 is now "**Preregister** before prompting: commit the interface, the invariants and the tests the change must pass — and, when you are debugging, a falsifiable prediction (…)". LAE-12.2's statement matches it (id and anchor unchanged). I left the lead-in at 149-150 unchanged: the suggested "is the Working with AI guide's loop" describes another fixer's guide, which this pass does not read.
- 12-interview-craft-transfer.mdx:278-283 (render, should-fix) — fixed by the split above. The second callout uses the default recruiter reminder.
- 04-rag-end-to-end.mdx:206-213, 10-finetune-vs-rag-vs-prompt.mdx:150-156, 07-rag-in-production.mdx:187-196 (render, should-fix) — fixed: inline links in each callout body. ch04 links OpenAI latest-model and Google's Gemini 3.6 notes. ch10 links the Google Cloud guide (and, in the second callout, OpenAI deprecations). ch07 links the OpenAI models and pricing pages. All are ledger URLs.

That covers every must-fix and should-fix finding. Two findings are partly the integrator's: data.note rendering, and claims.yml text (section 3).

Nits applied (one line each): 07 p95 wording ×2 ("barely moves the p95"); 07:287 ("5s of decode alone, not counting retrieval and prefill"); 07:181 ("tiers the callout's 80× apart"); 06:103-104 ("re-ranking and late-interaction models"); 05:150-151 (singular framework); 02:231 (`ef` in hnswlib, `hnsw.ef_search` in pgvector; claim_lae_hnsw_ef_tradeoff); 02:324-325 (aside deleted); 03:90-92 ("one vendor's published evaluation"); 09:104, 09:117; 12:197 ("Practice retrieval, not re-reading"); 12:266-267, 12:239-240, 12:273-274; 11:83-85, 11:128; 08:281 ("untrusted content kept out of the control flow"); llm_claims_demo name; capstone_design_demo:15, :28-29, :54; 10:19 label ("accessed 2026-12-07").

Nits left: 02:236 (would change B19); 06:272 vs 07:116; 05:194-195; 04:210-212 (Gemini 4 page, optional); 02:103-106 (no change needed); 03:12 and 06:13 (moved URLs; need caching); 06:189 (would change B24); 00:48/99 (the brief forbids anchor-slug changes); interview_signal_demo and production_myths_demo (not this guide's).

## 2. Blind-check passages changed

- **B02** — ch04: the generation-row paragraph, and inline OpenAI/Google links in the sampling callout.
- **B03** — ch08: the MCP paragraph ("a revision can remove features outright …"), and the callout href is now `modelcontextprotocol.io/docs/2026-07-28/learn/versioning`.
- **B08** — ch01: the callout source and href are now "Anthropic, Define tools" / `define-tools.md`; the text is unchanged.
- **B20** — ch10: the sample-count callout adds the December 15, 2026 cutoff and a link to Google's guide.
- **B21** — ch00 opener, and `llm_claims_demo.json` `stuff-the-context` (correct answer and explanation).
- **B22** — ch10 funnel step 3, ch01 Practice contract, and `adaptation_decision_demo.json` `format-behavior` (correct answer and explanation).
- **B25** — ch03: "one vendor's published evaluation".
- **B23** — the cascade-formula paragraph itself is unchanged; the ch07 callout and Practice near it changed. Re-run it if the finder may quote the Practice.

## 3. Requests for the integrator

1. **Merge staged claims and the staged manifest.** `check_chapter_sources.py --guide llm-app-engineering` reports 16 citations "in no ledger". All are the 8 moved URLs in my staging manifest:
   - models/overview.md, define-tools.md, claude-prompting-best-practices.md;
   - aistudio thinking and structured-output;
   - MCP learn/versioning;
   - anthropic.com/research ×2.
2. **Moved-URL claims.** Each staged `*_define_tools`, `*_moved`, `*_aistudio` and `*_best_practices` claim repeats the excerpts of an existing claim at the new URL (the claim it supersedes is named in a comment in the staging file). Either fold each into the existing claim id and drop the duplicate, or keep both. Keep the old-URL evidence until production-ai-systems stops citing it: models/overview.md (pas/01 and the pas/04 callout link), ai.google.dev (pas/00, 01, 02, 04, 10) and implement-tool-use.md. In blind_check.yml, the `sources:` of B03 and B08 still name the old URLs; the content at the new URLs is the same.
3. **claims.yml text.**
   - `claim_lae_reasoning_models_no_cot_prompt`: "vendors advise against 'think step by step' prompting" is wider than its excerpts. Replace it with the staged `claim_lae_reasoning_prompt_general_not_prescriptive`, or narrow it to "OpenAI calls step-by-step prompting unnecessary; Anthropic prefers general instructions over prescriptive steps". Then drop ch04 from the old claim.
   - `claim_lae_finetune_knowledge`: "learned slowly" is in no excerpt (the cached text says "learned significantly slower"), and "Fine-tuning is a poor way to inject facts" generalizes one comparison of RAG with *unsupervised* fine-tuning. Suggested text: "In one controlled comparison RAG outperformed unsupervised fine-tuning for knowledge injection; in another, fine-tuning examples with new knowledge, once learned, linearly increased hallucination."
   - `claim_lae_distillation_small_model`: "trained on a large model's outputs and rationales" is superseded by `claim_lae_distillation_needs_rationales`. Drop the old claim's ch10 chapter, or re-text the claim.
   - `claim_lae_structured_outputs_constrain` lists `llm-app-engineering/11-system-design-capstone`, which states no structured-output vendor fact. Drop ch11 from its `chapters:`.
4. **Component.** `OrchestraExplorer.tsx` does not render `data.note`, and nor do AgentTrace, Chunking, Confidence, DriftMonitor, JudgeBias, PassAtK, Reliability, Retrieval and Threshold (demos finding). Ch09's prose now discloses the scripting; rendering the note would cover every island.
5. **Proposed CORRECTIONS.md entries.**
   - **Distillation study.**
     - **Was:** "in one study, a 770M-parameter model trained on a large model's outputs and rationales beat the few-shot-prompted 540B model on a benchmark", cited for SFT on logged input→output pairs.
     - **Now:** the result depends on the rationales; standard fine-tuning of the same small model did not match.
     - **Evidence:** "our finetuned 770M T5 model outperforms the few-shot prompted 540B PaLM model using only 80% of available data on a benchmark, whereas standard finetuning the same T5 model struggles to match even by using 100% of the dataset" — [arXiv 2305.02301](https://arxiv.org/abs/2305.02301).
     - **Corrected:** `llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx` (Distillation paragraph); `src/data/adaptation_decision_demo.json` (`distill-latency`).
   - **Knowledge-injection scope.**
     - **Was:** "In controlled comparisons, retrieval beat fine-tuning at injecting knowledge".
     - **Now:** "In one controlled comparison, retrieval beat unsupervised fine-tuning at injecting knowledge".
     - **Evidence:** "LLMs struggle to learn new factual information through unsupervised fine-tuning" — [arXiv 2312.05934](https://arxiv.org/abs/2312.05934).
     - **Corrected:** ch10 Pitfall; `adaptation_decision_demo.json` (`knowledge-injection`); `llm_claims_demo.json` (`finetune-for-facts`).
6. **Optional known_false.tsv rows.** A grep of `src/` and `companion/` now finds no match for either, so both are safe to add:
   - `outputs and rationales` (C-distillation);
   - `retrieval beat fine-tuning at injecting` (C-knowledge-scope).

## 4. Staged claims and cached URLs

Staged in `staging/llm-app-engineering_claims.yml`. The `build_ledger.py --check` run printed "check: 11 claims, 29 evidence entries, 29 anchored links", exit 0.

- New facts:
  - `claim_lae_openai_ft_wind_down_dates` (ch10)
  - `claim_lae_distillation_needs_rationales` (ch10)
  - `claim_lae_reasoning_prompt_general_not_prescriptive` (ch04)
  - `claim_lae_one_manager_dropped_coding_round` (ch12)
- Moved pages:
  - `claim_lae_forced_tool_choice_define_tools` (ch01)
  - `claim_lae_tool_descriptions_define_tools` (ch08)
  - `claim_lae_role_sets_tone_best_practices` (ch01)
  - `claim_lae_gemini_structured_output_aistudio` (ch01, ch10)
  - `claim_lae_context_window_1m_moved` (ch00, ch02)
  - `claim_lae_mcp_current_revision_moved` (ch08)
  - `claim_lae_orchestrator_workers_moved` (ch09)

Cached on 2026-12-07 into `staging/llm-app-engineering_cache_manifest.yml`:

- https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
- https://aistudio.google.com/docs/thinking (stub capture; the text is present)
- https://aistudio.google.com/docs/structured-output (stub capture; the text is present)
- https://platform.claude.com/docs/en/models/overview.md
- https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning
- https://www.anthropic.com/research/building-effective-agents
- https://www.anthropic.com/research/multi-agent-research-system

The new-fact claims use pages already in the main manifest: the OpenAI supervised-fine-tuning and deprecations pages, arXiv 2305.02301, OpenAI reasoning-best-practices, and the Rieseberg post.

## Checks run (2026-12-07)

- `node scripts/research/check_mdx.mjs src/content/llm-app-engineering/*.mdx` — 13/13 compiled.
- `python3 scripts/freshness/known_false.py` — 0 matches of 56 phrases.
- `python3 scripts/check_dated_names.py` — 0 hits of 48 names.
- `python3 scripts/research/check_chapter_sources.py --guide llm-app-engineering` — 16 citations outside the ledger, all of them the staged moved URLs listed above.
- `build_ledger.py --check …llm-app-engineering_claims.yml --extra-manifest …` — exit 0.
- In each of the five authored demo JSONs, every `correct` is one of its `candidates`.

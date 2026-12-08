# Corrections

This file records factual corrections to the guides. Chapters carry no erratum notes: a page shows
the corrected text only, and this file keeps the history. Each entry gives the old claim, with
enough of its wording to search for; the corrected form; and the evidence that decided it.

- **The short list.** An old claim that a writer could plausibly bring back is also a row of
  `scripts/freshness/known_false.tsv`. The `fact-lint` workflow fails a pull request that repeats
  one. An entry names its rows under "Lint".
- **Before this file.** The June 2026 review gates recorded their fixes in
  `docs/REVIEW_FINDINGS_2026-06-{08,10,13,14}.md`. Those records are dated and are not edited
  backwards; entries below cite them where a June fix was incomplete or regressed.
- **Forward only.** Dated records (review findings, research notes, plans) keep the wording of their
  date. Where an entry lists pages under "Not yet corrected", those pages still carry the old claim
  and wait for the wave named there; "Corrected" lists the pages a wave fixed, with line numbers where
  the text was line-addressable, as they stood when the wave made the fix (before or after it; later
  edits move them).
- **Evidence lines** quote the source page word for word, without its markup. Each quote was found
  in a copy of the page fetched on the date given and cached under `~/Claude/research_cache`
  (topic `existing_guides_refresh`); Wave 1 enters those copies in the evidence ledger.

## Never reintroduce

The digest writers read before writing. Old form → what to say instead.

| Old form | Say instead | Entry |
|---|---|---|
| Trust, or ask for, SWE-bench Verified | OpenAI stopped reporting it in Feb 2026 and urged others to stop; benchmarks churn, so prefer a held-out set of your own tasks | C1, C11 |
| "SWE-bench Verified was retired" | OpenAI *stopped reporting* it; the leaderboard still exists | C11 |
| "Lower the temperature" as a fix for grounding or hallucination | Current reasoning models steer depth with an effort or thinking level; fix grounding with retrieval, instructions, validation and evals | C2 |
| MCP "is being standardized" | MCP has a dated current revision (2026-07-28); the MCP blog announced in December 2025 that Anthropic is donating MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation | C3 |
| Prices quoted in durable prose ($0.15/$0.60, $2.50/$10) | Tier ratios inside a dated callout, read from the vendor's pricing page | C4 |
| "~40–45% of failures across the demand baseline"; "the single most common reason"; "#1 documented reason"; "where the most offers are lost"; any ranking of failure reasons, stages or questions | No ranked statistic or ranking without a cited source | C5 |
| "a majority of new code at large shops is AI-generated" | One company's figure, dated and cited, inside a callout | C6 |
| "Rely solely on prompting → you fail", quoted from any employer | No T1 or T2 source carries it (only interview-prep blogs); state the point (prompt fluency alone is not what is judged) as the guide's own | C7 |
| "The documented rubrics (Meta, Google, Canva)" | The four dimensions are a synthesis across secondary reports | C8 |
| "Anthropic replaced its coding interview" | Two late-2026 reports, each about one team: a hiring manager's post, and a newsletter interview about another engineer's team, which is experimenting with interviews alongside coding agents. The published candidate guidance still says no AI in live interviews unless stated | C9 |
| Google's Gemini-assisted round went "company-wide" | Business Insider (Oct 2026, secondary) reported it had expanded beyond its first teams; Google still calls it a pilot | C10 |
| "63% of job seekers" have faced an AI interview | 63% of **US** job seekers (Greenhouse, Apr 2026) | C12 |
| MCP 2026-07-28 "removed" roots, sampling, logging; "CIMD replaces DCR" | Deprecated, still functional for at least twelve months; Dynamic Client Registration is deprecated in favour of Client ID Metadata Documents but remains available. The same revision did remove some methods (`ping`, `logging/setLevel`, `notifications/roots/list_changed`), so "only deprecated, nothing removed" is wrong too | C13, C60 |
| "Forced tool_choice was removed on the newest models" | Rejected with a 400 error on the models the tool-use pages list (Opus 5.5, Sonnet 5.5, Fable 5.1 and Mythos 5.1; the tool-definition page adds Fable 5.2 and Mythos 5.2); Haiku 5.5 still accepts `any` and `tool` | C14 |
| A METR time horizon without its interval | The point estimate with METR's 95% interval, and METR's caveat scoped as METR scopes it | C15 |
| "72% of recruiting leaders require in-person rounds (Gartner)" | Do not cite; found only secondhand | C16 |
| Skipping clarification is the "second-most-common" failure; restating "catches half of all misunderstandings" | No ranking and no rate; the restatement lets the other person correct you before anything is built | C17 |
| "Preregistration, not prompt theater" as the field's or the "frontier's" position | This guide's own thesis, stated as such | C18 |
| Chatbot Arena reports "Elo from votes" | Its paper fits Bradley–Terry coefficients; the platform now calls itself Arena (a dated callout) | C19 |
| Retrieval vs generation failures "are" intrinsic vs extrinsic hallucinations | Both of those compare output with its source (generation failures); a retrieval failure is neither | C20 |
| Verifiers or exact match are "unbiased" or "bias-free" | Free of judge biases, only as sound as their checks, and only as repeatable as their tests | C21 |
| A post-cutoff set is "contamination-proof" | Contamination-resistant while it stays newer than the model | C22 |
| A judge favours "its own family's style" | Self-preference concerns the judge's own outputs (scored above others' that humans rate as equal), not its family; not every judge shows it (C53) | C23 |
| "When a measure becomes a target …" quoted as Goodhart's words | Goodhart's own sentence, quoted; the measure/target form as an unquoted paraphrase | C24 |
| Canary strings are "planted in training data" | They go in the eval data, so corpus builders can filter it out and a model's probability for the marker can be probed | C25 |
| Continuous batching is "vLLM's core trick" | Iteration-level scheduling was introduced by Orca (OSDI 2022); PagedAttention, a later paper, pages the KV cache | C26 |
| Decode is bandwidth-bound because it reads "the KV cache, not the ALUs" | Each decode step reads the weights (and the KV cache) from GPU memory | C27 |
| An 8B model's KV cache is ~1.07 GB per request at 2,048 tokens; int8 frees ~16 GB | The published 8B shape uses grouped-query attention: ~0.27 GB and a batch of 29 in 8 GB; 8-bit weights free 8 GB | C28 |
| HNSW "×1.5 overhead" on the vectors | In hnswlib, links cost roughly M × 8–10 bytes per vector: small next to 1,024-dimension float32 vectors, not next to short ones | C29 |
| Fine-tuning needs "1K–100K" or "1K–10K+" examples | OpenAI reports gains from 50–100 examples; Google recommends starting with 100 and says quality matters far more than quantity; numbers go in a callout | C30 |
| Retrieval is "usually more accurate" than long context | A trade-off: in one study long context, given enough resources, led on average, and RAG was far cheaper | C31 |
| Fine-tune a format before trying the API's structured-output mode | Constrained decoding first, validation as defense in depth; fine-tune only behaviour inside valid output | C32 |
| A cascade is "the biggest single lever" that "typically cuts costs 3–5×" | No ranking and no typical range without a source; the cut is set by f and R: a router bills f/R + (1 − f) of the all-large bill, a cascade that tries the small model first 1/R + (1 − f), and neither cuts it by more than 1 / (1 − f) | C33 |
| Unsourced advanced-RAG multipliers (+5–20 nDCG, 10–50× ReAct, 2–3× calls) | Cut, or what the paper states | C34 |
| Chunking "routinely beats" a better embedding model | Chunking choices measurably move recall; the cited evaluation reports two embedding models but states no comparison between the two levers | C35 |
| "The most expensive current model" costs $8/$40 and "the cheapest" $0.10/$0.50 | The top and the low-cost model of each vendor's current lineup, at standard rates for short prompts; both price lists carry older and specialised models outside that range | C36 |
| Perry et al. as "the fluency trap, measured" | A user study on security tasks (first reported 2022) that measured code security and participants' confidence; its result is consistent with the fluency trap, which it did not measure | C37 |
| Below capacity, "every request is served immediately"; over it, "p99 triples" | Random arrivals queue below capacity too; past capacity the wait grows without bound | C38 |
| A rank-sum test detects "a fattening tail that leaves the mean unmoved" | Mann–Whitney detects one sample sitting above or below the other; it has little power against a symmetric change in spread | C39 |
| A paired-difference interval for two weeks of separately sampled queries | The two weeks are independent samples: an unpaired, two-sample interval; a paired one is for two versions scored on the same items | C40 |
| A small model "trained on a large model's outputs and rationales" beat the large one | The result depended on the rationales as extra supervision; standard fine-tuning of the same small model did not match it | C41 |
| "Retrieval beat fine-tuning at injecting knowledge" | In one comparison, RAG beat *unsupervised* fine-tuning | C42 |
| Published AI defaults "treat silence as no AI unless the company says otherwise" | Defaults differ by round: some treat silence in a live round as no AI, and a take-home can be open to AI unless the assignment forbids it; read the page or ask | C43 |
| In an AI-allowed take-home, "none of it is graded alone" | Some rounds also score the artifacts themselves: one company's published criteria name the README, the documentation, code quality and tests | C44 |
| "Companies that publish rules" for a take-home all say you will defend it | Several companies that allow AI on a take-home (the three quoted) say you will have to speak to the work; not every company that publishes rules | C45 |
| People's agreement with each other is "the ceiling" for a judge | It is the reference to read the judge against: in one MT-Bench setup a model judge agreed with people more often than people agreed with each other | C46 |
| "Both sheets" count Communication twice | Working with AI's rubric doubles Communication; the transcript self-review doubles the round's weighted dimension | C47 |
| The laws on AI in hiring "have in common" that the candidate is told AI is used, and what it assesses, before use | They differ on notice before use, explanation, human review or opt-out, who carries the duty and from when; each callout gives its own text's answers | C48 |
| Forward-deployed postings "share" discovery, scoping and evaluation | That combination is this guide's synthesis; not every posting names scoping or evaluation | C49 |
| Forward-deployed loops or the customer role-play "test" a stated skill, as fact | No company in this guide's evidence publishes the loop; label what it probes as this guide's synthesis from postings | C50 |
| With no interviewer, "the platform's instructions page is the rule" | The written instructions are the rule: the employer's invitation or assignment and the platform's page; on a conflict or silence, follow the stricter reading and tell the recruiter | C51 |
| A regression gate that blocks "when the drop is larger than the interval" | Fix a tolerated loss before the run; block when the paired interval lies wholly below it, ship when wholly above, otherwise hold | C52 |
| "A judge scores its own outputs above others'", stated as what every judge does | A judge may favour its own answers: one study measured it in some models, another could not confirm it; use a judge that is not the model under test | C53 |
| GDPR Article 22 applies "unless a contract, a law or their explicit consent allows it" | Unless the decision is necessary for a contract, authorised by law that lays down safeguards, or based on explicit consent | C54 |
| "52% of US employers" already use AI interviews | Greenhouse surveyed 568 US hiring managers and recruiters and, from their answers, reports 52% of employers | C55 |
| "Coding assistants have not removed" behavioral and design rounds | At least one employer describes those rounds as where it examines what an assistant cannot do for you | C56 |
| A vendor's caveat moved onto the wrong sentence ("six-hour runs … should not be assumed to generalize") | Put a caveat on the passage it qualifies (there, end-to-end autonomy); quote team sizes as the post gives them (three engineers, grown to seven) | C57 |
| METR's human baselines supply "only 9% of its estimates" | 9% for its new, harder tasks; most original-suite tasks were timed against people directly | C58 |
| "The vendors who ship compaction warn …"; "by the vendors' own account" | One vendor's post and docs warn; the other two vendors' compaction pages do not | C59 |
| An A2A server "must publish its Agent Card at the well-known URI"; the card "carries a JWS signature" | Availability is the MUST; the well-known URI is one of three ways to find a card; signing is optional | C61 |
| "File-edit tools are outside the sandbox; two vendors say so" | One vendor's sandbox covers built-in file operations; both say MCP tools are not sandboxed by the agent | C62 |
| "In both vendors' cloud runs, the secrets are kept out" | One vendor's sandbox design; the other's legacy cloud product, with a separate page for the current one | C63 |
| A vendor's client-side browser tool "builds what the model reads" | The tool runs in your application; the vendor's docs advise your executor to build reads from the rendered page | C64 |
| A do-nothing agent scores 38% on τ-bench | 38% on the airline subset, 6% on retail | C65 |
| Anti-cheating instructions have "a nearly negligible effect", unscoped | One task, 20 runs per prompt (METR, 2025) | C66 |
| "Small changes to a description move which tool the model picks" | One vendor reports large gains from small refinements; its example is an argument, not tool choice | C67 |
| A page fetch treated only as untrusted input | A fetch can carry data out in its address: it is also a way to communicate externally | C68 |
| One vendor's client-side SDK compaction as a current option | Deprecated in favour of server-side compaction; removed from one SDK | C69 |
| Terminal-Bench "2.0" as the benchmark | A versioned benchmark (4.1 as of 2026-11-09); the callout names the version its source reports | C70 |

## 2026-12-07 — Corrections found by the rebuild's research, guides 1–4

Found by the repository audit and the source-by-source fact check of the planning session
(2026-12-07). Pages fetched on 2026-12-07.

### C1 — SWE-bench Verified is not a signal to trust

- **Was:** "ask for **SWE-bench (verified)** or run your own held-out repo tasks"; "for our codebase
  I trust SWE-bench-verified and a private set far more" is the senior answer.
- **Now:** OpenAI stopped reporting SWE-bench Verified on 2026-02-23 and recommended that other
  developers stop too. It had audited a 27.6% subset of the set, problems that models often failed
  to solve, and found flawed tests in at least 59.4% of the audited problems. Its
  successor sets churn as well: SWE-Bench Pro V2 repaired or retired 480 of 731 tasks, and on the
  642 V2 tasks frontier agents resolve up to 99.4%. The durable lesson is benchmark churn and
  construct validity; the trusted signal is a held-out set of your own tasks.
- **Evidence:**
  - "This is why we have stopped reporting SWE-bench Verified scores, and we recommend that other model developers do so too." — [OpenAI, Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
  - "We audited a 27.6% subset of the dataset that models often failed to solve and found that at least 59.4% of the audited problems have flawed test cases" — same page
  - "repaired or retired 480 of the 731 tasks" — [arXiv 2610.24206](https://arxiv.org/abs/2610.24206)
  - "On the 642 V2 tasks frontier agents resolve up to 99.4%" — same page (ledger claim
    `claim_swebench_pro_v2_saturation`)
- **Lint:** `swebv-trust-target`.
- **Corrected (Wave 1):** `evaluation/08-benchmark-literacy.mdx:89,97,146,164` (the table row,
  the "harder; closer to real work" note and both trust lines; the old facts now sit in two dated
  callouts, and the chapter teaches churn); `src/data/benchmark_demo.json:41`.
- **Scope added (Wave 1 review):** the figure was given without the audited subset at
  `evaluation/08-benchmark-literacy.mdx:174` ("Its audit found that at least 59.4% of the audited
  problems had flawed test cases") and `evaluation/06-reference-based-vs-free.mdx:122-123` ("one
  audit of a widely used coding benchmark found that at least 59.4% of the problems it audited had
  flawed test cases"). Chapter 8 now gives the subset; Chapter 6 points to Chapter 8 without the
  number. No lint row: every word of the old sentence is true, and a pattern cannot see a missing
  scope.

### C2 — "Lower the temperature" is not general advice

- **Was:** "grounding rules, lower temperature, few-shot "not found" examples"; "stricter grounding
  prompt, lower temperature, a faithfulness …".
- **Now:** On current reasoning models the depth of reasoning is set by a discrete effort or thinking
  level, not by sampling parameters. Anthropic rejects `temperature`, `top_p` and `top_k` under API
  version 2026-10-21; OpenAI tells callers of its latest model to omit them; Google's newest Gemini
  models ignore them and will reject them in future generations. Grounding failures are fixed with
  retrieval, instructions, validation and evals.
- **Evidence:**
  - "The temperature, top_p, and top_k request parameters are removed. A request that sends any of them returns a 400 error on every model." — [Claude API, Versioning](https://platform.claude.com/docs/en/api/versioning)
  - "For Responses requests, omit temperature, top_p, and top_logprobs" — [OpenAI, Using the latest model](https://developers.openai.com/api/docs/guides/latest-model)
  - "Sampling parameter deprecation: temperature, top_p, and top_k are deprecated. The API ignores these parameters and returns an error in future model generations." — [Google AI Studio, What's new in Gemini 3.6](https://aistudio.google.com/docs/whats-new-gemini-3.6)
- **Lint:** `temperature-as-fix`.
- **Corrected (Wave 1):** `evaluation/09-rag-evaluation.mdx:173`;
  `evaluation/05-data-integrity.mdx:133` (pinning stays; on reasoning models the pinned setting is
  the effort or thinking level).
- **Corrected (Wave 1), also:** `llm-app-engineering/04-rag-end-to-end.mdx:176`, now the generation row
  of the table, with a callout on the three vendors' sampling parameters.

### C3 — MCP is not "being standardized"

- **Was:** "This interface layer is being standardized: **MCP** (Model Context Protocol)".
- **Now:** MCP has dated revisions; the current one is 2026-07-28. That revision made the protocol
  stateless (the `initialize` handshake and `Mcp-Session-Id` are gone) and deprecated, without
  removing, roots, sampling, logging, the HTTP+SSE transport and Dynamic Client Registration.
- **Evidence:**
  - "The current protocol version is 2026-07-28." — [MCP, Versioning](https://modelcontextprotocol.io/specification/versioning)
  - "Make MCP stateless: remove the initialize/notifications/initialized handshake." — [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
  - "Anthropic is donating MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation." — [MCP blog, 2025-12-09](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/)
- **Lint:** `mcp-being-standardized`.
- **Corrected (Wave 1):** `llm-app-engineering/08-agents-tool-use.mdx:156`, with a callout on the
  2026-07-28 revision. The callout says the MCP blog announced in December 2025 that Anthropic was
  "donating MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation", which is
  narrower than "hosted by".

### C4 — 2024 list prices in durable prose

- **Was:** "a mini-tier model at \$0.15/\$0.60 per MTok … a frontier model at \$2.50/\$10.00",
  with the monthly totals derived from them.
- **Now:** Prices go inside a dated callout, read from the vendors' pricing pages and expressed as
  tier ratios (in December 2026 the ratio between the top and the low-cost model of each
  vendor's current lineup, at standard rates for short prompts, is 80× at both Anthropic and
  OpenAI; see C36). The cost model gains cached-input and reasoning-token terms.
- **Evidence:** the Claude pricing page lists Claude Haiku 5.5 at "$0.10 / MTok for prompts up to
  100,000 tokens" input — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing).
  The rows behind the 80× ratio are quoted under C36.
- **Lint:** `price-mini-2024`, `price-frontier-2024`, `price-per-query-2024`, `frontier-bill-2024`.
- **Corrected (Wave 1):** `production-ai-systems/04-cost-engineering.mdx:72,100-102,169,182,198-200`
  (prices now sit in one callout as the 80× tier ratio; the prose uses ratios);
  `production-ai-systems/10-self-host-vs-api.mdx:104-109` (per-query and monthly figures replaced
  by the formula and its proportionality); `production-ai-systems/12-interview-craft-transfer.mdx:136-138`;
  `src/data/capstone_production_demo.json:15,27`; `scripts/build_demo_data.py` (`budget_demo`,
  `cascade_demo` and `break_even_demo` now price with `mini_prod.task_cost_usd` at the dated tier
  rates) and the JSON they generate; `src/components/BreakEvenExplorer.tsx` (its "frontier-class
  \$0.0060/q" label now comes from the JSON). `mini_rag.budget.api_cost_usd` keeps its two-term
  formula for the chapters that teach it, and points to `mini_prod.cost` for cache and reasoning
  terms. In the llm-app guide: `llm-app-engineering/07-rag-in-production.mdx:150-152` (a GPU at
  \$864/month against \$0.002/query, now the symbolic break-even), `:192-193`, `:198-202`, `:207-208`,
  `:211-216` and `:219` (the Practice, now in ratios, with the prices in a callout);
  `src/data/adaptation_decision_demo.json:46` ("\$0.008/query").

### C5 — The communication statistic and its superlatives

- **Was:** "~40–45% of failures across the demand baseline"; "across the whole demand baseline,
  failure to communicate is the single most common reason strong candidates are rejected";
  "Communication is the #1 documented reason strong candidates are rejected".
- **Now:** The June review of guide 2 traced the figure to one published review of about 50 hiring
  decisions and corrected guide 2. Guide 4, written later, reintroduced the wider attribution, and
  guide 4's own review marked it sound. The review's URL is in none of the research files, so the
  figure cannot meet rule 1. Wave 1 either finds and caches that source and quotes its scope, or
  removes the number; no chapter states a ranked "most common reason" without a cited source.
- **Evidence:** `docs/REVIEW_FINDINGS_2026-06-10.md` item 5 ("traced to ONE published ~50-hire
  review"); `docs/REVIEW_FINDINGS_2026-06-08.md` item 9 (superlatives "sourced only to the (private,
  unciteable) demand research"); `~/Claude/guides/docs/research/role_demand_and_interview_signals/_independent_baseline_2026-06-03.md:36-38`
  (no URL).
- **Lint:** `forty-five-demand-baseline`, `single-most-common-reason`, `number-one-documented-reason`,
  `most-offers-lost`, `one-of-most-common-reasons`, `single-most-common`, `very-common-rejection`,
  `ranked-rejection-reasons`, `ic-level-tell`, `number-one-judgment`, `most-easily-dropped`,
  `easiest-to-underweight`, `quiet-stages-drop-first`, `not-an-audit-answer`.
- **Corrected (Wave 1):** the figure and every ranking are removed from
  `working-with-ai/00-why-working-with-ai.mdx:23,133,134,167,180`;
  `working-with-ai/01-what-interviewers-test.mdx:127-128`;
  `working-with-ai/06-verification-under-automation.mdx:174-175,179-180`;
  `working-with-ai/07-communication-while-you-delegate.mdx:6,18-19,94-96` (line 6 is the
  `description`). No source for the ~50-hire review was looked for: the guide's argument does not
  need the number. In the evaluation guide: `evaluation/00-why-evaluation.mdx:72`,
  `evaluation/11-production-eval-monitoring.mdx:110`, `evaluation/12-eval-strategy-capstone.mdx:76`.
  In the production guide: `production-ai-systems/00-why-production-ai-systems.mdx:21-23,132-133`
  (an "~18% of signal" figure and "two of the top documented failure modes");
  `production-ai-systems/06-evaluating-in-production.mdx:139-140`;
  `production-ai-systems/07-drift-and-decay.mdx:18-20`;
  `production-ai-systems/11-system-design-capstone.mdx:18-19`;
  `production-ai-systems/12-interview-craft-transfer.mdx:6,18-20,35,74-76,85-87,98-99,181`
  (ranked rejection reasons and an "IC5-vs-IC4 tell"); `src/data/production_craft_demo.json:15,28,41`.
  In the llm-app guide: `llm-app-engineering/12-interview-craft-transfer.mdx:6,19-20,36,61,76-79,242-244`;
  `llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:6` ("The #1 judgment question");
  `llm-app-engineering/07-rag-in-production.mdx:22-23,108-110`;
  `llm-app-engineering/11-system-design-capstone.mdx:79-82` ("rejects more candidates than any
  knowledge gap"); `llm-app-engineering/09-multi-agent-orchestration.mdx:78`;
  `src/data/interview_craft_demo.json:15`; `src/data/capstone_design_demo.json:15`.
- **Corrected (Wave 1 review):** reworded rankings that the lint did not catch, all without a
  source. In `working-with-ai/`: `00-why-working-with-ai.mdx:141` ("the stage most easily
  dropped under pressure"); `06-verification-under-automation.mdx:185` and
  `07-communication-while-you-delegate.mdx:6` ("the easiest to underweight");
  `12-interview-craft-transfer.mdx:6,38,73,78` ("The two most at risk are the quiet ones", "the
  quiet stages drop first"); `03-preregistration.mdx:102` ("the
  single highest-leverage habit in the guide"); `04-strategic-prompting.mdx:99` ("almost never a
  cleverer sentence"); `08-anti-patterns.mdx:126` ("the trusted model is usually right");
  `02-clarify-before-you-code.mdx:195` ("frequently the binding requirement");
  `11-provenance-accountability.mdx:77,110` (what "an audit answer" is, with no source for what
  audits accept). In the demo data: `src/data/capstone_round_demo.json:15` ("exactly where pressure
  makes people skip them").

### C6 — "A majority of new code at large shops"

- **Was:** "by 2026 a majority of new code at large shops is AI-generated (Google reported ~75%
  internally; see the callout below)". No callout existed.
- **Now:** One company's figure, for new code only, inside a dated callout that quotes it: Google's
  CEO wrote on 2026-04-22 that 75% of all new code at Google is AI-generated and approved by
  engineers. "Major shops" and "large shops" are gone.
- **Evidence:** `docs/REVIEW_FINDINGS_2026-06-14.md` M1, M2; and "Today, 75% of all new code at
  Google is now AI-generated and approved by engineers, up from 50% last fall." —
  [Google blog, Cloud Next '26](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)
- **Lint:** `majority-new-code`, `phantom-callout`.
- **Corrected (Wave 1):** `working-with-ai/00-why-working-with-ai.mdx:91-92`, now a callout.

### C7 — "Rely solely on prompting → you fail" is not a direct quote

- **Was:** "\"Rely solely on prompting → you fail\" is a direct quote from how one frontier employer
  describes its bar."
- **Now:** No T1 or T2 source carries the line. Guide 4's review had changed it to "a reported quote from how
  one major employer (Meta's AI-assisted round) describes its bar"; Wave 1 looked for the report and
  found neither a Meta page nor a quotable report, only interview-prep blogs. Do not quote it.
  State the durable point, that prompt fluency alone is not what a round judges, as the guide's own.
- **Evidence:** `docs/REVIEW_FINDINGS_2026-06-14.md` M3; a web search of 2026-12-07 (Wave 1
  working-with-ai report) found no T1 or T2 page carrying the line.
- **Lint:** `direct-quote-prompting`.
- **Corrected (Wave 1):** `working-with-ai/00-why-working-with-ai.mdx:21-22,103-104`;
  `working-with-ai/01-what-interviewers-test.mdx:121-122`.
- **Corrected (Wave 1), also:** `llm-app-engineering/12-interview-craft-transfer.mdx:126-127`;
  `src/data/interview_craft_demo.json:28`.

### C8 — The four dimensions are a synthesis, not three published rubrics

- **Was:** "The documented AI-assisted rubrics (Meta, Google, Canva) name four things they assess."
- **Now:** "Across the documented AI-assisted rounds …, four things are consistently assessed": the
  four dimensions are this series' synthesis across secondary reports, not each company's published
  rubric. Company names move into dated callouts.
- **Evidence:** `docs/REVIEW_FINDINGS_2026-06-14.md` m1.
- **Lint:** `documented-rubrics`, `documented-ai-rubric`, `demand-research-converges`.
- **Corrected (Wave 1):** `working-with-ai/00-why-working-with-ai.mdx:19-20,214-215`;
  `working-with-ai/01-what-interviewers-test.mdx:6,19-20,38,62,93` (company names removed; a Canva
  callout shows Canva's own list); `working-with-ai/06-verification-under-automation.mdx:18-19`;
  `working-with-ai/12-interview-craft-transfer.mdx:137-139`; `companion/working-with-ai/review-rubric.md:3`;
  `companion/working-with-ai/README.md:11-12`; `src/data/capstone_round_demo.json`;
  `evaluation/00-why-evaluation.mdx:102` ("demand research across many companies converges").
- **Corrected (Wave 1), also:** `src/data/interview_craft_demo.json:28`;
  `llm-app-engineering/12-interview-craft-transfer.mdx:124-126`, which now says the four dimensions
  are this series' synthesis.
- **Corrected (Wave 1 review):** `working-with-ai/01-what-interviewers-test.mdx:67`, whose
  prerequisites said "This chapter is what an interview scores when you do"; they now say what an
  AI-assisted round can observe, and how this series scores it.

## 2026-12-07 — Research leads corrected before any writing

The planning session's research passes produced these leads; the fact check read each primary page
and found the lead wider than its source. None reached a chapter. They are recorded because the new
guides will cover the same ground.

### C9 — Anthropic did not replace its coding interview

- **Was:** "Anthropic phased out its coding interview because strong candidates 'no longer write code
  by hand'"; "Anthropic replaced its coding interview with agent-based exercises (Nov 2026)".
- **Now:** In late 2026 one Anthropic hiring manager wrote that they stopped asking candidates to
  do coding interviews, and a newsletter interview reports that another engineer's team phased the
  round out and is experimenting with interviews conducted together with coding agents. Each report
  is about one team; neither says whether the teams overlap. Anthropic's published candidate
  guidance still says no AI in live interviews unless stated. The company-wide framing came from a
  newsletter headline.
- **Evidence:**
  - "As a hiring manager at Anthropic, I stopped asking candidates to do them." — [Felix Rieseberg, 2026-10-27](https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/)
  - "Katelyn’s team phased out the coding interview after strong candidates kept failing it." — [The Pragmatic Engineer, 2026-11-25](https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in) (secondary; ledger claim `claim_anthropic_team_coding_phaseout`)
  - "In the absence of a set replacement, the team is actively experimenting with interviews conducted together with coding agents." — same page
  - "This is all you–no AI assistance unless we indicate otherwise." — [Anthropic, candidate AI guidance](https://www.anthropic.com/candidate-ai-guidance) ("Last updated Jul 10, 2025")
- **Lint:** `anthropic-replaced-coding`.
- **Corrected (Wave 1):** `working-with-ai/00-why-working-with-ai.mdx:68` said that in a "2026-style"
  round you are "allowed — expected — to use an AI assistant"; it now says rules are set round by
  round, with Anthropic's guidance in a callout. `llm-app-engineering/12-interview-craft-transfer.mdx:255-256`
  is now a callout that quotes the guidance and one hiring manager's post (the narrower of the two
  scopes the evidence supports).

### C10 — Google's Gemini-assisted round is a pilot that expanded, not a company-wide rollout

- **Was:** "Google's AI-assisted round went company-wide (Oct 2026)".
- **Now:** Business Insider reported in October 2026, from internal documents, that the
  Gemini-assisted code-comprehension pilot had expanded beyond its first teams; Google still calls it
  a pilot. The report is secondary; the original is not readable to the fetcher, so cite a
  syndication and say it is secondary.
- **Evidence:** "Google has not described the programme as a completed company-wide rollout" —
  [Tekedia, 2026-10-20](https://www.tekedia.com/google-expands-ai-powered-hiring-tests-making-ai-fluency-mandatory-for-software-engineers/)
- **Lint:** `google-company-wide`.
- **Corrected (Wave 1):** `llm-app-engineering/12-interview-craft-transfer.mdx:121-122` and
  `working-with-ai/01-what-interviewers-test.mdx`, both now callouts citing the Tekedia report as
  secondary.

### C11 — SWE-bench Verified was not "retired"

- **Was:** "SWE-bench Verified was retired by OpenAI on 2026-02-23 as contaminated".
- **Now:** OpenAI stopped reporting it and recommended that others stop; the page does not say
  "retired", and the leaderboard still exists. See C1 for the evidence.
- **Lint:** `swebv-retired`.

### C12 — The Greenhouse 63% is US job seekers

- **Was:** "63% of 2,950 job seekers have been interviewed by an AI".
- **Now:** "nearly two-thirds of US job seekers (63%)" (Greenhouse, report of 2026-04-29).
- **Evidence:** "nearly two-thirds of US job seekers (63%)" — [Greenhouse, 2026 candidate AI interview report](https://www.greenhouse.com/blog/2026-candidate-ai-interview-report)
- **Lint:** `greenhouse-63-all`.

### C13 — MCP 2026-07-28 deprecated features; it did not remove them

- **Was:** "sampling, roots and logging are removed"; "CIMD replaces DCR"; "HTTP+SSE is deprecated"
  presented as new in 2026-07-28.
- **Now:** Roots, Sampling and Logging are deprecated and remain fully functional during a
  deprecation window of at least twelve months. HTTP+SSE has been deprecated since 2025-03-26;
  2026-07-28 reclassified it under the new lifecycle policy. Dynamic Client Registration is
  deprecated in favour of Client ID Metadata Documents and remains available.
- **Evidence** ([MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)):
  - "Deprecate the Roots, Sampling, and Logging features (SEP-2577). These features remain fully functional during the deprecation window"
  - "Reclassify the HTTP+SSE transport (deprecated since protocol version 2025-03-26) as Deprecated under the feature lifecycle policy"
  - "It remains available for backwards compatibility with authorization servers that do not support Client ID Metadata Documents."
  - "a minimum twelve-month deprecation window"
- **Lint:** `mcp-features-removed`, `cimd-replaces-dcr`.

### C14 — Forced tool_choice is rejected on some current Claude models, not all

- **Was:** "forced `tool_choice` is removed on the newest models".
- **Now:** The Opus 5.5 migration guide says forcing a tool call is rejected; the pricing page lists
  `any`/`tool` tool-choice overhead for Haiku 5.5 and lists only `auto`/`none` for Opus 5.5 and
  Sonnet 5.5. Say which models, with the date.
- **Evidence:**
  - "Forcing a tool call with {\"type\": \"any\"} or {\"type\": \"tool\", \"name\": \"...\"} is rejected." — [Claude, Opus 5.5 migration guide](https://platform.claude.com/docs/en/models/opus-5-5/migration-guide)
  - Pricing table row: "Claude Haiku 5.5 … auto, none 286 tokens any, tool 406 tokens" — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- **Lint:** `forced-tool-choice-removed`.
- **Applied (Wave 1):** `llm-app-engineering/01-prompt-engineering-discipline.mdx` gains a callout
  that quotes the tool-use page's model list: `any` and `tool` return a 400 error on Opus 5.5,
  Sonnet 5.5, Fable 5.1 and Mythos 5.1, while models with thinking on by default, such as Haiku 5.5,
  accept them. The same table says manual extended thinking (`thinking: {type: "enabled"}`) rejects
  them on any model, and that a forced call skips thinking.
  - "Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, and Claude Mythos 5.1 | `any` and `tool` return a 400 error." and "models with thinking on by default, such as Claude Opus 5 and Claude Haiku 5.5, accept it" — [Claude, Implement tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use.md) (ledger claim `claim_lae_forced_tool_choice_models`)

### C15 — METR time horizons need their intervals

- **Was:** "Frontier models are at roughly 40-hour horizons."
- **Now:** Quote METR's point estimate with its 95% interval and its caveat. The doubling time is
  "roughly every 3.61 months (95% CI 2.08-4.94)"; individual horizons carry wide intervals (one row
  reads "40 h (13–2645)"); and METR calls its estimates of how long the hardest tasks take a top
  human expert "quite speculative". Use METR's model names.
- **Evidence** ([METR, Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)):
  - "time horizons are doubling roughly every 3.61 months (95% CI 2.08-4.94), or 110 days"
  - "Overall, we consider these estimates quite speculative." (said of the human-expert time
    estimates for the longest tasks)

### C16 — "72% of recruiting leaders require in-person rounds (Gartner)"

- **Was:** a Gartner statistic quoted in vendor articles.
- **Now:** Do not cite. The figure appears secondhand (Checkr, October 2026: "recent Gartner research
  showing 72% of recruiting leaders now require in-person rounds") and in no Gartner source the
  fact check could find.
- **Evidence:** [Checkr, hiring-hoax survey 2026](https://checkr.com/resources/articles/hiring-hoax-manager-survey-2026)
- **Lint:** `gartner-72-in-person`.

## 2026-12-07 — Corrections found in Wave 1

Found while correcting the four existing guides against the evidence ledger
(`docs/research/existing_guides_refresh/`). Each writer's report is in that folder's `staging/`.

### C17 — Clarification's ranking and its rate

- **Was:** "The second-most-common documented interview failure mode is jumping in without
  understanding the problem" (`working-with-ai/02-clarify-before-you-code.mdx:21-22`); "skipping it
  is the second-most-common reason strong candidates are cut" (`:102`); "The restatement alone
  catches half of all misunderstandings" (`:119`).
- **Now:** No ranking and no rate. Asking the question is itself signal, and the restatement gives
  the other person a chance to say "no, that's not it" before anything is built.
- **Evidence:** as for C5, the ranking traces to the private demand research
  (`_gather_new_topics_2026-06-03.md`, no URL) and `docs/REVIEW_FINDINGS_2026-06-14.md`
  ("clarification = #2 failure"). No source was found for either the ranking or the rate.
- **Lint:** `second-most-common-failure`, `half-of-misunderstandings`.
- **Corrected (Wave 1):** the three lines above.
- **A third form, corrected in the Wave 1 review:** how often an assistant asks. "An assistant,
  unless you ask it to question the request, often doesn't. It infers a reasonable interpretation
  and executes it confidently" (`02-clarify-before-you-code.mdx:83-84`), with "often picks an
  interpretation and proceeds" (`:6`) and "a model will often surface the dedup-key ambiguity"
  (`:143`). The chapter now states a capability, not a rate: an assistant can pick an
  interpretation and proceed without asking, so you cannot count on it to push back unless you ask
  it to question the request. No source for the rate was looked for; the argument needs only the
  capability.

### C18 — "Preregistration, not prompt theater" is this guide's phrase

- **Was:** "The design frontier of AI-assisted-coding assessment is 'preregistration, not prompt
  theater'" (`working-with-ai/03-preregistration.mdx:18-19`); "the chapter the interview frontier
  actually targets" (`:130-132`).
- **Now:** The guide's own thesis, stated as the guide's. Preregistration itself is defined from
  its source (Nosek et al., PNAS 2018).
- **Evidence:** the phrase appears only in the owner's research notes (`_gather_new_topics_2026-06-03.md`,
  no URL); a web search for it on 2026-12-07 found no use anywhere. Recorded as an absence.
- **Lint:** `design-frontier-prompt-theater`.
- **Corrected (Wave 1):** the two lines above.

### C19 — Chatbot Arena's rating is Bradley–Terry, and the platform was renamed

- **Was:** "| **Chatbot Arena** | human preference, head-to-head | Elo from votes |"
  (`evaluation/08-benchmark-literacy.mdx:91`).
- **Now:** The paper fits Bradley–Terry coefficients to the votes; earlier versions of its
  interface reported Elo. The platform now calls itself Arena ("formerly LMArena"), which the
  chapter gives in a dated callout.
- **Evidence:**
  - "A standard score function in this setting is the vector of Bradley-Terry (BT) coefficients" — [Chiang et al., Chatbot Arena](https://arxiv.org/html/2403.04132)
  - "previous evolutions of our online interface have reported different ranking scores, such as the Elo score" — same page
  - "Arena (formerly LMArena)" — [Arena, About](https://arena.ai/about) (undated; read 2026-12-07;
    `lmarena.ai/about` now redirects there)
- **Lint:** `arena-elo`; the name `lmarena` in `dated_names.tsv`. The pattern also matches "Arena …
  Elo scores", so a historical sentence says "earlier versions of its interface reported Elo".
- **Corrected (Wave 1):** the line above.

### C20 — Type-I/II in RAG is not the intrinsic/extrinsic split

- **Was:** "(the hallucination literature calls these *intrinsic* vs *extrinsic*)", said of the
  chapter's Type-I (generator unfaithful) and Type-II (retrieval missed) failures
  (`evaluation/09-rag-evaluation.mdx:168-169`).
- **Now:** Both intrinsic and extrinsic hallucinations compare the output with its source, so both
  are the chapter's Type-I; Type-II is a retrieval failure. Type-I/II is a mnemonic, not standard
  terminology.
- **Evidence:** "The generated output that contradicts the source content." and "The generated
  output that cannot be verified from the source content" — [Ji et al., Survey of Hallucination](https://arxiv.org/html/2202.03629)
- **Lint:** `intrinsic-extrinsic-type`.
- **Corrected (Wave 1):** the lines above.

### C21 — Verifiers are not "unbiased"

- **Was:** "verifiers are free, deterministic, and bias-free" (`evaluation/06-reference-based-vs-free.mdx:93`);
  "an executable verifier beats every other method: exact, free, and unbiased" (`:112`, `:137`);
  "cheap, exact, unbiased" (`src/data/reference_demo.json:35,40,41`).
- **Now:** Cheap and free of judge biases, but only as sound as their checks, and only as
  deterministic as the tests they run (a flaky test is not).
- **Evidence:** "We audited a 27.6% subset of the dataset that models often failed to solve and found that at least 59.4% of the audited problems have flawed test cases" — [OpenAI, Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
- **Lint:** `verifier-unbiased`.
- **Corrected (Wave 1):** the lines above.
- **Corrected (Wave 1 adversarial review):** `evaluation/06-reference-based-vs-free.mdx:100,120`
  and `src/data/reference_demo.json:41` still called verifiers deterministic; each now says
  repeatable only when the tests are.

### C22 — A post-cutoff set is contamination-resistant, not contamination-proof

- **Was:** "(the LiveBench idea from Chapter 8), which is contamination-proof by construction"
  (`evaluation/05-data-integrity.mdx:108`).
- **Now:** Contamination-resistant while it stays newer than the model: a stated cutoff can be
  wrong, and later models train on the items.
- **Evidence:** "designed to be resistant to both test set contamination and the pitfalls of LLM
  judging and human crowdsourcing" — [White et al., LiveBench](https://arxiv.org/abs/2406.19314)
- **Lint:** `contamination-proof`; `postcutoff-unmemorizable` for the echo "documents the model
  could not have memorized: private, post-cutoff, or synthetic".
- **Corrected (Wave 1):** the line above; the echo in `evaluation/05-data-integrity.mdx:97-98` and
  `src/data/leakage_demo.json:28`, found by the blind check.

### C23 — Self-preference concerns a judge's own outputs, not its "family"

- **Was:** "the judge favors its own family's style" (`evaluation/06-reference-based-vs-free.mdx:172`);
  "answers written in its **own** family's style" (`evaluation/07-llm-as-judge.mdx:78`), and the
  bias table's "judge ≈ generator family" (`:109`).
- **Now:** A judge scores its own outputs above others' that human annotators rate as equal. The
  measured bias concerns the judge's own outputs; the paper does not test a model family, so a
  judge that only shares a family needs its own check.
- **Evidence:** "where an LLM evaluator scores its own outputs higher than" … "while human
  annotators consider them of equal quality" — [Panickssery et al.](https://arxiv.org/abs/2404.13076)
- **Lint:** `self-preference-family`.
- **See also:** C53 (Wave 2): the bias is one some judges show, not a rule every judge follows.
- **Corrected (Wave 1):** the lines above and `evaluation/07-llm-as-judge.mdx:130,150`.

### C24 — "When a measure becomes a target" is not Goodhart's wording

- **Was:** "When a measure becomes a target, it ceases to be a good measure." quoted as Goodhart's
  law (`evaluation/08-benchmark-literacy.mdx:119`).
- **Now:** Quote Goodhart's own sentence; give the measure/target form unquoted, as a common
  paraphrase. No cacheable primary copy of the paraphrase's source was found, so the chapter does
  not attribute it.
- **Evidence:** "any observed statistical regularity will tend to collapse once pressure is placed
  upon it for control purposes." — Goodhart, quoted in [Manheim & Garrabrant, Categorizing Variants of Goodhart's Law](https://arxiv.org/html/1803.04585) (secondary)
- **Lint:** `goodhart-quoted-paraphrase`, for the paraphrase inside quotation marks; unquoted, it is
  fine.
- **Corrected (Wave 1):** the line above.

### C25 — Contamination canaries go in the eval data, not the training data

- **Was:** "**Canary strings** planted in training data: if they surface at eval time, you have a
  leak path" (`evaluation/05-data-integrity.mdx:103-104`). The mechanism was reversed.
- **Now:** A unique marker is embedded in every published copy of the eval data. A corpus builder
  can filter out documents that contain it, and the probability a model assigns to the marker lets
  you probe whether it trained on the set. A copy republished without the marker escapes both.
- **Evidence:** "The purpose of this canary string is to allow researchers to better filter
  BIG-bench tasks out of the training data for large language models." and "This canary string
  also makes it possible to probe whether a language model was trained on BIG-bench tasks, by
  evaluating the probability the model assigns to the canary string." — [BIG-bench, Training on the test set](https://raw.githubusercontent.com/google/BIG-bench/main/bigbench/benchmark_tasks/training_on_test_set/README.md)
- **Lint:** `canary-in-training-data`.
- **Corrected (Wave 1):** the line above.

### C26 — Continuous batching is Orca's, not vLLM's

- **Was:** "This is vLLM's core trick, with PagedAttention managing KV memory in pages to avoid
  fragmentation" (`production-ai-systems/03-throughput-levers.mdx:131-132`); "Continuous batching
  (vLLM's core trick, …)" (`src/data/throughput_levers_demo.json:28`).
- **Now:** Continuous batching was introduced as iteration-level scheduling by the Orca serving
  system (OSDI 2022). A later paper, PagedAttention, keeps each request's KV cache in fixed-size
  pages and reports near-zero waste in KV cache memory. Inference servers are named only inside a
  callout.
- **Evidence:**
  - "we propose iteration-level scheduling, a new scheduling mechanism that schedules execution at
    the granularity of iteration (instead of request)" — [Yu et al., Orca, OSDI '22](https://www.usenix.org/conference/osdi22/presentation/yu)
  - "near-zero waste in KV cache memory" — [Kwon et al., PagedAttention](https://arxiv.org/abs/2309.06180)
- **Lint:** `vllm-continuous-batching`; the names `serving-engines` in `dated_names.tsv`.
- **Corrected (Wave 1):** the lines above and `03-throughput-levers.mdx:19-20,202`.

### C27 — Decode reads the weights, not only the KV cache

- **Was:** "memory-bandwidth-bound (reading the KV cache, not saturating the ALUs)"
  (`production-ai-systems/02-latency-anatomy.mdx:99-100`, a docstring shown from
  `companion/src/mini_rag/budget.py:34-36`); and "the reason decode is memory-bandwidth-bound"
  said of the KV cache (`companion/src/mini_prod/latency.py:95-96`).
- **Now:** Each decode step reads the weights (and the KV cache) out of GPU memory. Ch 2 also
  derives what each rule-of-thumb constant assumes: prefill at about 2 × params × tokens
  operations (Kaplan et al.), so ~1 ms per billion params per 1K tokens assumes 2 × 10¹⁵
  operations a second; decode at 2 bytes a parameter, so 0.5 ms per token per billion params
  assumes 4 TB/s.
- **Evidence:**
  - "each step necessitates moving the full model parameters from High-Bandwidth Memory (HBM) to
    the accelerator" — [Cai et al., Medusa](https://arxiv.org/abs/2401.10774)
  - "Evaluating a forward pass of the Transformer involves roughly" … "add-multiply operations,
    where the factor of two comes from the multiply-accumulate operation used in matrix
    multiplication." — [Kaplan et al., Scaling Laws for Neural Language Models](https://ar5iv.labs.arxiv.org/html/2001.08361).
    The typeset formula between the two fragments is C_forward ≈ 2N + 2 n_layer n_ctx d_model; the
    second term, the attention, is under 2% of 2N for an 8B model of 32 layers and width 4,096 at
    1,024 tokens.
- **Lint:** `decode-reads-kv-not-weights`.
- **Corrected (Wave 1):** the chapter, `budget.py` and `latency.py` lines above.

### C28 — The 8B KV-cache example used a full multi-head shape, and int8 freed the wrong amount

- **Was:** "At a 2,048-token context (32 layers, hidden 4,096), one request's KV cache is ~1.07 GB,
  so `max_batch_from_memory` ≈ **7**" (`production-ai-systems/03-throughput-levers.mdx:107-109`);
  "quantize the weights to int8 (~16 GB freed → batch back up)" (`:180`).
- **Now:** The published 8B shape uses grouped-query attention, 32 query heads and 8 KV heads: about
  0.27 GB per request at 2,048 tokens, a batch of 29 in 8 GB (1.07 GB and 7 under full multi-head
  attention). 8-bit weights take ~8 GB, so 8 GB is freed and the KV budget goes from 8 GB to 16 GB.
- **Evidence:** the Llama 3 paper's model table, 8B column: "Attention Heads 32" and "Key/Value
  Heads 8", with "grouped query attention" — [Llama 3 herd of models](https://arxiv.org/html/2407.21783)
  (ledger claim `claim_llama3_8b_shape`); "introduce
  grouped-query attention (GQA), a generalization of multi-query attention" — [Ainslie et al.](https://arxiv.org/abs/2305.13245).
  The arithmetic is `mini_prod.latency.kv_cache_gb`, whose doctests give 1.074 and 0.268.
- **Lint:** `int8-frees-16gb`.
- **Corrected (Wave 1):** the lines above.

### C29 — HNSW's memory overhead is per-link, not ×1.5 the vectors

- **Was:** `\xrightarrow{\;\times 1.5 \text{ HNSW overhead}\;}\; \approx 28\,\text{GB}`
  (`llm-app-engineering/02-retrieval-101.mdx:215`).
- **Now:** In hnswlib, HNSW links cost roughly M × 8–10 bytes per stored vector: about 0.6–0.7 GB for 4.5M
  vectors at M = 16, small next to the 18 GB of float32 vectors, so the total is about 19 GB.
- **Evidence:** "The parameter also determines the algorithm's memory consumption, which is roughly
  `M * 8-10` bytes per stored element." — [hnswlib, ALGO_PARAMS](https://raw.githubusercontent.com/nmslib/hnswlib/master/ALGO_PARAMS.md)
- **Lint:** `hnsw-overhead-1-5x`.
- **Corrected (Wave 1):** the line above.

### C30 — The fine-tuning data floor

- **Was:** "Data needed | 0–20 examples | documents | 1K–100K examples"
  (`llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:110`); "**1K–10K+ clean labeled examples
  and a *behavioral* failure**" (`:125`); "**5K+ preference pairs**" (`:130`); "50K labeled examples
  clears the 1K–10K bar" and "1K+ labeled examples → SFT; 5K+ preference pairs → DPO"
  (`src/data/adaptation_decision_demo.json:41,67`).
- **Now:** OpenAI reports gains from 50–100 examples and Google recommends starting with 100, and
  Google says dataset quality matters far more than quantity. The numbers stay inside a callout;
  the durable advice (start small with curated examples, scale with measured lift) is the guide's
  own. No source was found for a preference-pair floor (the old "5K+" for DPO), so none is given.
- **Evidence:**
  - "We see improvements from fine-tuning on 50–100 examples, but the right number for you varies
    greatly and depends on the use case" — [OpenAI, Supervised fine-tuning](https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md)
  - "For best results, we recommend that you start with 100 examples." and "The quality of the
    dataset is far more important than the quantity." — [Google Cloud, Prepare supervised fine-tuning data](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini-supervised-tuning-prepare)
- **Lint:** `finetune-1k-floor`.
- **Corrected (Wave 1):** the lines above.

### C31 — Retrieval is not "usually more accurate" than long context

- **Was:** "Retrieval (RAG) fetches only the few relevant chunks per query — cheaper, faster, and
  usually more accurate." (`src/data/llm_claims_demo.json:15`)
- **Now:** Long context is a trade-off. In one study, long-context models given enough resources
  beat RAG on average, and RAG was far cheaper.
- **Evidence:** "Results reveal that when resourced sufficiently, LC consistently outperforms RAG in
  terms of average performance. However, RAG's significantly lower cost remains a distinct
  advantage." — [Li et al. 2024](https://arxiv.org/abs/2407.16833)
- **Lint:** `rag-usually-more-accurate`.
- **Corrected (Wave 1):** the line above.

### C32 — Structured output is enforced first, validated second

- **Was:** "This is the fine-tuning case … SFT the format in (after checking the provider's
  structured-output mode first, which may fix it for free)", the correct answer at
  `src/data/adaptation_decision_demo.json:35,40`; Chapter 1 taught prompt-then-validate only.
- **Now:** For schema violations the first fix is the API's structured-output mode (constrained
  decoding). Validation stays as defense in depth. Fine-tune only for behaviour that survives
  inside valid output.
- **Evidence:**
  - "Structured outputs guarantee schema-compliant responses through constrained decoding" —
    [Claude, Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md)
  - "Your application still needs to handle refusals, incomplete responses, and API errors, and
    validate any business rules that the schema does not express." — [OpenAI, Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs.md)
- **Lint:** `format-violations-to-sft` for the echo in Chapter 10's decision funnel, which sent
  "format violations" straight to supervised fine-tuning; the demo's old form is an ordering, not a
  phrase.
- **Corrected (Wave 1):** the demo lines above, `llm-app-engineering/01-prompt-engineering-discipline.mdx`,
  and the funnel in `llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:137`, found by the blind
  check.

### C33 — A cascade's savings are bounded

- **Was:** "**Model cascades** — the biggest single lever … typically cuts costs 3–5× with small
  quality loss" (`llm-app-engineering/07-rag-in-production.mdx:140-142`); "The single biggest cost
  lever in LLM serving" (`companion/src/mini_rag/budget.py`, `companion/src/mini_prod/cascade.py`).
- **Now:** A router that keeps a fraction f of queries on the small model bills f/R + (1 − f) of
  the all-large bill, where R is the price ratio; a cascade that runs the small model on every query
  and escalates the rest bills 1/R + (1 − f). Both assume queries cost alike; otherwise f is the
  kept queries' share of the all-large bill, and the bound below holds for that f. At f = 0.7 and R = 80 the router cuts the bill 3.24×
  and the cascade 3.2×, and neither beats 1/(1 − f) = 3.33×. FrugalGPT reports up to 98% cost
  reduction at matched quality and Ong et al. over 2× in some cases, each within its own setup and
  its own f. (Corrected after the Wave 1 adversarial review: this entry first gave the router's
  formula as the cascade's.)
- **Evidence:**
  - "FrugalGPT can match the performance of the best individual LLM (e.g. GPT-4) with up to 98%
    cost reduction" — [Chen et al. 2023](https://arxiv.org/abs/2305.05176)
  - "significantly reduces costs-by over 2 times in certain cases-without compromising the quality
    of responses" — [Ong et al. 2024](https://arxiv.org/abs/2406.18665)
  - The two bills and the bound are arithmetic: `cascade_cost_usd` in `companion/src/mini_rag/budget.py`,
    whose doctests give 3.2× for the cascade at f = 0.7 and R = 80 and 3.33× for a free small model,
    and its property test in `companion/tests/test_mini_rag.py`.
- **Lint:** `cascade-biggest-lever`.
- **Corrected (Wave 1):** the lines above.

### C34 — Unsourced advanced-RAG numbers

- **Was:** "+5–20 nDCG points"; "~98% of the quality at ~60% of the latency"; "+15–25% recall@5 for
  50–100ms"; "10–50× ReAct's cost" (LATS); "2–3× LLM calls" (Self-RAG) and "1.5–2×" (CRAG);
  "quality retention around 97–98%" (`llm-app-engineering/06-advanced-rag.mdx`). GraphRAG was
  described as "a graph DB to build and operate".
- **Now:** Cut, or replaced by what the papers state. GraphRAG builds an LLM-extracted entity graph
  and community summaries.
- **Evidence:**
  - "re-ranking and late-interaction-based models on average achieve the best zero-shot
    performances, however, at high computational costs" — [BEIR](https://arxiv.org/abs/2104.08663)
  - "first, to derive an entity knowledge graph from the source documents, then to pregenerate
    community summaries for all groups of closely related entities" — [Edge et al. 2024](https://arxiv.org/abs/2404.16130)
- **Lint:** `lats-cost-multiplier`; the others are too varied to pattern.
- **Corrected (Wave 1):** the lines above.

### C35 — Chunking versus the embedding model

- **Was:** "A better chunking strategy routinely beats a more expensive embedding model"
  (`llm-app-engineering/03-chunking-document-representation.mdx:86-87`).
- **Now:** Chunking choices measurably move recall. The cited evaluation reran its chunkers with a
  second embedding model and reports both tables, but it states no comparison between the two
  levers, so it does not support "chunking beats a better embedding model".
- **Evidence:** "We demonstrate that the choice of chunking strategy can have a significant impact on
  retrieval performance, with some strategies outperforming others by up to 9% in recall." —
  [Chroma Research](https://research.trychroma.com/evaluating-chunking)
- **Lint:** `chunking-beats-embedding`.
- **Corrected (Wave 1):** the line above.

## 2026-12-07 — Found by the Wave 1 acceptance gate

Found by the six-dimension review of the Wave 1 pull request, before it was merged. Pages fetched
on 2026-12-07.

### C36 — The 80× ratio is within each vendor's current lineup, not the whole price list

- **Was:** "On both Anthropic's and OpenAI's price lists, the most expensive current model costs \$8
  per million input tokens and \$40 per million output tokens, and the cheapest \$0.10 and \$0.50"
  (Wave 1 draft of `production-ai-systems/04-cost-engineering.mdx:131-133` and
  `llm-app-engineering/07-rag-in-production.mdx:188-191`, ledger claim
  `claim_price_tier_ratio_80x`, and the notes of three computed demos). The same callout put
  OpenAI's cache reads at "5% to 10%" of input "on OpenAI's listed rates".
- **Now:** The top and the low-cost model of each vendor's current lineup (Anthropic's
  latest-models table; the flagship and the cost-sensitive model OpenAI's models page recommends)
  list at \$8 / \$40 and \$0.10 / \$0.50, 80× apart, at standard rates for short prompts. Both price
  lists also carry older and specialised models outside that range. The 5–10% cache-read rate holds
  for those two OpenAI models.
- **Evidence:**
  - "| Claude Fable 5.2 | \$8 / MTok | \$10 / MTok | \$16 / MTok | \$0.20 / MTok1 | \$40 / MTok |" and
    "| Claude Haiku 5.5 (for prompts up to 100,000 tokens) | \$0.10 / MTok | \$0.125 / MTok |
    \$0.20 / MTok | \$0.01 / MTok | \$0.50 / MTok |" — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing.md)
  - "| gpt-6.2-astra | \$8.00 | \$40.00 | \$0.40 |" and "| gpt-6-luna | \$0.10 | \$0.50 | \$0.01 |",
    the first three columns of "Short context input | Short context output | Short context cached
    input" — [OpenAI pricing](https://developers.openai.com/api/docs/pricing.md) (ledger claims
    `claim_price_tier_ratio_80x`, `claim_prompt_cache_pricing`)
  - Anthropic's price table lists, with no retirement note, "Claude Fable 5.1 | \$10 / MTok" input
    and "\$50 / MTok" output — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing.md)
  - OpenAI's price table lists "gpt-5.5-pro (<272K context length) | \$30.00 | \$180.00" —
    [OpenAI pricing](https://developers.openai.com/api/docs/pricing.md)
  - "use GPT-6.2 Astra, our flagship model for complex reasoning and coding" and "or GPT-6 Luna for
    cost-sensitive, high-volume workloads" — [OpenAI models](https://developers.openai.com/api/docs/models)
- **Lint:** `most-expensive-current`.
- **Corrected (Wave 1, before merge):** the two callouts, the ledger claims
  `claim_price_tier_ratio_80x` and `claim_prompt_cache_pricing`, the rate comment and demo notes in
  `scripts/build_demo_data.py`, and C4's wording.

### C37 — Perry et al. measured security and confidence, not polish

- **Was:** "In a controlled user study, participants with access to an AI code assistant wrote
  significantly less secure code … More confidence, less security: the fluency trap, measured."
  (`working-with-ai/05-reading-ai-code.mdx:119-122`). The chapter offered the study as evidence that
  polish invites trust it has not earned.
- **Now:** A large-scale user study on security-related tasks, first reported in 2022 with an
  assistant built on a code model of that time (codex-davinci-002). Participants with the assistant wrote less secure code
  and were more likely to believe they had written secure code. The result is what the fluency
  trap predicts, but the study measured security and confidence, not the code's polish.
- **Evidence:** "We conduct the first large-scale user study examining how users interact with an AI
  Code assistant to solve a variety of security related tasks across different programming
  languages."; "codex-davinci-002 model wrote significantly less secure code"; "participants with
  access to an AI assistant were more likely to believe they wrote secure code than those without
  access to the AI assistant"; and "Submitted on 7 Nov 2022" — [Perry et al., arXiv 2211.03622](https://arxiv.org/abs/2211.03622)
  (ledger claims `claim_wai_perry_study_scope`, `claim_wai_ai_assistant_overconfidence`).
- **Lint:** `fluency-trap-measured`.
- **Corrected (Wave 1 review):** `working-with-ai/05-reading-ai-code.mdx:119-122` and its
  description.

### C38 — Below capacity is not "no queue", and over capacity p99 does not "triple"

- **Was:** "At launch traffic (well under that) every request is served immediately and p99 ≈ the
  service time." (`production-ai-systems/02-latency-anatomy.mdx:187-188`); "Yet every morning between
  9 and 10, p99 latency triples and blows through the 2-second SLA" (`02:77`); "p99 latency triples
  every day between 9 and 10 a.m." (`00-why-production-ai-systems.mdx:161`); "you need at least
  **8 slots** to keep the queue from forming" (`02:235`).
- **Now:** Random arrivals queue below capacity too: in the chapter's own demo, 1 request a second
  on 2 slots gives a p99 of about 1.9 s. At the promo's 6 a second on 2 slots the queue grows
  for as long as the overload lasts: in the demo's 60-second window p99 passes a minute. Only more
  slots than the mean load needs stop the growth (at exactly the mean load the queue still grows),
  and near full utilization the tail still breaks a 2 s SLA.
- **Evidence:** `src/data/latency_demo.json` (computed by `mini_prod`'s queue simulator): the
  1 qps / 2 slots / 200-token cell has `"service_ms": 812`, `"capacity_qps": 2.5` and `"p99": 1909`
  (utilization 0.41; the p99 is 2.35× the service time), and the 6 qps / 2 slots / 200-token cell
  `"p99": 78004`.
- **Lint:** `launch-p99-service-time`, `p99-triples-promo`, `queue-from-forming`.
- **Corrected (Wave 1 review):** `02-latency-anatomy.mdx:77-78,189-192,237-241`;
  `00-why-production-ai-systems.mdx:164`.

### C39 — A rank-sum test does not detect a symmetric fattening tail

- **Was:** "so it detects a distribution shift — including a fattening tail that leaves the mean
  unmoved — without assuming a shape" (`production-ai-systems/07-drift-and-decay.mdx:131-133`), and
  the companion's docstring, which said the test asks whether "a and b come from different
  distributions" (`companion/src/mini_prod/drift.py:41-44`).
- **Now:** Mann–Whitney detects one sample's values sitting systematically above or below the
  other's. A tail that fattens evenly on both sides leaves the ranks balanced, so the test has
  little power against it.
- **Evidence:** a simulation with `mini_prod.drift.mann_whitney_u`, 500 trials of 200 against 200
  normal samples, all drawn from one `random.Random(7).gauss` stream (2026-12-07): with no change the test rejects at α = 0.05 in 5.6% of trials; when the
  second sample's spread doubles at the same median, in 5.4%; for a shift of 0.4 standard
  deviations, in 97.4%.
- **Lint:** `mw-fattening-tail`.
- **Corrected (Wave 1 review):** `07-drift-and-decay.mdx:131-133`; `companion/src/mini_prod/drift.py:41-46`.

### C40 — A week-over-week change is not a paired comparison

- **Was:** "gate on whether the paired difference's confidence interval excludes zero", for a score
  that moved "0.94 last week to 0.91 this week, measured on 40 sampled queries each"
  (`src/data/eval_in_prod_demo.json:20`); "compute the bootstrap CI on the paired difference vs the
  prior baseline" (`production-ai-systems/06-evaluating-in-production.mdx:188`).
- **Now:** Two weeks of separately drawn samples are independent, so the interval is an unpaired,
  two-sample one. The
  paired interval is for two versions scored on the same items. The demo's metric is per-query
  accuracy, so on 40 items it moves in steps of 0.025 and 0.94 and 0.91 cannot occur; the scenario
  now uses 100 a week.
- **Evidence:** "Bootstrap CI on the difference metric(B) − metric(A), paired by example." and
  "Both models are scored on the *same* resampled examples each round"
  (`companion/src/mini_eval/confidence.py:83-86`).
- **Lint:** none. "Paired difference" is right for same-item comparisons, so a pattern would flag
  correct text.
- **Corrected (Wave 1 review):** `06-evaluating-in-production.mdx:80-88,135-136,142-151,194-196`;
  `src/data/eval_in_prod_demo.json:19-30`; the `regression_gate` docstring in
  `companion/src/mini_prod/monitor.py`, which gave "a 2-point drop on 40 samples".

### C41 — Distilling Step-by-Step depended on the rationales

- **Was:** "in one study, a 770M-parameter model trained on a large model's outputs and rationales
  beat the few-shot-prompted 540B model on a benchmark", cited for supervised fine-tuning on logged
  input→output pairs (`llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx`, the distillation
  paragraph).
- **Now:** The small model was trained with the large model's rationales as extra supervision, and
  beat the large model on one benchmark. Standard fine-tuning of the same small model struggled to
  match it, and the paper says fine-tuning and distillation need large amounts of data to come close
  to the large model. The result rests on the rationales; it does not show that a small model
  fine-tuned on logged input→output pairs beats the large one. In the paper's terms the 770M model
  was *finetuned*, so it learned from human labels plus the large model's rationales, not from the
  large model's outputs.
- **Evidence:** "researchers train smaller task-specific models by either finetuning with human
  labels or distilling using LLM-generated labels"; "our finetuned 770M T5 model outperforms the few-shot prompted 540B PaLM model using
  only 80% of available data on a benchmark, whereas standard finetuning the same T5 model struggles
  to match even by using 100% of the dataset" and "However, finetuning and distillation require
  large amounts of training data to achieve comparable performance to LLMs." —
  [Hsieh et al., Distilling Step-by-Step, arXiv 2305.02301](https://arxiv.org/abs/2305.02301)
- **Lint:** `outputs-and-rationales`.
- **Corrected (Wave 1 review):** the distillation paragraph of `10-finetune-vs-rag-vs-prompt.mdx`;
  `src/data/adaptation_decision_demo.json` (item `distill-latency`).

### C42 — Retrieval beat *unsupervised* fine-tuning, in one comparison

- **Was:** "In controlled comparisons, retrieval beat fine-tuning at injecting knowledge"
  (`llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx`, the Pitfall).
- **Now:** In one controlled comparison, retrieval beat unsupervised fine-tuning at injecting
  knowledge.
- **Evidence:** "RAG consistently outperforms it, both for existing knowledge encountered during
  training and entirely new knowledge" and "LLMs struggle to learn new factual information through
  unsupervised fine-tuning" — [Ovadia et al., arXiv 2312.05934](https://arxiv.org/abs/2312.05934)
  (ledger claim `claim_lae_finetune_knowledge`)
- **Lint:** `retrieval-beat-finetuning`.
- **Corrected (Wave 1 review):** the Pitfall of `10-finetune-vs-rag-vs-prompt.mdx`;
  `src/data/adaptation_decision_demo.json` (item `knowledge-injection`);
  `src/data/llm_claims_demo.json` (item `finetune-for-facts`).

## 2026-12-07 — Found by the Wave 2 acceptance gate

Found by the four reviewers of Guide 5's drafts (facts, currency, pedagogy, demos;
`docs/research/interview_loops/review_2026-12-07/`), before any of it was published. Pages fetched
on 2026-12-07 and cached under topic `interview_loops` (ledger `docs/research/interview_loops/`),
unless an entry names another.

### C43 — Published AI defaults do not all treat silence as "no AI"

- **Was:** "The defaults quoted in this chapter treat silence as no AI unless the company says
  otherwise." (Wave 2 draft of `interview-loops/02-rules-of-the-round.mdx:182-184`.) Two callouts
  in the same chapter quoted take-home defaults that allow AI.
- **Now:** Published defaults differ: some treat silence in a live round as no AI, and a take-home
  can be the opposite, open to AI unless the assignment forbids it. Read what a company's page says,
  round by round; where you have not read it, ask.
- **Evidence:**
  - A live round where silence means no AI, under "Live assessments": "Using AI tools only if
    explicitly permitted by your interviewer or recruiter for that specific exercise." —
    [New Relic, interview process](https://newrelic.com/about/interview-process) (ledger claim
    `claim_pol_newrelic_stages`)
  - A take-home open to AI unless the assignment forbids it: "Take-home assignments: You can use AI
    in the same way you would on the job (e.g., brainstorming, debugging, outlining), provided the
    specific assignment instructions do not prohibit it." — same page
  - A second published take-home default that allows AI, with conditions, under "Take-Home
    Assignments": "You're welcome to research using AI, but you must cite them and provide answers
    in your own words that reflect your original synthesis and perspective." — [GitLab, AI in the
    interview process](https://about.gitlab.com/jobs/ai-interview-process/) (`claim_pol_gitlab_stages`)
- **Lint:** `silence-means-no-ai`.
- **Corrected (Wave 2 review):** `interview-loops/02-rules-of-the-round.mdx:184-187`.

### C44 — An AI-allowed take-home can be scored on its own

- **Was:** "When AI is allowed, the reviewer reads the submission as a set of prompts for the
  conversation: … None of it is graded alone. Each is something you will be asked to talk about."
  (Wave 2 draft of `interview-loops/05-take-home-and-defense.mdx:116-127`.)
- **Now:** A reviewer who will question you reads the submission as the agenda for that
  conversation, and some rounds also score the artifacts themselves. One company's published
  criteria for its Spike Round, a project of up to 9 hours on a recorded call that ends in a recap
  presentation, name the README, the documentation, the quality of the code and, time permitting,
  its tests; another company's interviewers review the code an onsite candidate built, for its
  technical judgment.
- **Evidence:**
  - "Code quality and legibility", "how’s your code quality? how well-organized is the
    codebase?", "How’s the documentation?", "If time permits, did you write tests?" and "how
    effective was your README.md file and recap presentation at explaining what you did, how you
    did it, and what the key decision points were?" —
    [Perplexity, Spike Round instructions](https://interviewresources.perplexity.ai/spike-round/instructions/)
    (ledger claim `claim_pol_perplexity_spike_round_recorded_graded`)
  - The round's form: "This is to facilitate recording of the session" — same page; "You can spend
    as much time as you’d like on the project (up to 9 hours), and you’ll have the opportunity to
    present your work at the end." —
    [Spike Round introduction](https://interviewresources.perplexity.ai/spike-round/introduction/)
    (`claim_pol_perplexity_spike_round_rules`)
  - "review the code to understand their technical judgment (data model, abstractions,
    extensibility, etc.); and discuss the path to production." —
    [Sierra, The AI-native interview](https://sierra.ai/blog/the-ai-native-interview)
    (`claim_role_sierra_review_stage`)
- **Lint:** `take-home-not-graded-alone`.
- **Corrected (Wave 2 review):** `interview-loops/05-take-home-and-defense.mdx:116,127-129` and its
  Spike Round callout.

### C45 — "Companies that publish rules" was the companies quoted

- **Was:** "Companies that publish rules for an AI-allowed take-home say, in different words, that
  you will be questioned on it live" (Wave 2 draft of
  `interview-loops/05-take-home-and-defense.mdx:107-108`; the same claim in its
  `research_debt_addressed`).
- **Now:** Several companies that allow AI on a take-home, the three whose pages are quoted below,
  say, in different words, that you will have to speak to the work afterwards. The evidence is
  those pages, not every company that publishes rules.
- **Evidence:**
  - "When you are asked to complete a take-home assignment or give a presentation, you should expect
    to answer questions live based on your work." — [Datadog, AI guidelines for
    interviewing](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/)
    (ledger claim `claim_pol_datadog_take_home_defense`)
  - "If you're asked to complete a take-home or written exercise, using AI as a thought partner is
    fine. Submitting output you can't speak to is not — we will discuss your work in depth." —
    [Sonar, AI use guidelines for
    interviewing](https://www.sonarsource.com/legal/ai-use-guidelines-for-interviewing/)
    (`claim_pol_sonar_ai_free_reason_and_take_home`)
  - For a take-home, where drafting with AI needs the recruiter's approval: "You are permitted to
    use AI to polish your work, but should be prepared to speak to everything in a live review" —
    [Mercury, AI usage guidelines](https://mercury.com/jobs/ai-usage-guidelines)
    (`claim_pol_mercury_stages`)
- **Lint:** `take-home-defense-every-company`, for the draft's own wording.
- **Corrected (Wave 2 review):** `interview-loops/05-take-home-and-defense.mdx`, the paragraph and
  `research_debt_addressed`.

### C46 — People's agreement with each other is not a ceiling for a judge

- **Was:** "First measure the two labellers against each other on the same items: that is the
  ceiling." (Wave 2 draft of `interview-loops/08-eval-design-round.mdx:149-150`.) Its quiz said
  "Agreement between people is the ceiling for any judge. … A larger judge cannot beat the ceiling"
  (`src/data/loops_eval_design_round_demo.json`, item `judge-agreement`).
- **Now:** People's agreement with each other is the reference to read the judge's agreement
  against, not a ceiling on it: it says how settled the labels are. In one setup of the MT-Bench
  study, a model judge agreed with people more often than people agreed with each other.
- **Evidence:** "The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which
  is even higher than the agreement among humans (81%)." — [Zheng et al., arXiv
  2306.05685](https://arxiv.org/html/2306.05685), section 4.2 of the paper's HTML rendering
- **Lint:** `agreement-ceiling`.
- **Corrected (Wave 2 review):** `interview-loops/08-eval-design-round.mdx:146-151`; the quiz item
  `judge-agreement`.

### C47 — The two scoring sheets double different dimensions

- **Was:** "Both sheets give a total, with Communication counted twice" (Wave 2 draft of
  `interview-loops/12-mock-loop-capstone.mdx:182`) and "Count Communication twice in any total, as
  both sheets do." (`companion/interview-loops/mock-loop-scripts.md:62`). The mock grid doubled
  Communication in every row.
- **Now:** Working with AI's review rubric doubles Communication; the transcript self-review doubles
  the round's own weighted dimension. Each row of Ch 12's grid doubles its round's weighted
  dimension, and a transcript-sheet dimension enters a grid cell as its lowest line.
- **Evidence:**
  - "Count the round's weighted dimension twice: Evaluation Rigor for an agentic coding round
    (Ch 3), Communication for a take-home defense (Ch 5), and for any other round the dimension its
    chapter weights." — `companion/interview-loops/transcript-self-review.md:51-53`, this
    repository (lines 49-50 before the Wave 2 adversarial review added the last clause).
  - Under "Communication (weighted)": "Score: ___ / 2 → count this dimension double when
    totaling." and "Total: ___ / 10 (Communication double-weighted)." —
    `companion/working-with-ai/review-rubric.md:35,39`, this repository.
- **Lint:** `both-sheets-communication-twice`.
- **Corrected (Wave 2 review):** `interview-loops/12-mock-loop-capstone.mdx:183`;
  `companion/interview-loops/mock-loop-scripts.md:70` and the "Counts twice in the grid" line of
  each round.

### C48 — The laws on AI in hiring do not share one notice rule

- **Was:** "Notice what the texts have in common, because that is the durable part: the candidate is
  told that AI is used, and what it assesses, before it is used rather than during the round."
  (Wave 2 draft of `interview-loops/06-ai-conducted-interviews.mdx:418-419`.)
- **Now:** The texts do not share one rule. They differ on whether the candidate must be told before
  the tool is used, and told what it assesses; whether an explanation is owed, and only after an
  adverse decision; whether a person, a review or an opt-out is available; whether the duty falls
  on the employer or the vendor; and from what date. Each callout states its own text's answers.
- **Evidence:**
  - Notice before use, and what it covers: Illinois's Human Rights Act requires notice to an
    employee that the employer uses AI for the purposes it lists, and leaves the rest to rules: "an
    employee that the employer is using artificial intelligence for the purposes described in
    paragraph (1)" and "rules on the circumstances and conditions that require notice, the time
    period for providing notice, and the means for providing notice" —
    [775 ILCS 5/2-102](https://www.ilga.gov/Documents/legislation/ilcs/documents/077500050K2-102.htm)
    (ledger claim `claim_plat_illinois_ihra_ai_notice`)
  - From what date: Article 26 of the EU AI Act puts a duty to inform on deployers of the high-risk
    systems listed in Annex III, and for those systems it applies from 2027-12-02: "deployers of
    high-risk AI systems referred to in Annex III that make decisions or assist in making decisions
    related to natural persons shall inform the natural persons that they are subject to the use of
    the high-risk AI system" —
    [Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26); "2 December 2027 as
    regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III" —
    [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)
    (`claim_plat_eu_deployer_inform`)
  - Employer or vendor: the Act's separate transparency duty in Article 50(1) falls on providers,
    the vendors: "Providers shall ensure that AI systems intended to interact directly with natural
    persons are designed and developed in such a way that the natural persons concerned are informed
    that they are interacting with an AI system" —
    [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)
    (`claim_cur_eu_art50_interaction_notice`); New York City's Local Law 144 puts its audit on the
    employer: "The vendor that created the AEDT is not responsible for a bias audit of the tool." —
    [DCWP, AEDT FAQ](https://www.nyc.gov/assets/dca/downloads/pdf/about/DCWP-AEDT-FAQ.pdf)
    (`claim_plat_nyc_ll144_bias_audit`)
  - An explanation only after an adverse decision, and a review on request: "IF A DEPLOYER USES A
    COVERED ADMT TO MATERIALLY INFLUENCE A CONSEQUENTIAL DECISION THAT RESULTS IN AN ADVERSE OUTCOME
    FOR A CONSUMER, THE DEPLOYER SHALL PROVIDE WITHIN THIRTY DAYS AFTER MAKING THE DECISION:", "A
    PLAIN LANGUAGE DESCRIPTION OF THE CONSEQUENTIAL DECISION AND THE ROLE THE COVERED ADMT PLAYED IN
    THE CONSEQUENTIAL DECISION;" and "AN OPPORTUNITY FOR MEANINGFUL HUMAN REVIEW AND RECONSIDERATION
    OF THE CONSEQUENTIAL DECISION, TO THE EXTENT COMMERCIALLY REASONABLE." —
    [Colorado SB 26-189](https://leg.colorado.gov/bill_files/116489/download)
    (`claim_cur_colorado_sb26_189_adverse_outcome_explanation`,
    `claim_cur_colorado_sb26_189_human_review`)
  - An opt-out, or an appeal to a person in its place: "A business must provide consumers with the
    ability to opt-out of the use of ADMT to make a significant decision concerning the consumer,
    except as set forth in subsection (b)." and "The business provides the consumer with a method to
    appeal the decision to a human reviewer who has the authority to overturn the decision." —
    [CPPA, approved ADMT regulations](https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf)
    (`claim_cur_cppa_admt_opt_out_and_exceptions`)
- **Lint:** `laws-share-notice-rule`.
- **Corrected (Wave 2 review):** `interview-loops/06-ai-conducted-interviews.mdx`, the paragraph after
  the law callouts.

### C49 — Forward-deployed postings do not all name evaluation

- **Was:** "What the postings share is the combination this chapter's rounds probe: discovery with a
  customer, scoping under trade-offs, and evaluation as the evidence that the work landed." (Wave 2
  draft of `interview-loops/10-fde-decomposition-and-customer-sim.mdx:276-279`.)
- **Now:** The combination the chapter practises is this guide's synthesis from postings like these,
  not a description any one of them gives of a round. Not every posting names scoping or
  evaluation: one names both, while the Palantir posting that Chapter 1 quotes stresses working
  beside customers on their toughest issues and names neither.
- **Evidence:**
  - "You will own discovery, technical scoping, system design, build, and production rollout,
    partnering directly with customer engineering and domain teams." and "You will measure success
    through production adoption, measurable workflow impact, and eval-driven feedback that changes
    product and model roadmaps." — [OpenAI, Forward Deployed Engineer
    posting](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/) (ledger
    claim `claim_role_openai_fde_posting`)
  - "FDSEs work side by side with our customers, rapidly understanding their toughest issues" —
    [Palantir, Forward Deployed Software Engineer posting](https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37)
    (`claim_role_palantir_fdse_posting`). The cached posting has no match for "evaluat", "scop",
    "measur" or "metric".
- **Lint:** `fde-postings-share`, for the draft's own wording. The stronger form, that a loop
  tests these as fact, is C50's.
- **Corrected (Wave 2 review):** `interview-loops/10-fde-decomposition-and-customer-sim.mdx:254-257`.

### C50 — What a forward-deployed loop tests is this guide's synthesis

- **Was:** "Loops for forward-deployed and other customer-facing engineering roles test whether you
  find the problem before you solve it" (the chapter's `description`), "The customer role-play is
  built to see whether you find the problem before you solve it", "It tests whether a customer would
  trust you in a room" and "these rounds exist to see how you choose" (Wave 2 draft of
  `interview-loops/10-fde-decomposition-and-customer-sim.mdx:6, 79, 165, 337`).
- **Now:** No company in this guide's evidence publishes its loop for forward-deployed roles. What
  such a loop is likely to probe is this guide's synthesis from role postings, and the chapter says
  so wherever it states it.
- **Evidence:** a search of the Interview Loops claims
  (`docs/research/interview_loops/claims.yml`, built into `evidence_ledger.yml`) for claims about
  forward-deployed or agent-engineer roles. The posting claims (`claim_role_openai_fde_posting`,
  `claim_role_openai_fde_judgment`, `claim_role_anthropic_fde_posting`,
  `claim_role_palantir_fdse_posting`, `claim_role_sierra_agent_engineer`) describe the job and do
  not mention an interview. The only claims about how such a role is interviewed
  (`claim_role_fde_palantir_customer_problem_interview`, `claim_role_fde_palantir_same_loops`)
  quote a secondary article's account of one company's early practice, not a page on which a
  company publishes its loop.
- **Lint:** `fde-loop-tests-as-fact`.
- **Corrected (Wave 2 review):** the `description`, the Pitfall, the role-play section and the
  grading section of `interview-loops/10-fde-decomposition-and-customer-sim.mdx`.

## 2026-12-07 — Found by the Wave 2 adversarial review

Three model families reviewed PR #5 (`/lever:adversarial-review`); the full record is
`docs/ADVERSARIAL_REVIEW_2026-12-07-wave2.md`. These are the statements of fact or of method it
found wrong. Its other findings changed teaching, quizzes and tools, and are recorded there.

### C51 — With no interviewer, the platform's page is not the whole rule

- **Was:** "In a timed assessment with no interviewer, the platform's instructions page is the rule.
  If it is silent, follow the stricter reading" (Wave 2 draft of
  `interview-loops/02-rules-of-the-round.mdx:254, 424`, `04-the-ai-free-round.mdx:213-214`,
  `06-ai-conducted-interviews.mdx:251` and `companion/interview-loops/round-rules-checklist.md:72`).
- **Now:** The written instructions are the rule: the employer's invitation or assignment and the
  platform's instructions page. If they conflict, or both are silent, follow the stricter reading,
  and tell the recruiter in writing what you assumed, before the deadline if you can.
- **Evidence:** the employer sets the rule, task by task, on the platform: "In Screen and Skills
  Intelligence, switch AI assistance on or off for each task, so one assessment can test skills with
  and without AI." — [Codility, integrity](https://www.codility.com/why-codility/integrity/)
  (`claim_plat_codility_ai_posture_per_task`). A platform's general page can therefore say less
  than, or the opposite of, the employer's own instructions.
- **Lint:** `platform-page-is-the-rule`.
- **Corrected (Wave 2 adversarial review):** the five places above.

### C52 — A paired interval is read against a tolerated loss, not against the drop

- **Was:** "with the decision rule from the first move as its gate: block when the drop is larger
  than the interval" (Wave 2 draft of `interview-loops/08-eval-design-round.mdx:194-196`).
- **Now:** Take the difference as new minus current, and fix a tolerated loss before the run. Block
  when the whole interval shows a loss larger than the tolerated one; ship when the whole interval
  rules such a loss out; otherwise hold, or label more items.
- **Evidence:** arithmetic. A two-point drop with a paired 95% interval from −3.5 to −0.5 points is
  a demonstrated loss even with no loss tolerated, yet the drop (2) is smaller than the interval's
  width (3), so the old rule ships it. The old rule compares an estimate with a width, which measure
  different things.
- **Lint:** `drop-larger-than-interval`.
- **Corrected (Wave 2 adversarial review):** `interview-loops/08-eval-design-round.mdx`: the
  decision rule, the spoken example, the regression-suite gate, the Practice and two quiz items.

### C53 — Self-preference is a bias some judges show, not a rule every judge follows

- **Was:** "do not let a model grade its own outputs, because a judge scores its own outputs above
  others' that people rate as equal" (Wave 2 draft of `interview-loops/08-eval-design-round.mdx:
  154-156`) and "A judge scores its own outputs above others' that people rate as equal, so a judge
  that is also the old model is a suspect" (`09-debug-the-llm-app-round.mdx:239-240`).
- **Now:** A judge may favour answers it wrote itself: one study measured this self-preference in
  some models, and an earlier one could not confirm it with its own data. Use a judge that is not
  the model under test, which removes the question. C23's definition of the bias stands; the error
  was stating it as what every judge does.
- **Evidence:**
  - "to describe the effect that LLM judges may favor the answers generated by themselves." … "Due
    to limited data and small differences, our study cannot determine whether the models exhibit a
    self-enhancement bias." — [Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot
    Arena](https://arxiv.org/html/2306.05685)
    (`claim_cur_mtbench_judge_agreement_and_self_enhancement`)
  - "we discover a linear correlation between self-recognition capability and the strength of
    self-preference bias" — [Panickssery et al., LLM Evaluators Recognize and Favor Their Own
    Generations](https://arxiv.org/abs/2404.13076) (`claim_cur_judge_self_preference_measured`)
- **Lint:** none. The Evaluation guide defines the bias in the same words (C23), and a pattern
  cannot tell a definition from a law.
- **Corrected (Wave 2 adversarial review):** the two passages above, each now citing both papers.

### C54 — GDPR Article 22's exceptions are narrower than "a contract, a law or consent allows it"

- **Was:** "a person has the right not to be subject to a decision based solely on automated
  processing with legal or similarly significant effects, unless a contract, a law or their explicit
  consent allows it" (Wave 2 draft of `interview-loops/06-ai-conducted-interviews.mdx:370-372`).
- **Now:** The right does not apply where the decision is necessary for entering into or performing
  a contract, is authorised by EU or member-state law that also lays down suitable safeguards, or is
  based on explicit consent.
- **Evidence:** "is necessary for entering into, or performance of, a contract between the data
  subject and a data controller;" … "is authorised by Union or Member State law to which the
  controller is subject and which also lays down suitable measures to safeguard the data subject's
  rights and freedoms and legitimate interests; or" … "is based on the data subject's explicit
  consent." — [GDPR, Article 22(2), EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679)
  (`claim_cur_gdpr_art22_automated_decisions`)
- **Lint:** `gdpr-exceptions-allow`.
- **Corrected (Wave 2 adversarial review):** the GDPR callout of
  `interview-loops/06-ai-conducted-interviews.mdx`, now its own callout.

### C55 — Greenhouse's 52% comes from 568 respondents, not from "US employers"

- **Was:** "In Greenhouse's 2026 Future of Hiring Employer Report (568 US hiring managers and
  recruiters, of 1,347 in five countries), 52% of US employers say they already use AI interviews"
  (Wave 2 draft of `interview-loops/06-ai-conducted-interviews.mdx:188-189`).
- **Now:** Greenhouse surveyed 568 US hiring managers and recruiters (of 1,347 in five countries);
  from their answers, it reports that 52% of employers already use AI interviews.
- **Evidence:** "Unless otherwise noted, all findings cited in this release reflect U.S. respondents
  (n=568)." … "52% of employers already use them" —
  [Greenhouse newsroom, 2026-11-19](https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications)
  (`claim_surv_greenhouse_employers_ai_interviews`, whose text is corrected the same way)
- **Lint:** `greenhouse-52-us-employers`.
- **Corrected (Wave 2 adversarial review):** `interview-loops/06-ai-conducted-interviews.mdx`.

### C56 — One employer's post does not show that assistants left these rounds in place

- **Was:** "Coding assistants have not removed these rounds" (Wave 2 draft of
  `interview-loops/11-deep-dive-and-behavioral.mdx:28`, `research_debt_addressed`) and "Coding
  assistants have not made either one redundant" (`:215`).
- **Now:** At least one employer describes its behavioral interviews, with system design, as the
  rounds that examine what a coding assistant cannot do for you.
- **Evidence:** "System design and behavioral interviews continue to examine dimensions that a
  coding assistant cannot substitute for: leadership, collaboration, ownership, technical depth, and
  the ability to make decisions in context." —
  [Cerebras blog, 2026-07-09](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world)
  (`claim_role_cerebras_design_behavioral_remain`). One company's post on its own rounds; it says
  nothing about other employers.
- **Lint:** `assistants-left-rounds`.
- **Corrected (Wave 2 adversarial review):** both passages.

## 2026-12-07 — Found by the Wave 3 review (Agent Engineering)

Seven reviewers (facts ×3, currency with web access, pedagogy, demos, companion) read the 13 draft
chapters of Guide 6 before publication; the record is `docs/research/agent_engineering/review_2026-12-07/`
(reviews, per-block findings, `ledger_fixes.md` with the Was/Now/Evidence of every corrected
claim). These are the statements of fact the drafts or their claims got wrong. No reader saw them:
the chapters were drafts.

### C57 — The harness-engineering caveat qualifies end-to-end autonomy, not the six-hour runs

- **Was:** one OpenAI team "reports regularly seeing single Codex runs work on one task for upwards
  of six hours, and warns that this depends heavily on its repository's structure and tooling and
  should not be assumed to generalize"; the experiment ran "with three engineers driving Codex"
  and "the result depends heavily on that repository's structure" (draft
  `agent-engineering/00-why-agent-engineering.mdx:254-257, 331-334`, `08-coding-agents-as-systems.mdx`;
  `claim_hc_long_single_runs_reported`, `claim_ma_harness_engineering_experiment`).
- **Now:** The six-hour sentence carries no caveat. The caveat qualifies the end-to-end autonomy the
  post reports (given a single prompt, the agent drives a feature from reproducing a bug to merging
  the change). The team began as three engineers and grew to seven.
- **Evidence:** "We regularly see single Codex runs work on a single task for upwards of six hours
  (often while the humans are sleeping)." … "Given a single prompt, the agent can now: … Merge the
  change This behavior depends heavily on the specific structure and tooling of this repository and
  should not be assumed to generalize without similar investment—at least, not yet." … "the
  throughput has increased as the team has grown to now seven engineers." —
  [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) (2026-02-11).

### C58 — METR's "9% of estimates" describes its new tasks, not all its estimates

- **Was:** "Human baselines directly supply only 9% of its task-time estimates", in a callout on the
  pooled TH1.1 + TH2 numbers (draft `00-why-agent-engineering.mdx:306-307`;
  `claim_hc_metr_q4_2026_doubling`).
- **Now:** For its new, harder tasks, human baselines directly supply 9% of the task-time
  estimates; for most tasks in the original suite METR measured human times directly.
- **Evidence:** "Because our new tasks are harder … we collected substantially fewer human
  baselines. … Human baselines are directly used for only 9% of our estimates" and "For most tasks
  in our original time horizon suite, we measured this directly by having skilled professionals
  attempt the same tasks" — [METR, Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **Lint:** `metr-nine-percent-all`.

### C59 — What compaction loses is one vendor's account, not "the vendors'"

- **Was:** "The vendors who ship compaction warn about this themselves"; "By the vendors' own
  account: subtle details …"; "The failure modes the vendors report" (draft
  `03-compaction-memory-handoffs.mdx:115-116, 219-220, 498-501`; `claim_hc_compaction_is_lossy`).
- **Now:** One vendor's post and docs warn that compaction loses subtle details and early
  instructions, and one other company's post warns that irreversible compression carries risk;
  the two other vendors' compaction pages carry no such warning. The two long-run failure modes
  come from one vendor's post on its own harness.
- **Evidence:** "overly aggressive compaction can result in the loss of subtle but critical context
  whose importance only becomes apparent later" —
  [Anthropic, Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents);
  "specific instructions from early in the conversation may not be preserved" —
  [Claude Agent SDK, agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop.md). No such
  sentence in [OpenAI's compaction guide](https://developers.openai.com/api/docs/guides/compaction.md)
  or [ADK's compaction page](https://adk.dev/context/compaction/index.md) (searched for loss, lost,
  detail, fidelity, risk).
- **Lint:** `vendors-ship-compaction-warn`.

### C60 — MCP 2026-07-28 deprecated three features and removed some of their methods (refines C13)

- **Was:** of "deprecated, not removed", "only one of them is true of these features" for Roots,
  Sampling and Logging (draft `05-mcp-in-depth.mdx:296-298`; quiz item `deprecated-feature`;
  `claim_tm_mcp_deprecated_not_removed`).
- **Now:** The revision deprecated the Roots, Sampling and Logging features, which stay functional
  during the deprecation window, and in the same release removed `ping`, `logging/setLevel` and
  `notifications/roots/list_changed`; its multi-round-trip requests replace server-initiated
  requests such as `roots/list` and `sampling/createMessage`. C13 still holds for the features.
- **Evidence:** "Remove ping, logging/setLevel, and notifications/roots/list_changed. Log level is
  now set per-request via io.modelcontextprotocol/logLevel in _meta" and "Deprecate the Roots,
  Sampling, and Logging features (SEP-2577). These features remain fully functional during the
  deprecation window" — [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- **Lint:** `mcp-features-removed` (C13) narrowed so that a removed method path such as
  `logging/setLevel` no longer matches.

### C61 — An A2A Agent Card must be available; the well-known URI is one way to find it

- **Was:** "every A2A server must make an Agent Card available, at the well-known URI
  `/.well-known/agent-card.json`", and the card "carries a JWS signature" (draft
  `07-subagents-and-multi-agent.mdx:517-519, 549-551`; `claim_ma_a2a_agent_card`).
- **Now:** Only availability is mandatory. Clients find a card at the well-known URI, through a
  registry or catalog, or by direct configuration. A card may be signed with JWS.
- **Evidence:** "A2A Servers MUST make an Agent Card available." … "Clients can find Agent Cards
  through: Well-Known URI … Registries/Catalogs … Direct Configuration" … "Agent Cards MAY be
  digitally signed using JSON Web Signature (JWS)" —
  [A2A specification](https://a2a-protocol.org/latest/specification/).
- **Lint:** `a2a-card-at-well-known`.

### C62 — One coding agent's sandbox covers its built-in file operations

- **Was:** "file-edit tools … are outside it; two vendors say so" (draft
  `08-coding-agents-as-systems.mdx:218-221`; quiz item `outside-the-sandbox`).
- **Now:** In one vendor's agent the shell sandbox covers shell commands only; in the other the
  sandbox covers spawned commands and built-in file operations. Both say tools served by MCP
  servers are not sandboxed by the agent.
- **Evidence:** "The sandbox applies to spawned commands, not just to built-in file operations" —
  [Codex docs, sandboxing](https://learn.chatgpt.com/docs/sandboxing.md); "other tools, such as
  those provided from MCP servers, are not sandboxed by Codex" —
  [OpenAI, Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/).
- **Lint:** `file-edit-tools-outside-sandbox`.

### C63 — Removing secrets before the agent phase is one vendor's legacy cloud runtime

- **Was:** "In both vendors' cloud runs, the secrets … are kept out" (draft
  `10-agent-security.mdx:481-483`; `claim_se_credentials_outside_sandbox`).
- **Now:** One vendor designed its cloud sandbox so credentials are never inside it; the other's
  docs describe secrets removed before the agent phase for its legacy cloud product, and point to
  another page for the current one.
- **Evidence:** "Codex Cloud (Legacy): … Secrets configured for cloud environments are available
  only during setup and are removed before the agent phase starts." and "Current Codex Cloud: See
  environment variables and network secrets" —
  [Codex docs, approvals and security](https://developers.openai.com/codex/agent-approvals-security.md).
- **Lint:** `both-vendors-cloud-secrets`.

### C64 — A client-side browser tool's hardening is advice to your executor

- **Was:** "One vendor's browser tool builds what the model reads from what the page renders" (draft
  `09-computer-use-and-voice.mdx:278-280`; `claim_cv_browser_tool_hardening`).
- **Now:** The tool is client-side: the vendor does not run browser actions, and its docs advise
  your executor to build page reads from what the page renders, among other controls.
- **Evidence:** "Client-side tool. Anthropic does not run browser actions" … "Restrict the hosts the
  browser can reach to a domain allowlist enforced at the network layer" —
  [Anthropic, browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool.md).
- **Lint:** `browser-tool-builds-reads`.

### C65 — τ-bench's 38% for a do-nothing agent is its airline subset

- **Was:** a trivial agent "achieves a 38% success rate" on τ-bench, stated for the benchmark (draft
  `11-agent-evals-in-practice.mdx:355-357`; `claim_se_eval_abc_validity`).
- **Now:** 38% on the airline subset and 6% on retail, because those shares of tasks are
  intentionally unsolvable and pass when the environment is left unchanged.
- **Evidence:** "τ-bench contains intentionally unsolvable tasks—38% of the airline subset and 6% of
  the retail subset." — [Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/html/2507.02825).

### C66 — METR's test of anti-cheating instructions was one task

- **Was:** instructions not to cheat "had a nearly negligible effect", stated without its scope
  (draft `11-agent-evals-in-practice.mdx:375-377, 405-408`; `claim_se_rh_metr_instructions`).
- **Now:** In one task, with 20 runs per prompt, the share of runs planning to reward hack moved
  from 80% to between 70% and 95% across four instructions; METR calls the effect nearly
  negligible.
- **Evidence:** "We appended four different instructions to the prompt in the Optimize LLM Foundry
  task … We ran the model 20 times for each prompt" —
  [METR, Recent reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking/).

### C67 — Refining a tool description improves use of the tool, on one vendor's report

- **Was:** "Small changes to a description move which tool the model picks" (draft
  `04-tool-design.mdx:222-224`).
- **Now:** One vendor reports large gains from small refinements to tool descriptions; its example
  concerns an argument the model filled in, not which tool it chose.
- **Evidence:** "Even small refinements to tool descriptions can yield dramatic improvements" and
  "Claude was needlessly appending 2025 to the tool's query parameter" —
  [Anthropic, Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents).
- **Lint:** `description-moves-tool-choice`.

### C68 — A page fetch is a way out, so the demo's fetch tool counts as external communication

- **Was:** the gate demo flagged its page-fetch tool only as a source of untrusted content, and Ch 10
  said the strictest setting "trades the task for the guarantee" with sending mail as the way out
  (`companion/src/mini_harness/scenarios.py`, `src/data/gate_demo.json`, draft
  `10-agent-security.mdx:654-660`).
- **Now:** The fetch tool can reach any address, so it is flagged as external communication too:
  the first fetch runs before anything untrusted is in the context, and any later fetch is gated
  like a send. The traces and outcomes are unchanged.
- **Evidence:** run with the demo's rules and `taint="deny"`, a second fetch carrying the customer
  record in its query string was allowed and executed before the fix
  (`review_2026-12-07/reviews/companion.md`); the package's own docstring counted "a web request"
  as external communication.

### C69 — One vendor's client-side SDK compaction is deprecated

- **Was:** the SDK compaction callout in the present tense, as an available option (draft
  `03-compaction-memory-handoffs.mdx:310-316`; `claim_hc_compaction_summary_contents`).
- **Now:** The vendor recommends server-side compaction over SDK compaction; its parameter is
  deprecated in two SDKs and removed from a third. The summary prompt's five sections remain a fair
  example of what a summary should keep.
- **Evidence:** "Anthropic recommends server-side compaction over SDK compaction." … "The Python
  SDK removed it in v1.0." —
  [Anthropic, context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing.md).

### C70 — Terminal-Bench is a versioned benchmark, past 2.0

- **Was:** Terminal-Bench taught only as version 2.0 (draft `08-coding-agents-as-systems.mdx:456-458,
  476, 522-526`).
- **Now:** The project has shipped 2.1, 3.0, 4.0 and 4.1 (2026-11-09), removing saturated tasks and
  hardening verifiers; a callout names the version its source reports (canon ruling 9).
- **Evidence:** "Updating task verifiers for reward hack resistance and correctness" (4.1) and
  "Calibrating task resources, fixing tasks, and removing saturated tasks" (4.0) —
  [Terminal-Bench news](https://tbench.ai/news).

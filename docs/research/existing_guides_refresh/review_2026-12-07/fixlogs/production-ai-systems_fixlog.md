# Review-fix log — production-ai-systems (2026-12-07)

Findings file: 6 must-fix, 49 should-fix, 40 nit. Of the 55 must-fix and should-fix findings:
**45 fixed, 0 declined, 9 already fixed, 1 integrator.** Two of the fixed ones also need an
integrator step (marked "+ integrator"). Every edit is in `src/content/production-ai-systems/`,
the eight authored demos, or these staging files.

## 1. Must-fix and should-fix, in findings order

- src/content/production-ai-systems/02-latency-anatomy.mdx:184-185 (math, must-fix) — fixed: the launch sentence now says that at about 1 req/s most requests start at once but random arrivals still queue, so p99 is about 1.9 s (island, 1 qps, 2 slots: `"p99": 1909`), more than twice the service time. A 1-hour run of `simulate_queue` (seed 11) gives p99 1,803 ms. The display formula now sits on its own lines.
- src/content/production-ai-systems/02-latency-anatomy.mdx:77 (and 00-why-production-ai-systems.mdx:158) (math, must-fix) — fixed: Ch 2 now reads "p99 latency goes from under 2 seconds to over a minute, far past the 2-second SLA" (island default `"p99": 78004`). Ch 0 Practice item 2 now reads "p99 latency blows through the SLA every day between 9 and 10 a.m."
- src/content/production-ai-systems/04-cost-engineering.mdx:131-134 (facts, must-fix) — already fixed (C36 price callout).
- src/content/production-ai-systems/04-cost-engineering.mdx:131-133 (currency, must-fix) — already fixed (C36 price callout).
- src/content/production-ai-systems/10-self-host-vs-api.mdx:114 (pedagogy, must-fix) — fixed: added a worked example before "Two things the formula makes obvious", in a `<DatedCallout reminder="source">` (href Anthropic pricing.md, with OpenAI pricing.md linked in the body). It uses Chapter 4's per-query rates (\$0.02 and \$0.00025), 20,000 queries a day and an illustrative \$3,000 GPU. Frontier tier: crossover 5,000/day, \$12,000 API vs \$3,000 self-hosted. Low-cost tier: crossover 400,000/day, \$150 API, a twentieth of the GPU. This answers the opener's Predict and works PAS-10.1 (calculate) once. `DatedCallout` is now imported.
- src/content/production-ai-systems/12-interview-craft-transfer.mdx:201 (pedagogy, must-fix) — fixed: the heading is now `## Stretch: the question that started the guide`. The section adds a stretch problem (give the three-clause answer for the voice assistant and note which clause changes) and ends with "Next: the **Working with AI** guide (Part 4) …".
- src/content/production-ai-systems/04-cost-engineering.mdx:280 (math, should-fix) — already fixed (integrator rewrote the comparison to "at equal cost"). I checked it against `cascade_demo.json`: every miscalibrated point is matched or beaten by a calibrated point that costs no more.
- src/content/production-ai-systems/04-cost-engineering.mdx:174 (math, should-fix) — already fixed ("about 31% of frontier-only … never more than 1/(1 − f)").
- src/content/production-ai-systems/04-cost-engineering.mdx:165-172 (math, should-fix) — already fixed (`small_answers_first`; the prose says an escalated query pays for both).
- src/content/production-ai-systems/00-why-production-ai-systems.mdx:74 (math, should-fix) — fixed: "a promo **6×'d traffic**". The serve-stage line now reads "under 6× load".
- src/content/production-ai-systems/00-why-production-ai-systems.mdx:70 vs 07-drift-and-decay.mdx:73 (math, should-fix) — fixed: both metrics are named. Ch 0: "a golden set on which it scored 0.92 answer accuracy". Ch 7, at :73 and :80: "~0.78 groundedness" (the drift demo's `ylabel` is "groundedness (judge score)").
- src/content/production-ai-systems/06-evaluating-in-production.mdx:76, :139, :185 and src/data/eval_in_prod_demo.json:20 (math, should-fix) — fixed. :141 now separates the cases: unpaired (two-sample) bootstrap across weeks; paired only when both versions are scored on the same items. The Practice gate says the same. The demo's correct answer reads "the confidence interval of the difference (two independent weekly samples)". + integrator: the companion docstring (§3).
- src/data/eval_in_prod_demo.json:20 and 06-evaluating-in-production.mdx:80-81, :124 (math, should-fix) — fixed: the scenario now uses 100 sampled queries a week, so 0.94 and 0.91 are possible values. A 20,000-resample unpaired bootstrap of 94/100 vs 91/100 gives [−0.10, +0.04], so the Pitfall says "about ±7 points". The displayed `regression_gate` docstring now reads "A small drop on a small sample usually straddles zero".
- src/content/production-ai-systems/02-latency-anatomy.mdx:232 (math, should-fix) — fixed: "at least **8 slots** just to keep the queue from growing without bound — and at 8 slots you run at 90% utilization, where random bursts still push the tail past a 2 s SLA. Size for headroom (say ~70% utilization): 7.2 ÷ 0.7 ≈ 10.3, so 10–11 slots". Checked with `simulate_queue`, 12 qps, 600 ms, 600 s, seeds 11–15. p99 at 8 slots: 2,065 / 1,349 / 2,109 / 2,326 / 2,189 ms. At 10 slots: 896–988 ms.
- src/content/production-ai-systems/10-self-host-vs-api.mdx (island) / scripts/build_demo_data.py:1342 (math, should-fix) — integrator: the \$6,000 / frontier / 10K cell is a tie that is reported as `"cheaper": "api"`.
- src/data/break_even_demo.json defaults vs 10-self-host-vs-api.mdx:121-128 (demos, should-fix) — fixed in the prose: the island paragraph now names the defaults. It says the frontier-tier comparison assumes the self-hosted model does the job as well as the frontier model, and that for an open model the like-for-like rate is its hosted price. + integrator: the same sentence belongs in the computed demo's `note` (§3).
- src/data/eval_in_prod_demo.json:19-30 (demos, should-fix) — fixed (see the two math rows above). The explanation now names the unpaired test across weeks and the paired test for the same items.
- src/data/guardrails_demo.json:3, :6-16 (demos, should-fix) — fixed. The note reads "the guardrail that best limits it". The correct answer adds "keep anything secret out of the system prompt" and "these lower the odds, they don't make it zero". The explanation drops "usually wins" ("an arms race you cannot win by wording alone").
- src/content/production-ai-systems/04-cost-engineering.mdx:136-137 (facts, should-fix) — already fixed (callout reads "on those two OpenAI models"). The claim narrowing is the integrator's (§3).
- src/content/production-ai-systems/04-cost-engineering.mdx:174 (facts, should-fix) — already fixed (same sentence as the math row above).
- src/content/production-ai-systems/04-cost-engineering.mdx:147-149 (facts, should-fix) — already fixed ("it can cut the bill a long way — but never by more than 1/(1 − f)").
- src/content/production-ai-systems/04-cost-engineering.mdx:150-152 (facts, should-fix) — fixed: "a prompt prefix written to the provider's cache … is billed at the cache-read rate … when a later request repeats it. Whether a prefix gets cached depends on the API — it is opt-in on some, and only a prefix above a minimum length qualifies". Staged claim_pas_prompt_cache_conditions. Both prompt-caching pages are added to `sources:`.
- src/content/production-ai-systems/04-cost-engineering.mdx:280 (facts, should-fix) — already fixed (same as the math row).
- src/content/production-ai-systems/10-self-host-vs-api.mdx:179-180 (facts, should-fix) — fixed: "notice how far switching the API tier moves the crossover, and how rarely the two bills are close". The 80× ratio stays out of durable prose (C4).
- src/content/production-ai-systems/03-throughput-levers.mdx:135-137 (facts, should-fix) — fixed: appended "— a comparison between two models that differ in more than their attention".
- src/content/production-ai-systems/07-drift-and-decay.mdx:129-131 (facts, should-fix) — fixed: the "fattening tail" clause is cut. The test now "detects one window's scores sitting systematically above or below the other's". Checked with the companion's `mann_whitney_u`, 500 trials of 200 vs 200, α = 0.05. For a symmetric fattening tail with the same median (20% of the recent window from a 5× wider normal) it rejects 3.2% of the time, which is the false-alarm rate. For a 0.02 location shift it rejects 97.6% of the time.
- src/content/production-ai-systems/08-guardrails.mdx:132 (facts, should-fix) — fixed: "Some designs go further and keep untrusted text out of the control flow altogether".
- src/content/production-ai-systems/12-interview-craft-transfer.mdx:87-90 (also :98, :101, :105) (facts, should-fix) — fixed: the labels are unquoted, "often" is now "can be", and each "Counters …" bullet reads "Counters the read that you …".
- src/content/production-ai-systems/10-self-host-vs-api.mdx:126-128 (facts, should-fix) — fixed: "The like-for-like comparison is self-host-an-open-model vs call-that-same-open-model."
- src/content/production-ai-systems/10-self-host-vs-api.mdx:161 (facts, should-fix) — fixed: "The decision need not be all-or-nothing: a **hybrid** can take the best of each". That also removes "rarely".
- src/content/production-ai-systems/10-self-host-vs-api.mdx:226, :230 (facts, should-fix) — fixed: "API first fits: …"; "the hybrid (private core, API edges) fits this segment".
- src/content/production-ai-systems/11-system-design-capstone.mdx:79 (facts, should-fix) — fixed: "The failure to avoid is solving before you know what you're solving for".
- src/data/production_myths_demo.json:35, :40 (facts, should-fix) — fixed: "A user who gets a bad answer can stop trusting the feature without reporting it, and …" (candidate and correct).
- src/content/production-ai-systems/08-guardrails.mdx:112-118 (frontmatter :12-13) (currency, should-fix) — fixed: I read and cached the 2026 list, LLM01:2026 and LLM09:2026. The callout now cites the 2026 edition: LLM01:2026, the indirect-injection scope ("a web page, a document or a retrieved RAG passage"), "no reliable prevention mechanism exists today", and LLM09:2026. It names the 2025 numbers (LLM01:2025, LLM08:2025) as the prior edition. The href is the LLM01:2026 page, and the three 2026 pages are added to `sources:`. Staged: claim_pas_owasp_2026_list, claim_pas_owasp_llm01_2026, claim_pas_owasp_llm09_2026.
- src/content/production-ai-systems/02-latency-anatomy.mdx:16, 04-cost-engineering.mdx:16, 10-self-host-vs-api.mdx:17 (currency, should-fix) — fixed: in all three `sources:` lists the legacy extended-thinking.md row is replaced by thinking.md. Staged claim_pas_thinking_billed_as_output (thinking.md plus OpenAI reasoning) and claim_pas_thinking_before_answer (thinking.md). + integrator: re-point the two claims.yml claims that still cite extended-thinking.md (§3).
- src/content/production-ai-systems/04-cost-engineering.mdx:72 (pedagogy, should-fix) — fixed: bullet 1 is restored to the per-query decomposition, and a fourth bullet ("What an **agent task** costs — …") mirrors PAS-4.4.
- src/content/production-ai-systems/03-throughput-levers.mdx:80 (pedagogy, should-fix) — fixed: the opener reads "with the server reserving a 4,096-token context for each request, you try to raise the batch from 8 to 16". The Predict reads "at 4,096 tokens of context, batch 8 fits and batch 16 OOMs". The "opening wall" sentence reads "with 4,096 tokens reserved per request".
- src/content/production-ai-systems/03-throughput-levers.mdx:205 (pedagogy, should-fix) — fixed: the throughline names a fourth limit, "when requests share a prefix, repeated prefill". The cost list adds "a prefix cache holds memory that pays off only when the prefix really repeats".
- src/content/production-ai-systems/03-throughput-levers.mdx:72 (pedagogy, should-fix) — fixed: the bullet adds "and how grouped-query attention cheapens it".
- src/content/production-ai-systems/03-throughput-levers.mdx:210 (pedagogy, should-fix) — fixed: "Your bot serves the 8B shape above … at about 2,048 tokens of context per request … triple the context per request". This also applies the "triple the context length" nit.
- src/content/production-ai-systems/03-throughput-levers.mdx:136 (pedagogy, should-fix) — fixed: "The DeepSeek-V2 paper, which introduced it, reports a KV cache 93.3% smaller than DeepSeek 67B's". Each line carries a `names-ok` reason. It matches claim_mla_kv_reduction's text and excerpts.
- src/content/production-ai-systems/08-guardrails.mdx:43 (pedagogy, should-fix) — fixed. The LOS PAS-8.1 statement now ends "isolating untrusted content, screening inputs, and keeping untrusted text out of the control flow, not a hardened system prompt" (id and anchor unchanged). The graded bullet adds "keep untrusted text out of the control flow". The Practice input-gate bullet adds "take the plan from the user's request only, so retrieved text can fill in values but never choose the next tool call".
- src/content/production-ai-systems/10-self-host-vs-api.mdx:121 (pedagogy, should-fix) — fixed: "**The crossover rises with the GPU bill and falls as the API price rises.**" The graded bullet reads "scales with the GPU bill and inversely with the API price".
- src/content/production-ai-systems/10-self-host-vs-api.mdx:178 (pedagogy, should-fix) — fixed: "The island opens on that illustrative \$3,000-a-month GPU against the frontier-tier rate at 10,000 queries a day. **Predict** … then switch the API to the low-cost tier …". The tier names match the island's `api_rate_labels`.
- src/content/production-ai-systems/00-why-production-ai-systems.mdx:81 (pedagogy, should-fix) — fixed: the reveal now says only the latency breach is visible to infra telemetry, and only if something alerts on p99 rather than the mean, which is why it crossed quietly. It also answers the "how many days later" half: without quality measurement the other two reach you from users, days or weeks later, if at all.
- src/content/production-ai-systems/07-drift-and-decay.mdx:150 (pedagogy, should-fix) — fixed: :153 now reads "the stale index began as a data change nobody gated (Chapter 1) and, once it shipped, decayed like drift — caught only by rolling detection". :71 reads "No code deploy caused it", and :167 "(the ungated corpus reorg)".
- src/content/production-ai-systems/06-evaluating-in-production.mdx:221 (pedagogy, should-fix) — fixed: "But Chapter 0's fourth practice incident had no single change behind it: answer quality slid for a month as the query mix drifted and the corpus aged". The heading is now "… but some decay has none".
- src/content/production-ai-systems/01-deploying-ai-safely.mdx:177 (pedagogy, should-fix) — fixed: the golden set is now "the one you built in the LLM App Engineering guide (Chapter 3) and keep frozen and versioned as the Evaluation guide's Chapter 5 teaches". Both cross-references were checked by grep (`llm-app-engineering/03:69,225`, `evaluation/05:149`).
- src/content/production-ai-systems/00-why-production-ai-systems.mdx:74 (pedagogy, should-fix) — fixed (6×, at :74 and in the serve-stage line).
- src/content/production-ai-systems/00-why-production-ai-systems.mdx:183 (pedagogy, should-fix) — fixed: "**Technical Correctness** — this chapter's weighted dimension: …".
- src/content/production-ai-systems/11-system-design-capstone.mdx:204 (pedagogy, should-fix) — fixed: "the Working with AI guide's habit carries over unchanged: state the contract and its tests before you prompt (its Chapter 3), and say how you'd evaluate the result". Working with AI Ch 3's LOS reads "preregister a usable contract before prompting".
- src/content/production-ai-systems/12-interview-craft-transfer.mdx:198 (pedagogy, should-fix) — fixed: "narrate the contract and tests you'd hold the code to (the Working with AI guide, Chapter 3) and how you'd evaluate it — the same three signals, now demonstrated in code".
- src/content/production-ai-systems/10-self-host-vs-api.mdx:67 (pedagogy, should-fix) — fixed: the prerequisites now read "Chapter 4's per-query cost arithmetic. The break-even formula is derived below; it first appears in the LLM App Engineering guide, Chapter 7." (`llm-app-engineering/07:180-181`).
- src/content/production-ai-systems/04-cost-engineering.mdx:152 (pedagogy, should-fix) — fixed: "… what falls is their price — and, because the provider resumes from the cached prefix instead of reprocessing it, time to first token falls with it (Chapter 3's prefix caching is the self-hosted form of the same idea)". This rests on claim_lae_prompt_cache_latency. + integrator: add ch04 to its `chapters:` (§3).
- src/content/production-ai-systems/02-latency-anatomy.mdx:180 (render, should-fix) — fixed: each `$$` is on its own line.

**Nits applied** (each one line, and I agreed with each). Ch 2: 10–11 slots; "say ~70%"; "if prompts are long". Ch 3: "not the compute"; the interview clause cut; the 4,096-token reservation. Ch 4: "what you can save is set by the gap"; "some of the savings, and the quality loss lands on exactly the hard queries"; the full `cost_breakdown_usd` name and "Anthropic's top-tier rates"; why the cascade outscores frontier-only; "can be the whole cost program"; Ch 5 as the observe stage. Ch 5: "as Chapter 2's arithmetic predicted". Ch 6: "When eval-in-prod scores with an LLM judge"; the demo's `eval-everything` answer split into two sentences; `uniform-sampling` "without slicing the results by segment". Ch 8: spotlighting named (Hines et al., 2024); "behavior", "defense"; the agents chapter fully named; "can be a separate, owned classifier". Ch 10: "customize"; "has grown to 20,000"; "can be small"; "levers" for "sliders". Ch 12: "A painful", "shows you have run one", "A useful drill", "Three clauses … block of chapters". Ch 0: "Serve gets three chapters …". Ch 1: "… flag and fallback". Demos: the asterisks are removed from deploy_rollout, throughput_levers, guardrails, incident and capstone_production; throughput "which pairs well with paged KV memory".

**Other changes:**
- `04-cost-engineering.mdx:191` said "with tiers 80× apart". It was the integrator's text, and it put a tier ratio in durable prose (C4). It now reads "at the tier prices in the callout above".
- The Ch 4 nit on "whether or not the API returns the reasoning" is now backed by staged claim_pas_thinking_billed_as_output, which covers Anthropic and OpenAI. The text is unchanged.

## 2. Blind-check passages changed

- **B18** (throughput-levers, the 8B KV-cache numbers). The bullets that carry the numbers changed around them: the MLA sentence now names DeepSeek-V2 / DeepSeek 67B and adds its caveat, and the "opening wall" sentence adds "with 4,096 tokens reserved per request". The Practice prompt now states its 2,048-token baseline. No number changed.
- Not changed:
  - B04: I edited the sentence before the price callout, not the callout.
  - B16: Orca and PagedAttention are untouched.
  - B17: the decode passage is untouched.

## 3. Requests for the integrator

**Staging headers.** My staging files would not pass `build_ledger.py --check` with the headers they were given.
- The claims file needed `schema_version: 1` and `topic: existing_guides_refresh`. It had `schema_version: 3` and no topic.
- The cache manifest needed `cache_root: ~/Claude/research_cache`. Without it the check fails with "manifests disagree on cache_root".
- I fixed both in my files. The other guides' staging files have the same headers.

**`claims.yml`**
- `claim_lae_prompt_cache_latency`: add `production-ai-systems/04-cost-engineering` to `chapters:`. Ch 4 now states the time-to-first-token effect, and both of the claim's URLs are in its `sources:`.
- `claim_reasoning_billed_as_output`:
  - Replace the `extended-thinking.md` excerpt with the thinking.md one: "the tokens Claude spends reasoning are billed as output tokens, even when the thinking text isn’t returned to you" (staged in claim_pas_thinking_billed_as_output).
  - Narrow "whether or not the API returns them" to Anthropic and OpenAI. The Google excerpt does not say it.
  - Or drop ch04 and ch10 from its `chapters:`; the staged claim covers them.
  - Ch02, ch04 and ch10 no longer list extended-thinking.md in `sources:`.
- `claim_pas_reasoning_before_answer`: replace the `extended-thinking.md` excerpt with thinking.md's "That up-front thinking arrives in `thinking` content blocks ahead of the response" (staged in claim_pas_thinking_before_answer). extended-thinking.md now opens "Extended thinking is a legacy feature" (main cache, occurrence 1).
- `claim_prompt_cache_pricing`: its only OpenAI excerpt is the gpt-6.2-astra row (5%). Add the gpt-6-luna row for the 10% end, as the review asked.
- `claim_pas_owasp_llm01`, `claim_pas_owasp_llm08`: keep ch08. The callout still names LLM01:2025 and LLM08:2025 as the prior edition and links both.

**Computed demo, component, companion**
- `scripts/build_demo_data.py:1342` and `BreakEvenExplorer.tsx` (finding: island tie). At \$6,000, frontier tier, 10K/day the crossover is exactly 10,000, and both bills are \$6,000. Today it reports `"cheaper": "api"`. Emit `"tie"` when `abs(vol − crossover) < 1`, and print "a tie — the bills are equal; the non-cost factors decide".
- `break_even_demo.json` `note` (computed): add "the frontier-tier comparison assumes your self-hosted model does the job as well as the frontier model; the like-for-like rate is the hosted price of the open model you'd run". Optional:
  - a 20,000/day volume lever, to match the Ch 10 opener and its new worked example;
  - a hosted-open-model rate, once a ledgered price exists.
- `companion/src/mini_prod/monitor.py:47-50` (`regression_gate` docstring).
  - "A 2-point drop on 40 samples usually straddles zero" is a value that cannot occur: a paired difference on 40 items moves in steps of 0.025.
  - The chapter's displayed copy now reads "A small drop on a small sample usually straddles zero"; mirror it.
  - Consider an unpaired two-sample bootstrap helper in `mini_eval.confidence` for week-over-week comparisons. Ch 6 now describes one.
- `companion/src/mini_prod/cascade.py:13`: "all of the savings, none of the quality". Ch 4 now says "some of the savings, and the quality loss lands on exactly the hard queries" (the demo's miscalibrated cascade costs 2.3× the calibrated one at lower accuracy).

**`CORRECTIONS.md` (proposed entries)**

1. **Below capacity is not "no queue".**
   - **Was:**
     - "At launch traffic (well under that) every request is served immediately and p99 ≈ the service time." (`02-latency-anatomy.mdx:187-188`)
     - "Yet every morning between 9 and 10, p99 latency triples and blows through the 2-second SLA" (`02:77`)
     - "p99 latency triples every day between 9 and 10 a.m." (`00:161`)
     - "you need at least **8 slots** to keep the queue from forming" (`02:235`)
   - **Now:**
     - Random arrivals queue below capacity too: at about 1 req/s on 2 slots with an 812 ms service, p99 is about 1.9 s.
     - At the promo's 6 req/s, p99 goes past a minute.
     - 8 slots for 7.2 concurrent requests only stops unbounded growth; at 90% utilization the tail still breaks a 2 s SLA.
   - **Evidence:** `src/data/latency_demo.json`, the 1 qps / 2 slots / 200-token cell `"p99": 1909` and the 6 qps / 2 slots / 200-token cell `"p99": 78004`. Also `mini_prod.simulate_queue` at 12 qps, 600 ms, 8 slots, seeds 11–15: p99 2,065 / 1,349 / 2,109 / 2,326 / 2,189 ms.
   - **Corrected:** `02-latency-anatomy.mdx:77-78,189-192,237-241`; `00-why-production-ai-systems.mdx:164`.
2. **A rank-sum test does not detect a symmetric fattening tail.**
   - **Was:** "so it detects a distribution shift — including a fattening tail that leaves the mean unmoved — without assuming a shape" (`07-drift-and-decay.mdx:131-133`).
   - **Now:** Mann–Whitney detects one sample's values sitting systematically above or below the other's. A symmetric widening of the tail leaves that balance near one half, so the test has little power against it.
   - **Evidence:**
     - The companion's own docstring: "asks if one side's ranks are systematically higher" (`07-drift-and-decay.mdx:122`, displayed code).
     - A simulation with `mini_prod.drift.mann_whitney_u`, 500 trials of 200 vs 200: rejection 3.2% for a same-median fattening tail and 97.6% for a 0.02 location shift.
     - No page is cached. If the entry needs a quoted primary source, cache one first.
   - **Corrected:** `07-drift-and-decay.mdx:131-133`.
3. **A week-over-week change is not a paired comparison.**
   - **Was:**
     - "gate on whether the paired difference's confidence interval excludes zero", for "0.94 last week to 0.91 this week, measured on 40 sampled queries each" (`src/data/eval_in_prod_demo.json:20`)
     - "compute the bootstrap CI on the paired difference vs the prior baseline" (`06-evaluating-in-production.mdx:188`)
   - **Now:**
     - Two weeks' samples are independent, so use an unpaired, two-sample interval.
     - The paired interval is for two versions scored on the same items.
     - On 40 items an accuracy moves in steps of 0.025, so the scenario uses 100 a week.
   - **Evidence:** "Bootstrap CI on the difference metric(B) − metric(A), paired by example." and "Both models are scored on the *same* resampled examples each round" (`companion/src/mini_eval/confidence.py:83-86`).
   - **Corrected:** `06-evaluating-in-production.mdx:80-88,135-136,142-151,194-196`; `src/data/eval_in_prod_demo.json:19-30`.

**`known_false.tsv` (proposed rows).** I grepped each pattern over `src/content`, `src/data` and `companion`, and none matches the current text.

| id | pattern | fixture | source | note |
|---|---|---|---|---|
| `launch-p99-service-time` | `served immediately and p99` | At launch traffic (well under that) every request is served immediately and p99 ≈ the service time. | https://github.com/brandon-behring/guides-ai-engineering/blob/main/src/data/latency_demo.json | Entry 1. Random arrivals queue below capacity. |
| `p99-triples-promo` | `p99 (latency )?triples` | every morning between 9 and 10, p99 latency triples and blows through the 2-second SLA | same | Entry 1. Over capacity, the wait is unbounded. |
| `queue-from-forming` | `keep the queue from forming` | you need at least **8 slots** to keep the queue from forming | same | Entry 1. 90% utilization still queues. |
| `mw-fattening-tail` | `fattening tail that leaves the mean` | including a fattening tail that leaves the mean unmoved | https://github.com/brandon-behring/guides-ai-engineering/blob/main/companion/src/mini_prod/drift.py | Entry 2. |

There is no row for entry 3: "paired difference" is correct for same-item comparisons.

**`dated_names.tsv`:** no new rows. DeepSeek and OWASP are already listed; the two DeepSeek lines carry `names-ok`.

## 4. Staged claims and cached URLs

Staged (`staging/production-ai-systems_claims.yml`; `build_ledger.py --check` reports "6 claims, 13 evidence entries, 13 anchored links", exit 0):

- `claim_pas_thinking_billed_as_output`: thinking.md and the OpenAI reasoning guide. Chapters 04, 10.
- `claim_pas_thinking_before_answer`: thinking.md. Chapter 02.
- `claim_pas_prompt_cache_conditions`: Anthropic prompt-caching.md (opt-in, minimum length) and OpenAI prompt-caching.md (minimum length). Chapter 04.
- `claim_pas_owasp_2026_list`, `claim_pas_owasp_llm01_2026`, `claim_pas_owasp_llm09_2026`: chapter 08.

Cached on 2026-12-07 (`staging/production-ai-systems_cache_manifest.yml`):

- https://platform.claude.com/docs/en/build-with-claude/thinking.md (extraction ok)
- https://genai.owasp.org/top-10-for-llm-applications-2026/ (stub capture; the text is present; datePublished 2026-10-27 in the page metadata)
- https://genai.owasp.org/llm2026/llm012026-prompt-injection/ (stub capture; the text is present)
- https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/ (stub capture; the text is present)

The other excerpts come from captures already in the main `cache_manifest.yml`: prompt-caching.md for both vendors, and the OpenAI reasoning guide.

`check_chapter_sources.py --guide production-ai-systems` reports 9 citations "in no ledger". All of them are the four staged URLs above: thinking.md in ch02, ch04 and ch10, and the three OWASP 2026 pages in ch08's `sources:` and callout. They clear once staging merges.

## 5. Checks (run after the last edit)

| check | result |
|---|---|
| `node scripts/research/check_mdx.mjs src/content/production-ai-systems/*.mdx` | 13/13 compiled, exit 0 |
| `python3 scripts/freshness/known_false.py` | 0 matches of 51 phrases, exit 0 |
| `python3 scripts/check_dated_names.py` | 0 hits of 48 names, exit 0 |
| `python3 scripts/research/check_chapter_sources.py --guide production-ai-systems` | 9 outside the ledger, all staged (§4), exit 1 until the merge |
| `build_ledger.py … --check staging/production-ai-systems_claims.yml …` | 6 claims, 13 evidence entries, 13 anchored links, exit 0 |
| Every authored demo: `correct` ∈ `candidates`, valid JSON | 8/8 files pass |
| `npm run build` | not run (brief) |

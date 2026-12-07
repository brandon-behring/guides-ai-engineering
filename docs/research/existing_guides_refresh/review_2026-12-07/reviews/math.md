# Wave 1 acceptance gate — math and arithmetic review

Branch `wave1/correct-and-cite`. I worked read-only in the repo. Every demo regeneration and test ran
in `/tmp/claude-1000/s/812751752464/scratchpad/review/math-copy`.

Re-run the evidence:
- `cd math-copy && python3 scripts/build_demo_data.py && git status`: the regenerated JSON is
  byte-identical to the committed JSON (clean tree).
- `python3 companion/tests/test_mini_{eval,rag,agent,prod}.py`: 26, 31, 12 and 54 tests pass.
- `python3 -m doctest scripts/build_demo_data.py`: passes.
- The queue simulations quoted below use `mini_prod.latency.poisson_arrivals` and `simulate_queue`.

Counts: **must-fix 3 · should-fix 11 · nit 11**

## 1. Findings, most severe first

### must-fix

- [must-fix] src/content/production-ai-systems/02-latency-anatomy.mdx:184-185 — the chapter says "At launch traffic (well under that) every request is served immediately and p99 ≈ the service time." That is false for Poisson arrivals, and the chapter's own demo shows it is false.
  - Evidence: the launch config is 1 req/s (the promo "jumps 6×" to 6 req/s) on 2 slots with 200-token answers. `latency_demo.json` gives p50 812 ms, p95 1,597 ms and p99 **1,909 ms**, which is 2.35× the 812 ms service time and 95% of the 2 s SLA.
  - A one-hour simulation (1 qps, 2 slots, 812 ms, seed 11) gives p99 1,803 ms.
  - At utilisation ρ = 1/2.46 ≈ 0.41, random bursts still queue.
  - Fix: "At launch traffic (well under that) most requests start at once, but random bursts still queue: p99 is about 1.9 s, more than twice the service time and already close to the SLA."

- [must-fix] src/content/production-ai-systems/02-latency-anatomy.mdx:77 (and production-ai-systems/00-why-production-ai-systems.mdx:158) — "p99 latency triples" contradicts both the chapter's own capacity arithmetic and its demo.
  - Evidence: the offered load is 6 req/s against a capacity of 2 ÷ 0.812 = 2.46 req/s. The backlog therefore grows by 3.54 req/s, and the wait has no bound (the chapter says so at :187).
  - The demo's default promo cell (6 qps, 2 slots, 200 tokens, 60 s window) gives p99 **78,004 ms**. That is 41× the launch p99 of 1,909 ms, and the chapter itself says "p99 is *over a minute*" at :212.
  - A one-hour simulation of the same config gives p99 ≈ 5.15 × 10⁶ ms, about 86 minutes.
  - Fix, Ch 2: "p99 goes from under 2 seconds to over a minute, far past the 2-second SLA". Ch 0 practice item 2: "p99 latency blows through the SLA every day between 9 and 10 a.m."

- [must-fix] src/content/evaluation/02-threshold-tradeoff.mdx:71 and :132 — the opener's classifier reports **99.2% accuracy** (and the Pitfall assumes 99% legitimate traffic). Then :132 says the demo is "the same imbalanced, fraud-like classifier from the opener — 2,000 transactions, ~8% fraud".
  - Evidence: `threshold_demo.json` has prevalence 0.0835. Flagging nothing scores 0.9165, and the best accuracy at any threshold is **0.9305** (t = 0.75). The demo classifier cannot be 99.2% accurate.
  - Fix: either make the opener consistent ("reports **93% accuracy**", and in the Pitfall "If 92% of transactions are legitimate, a model that flags nothing is 92% accurate"), or drop "the same … from the opener" at :132 and call it "a fraud-like classifier".

### should-fix

- [should-fix] src/content/production-ai-systems/04-cost-engineering.mdx:280 — "every threshold pays more for less" is false at the same threshold for low thresholds.
  - Evidence, from `cascade_demo.json`, miscalibrated vs calibrated accuracy at the same threshold:

    | Threshold | Miscalibrated | Calibrated |
    | --- | --- | --- |
    | 0.1 | 0.773 | 0.735 |
    | 0.2 | 0.787 | 0.735 |
    | 0.3 | 0.813 | 0.757 |
    | 0.4 | 0.835 | 0.823 |

    So at 0.1–0.4 the miscalibrated signal pays more *and gets more* accuracy.
  - What is true is dominance on the cost–accuracy plane. Every miscalibrated point has a calibrated point that costs no more and scores higher. For example, miscalibrated 0.3 costs $1,783 for 0.813, while calibrated 0.6 costs $1,586 for 0.980.
  - Fix: "With a **miscalibrated** one, every point on its curve is beaten: for whatever it spends, some calibrated threshold buys more accuracy for less. At the same threshold it …"

- [should-fix] src/content/production-ai-systems/04-cost-engineering.mdx:174 — "Route 70% to the cheap model and the blended cost drops toward the cheap tier" contradicts the bound in LAE Ch 7 (:179-184) and correction C33.
  - Evidence: f/R + (1 − f) = 0.7/80 + 0.3 = 0.309 of the frontier bill, which is 24.7× the cheap tier's cost. The 30% that is escalated sets the bill.
  - Fix: "Route 70% to the cheap model and the blended cost falls to about 31% of frontier-only (0.7/80 + 0.3) — the 30% you escalate sets the floor — *if* the 70% you kept …"

- [should-fix] src/content/production-ai-systems/04-cost-engineering.mdx:165-172 (with companion/src/mini_prod/cascade.py:39 and companion/src/mini_rag/budget.py:123) — the cost formula leaves out a cost the mechanism incurs.
  - The cascade routes on "the cheap model's self-reported confidence", so the cheap model runs on every query.
  - `cascade_cost_usd` = f·c_easy + (1 − f)·c_hard charges escalated queries only the frontier price. The true cost is c_easy + (1 − f)·c_hard.
  - Evidence at R = 80 (small):
    - Calibrated, t = 0.6: $1,586 → $1,605 a month.
    - Miscalibrated, t = 1.0: $6,000 → $6,075, which is *above* frontier-only.
  - Evidence at R = 5, f = 0.7 (large): 0.44 → 0.50 of the frontier bill, a 14% understatement.
  - The chapter's rounded claims survive at R = 80.
  - Fix: state the assumption ("the routing signal is computed before any model call, by a classifier; if you route on the cheap model's own confidence, every escalated query also pays the cheap call: c_easy + (1 − f)·c_hard"), or add the term to `cascade_metrics`.

- [should-fix] src/content/production-ai-systems/00-why-production-ai-systems.mdx:74 — "a promo **10×'d traffic**" disagrees with the rest of the guide.
  - Evidence: production-ai-systems 01:195 ("traffic jumps 6×"), 02:75 ("jumps 6×"), 02:270 ("6× the load"), 03:77 ("Serving 6×") and `LatencyExplorer.tsx:73` ("6×'d traffic to 6 qps") all say 6×.
  - Fix: "a promo **6×'d traffic**".

- [should-fix] src/content/production-ai-systems/00-why-production-ai-systems.mdx:70 vs production-ai-systems/07-drift-and-decay.mdx:73 — the same support bot's offline golden set scores 0.92 in Ch 0 and "a steady ~0.78" in Ch 7 (the drift demo's offline series is about 0.78). Neither chapter names the metric.
  - Fix: name the metrics. For example, Ch 0 "a golden set it scored 0.92 on (answer accuracy)" and Ch 7 "the frozen set's judged groundedness held at ~0.78". Or make the numbers agree.

- [should-fix] src/content/production-ai-systems/06-evaluating-in-production.mdx:76, :139, :185 and src/data/eval_in_prod_demo.json:20 — the week-over-week alarm is gated with the *paired* difference CI (`paired_diff_ci` / `regression_gate`).
  - The two weeks are different sampled requests ("measured on 40 sampled queries each"), so there is nothing to pair. `regression_gate` requires two equal-length lists indexed by the same items.
  - Pairing is valid for candidate vs baseline scored on the same items, which is what :120-121 describes. It is not valid for this week's sample vs last week's.
  - Fix: for week-over-week, use an unpaired two-sample bootstrap (or a two-proportion interval). Keep the paired gate for "score both versions on the same sample".
  - Wording, :185: "compute the bootstrap CI on the difference — paired if both versions were scored on the same sampled items, unpaired across weeks". Demo :20 candidate: "… gate on whether the confidence interval of the difference (two independent samples) excludes zero …".

- [should-fix] src/data/eval_in_prod_demo.json:20 and production-ai-systems/06-evaluating-in-production.mdx:80-81, :124 — the numbers cannot occur.
  - Evidence: an accuracy on 40 graded queries is a multiple of 1/40 = 0.025. "0.94 … 0.91 … on 40 sampled queries each" cannot happen (0.94 × 40 = 37.6; 0.91 × 40 = 36.4), and neither can "a 3-point drop on 40 samples" (the smallest step is 2.5 points).
  - The lesson still holds at legal values. 0.95 → 0.925 (38/40 → 37/40) has an unpaired 95% half-width of about ±10.6 points.
  - Fix: use 40 samples with "0.95 → 0.925" ("a 2.5-point drop"), or keep 0.94 → 0.91 with "100 sampled queries each".

- [should-fix] src/content/production-ai-systems/02-latency-anatomy.mdx:232 — "at least **8 slots** to keep the queue from forming" is wrong. Eight slots is the stability floor (ρ = 7.2/8 = 0.90), and a queue does form there.
  - Evidence: 12 qps, 600 ms service, 600 s, seeds 11–15. p99 at 8 slots = 2,065 / 1,349 / 2,109 / 2,326 / 2,189 ms, which breaches the 2 s SLA in 4 of 5 seeds. At 10 slots p99 = 896–988 ms.
  - Fix: "so you need at least **8 slots** just to keep the queue from growing without bound — and at 90% utilization its tail still breaks a 2 s SLA; size for ~70% utilization, so ~10–11 slots".

- [should-fix] src/content/production-ai-systems/10-self-host-vs-api.mdx (island) / scripts/build_demo_data.py:1342 — one island cell reports a false winner.
  - Evidence: for $6,000 GPU, frontier tier, 10K/day, the crossover is 6000/30/0.02 = 10,000.0 exactly, which equals the volume. Both bills are $6,000/mo, yet `"cheaper": "api"` (because `vol > crossover` is False), so the island prints "API is cheaper" over two equal bars.
  - Fix: emit `"tie"` when `abs(vol - crossover) < 1` and have `BreakEvenExplorer` print "a tie — the bills are equal; the non-cost factors decide". That is the chapter's own lesson, shown exactly.

- [should-fix] src/content/evaluation/02-threshold-tradeoff.mdx:126 — the worked example says "Recall falls; precision may rise". In this example precision *falls*.
  - Evidence: at t = 0.7 the predicted positives are {0.9 (label 1), 0.8 (label 0)}. So TP = 1 and FP = 1, giving P = 1/2 = **0.50**, down from 0.67, and R = 1/3 = **0.33**.
  - Fix: "Recall falls to 1/3 — and here precision falls too, to 1/2, because the example you dropped was a true positive. Precision is not monotone in the threshold, which is why you sweep it."

- [should-fix] src/content/evaluation/02-threshold-tradeoff.mdx:147 — the NoteBox right after the demo quotes "AUC 0.94" and "average precision 0.41". Neither is the demo's value.
  - Evidence: on the demo's 2,000 scores (seed 7), exact rank AUC = **0.883** and `mini_eval.average_precision` = **0.505**.
  - Fix: use the demo's numbers ("AUC 0.88" or "average precision 0.50"), or mark them as a hypothetical model.

- [should-fix] src/content/evaluation/09-rag-evaluation.mdx:102 and :224 — "recall@5 is 0.6, so 40% of answerable questions never get the chunk" holds only if each question has exactly one relevant chunk.
  - With several relevant chunks (the chapter's own demo query has 3), a mean recall@5 of 0.6 can mean that *every* question got some relevant chunk.
  - The statistic for "never gets the chunk" is the miss rate, 1 − hit@5 (`mini_eval.hit_at_k`).
  - Fix: "hit@5 is 0.6, so 40% of answerable questions never get a relevant chunk", or add "(one relevant chunk per question)".

### nit

- [nit] src/content/production-ai-systems/02-latency-anatomy.mdx:233-234 — "size for ~70% utilization, so ~10 slots". 7.2/0.7 = 10.3, so ≤70% needs 11 slots; 10 slots is 72%. Fix: "~70% utilization, so 10–11 slots".
- [nit] src/content/production-ai-systems/03-throughput-levers.mdx:139-140 — the "opening wall" at 4,096 tokens is not the bot's context.
  - Ch 2's bot sends ~1,700 tokens (1,500 in + 200 out). At that length the GQA ceiling in 8 GB is int(8 / 0.2228) = 35, so batch 16 would fit.
  - The wall holds only if the server reserves a 4,096-token context per slot. Fix: say so ("with the server reserving a 4,096-token context per slot").
- [nit] src/content/production-ai-systems/03-throughput-levers.mdx:211, :217 — "triple the average prompt length" is computed as tripling the whole 2,048-token context.
  - Tripling Ch 2's 1,500-token prompt gives ~4,700 tokens. That is 0.616 GB per request, so batch 12 in 8 GB and 25 in 16 GB, not 9 and 19.
  - Fix: "triple the context length (2,048 → 6,144 tokens)".
- [nit] src/content/production-ai-systems/04-cost-engineering.mdx:179 — "all of the savings, none of the quality" describes an *over*confident signal. The demo's miscalibrated signal (uniform noise) shows a different failure: at t = 0.6 it costs 2.3× the calibrated cascade ($3,709 vs $1,586) at lower accuracy. Fix: "some of the savings and the quality loss on exactly the hard queries".
- [nit] src/content/production-ai-systems/05-observability-stack.mdx:138 — "decode, exactly Chapter 2's prediction": the trace's generate span is 748 ms, Ch 2 estimated 812 ms. Fix: "as Chapter 2 predicted".
- [nit] src/content/production-ai-systems/10-self-host-vs-api.mdx:75 — the opener's "20,000 queries a day" is not one of the island's volume levers (2K / 10K / 50K; default 10K). Fix: align it with 10K, or add a 20K lever.
- [nit] src/content/llm-app-engineering/07-rag-in-production.mdx:151, :281 — "helps the bill and the average, not the p95" overstates.
  - With near-instant hits at a 30% hit rate, the overall p95 becomes the misses' (0.95 − 0.30)/0.70 = 92.9th percentile. That is lower, slightly or more depending on the tail.
  - Fix: "barely moves the p95 — misses still pay full latency".
- [nit] src/content/llm-app-engineering/07-rag-in-production.mdx:287 — "a 200-token answer is 5s before retrieval even starts": decode runs after retrieval. Fix: "200 tokens at 40 tokens/s is 5 s of decode alone, before retrieval and TTFT".
- [nit] src/content/llm-app-engineering/02-retrieval-101.mdx:236 — "Half a million 10-page documents chunk to roughly 4.5M chunks" implies 9 chunks per 10 pages, about 1.1 pages per chunk.
  - At the guide's own ~300-token chunks (:35-36, `budget_demo`), the count and the 18 GB roughly double for typical prose pages.
  - Fix: state the chunk size behind 4.5M.
- [nit] src/content/llm-app-engineering/06-advanced-rag.mdx:272 vs llm-app-engineering/07-rag-in-production.mdx:116 — the retrieval stage that "went from 180ms to 520ms" becomes "~100 ms" of stages in Ch 7's formula, and 115 ms in its budget demo (`build_demo_data.py:822`). Fix: say Ch 7's demo models the post-fix pipeline, or align the numbers.
- [nit] src/content/evaluation/02-threshold-tradeoff.mdx:182 — the example guardrail "recall ≥ 0.9 subject to precision ≥ 0.3" cannot be met on the chapter's demo. The best precision at recall ≥ 0.9 is 0.204 (t = 0.48). Fix: "precision ≥ 0.2", or say it is a different system.
- [nit] src/content/evaluation/03-confidence-statistical-rigor.mdx:172 — "71.2% … on our 200-question benchmark": 0.712 × 200 = 142.4, not attainable for a single-sample pass@1 (steps of 0.5%). Fix: "71.0% to 73.0%" (a 2-point move), or say pass@1 is averaged over several samples.
- [nit] src/content/evaluation/07-llm-as-judge.mdx:103 — "may flip to 'B' if the bias exceeds the quality gap": with these inputs (gap 0.08 > bias 0.06) it cannot flip. Running the snippet prints `A A A`. Fix: set `position_bias=0.10`, or comment "stays 'A' here: the 0.06 bias is under the 0.08 gap".

## 2. Checked and found correct

### Production AI Systems

- **Ch 2 latency constants and their implied hardware rates.**
  - prefill 8 × 1.5 = 12 ms; decode 0.5 × 8 × 200 = 800 ms; service 812 ms.
  - 2 × 8e9 × 1,500 = 2.4e13 ops; 2.4e13 / 0.012 s = 2e15 op/s.
  - 2 GB per billion params / 0.5 ms = 4 TB/s.
  - A 400-token answer gives 1,600 ms; 2,000 reasoning tokens give 8,000 ms.
  - Capacity 2/0.812 = 2.46 ≈ 2.5 req/s; 6/2.46 = 2.4× ("more than double").
  - Practice: 12 × 0.6 = 7.2 concurrent requests.
  - The chapter's `percentile` and `simulate_queue` match the companion.
  - Demo claims hold: p99 over a minute at the default; 8 slots fixes 200-token answers (p99 1,180 ms); 8 slots is not enough at 400 tokens (p99 10.1 s).
  - LAE Ch 7 states the same constants (2 PFLOP/s, 4 TB/s, 12 ms / 800 ms, 500/20 = 25×).
  - Not raised as a finding, for the facts reviewer: 2e15 op/s sustained is a high bar for one accelerator. The text tells the reader to compare against sustained rates.
- **Ch 3 KV cache**, re-run with `kv_cache_gb` / `max_batch_from_memory`:
  - 0.2684 GB → 29; full MHA 1.0737 GB → 7; 4,096 tokens 0.537 GB → 14 (8 fits, 16 doesn't).
  - 16 GB budget → 59; 6,144 tokens 0.805 GB → 9 and 19.
  - GQA ratio 32/8 = 4×; weights 8B × 2 B = 16 GB, 8-bit = 8 GB; 8-bit halves and 4-bit quarters the weights.
  - Matches correction C28 and the doctests (1.074, 0.268, 7, 29).
- **Ch 4 cost.**
  - $8/$40 vs $0.10/$0.50 → 80× on both input and output.
  - Frontier query 1,500 × 8e-6 + 200 × 40e-6 = $0.020; cheap query $0.00025; $6,000 vs $75 a month at 10K/day × 30.
  - Agent loop: per-turn input 6,000 + 1,500t + 300(t − 1); totals 7,500 / 156,000 / 1,008,000; ratios 6.46× and 134×.
  - Cache write 59,700 and reads 948,300; reasoning 90,000 tokens.
  - Priced input side $0.06 / $1.248 / $8.064 uncached and $0.075 / $0.2635 / $0.7867 cached; reasoning $0.12 a turn and $3.60 total; total $4.7467. All match `cascade_demo.json["agent_loop"]` and the ledger rates (0.025× read, 1.25× write).
  - Cascade demo: 74.5% cheap; 0.98 vs 0.977; −73.6% ("about three-quarters"); "near a quarter" = 26.4%; × 0.7 = 18.5% ("under a fifth").
  - Miscalibrated at 0.6: 38.7% cheap ("fewer than two in five"), $3,709 = 2.34× calibrated, accuracy 0.885, escalation precision 0.266.
  - Escalation precision is computed as defined.
  - The cascade-to-cost callouts in Ch 12 (4× over budget, "about a quarter") agree.
- **Ch 5 trace:** 748/868 = 86.2%; 112/868 = 12.9%.
- **Ch 6:** 5% of 10K = 500 a day, 1/20 of the judge cost.
- **Ch 7:** the drift demo's 3-day rolling mean first falls below 0.70 at day 18 (0.689), as stated.
- **Ch 9:** 99.9% → 0.1% error budget.
- **Ch 10 break-even** = G/30/r.
  - Proportionality: halving G halves it; a tenfold API-price cut raises it tenfold.
  - All 18 island cells re-derived (crossover 2,500–800,000 a day).
  - Practice: 50K/day is 5–20× above the frontier crossover and 4–16× below the cheap-tier crossover at the island's GPU prices.

### LLM App Engineering

- **Ch 2 TF-IDF example:** idf ln(4/3) + 1 = 1.288 and ln(4/2) + 1 = 1.693. Running the companion gives cos 0.5319 / 0.1672 / 0 and confirms the "support hours" exercise (B wins, two zeros).
- **Ch 2 memory and search arithmetic:**
  - 50K × 300 = 15M tokens.
  - 100K × 1,024 ≈ 1e8 and 30K × 1,024 ≈ 3.1e7 multiply-adds.
  - 4.5M × 1,024 × 4 B = 18.4 GB; 4.5M × 16 × 8–10 B = 0.58–0.72 GB; total about 19 GB, as in C29.
- **Ch 3:** fixed-size coherence spans 0.17–0.67, and the grid has 12 configs.
- **Ch 6:** 50,000 × 3.5 ms = 175 s ("about three minutes"); 350/400 = 87.5%; cascade 100 + 105 = 255 ms; 180 → 520 ms ≈ "tripled".
- **Ch 7 cascade bound** f/R + (1 − f): 0.30875 → 3.24× (doctest), at most 1/(1 − f).
- **Ch 7 Practice:**
  - Output share 2,250/3,550 = 63%.
  - Blend 0.8/80 + 0.2 = 0.21 → a 79% cut; with the cache 0.147.
  - Cheap-tier share 1%; GPU condition 8,000 ≥ G/(30c).
  - 40 tokens/s × 200 tokens = 5 s.
  - Budget demo: default $5,760 a month and 5,665 ms; the cheapest corner (small, k = 2, 50 tokens, 60% cache) is the global minimum at $13.
- **Ch 11:** 5 + 10 + 15 + 8 + 7 = 45 minutes.

### Evaluation

- **Ch 2 worked example at t = 0.5:** TP 2, FP 1, FN 1, TN 2 → P = R = F1 = 0.67.
- **Ch 2 demo at t = 0.5:** precision 0.2199, recall 0.886, FP/TP = 3.5, F1 0.352. The 30× cost-optimal threshold is t = 0.48 at recall 0.91, which matches the "recall 0.9 at ~30×" line.
- **Ch 3:**
  - A/B 0.586 → 0.647, diff 0.0605, CI [0.001, 0.121], p = 0.0487.
  - CI width ratio n = 100 → 1,000 is 3.06 ≈ √10.
  - 1 − 0.95²⁰ = 64%; 20 × 0.05 = 1 false positive.
- **Ch 4:**
  - ECE 0.0161 vs 0.1035 (6.4×); Brier 0.165 vs 0.175.
  - The overconfident high bins sit below the diagonal.
  - 135/200 = 0.675 and the 0.225 gap.
  - The ECE and Brier formulas are correct.
- **Ch 8:**
  - 1/89 > 1 point.
  - SWE-Bench Pro V2: 731 − 89 = 642; 27/51 = 52.9%; 50/51 = 98.0%; 638/642 = 99.4%. All three match the ledger.
- **Ch 9:** NDCG sweep (e.g. k = 2: 1/1.631 = 0.613); faithfulness 2/3.
- **Ch 10:**
  - pass@k unbiased estimator; `pass_at_k(10, 4, 5)` = 0.976.
  - p = 0.35: pass@5 0.884, pass^5 0.0053, pass@10 0.987.
  - 0.8⁵ = 0.328.
  - pass^k = C(c, k)/C(n, k) (hypergeometric); doctests 56/252 and (1 + 1/6)/2.
  - Demo pass@1 0.37 and 0.79, both about 100% at pass@10.
- **Ch 11:** the monitoring demo's shift is at day 12 and its breach at day 22, as stated.

### Working with AI

- The interval boundary tests in Ch 12 (merge and covered length) are correct.

### Companion docstrings Wave 1 added

- reasoning tokens triple a $0.004 call to $0.012
- `agent_loop_calls` doctests
- `_kv_width` (4096 / 1024 / 128)

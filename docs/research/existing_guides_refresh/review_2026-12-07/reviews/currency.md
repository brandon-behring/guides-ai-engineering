# Currency review — Wave 1 (`wave1/correct-and-cite`), live web read 2026-12-07

I checked all 26 `<DatedCallout>` blocks and every link inside them against the live pages. I also spot-checked each vendor claim in `claims.yml` that a chapter uses, and liveness-checked all 120 unique URLs in the four guides with `curl -L`. All 120 return 200. Fourteen of them get there only through a redirect. No page failed to load, so nothing below is marked unverified.

Raw pages I used are cached under `/tmp/claude-1000/s/812751752464/scratchpad/dl/`. The URL status list is `/tmp/claude-1000/s/812751752464/scratchpad/url_status.txt`.

## 1. Findings (most severe first)

- [must-fix] src/content/production-ai-systems/04-cost-engineering.mdx:131-133 — The callout says "On both Anthropic's and OpenAI's price lists, the most expensive current model costs $8 … and $40". Read literally, that is false on both live price lists. The $8/$40 figure is true only of each vendor's featured or latest lineup.
  - OpenAI's standard table lists models that are not deprecated at higher prices. Evidence: "| gpt-5.5-pro (<272K context length) | $30.00 | $180.00 |" and "| gpt-6-astra | $10.00 | $50.00 | $1.00 |" (https://developers.openai.com/api/docs/pricing.md, read 2026-12-07). Neither model is on the deprecations page; gpt-5.4-pro ($30/$180) and gpt-5.2-pro ($21/$168) are not either.
  - Anthropic lists "| Claude Fable 5.1 | $10 / MTok | … | $50 / MTok |" (https://platform.claude.com/docs/en/about-claude/pricing.md). Fable 5.1 is "Active … Not sooner than September 1, 2027" (model-deprecations.md).
  - Fix: scope the claim, for example "the most expensive model in each vendor's current lineup (Anthropic's 'Latest models' table, OpenAI's 'Featured models')". The numbers and the 80× ratio then stand. Apply the same wording to `claims.yml` `claim_price_tier_ratio_80x` and to the comment at `scripts/build_demo_data.py:42-43`.
- [must-fix] src/content/llm-app-engineering/07-rag-in-production.mdx:188-191 — Same claim: "the most expensive current models at Anthropic and at OpenAI (Claude Fable 5.2, gpt-6.2-astra) list at $8 / $40". Evidence is the same rows as above: gpt-6-astra "$10.00 | $50.00" and gpt-5.5-pro "$30.00 | $180.00" (OpenAI), Claude Fable 5.1 "$10 / MTok … $50 / MTok" (Anthropic), read 2026-12-07.
  - The cheap end holds. The only cheaper OpenAI model, gpt-5-nano ($0.05/$0.40), is "Deprecated" with shutdown "Dec 11, 2026".
  - Fix: same scoping as above ("the flagship and the cheapest model of each vendor's current lineup").
- [should-fix] src/content/llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:195-200 (and the OpenAI half of :150-156) — The wind-down now has dates the callout leaves out. New jobs stop in 8 days, and every OpenAI-hosted fine-tune stops serving on 2027-01-14, well inside this chapter's 180-day volatility window.
  - Evidence: "Eligible existing customers can create training jobs until December 15, 2026, unless the base model shuts down earlier." … "`gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14`, and their fine-tuned versions shut down on January 14, 2027" (https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md, read 2026-12-07).
  - Also: "We're moving that cutoff up to **December 15, 2026**." and "| Dec 15, 2026 | Starting on this date, no organization can create new self-serve fine-tuning jobs. |" (https://developers.openai.com/api/docs/deprecations.md).
  - Fix: state both dates in the :195 callout. In the :150 callout, say that OpenAI's 50–100-example guidance describes a platform closing to new jobs on 2026-12-15, or lead with Google's guidance alone.
- [should-fix] src/content/production-ai-systems/08-guardrails.mdx:112-118 (frontmatter :12-13) — A 2026 edition of the OWASP LLM Top 10 is now published. In it, Vector and Embedding Weaknesses is renumbered from LLM08 to LLM09.
  - Evidence: "2026 Top 10 Critical Security Risks for LLM Applications" with "LLM01:2026 Prompt Injection" … "LLM08:2026 Hidden Context Exposure", "LLM09:2026 Vector and Embedding Weaknesses" (https://genai.owasp.org/top-10-for-llm-applications-2026/, page metadata datePublished 2026-10-27, read 2026-12-07). Its "Download PDF Guide" link still points to the 2025 resource, so the edition's formal status is unclear.
  - The LLM01:2026 page says "no reliable prevention mechanism exists today" (https://genai.owasp.org/llm2026/llm012026-prompt-injection/).
  - The callout names the 2025 edition explicitly, so it is not false, but it is no longer the current list. Fix: cite LLM01:2026 and LLM09:2026, https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/, or add one sentence noting the 2026 renumbering. Add both pages to the ledger.
- [should-fix] src/content/evaluation/08-benchmark-literacy.mdx:118 — The Terminal-Bench 2.0 row is stale. The 89-task set was repaired, then succeeded twice.
  - Evidence: "We're releasing Terminal-Bench 2.1 to fix issues in 28 of the 89 tasks in Terminal-Bench 2.0." (https://www.tbench.ai/news/terminal-bench-2-1). "Our first release contains 74 tasks across 7 domains." (https://www.tbench.ai/news/terminal-bench-3-0). "Terminal-Bench 4.0 calibrates task resources (time, CPU, memory), implements task fixes, and removes saturated tasks." (https://www.tbench.ai/news/terminal-bench-4-0). The news index lists "Terminal-Bench 4.1" on Nov 09 2026 (https://tbench.ai/news). All read 2026-12-07.
  - This is the chapter's own "benchmarks churn" lesson. Fix: add the successors to the "Watch out for" column, or move the dated detail into a callout.
- [should-fix] src/content/evaluation/08-benchmark-literacy.mdx:119 — τ²-bench has two successors in the same official repository.
  - Evidence: "## τ-bench 2.0" and "### Previous release: τ³-bench (v1.0)" … "τ³-bench added voice full-duplex evaluation, the `banking_knowledge` domain and 75+ task fixes." (https://raw.githubusercontent.com/sierra-research/tau2-bench/main/README.md, read 2026-12-07).
  - Fix: note the successors, especially the "75+ task fixes", which bear on reading old τ²-bench scores.
- [should-fix] src/content/evaluation/08-benchmark-literacy.mdx:120 — OSWorld has a successor.
  - Evidence: "OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks", "Submitted on 28 Jun 2026", "a benchmark of 108 long-horizon computer-use workflows" (https://arxiv.org/abs/2606.29537, read 2026-12-07).
  - Search results also mention a 2025 "OSWorld-Verified" revision. That is a lead only; I did not open a primary page for it.
  - Fix: mention OSWorld 2.0 in the row or in a callout.
- [should-fix] src/content/evaluation/08-benchmark-literacy.mdx:29, :133 — The Arena callout href has moved domains: `https://lmarena.ai/about` returns 301 to `https://arena.ai/about`, which redirects again to `https://arena.ai/company/about`. The content is unchanged: "Arena (formerly LMArena)" and "The platform, previously known as Chatbot Arena" (https://arena.ai/about, read 2026-12-07). Fix: point the href, the source and the ledger entry at arena.ai.
- [should-fix] src/content/production-ai-systems/02-latency-anatomy.mdx:16, 04-cost-engineering.mdx:16, 10-self-host-vs-api.mdx:17 — The cited Anthropic page is now a legacy-feature page.
  - Evidence: "Extended thinking is a legacy feature. Extended thinking (`thinking.type: "enabled"` with `budget_tokens`) is deprecated. Claude 4.7 and later models do not support it and reject requests that use it, returning a 400 error." (https://platform.claude.com/docs/en/build-with-claude/extended-thinking.md, read 2026-12-07).
  - The current page carries the general billing claim: "the tokens Claude spends reasoning are billed as output tokens, even when the thinking text isn't returned to you" (https://platform.claude.com/docs/en/build-with-claude/thinking.md).
  - Fix: cite thinking.md (and thinking-steering-and-cost.md) for claim_reasoning_billed_as_output and claim_pas_reasoning_before_answer.
- [should-fix] src/content/llm-app-engineering/01-prompt-engineering-discipline.mdx:194 (frontmatter :16; 08-agents-tool-use.mdx:15) — The callout href `…/tool-use/implement-tool-use.md` returns 307 to `…/tool-use/define-tools.md`, which is titled "Define tools".
  - The claim still holds there: "Claude Fable 5.2, Claude Mythos 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, and Claude Mythos 5.1 | `any` and `tool` return a 400 error" and "models with thinking on by default, such as Claude Opus 5 and Claude Haiku 5.5, accept it" (https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md, read 2026-12-07).
  - Fix: update the href and the ledger URL.
- [should-fix] src/content/llm-app-engineering/01-prompt-engineering-discipline.mdx:18, 04-rag-end-to-end.mdx:17 — `…/prompt-engineering/extended-thinking-tips.md` returns 308 to `…/claude-prompting-best-practices.md#leverage-thinking-and-interleaved-thinking-capabilities`. Both cited sentences are present there: "Setting a role in the system prompt focuses Claude's behavior and tone for your use case." and "Claude calibrates its thinking based on two factors: the `effort` parameter and query complexity." Fix: update the URL; the labels already say "Prompting best practices".
- [should-fix] src/content/llm-app-engineering/02-retrieval-101.mdx:103 (:14), production-ai-systems/01-deploying-ai-safely.mdx:120 (:12), 00-why-production-ai-systems.mdx:12, 02-latency-anatomy.mdx:17, 04-cost-engineering.mdx:15, 10-self-host-vs-api.mdx:18, llm-app-engineering/01-prompt-engineering-discipline.mdx:14 — The Gemini API docs moved host. `https://ai.google.dev/gemini-api/docs/{thinking,models,structured-output}` return 301 to `https://aistudio.google.com/docs/{thinking,models,structured-output}`. Every cited sentence is present at the new URL, for example "Input, thinking, and output tokens share a single 1M-token context window (`1,048,576` tokens)." and "A **2-week notice** will be provided through email before the version behind latest is changed." Fix: update the hrefs and the ledger.
- [should-fix] src/content/llm-app-engineering/00-why-llm-app-engineering.mdx:159 (:15), production-ai-systems/01-deploying-ai-safely.mdx:126 (:13) — `…/about-claude/models/overview.md` returns 307 to `…/docs/en/models/overview.md`. The content holds: "| Context window | 1M tokens | 1M tokens | 1M tokens | 1M tokens |" and "Dateless IDs are their own pinned snapshot". Fix: update the URL.
- [should-fix] src/content/llm-app-engineering/08-agents-tool-use.mdx:185 (:18) — The MCP versioning page returns 308 to `https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning`.
  - The content holds: "The **current** protocol version is **2026-07-28**."
  - The deprecated-features registry gives Roots, Sampling and Logging "Earliest removal: First revision released on or after 2027-07-28", which is the twelve months the callout states.
  - The MCP blog has no release candidate after 2026-07-28; its latest post is "Nov 11: A More Predictable Release Cycle for MCP".
  - Fix: update the href.
- [should-fix] src/content/llm-app-engineering/09-multi-agent-orchestration.mdx:246 (:12-13) — `anthropic.com/engineering/{multi-agent-research-system,building-effective-agents}` return 308 to `anthropic.com/research/…`. The quotes are intact: "Our Research system uses a multi-agent architecture with an orchestrator-worker pattern" and "where a lead agent coordinates the process", published "Jun 13, 2025". Fix: update the URLs.
- [nit] src/content/llm-app-engineering/12-interview-craft-transfer.mdx:278-283 — The callout prints "As of 2025-07-10", which is the date of the Anthropic guidance page, but its body also carries an October 2026 fact. That fact comes from a page the callout does not link: "As a hiring manager at Anthropic, I stopped asking candidates to do them." (https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/, dated 27 October 2026). Fix: split it into two callouts, each with its own asOf and href.
- [nit] src/content/llm-app-engineering/04-rag-end-to-end.mdx:210-212 — The callout cites the Gemini 3.6 notes, but Gemini 4 is now the current generation. Gemini 4 still ignores the parameters rather than rejecting them: "Remove `temperature`, `top_p`, and `top_k` from your requests. If provided, they are ignored." (https://aistudio.google.com/docs/whats-new-gemini-4-carbon.md). Gemini 4 Neon adds: "Out-of-range values return a `400` validation error." The callout is not wrong. Optionally cite the Gemini 4 page.
- [nit] src/content/llm-app-engineering/02-retrieval-101.mdx:103-106 — One of the four Gemini 4 models behind the 1,048,576 figure is being withdrawn: "`gemini-4-argon` is deprecated. Effective December 15, 2026, it will no longer be available to select in Google A[I Studio]…" (https://aistudio.google.com/docs/models). The thinking page still lists argon among "Gemini 4 models". No change to the claim is needed.
- [nit] src/content/evaluation/08-benchmark-literacy.mdx:170-174 — The OpenAI post also says "OpenAI recommends reporting results for SWE-bench Pro." It would make a useful bridge to the SWE-Bench Pro V2 callout below it. Optional.
- [nit] src/content/llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:19 — The source label says "(updated 2026-12-05)", but the live page reads "Last updated 2026-12-07 UTC." All three cited sentences are unchanged.
- [nit] working-with-ai/01-what-interviewers-test.mdx:116, 04-strategic-prompting.mdx:118, 05-reading-ai-code.mdx:103, llm-app-engineering/12-interview-craft-transfer.mdx:134 (and frontmatter) — `https://canva.dev/blog/...` returns 301 to `https://www.canva.dev/blog/.../` with a trailing slash. Cosmetic.
- [nit] llm-app-engineering/03-chunking-document-representation.mdx:12, 06-advanced-rag.mdx:13 — Two frontmatter sources have moved. `research.trychroma.com/evaluating-chunking` returns 301 to `www.trychroma.com/research/evaluating-chunking`; the quotes are intact. `plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf` returns 302 to `cormack.uwaterloo.ca/…`, and the PDF still serves.

Checked and still current, with no finding:
- The 59.4% figure and the stopped-reporting sentence on OpenAI's SWE-bench Verified page.
- SWE-Bench Pro V2: v2 dated 11 Nov 2026 is the latest version; 480/731, 642, 99.4%, 51-task Hard split, 52.9–98.0%.
- HLE: v12 dated 19 Oct 2026, still 2,500 questions.
- Terminal-Bench paper: 89 tasks, v1 only.
- Anthropic API version 2026-10-21 rejects temperature, top_p and top_k. OpenAI's latest-model guide (GPT-6.2 Astra) says "omit `temperature`, `top_p`, and `top_logprobs`". The Gemini 3.6 notes are verbatim as quoted.
- Anthropic pricing: Fable 5.2 $8/$40 with 0.025× cache reads; Opus 5.5 and Sonnet 5.5 at 0.05×; 5-minute write at 1.25×; Haiku 5.5 $0.10/$0.50.
- OpenAI prompt caching: 30-minute write at 1.25×; cached input at 5–10% on every non-deprecated model.
- Anthropic's 60-day deprecation notice; OpenAI's definition of "Deprecated".
- Reasoning billed as output at OpenAI and Google.
- The OpenAI reasoning guide's GPT-5.6 sentence.
- Structured outputs and strict tools at all three vendors.
- OpenAI's function-calling advice.
- pgvector (ef_search default 40, exact search by default), hnswlib, FAISS and BIG-bench canary text.
- OpenTelemetry signals: still Traces, Metrics, Logs and Baggage, with Profiles "under development".
- MCP's Agentic AI Foundation post of Dec 9, 2025.
- All interview-policy pages: Canva, Jane Street, Tekedia, Anthropic guidance (last updated Jul 10, 2025), the Google blog, and Felix Rieseberg's post.

## 2. Callouts checked

| # | file:line | URL (href) | Status |
|---|---|---|---|
| 1 | evaluation/08-benchmark-literacy.mdx:133 | https://lmarena.ai/about | confirmed (href 301 to arena.ai) |
| 2 | evaluation/08-benchmark-literacy.mdx:170 | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ | confirmed |
| 3 | evaluation/08-benchmark-literacy.mdx:176 | https://arxiv.org/abs/2610.24206 | confirmed (v2, 11 Nov 2026, is latest) |
| 4 | working-with-ai/00-why-working-with-ai.mdx:97 | https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/ | confirmed |
| 5 | working-with-ai/00-why-working-with-ai.mdx:212 | https://www.anthropic.com/candidate-ai-guidance | confirmed |
| 6 | working-with-ai/01-what-interviewers-test.mdx:116 | https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews | confirmed (href 301 to www) |
| 7 | working-with-ai/01-what-interviewers-test.mdx:139 | https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/ | confirmed |
| 8 | working-with-ai/01-what-interviewers-test.mdx:215 | https://www.tekedia.com/google-expands-ai-powered-hiring-tests-making-ai-fluency-mandatory-for-software-engineers/ | confirmed |
| 9 | working-with-ai/04-strategic-prompting.mdx:118 | https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews | confirmed |
| 10 | working-with-ai/05-reading-ai-code.mdx:103 | https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews | confirmed |
| 11 | llm-app-engineering/00-why-llm-app-engineering.mdx:159 | https://platform.claude.com/docs/en/about-claude/models/overview.md | confirmed (href 307 to /docs/en/models/overview.md) |
| 12 | llm-app-engineering/01-prompt-engineering-discipline.mdx:194 | https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use.md | confirmed (href 307 to define-tools.md) |
| 13 | llm-app-engineering/02-retrieval-101.mdx:103 | https://ai.google.dev/gemini-api/docs/thinking | confirmed (href 301 to aistudio.google.com) |
| 14 | llm-app-engineering/04-rag-end-to-end.mdx:206 | https://platform.claude.com/docs/en/api/versioning (+ OpenAI latest-model, Gemini 3.6 notes) | confirmed |
| 15 | llm-app-engineering/07-rag-in-production.mdx:187 | https://platform.claude.com/docs/en/about-claude/pricing.md (+ OpenAI pricing) | changed: false as worded ("most expensive current"); rates confirmed |
| 16 | llm-app-engineering/08-agents-tool-use.mdx:185 | https://modelcontextprotocol.io/specification/versioning | confirmed (href 308; 2026-07-28 still current) |
| 17 | llm-app-engineering/09-multi-agent-orchestration.mdx:246 | https://www.anthropic.com/engineering/multi-agent-research-system | confirmed (href 308 to /research/) |
| 18 | llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:150 | https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md (+ Google Cloud tuning page) | confirmed; context moved (OpenAI job cutoff 2026-12-15) |
| 19 | llm-app-engineering/10-finetune-vs-rag-vs-prompt.mdx:195 | https://developers.openai.com/api/docs/guides/supervised-fine-tuning.md | confirmed but moved: dated cutoffs (2026-12-15 jobs, 2027-01-14 serving) missing |
| 20 | llm-app-engineering/12-interview-craft-transfer.mdx:134 | https://canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews | confirmed |
| 21 | llm-app-engineering/12-interview-craft-transfer.mdx:141 | https://www.tekedia.com/google-expands-ai-powered-hiring-tests-making-ai-fluency-mandatory-for-software-engineers/ | confirmed |
| 22 | llm-app-engineering/12-interview-craft-transfer.mdx:278 | https://www.anthropic.com/candidate-ai-guidance (+ unlinked felixrieseberg.com) | confirmed (asOf understates the Oct 2026 fact) |
| 23 | production-ai-systems/01-deploying-ai-safely.mdx:120 | https://ai.google.dev/gemini-api/docs/models (+ Claude models overview, Claude deprecations, OpenAI deprecations) | confirmed (hrefs 301/307) |
| 24 | production-ai-systems/04-cost-engineering.mdx:130 | https://platform.claude.com/docs/en/about-claude/pricing.md (+ OpenAI pricing) | changed: false as worded ("most expensive current model … on both price lists"); rates and 80× confirmed |
| 25 | production-ai-systems/04-cost-engineering.mdx:254 | https://platform.claude.com/docs/en/about-claude/pricing.md | confirmed (recomputed: $0.06/$1.25/$8.06; $0.075/$0.26/$0.79; $0.12/turn; $3.60 of $4.75) |
| 26 | production-ai-systems/08-guardrails.mdx:112 | https://genai.owasp.org/llmrisk/llm01-prompt-injection/ (+ LLM08:2025 page) | confirmed for the 2025 edition; superseded by the 2026 edition (LLM09:2026) |

Counts: 2 must-fix (one root cause, two files), 13 should-fix, 7 nit. Unverified: 0.

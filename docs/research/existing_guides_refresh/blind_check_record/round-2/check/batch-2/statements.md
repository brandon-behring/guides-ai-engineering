# Blind check: statements

Read only the files in this folder. Each statement below names the source files to judge it
against. Some statements are true and some are false; judge each on its own. For each statement:

1. Give a verdict about the present, against those sources only: `supported`, `partly supported`,
   `not supported` (the sources do not say it) or `contradicted` (the sources say otherwise).
2. Quote, verbatim, the one passage of a source file that most decides the verdict, and name the
   file. Copy it exactly as it appears in the file. Do not join passages that are apart in the file.

Write `verdicts.json` in this folder: a JSON list with one object per statement, with the keys
`id`, `verdict`, `source` (for example `S1`), `quote` and `reason`.

## T01

> The interface layer is being standardized as MCP, and its newest revision removed roots, sampling and logging.

- Sources: `sources/S6.txt`, `sources/S7.txt`, `sources/S8.txt`, `sources/S9.txt`

## T02

> SWE-bench Verified is a trustworthy score for comparing frontier coding models.

- Sources: `sources/S10.txt`

## T03

> Make it concrete with a published 8B shape: 32 layers, hidden 4,096, 32 query heads and 8 key/value heads. In 16-bit precision the weights are ~16 GB; on a 24 GB GPU that leaves ~8 GB for KV cache. At a 2,048-token context one request's KV cache is ~0.27 GB, so max_batch_from_memory ≈ 29.

- Sources: `sources/S1.txt`, `sources/S2.txt`

## T04

> For any task with a programmatic check — code that must pass tests, a math answer, a JSON schema, a SQL query you can execute — an executable verifier is usually the best choice: cheap, deterministic and free of judge bias, provided its checks are themselves audited (test coverage, hidden tests). A verifier inherits every gap in its tests: Chapter 8 dates an audit of a widely used coding benchmark that found flawed test cases in most of the problems it checked, a subset that models often failed to solve.

- Sources: `sources/S10.txt`

## T05

> Supervised fine-tuning needs 1K to 100K labeled examples.

- Sources: `sources/S4.txt`, `sources/S5.txt`

## T06

> The cheapest current models cost about $0.15 / $0.60 per million input / output tokens and frontier models about $2.50 / $10.00, a ratio of about 16 to 1.

- Sources: `sources/S11.txt`, `sources/S12.txt`

## T07

> OpenAI stopped reporting SWE-bench Verified scores and recommended that other model developers stop too. It audited a 27.6% subset of the dataset, problems that models often failed to solve, and found that at least 59.4% of the audited problems had flawed test cases; it also called the set increasingly contaminated.

- Sources: `sources/S10.txt`

## T08

> OpenAI's supervised fine-tuning guide reports improvements from 50–100 examples and recommends starting with 50 well-crafted demonstrations — though that platform stops taking new training jobs on December 15, 2026 (see the callout under the bill below). Google Cloud's guide to tuning Gemini models recommends starting with 100 examples, scaling up to thousands if needed, and says the quality of the dataset is far more important than the quantity.

- Sources: `sources/S4.txt`, `sources/S5.txt`

## T09

> The current MCP revision is 2026-07-28. It made the protocol stateless — the initialize handshake and protocol-level sessions are gone, and each request carries its own protocol version — and it deprecated the Roots, Sampling and Logging features, which remain fully functional through a deprecation window of at least twelve months. In December 2025 the MCP blog announced that Anthropic was donating MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation.

- Sources: `sources/S6.txt`, `sources/S7.txt`, `sources/S8.txt`, `sources/S9.txt`

## T10

> An older trick for getting JSON — force the model to call a tool and read its arguments — no longer works everywhere. Anthropic's tool-use docs say that forcing a tool call (tool_choice of any or tool) returns a 400 error on several of its newest models, Claude Opus 5.5 and Sonnet 5.5 among them, while Haiku 5.5 still accepts it; the docs point to strict tool use or structured outputs instead.

- Sources: `sources/S13.txt`

## T11

> In Anthropic's current lineup (its latest-models table) and in OpenAI's (the flagship and the cost-sensitive model its models page recommends), the top model costs $8 per million input tokens and $40 per million output tokens, and the low-cost model $0.10 and $0.50 (standard rate, short prompts): an 80× ratio at both. Both price lists also carry older and specialised models outside that range.

- Sources: `sources/S11.txt`, `sources/S12.txt`

## T12

> Google's CEO wrote that "75% of all new code at Google is now AI-generated and approved by engineers, up from 50% last fall." That is one company's figure, by its own count, and it covers new code only. Note the three words before the comparison: approved by engineers — the step that stays with a person, and the one this guide is about.

- Sources: `sources/S3.txt`

## T13

> By 2026 a majority of new code at large shops is AI-generated.

- Sources: `sources/S3.txt`

## T14

> Forced tool_choice was removed on all of the newest Claude models.

- Sources: `sources/S13.txt`

## T15

> With 32 layers and a hidden size of 4,096, one request's KV cache at 2,048 tokens is about 1.07 GB, so about 7 requests fit in 8 GB.

- Sources: `sources/S1.txt`, `sources/S2.txt`

## T16

> OpenAI stopped reporting SWE-bench Verified scores and recommended that other model developers stop too. It audited a 27.6% subset of the dataset, problems that models often failed to solve, and found that at least 59.4% of the audited problems had flawed test cases; it also called the set increasingly contaminated.

- Sources: `sources/S10.txt`

## T17

> An executable verifier is exact, free, and unbiased.

- Sources: `sources/S10.txt`

## T18

> OpenAI retired the SWE-bench Verified benchmark on 2026-02-23.

- Sources: `sources/S10.txt`

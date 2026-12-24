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

> A better chunking strategy routinely beats a more expensive embedding model.

- Sources: `sources/S8.txt`

## T02

> But the chunker runs before the embedding model and decides what any vector can possibly say, and no embedding model can represent text that isn't in its chunk. It is measurable, too: one published evaluation found chunking strategies differing by up to 9% in recall, with some popular strategies' default settings performing relatively poorly. Tune the cheap upstream decision before paying for the expensive downstream one.

- Sources: `sources/S8.txt`

## T03

> An HNSW index adds about 1.5 times the vectors' memory as overhead.

- Sources: `sources/S7.txt`

## T04

> Anthropic's guidance for candidates says of live interviews: "This is all you–no AI assistance unless we indicate otherwise."

- Sources: `sources/S9.txt`, `sources/S10.txt`

## T05

> Fine-tune the format in, after checking the provider's structured-output mode.

- Sources: `sources/S4.txt`, `sources/S5.txt`

## T06

> Canary strings are planted in training data; if they surface at evaluation time, you have a leak path.

- Sources: `sources/S6.txt`

## T07

> The idea was introduced as iteration-level scheduling by the Orca serving system (OSDI 2022). A later paper, PagedAttention, keeps each request's KV cache in fixed-size pages so memory is not lost to fragmentation, and reports near-zero waste in KV cache memory.

- Sources: `sources/S12.txt`, `sources/S13.txt`

## T08

> Several vendors' model APIs offer a structured-output mode: you send a JSON Schema with the request, and the API constrains decoding so the reply follows it — valid JSON, every required field present, every type right. Where the mode exists, it is the first tool, not an optimization; asking for JSON in the prompt and hoping is the fallback for an API that lacks it.

- Sources: `sources/S4.txt`, `sources/S5.txt`

## T09

> Sampling parameters are leaving the reasoning-model APIs. Anthropic's API version 2026-10-21 rejects temperature, top_p and top_k with a 400 error on every model; OpenAI tells Responses callers of its latest model to omit temperature and top_p; Google's release notes for Gemini 3.6 deprecate all three, saying the API ignores them and will return an error in future model generations.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`

## T10

> Canary strings: a unique marker embedded in every published copy of the eval data. A corpus builder can drop any document that contains it, and a model that assigns the marker an unusually high probability has probably trained on the set.

- Sources: `sources/S6.txt`

## T11

> Google rolled its AI-assisted interview round out company-wide in October 2026.

- Sources: `sources/S11.txt`

## T12

> Anthropic replaced its coding interview with agent-based exercises.

- Sources: `sources/S9.txt`, `sources/S10.txt`

## T13

> The graph is cheap next to the vectors: the HNSW authors' library estimates its links at roughly M× 8–10 bytes per vector, where M is the links per node.

- Sources: `sources/S7.txt`

## T14

> Lowering the temperature is a control you can use on the newest models of the major LLM APIs to make answers more grounded.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`

## T15

> A secondary report, based on internal documents reviewed by Business Insider, says Google's updated hiring framework includes a new "code comprehension" interview in which candidates can use Gemini as an assistant. Google says the changes remain part of a pilot.

- Sources: `sources/S11.txt`

## T16

> Continuous batching is vLLM's core trick.

- Sources: `sources/S12.txt`, `sources/S13.txt`

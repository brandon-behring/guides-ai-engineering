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

> When the corpus is larger than the window, changes per question, or must be cited, retrieval keeps each call small. When it fits and repeats, measure long context against retrieval on your own questions — one study found well-resourced long-context models ahead of retrieval on average, with retrieval far cheaper.

- Sources: `sources/S7.txt`

## T02

> Retrieval fetches only the few relevant chunks per query, so it is cheaper, faster, and usually more accurate than long context.

- Sources: `sources/S7.txt`

## T03

> Chatbot Arena ranks models by Elo ratings computed from votes.

- Sources: `sources/S10.txt`, `sources/S11.txt`

## T04

> Model cascades are the biggest single cost lever and typically cut costs 3 to 5 times.

- Sources: `sources/S1.txt`, `sources/S2.txt`

## T05

> A benchmark of questions newer than the training cutoff is contamination-proof by construction.

- Sources: `sources/S6.txt`

## T06

> Goodhart's law, in Goodhart's words: "When a measure becomes a target, it ceases to be a good measure."

- Sources: `sources/S8.txt`

## T07

> The hallucination literature's own split is different: an intrinsic hallucination contradicts the source, and an extrinsic one cannot be verified from it. Both compare the output with its source, so both are Type-I failures here; Type-II, a faithful answer drawn from the wrong context, is a retrieval failure and neither.

- Sources: `sources/S9.txt`

## T08

> Decode is memory-bandwidth-bound because it reads the KV cache, not because it reads the weights.

- Sources: `sources/S3.txt`

## T09

> GraphRAG means running a graph database that you build and operate.

- Sources: `sources/S5.txt`

## T10

> | Graph-RAG | an LLM extracts an entity graph from the corpus and pre-writes summaries of each community of related entities | an LLM pass over the whole corpus at index time, repeated as it changes | global questions about the whole corpus ("what are the main themes?") that chunk retrieval can't answer |

- Sources: `sources/S5.txt`

## T11

> As a fraction of the all-large bill, the cascade costs f/R+(1−f), where R is the per-query price ratio between the tiers — so no cascade can cut the bill by more than 1/(1−f), however cheap the small model. At f=0.7 and the demo's 80× tier ratio, that is about a 3.2× cut. Published cascades and routers report large cuts at matched quality (up to 98% in one study, over 2× in some cases in another), but the f your small model actually earns is the number to measure.

- Sources: `sources/S1.txt`, `sources/S2.txt`

## T12

> Generate one token at a time — memory-bandwidth-bound: each step reads the weights (and the KV cache) out of GPU memory.

- Sources: `sources/S3.txt`

## T13

> A RAG system's retrieval failures and generation failures are what the hallucination literature calls intrinsic and extrinsic hallucinations.

- Sources: `sources/S9.txt`

## T14

> Temporal holdout: evaluate only on data created after the training cutoff (the idea behind LiveBench, Chapter 8). That makes a set contamination-resistant while it stays newer than the model, not contamination-proof: a stated cutoff can be wrong, and later models train on the items.

- Sources: `sources/S6.txt`

## T15

> Chatbot Arena does not rank by online Elo: its paper fits Bradley–Terry coefficients to the votes, and says the coefficients replaced the Elo scores of its earlier interface because they are better for statistical estimation.

- Sources: `sources/S10.txt`, `sources/S11.txt`

## T16

> The documented ones: its verdict can change when you swap the order of the two answers (position bias; which slot it favors depends on the judge), it tends to prefer the longer answer (verbosity bias), and it can score its own outputs above others' that human annotators rate as equal (self-preference).

- Sources: `sources/S4.txt`

## T17

> Self-preference bias is a judge favouring answers written in its own model family's style.

- Sources: `sources/S4.txt`

## T18

> Goodhart's law, as originally formulated, says that "any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes."

- Sources: `sources/S8.txt`

# Blind check: topics

Read only the files in this folder. For each topic below, read its page files (and demo files, if
listed) and copy, verbatim, the passage that answers the topic question as the pages now answer it:
one sentence, or two or three consecutive sentences when one does not carry the answer. Copy the
text exactly as it appears in the file.

If a page also gives a different answer somewhere else, copy that passage too, into
`other_answers`.

Write `found.json` in this folder: a JSON list with one object per topic, with the keys `id`,
`page` (the page id, or the demo file name), `quote`, `other_answers` (a list, usually empty) and
`note`.

## B09
- Topic question: How does Chatbot Arena turn votes into a ranking, and what is the platform called now?
- Pages: `pages/evaluation__benchmark-literacy.txt` (page id `evaluation/benchmark-literacy`)

## B10
- Topic question: What are intrinsic and extrinsic hallucinations, and is a retrieval failure one of them?
- Pages: `pages/evaluation__rag-evaluation.txt` (page id `evaluation/rag-evaluation`)

## B11
- Topic question: Is grading code with an executable verifier (unit tests) free of bias?
- Pages: `pages/evaluation__reference-based-vs-free.txt` (page id `evaluation/reference-based-vs-free`)

## B12
- Topic question: Does building a benchmark from questions newer than a model's training data rule out contamination?
- Pages: `pages/evaluation__data-integrity.txt` (page id `evaluation/data-integrity`)

## B13
- Topic question: What is self-preference bias in an LLM judge?
- Pages: `pages/evaluation__llm-as-judge.txt` (page id `evaluation/llm-as-judge`)

## B14
- Topic question: What did Goodhart himself write?
- Pages: `pages/evaluation__benchmark-literacy.txt` (page id `evaluation/benchmark-literacy`)

## B15
- Topic question: Where are canary strings placed, and what are they for?
- Pages: `pages/evaluation__data-integrity.txt` (page id `evaluation/data-integrity`)

## B16
- Topic question: Which system introduced continuous (iteration-level) batching for LLM serving, and what did PagedAttention add?
- Pages: `pages/production-ai-systems__throughput-levers.txt` (page id `production-ai-systems/throughput-levers`)

## B17
- Topic question: What does each decode step have to read from GPU memory?
- Pages: `pages/production-ai-systems__latency-anatomy.txt` (page id `production-ai-systems/latency-anatomy`)

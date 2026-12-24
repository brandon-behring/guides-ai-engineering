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

## B18
- Topic question: How large is one request's KV cache for the published Llama 3 8B model at a 2,048-token context in 16-bit precision, and how many such requests fit in 8 GB?
- Pages: `pages/production-ai-systems__throughput-levers.txt` (page id `production-ai-systems/throughput-levers`)

## B19
- Topic question: How much memory does an HNSW index add on top of the vectors it stores?
- Pages: `pages/llm-app-engineering__retrieval-101.txt` (page id `llm-app-engineering/retrieval-101`)

## B20
- Topic question: How many training examples do vendor guides suggest starting supervised fine-tuning with?
- Pages: `pages/llm-app-engineering__finetune-vs-rag-vs-prompt.txt` (page id `llm-app-engineering/finetune-vs-rag-vs-prompt`)

## B21
- Topic question: Is retrieval (RAG) more accurate than giving a long-context model the whole corpus?
- Pages: `pages/llm-app-engineering__why-llm-app-engineering.txt` (page id `llm-app-engineering/why-llm-app-engineering`)
- Demo files: `demos/llm_claims_demo.json`

## B22
- Topic question: When a model's output keeps violating a JSON schema, what is the first fix to try?
- Pages: `pages/llm-app-engineering__prompt-engineering-discipline.txt` (page id `llm-app-engineering/prompt-engineering-discipline`), `pages/llm-app-engineering__finetune-vs-rag-vs-prompt.txt` (page id `llm-app-engineering/finetune-vs-rag-vs-prompt`)
- Demo files: `demos/adaptation_decision_demo.json`

## B23
- Topic question: How much can routing easy queries to a cheap model (a cascade) cut the bill?
- Pages: `pages/llm-app-engineering__rag-in-production.txt` (page id `llm-app-engineering/rag-in-production`)

## B24
- Topic question: What does GraphRAG build from the source documents?
- Pages: `pages/llm-app-engineering__advanced-rag.txt` (page id `llm-app-engineering/advanced-rag`)

## B25
- Topic question: How much does the choice of chunking strategy affect retrieval, and how does it compare with a better embedding model?
- Pages: `pages/llm-app-engineering__chunking-document-representation.txt` (page id `llm-app-engineering/chunking-document-representation`)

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

## B01
- Topic question: Is SWE-bench Verified a score to trust when comparing coding models today?
- Pages: `pages/evaluation__benchmark-literacy.txt` (page id `evaluation/benchmark-literacy`)

## B26
- Topic question: What did OpenAI announce about SWE-bench Verified in February 2026?
- Pages: `pages/evaluation__benchmark-literacy.txt` (page id `evaluation/benchmark-literacy`)

## B02
- Topic question: What do the major LLM APIs now say about temperature and other sampling parameters on their newest models, and what fixes an ungrounded answer?
- Pages: `pages/llm-app-engineering__rag-end-to-end.txt` (page id `llm-app-engineering/rag-end-to-end`), `pages/evaluation__rag-evaluation.txt` (page id `evaluation/rag-evaluation`)

## B03
- Topic question: What is the status of the Model Context Protocol specification, and what did its current revision change about roots, sampling and logging?
- Pages: `pages/llm-app-engineering__agents-tool-use.txt` (page id `llm-app-engineering/agents-tool-use`)

## B04
- Topic question: How far apart are the list prices of the most and the least expensive current models at Anthropic and at OpenAI?
- Pages: `pages/production-ai-systems__cost-engineering.txt` (page id `production-ai-systems/cost-engineering`)

## B05
- Topic question: How much new code is AI-generated, and at which company?
- Pages: `pages/working-with-ai__why-working-with-ai.txt` (page id `working-with-ai/why-working-with-ai`)

## B06
- Topic question: May candidates use AI assistance in Anthropic's live interviews?
- Pages: `pages/working-with-ai__why-working-with-ai.txt` (page id `working-with-ai/why-working-with-ai`), `pages/llm-app-engineering__interview-craft-transfer.txt` (page id `llm-app-engineering/interview-craft-transfer`)

## B07
- Topic question: What is the status of Google's AI-assisted code-comprehension interview?
- Pages: `pages/working-with-ai__what-interviewers-test.txt` (page id `working-with-ai/what-interviewers-test`), `pages/llm-app-engineering__interview-craft-transfer.txt` (page id `llm-app-engineering/interview-craft-transfer`)

## B08
- Topic question: Can you force a tool call (tool_choice of any or tool) on current Claude models?
- Pages: `pages/llm-app-engineering__prompt-engineering-discipline.txt` (page id `llm-app-engineering/prompt-engineering-discipline`)

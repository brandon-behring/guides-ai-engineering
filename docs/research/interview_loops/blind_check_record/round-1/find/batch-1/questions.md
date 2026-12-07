# Blind check: topics

Read only the files in this folder. For each topic below, read its page files (and demo files, if
listed) and copy, verbatim, the passage that answers the topic question as the pages now answer it:
one sentence, or two or three consecutive sentences when one does not carry the answer. Copy the
text exactly as it appears in the file.

If a page also gives a different answer somewhere else, copy that passage too, into
`other_answers`.

Write `found.json` in this folder: a JSON list with one object per topic, with the keys `id`,
`page` (the page id or the demo id, exactly as listed), `quote`, `other_answers` (a list, usually
empty) and `note`.

## L01
- Topic question: Has Anthropic replaced its coding interview with interviews that use coding agents, and what does its published candidate guidance say about AI in live interviews?
- Pages: `pages/interview-loops__agentic-coding-round.txt` (page id `interview-loops/agentic-coding-round`)

## L02
- Topic question: How far has Google's AI-assisted coding interview spread, and how does Google describe it?
- Pages: `pages/interview-loops__agentic-coding-round.txt` (page id `interview-loops/agentic-coding-round`)

## L04
- Topic question: When a company's published AI rules say nothing about a round, how should a candidate read the silence?
- Pages: `pages/interview-loops__rules-of-the-round.txt` (page id `interview-loops/rules-of-the-round`)

## L05
- Topic question: In a take-home where AI is allowed, is the submission scored on its own, or only used for the conversation afterwards?
- Pages: `pages/interview-loops__take-home-and-defense.txt` (page id `interview-loops/take-home-and-defense`)

## L06
- Topic question: What do companies that allow AI on a take-home say will happen after you submit it?
- Pages: `pages/interview-loops__take-home-and-defense.txt` (page id `interview-loops/take-home-and-defense`)

## L07
- Topic question: When you validate an LLM judge, what role does people's agreement with each other play: is it a ceiling on the judge's agreement with people?
- Pages: `pages/interview-loops__eval-design-round.txt` (page id `interview-loops/eval-design-round`)
- Demo files: `demos/loops_eval_design_round_demo.json` (demo id `loops_eval_design_round_demo.json`)

## L03
- Topic question: According to Greenhouse's 2026 candidate report, what share of job seekers have already experienced an AI interview, and which job seekers does the figure describe?
- Pages: `pages/interview-loops__ai-conducted-interviews.txt` (page id `interview-loops/ai-conducted-interviews`)

## L08
- Topic question: Do the laws on AI in hiring share one rule that the candidate is told, before the tool is used, that AI is used and what it assesses?
- Pages: `pages/interview-loops__ai-conducted-interviews.txt` (page id `interview-loops/ai-conducted-interviews`)

## L09
- Topic question: Do forward-deployed engineering postings all describe the same combination of discovery with a customer, scoping under trade-offs, and evaluation?
- Pages: `pages/interview-loops__fde-decomposition-and-customer-sim.txt` (page id `interview-loops/fde-decomposition-and-customer-sim`)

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

> The cheapest current models cost about $0.15 / $0.60 per million input / output tokens and frontier models about $2.50 / $10.00, a ratio of about 16 to 1.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`, `sources/S4.txt`

## T02

> In Anthropic's current lineup (its latest-models table) and in OpenAI's (the flagship and the cost-sensitive model its models page recommends), the top model costs $8 per million input tokens and $40 per million output tokens, and the low-cost model $0.10 and $0.50 (standard rate, short prompts): an 80× ratio at both. Both price lists also carry older and specialised models outside that range.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`, `sources/S4.txt`

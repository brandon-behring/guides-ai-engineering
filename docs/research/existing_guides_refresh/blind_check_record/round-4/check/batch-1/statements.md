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

> For any task with a programmatic check - code that must pass tests, a math answer, a JSON schema, a SQL query you can execute - an executable verifier is usually the best choice: cheap and free of judge bias, provided its checks are themselves audited (test coverage, hidden tests) and repeatable: a test that depends on timing or outside state can pass one run and fail the next. A verifier inherits every gap in its tests: Chapter 8 dates an audit of a widely used coding benchmark that found flawed test cases in most of the problems it checked, a subset that models often failed to solve.

- Sources: `sources/S1.txt`

## T02

> Canary strings are planted in training data; if they surface at evaluation time, you have a leak path.

- Sources: `sources/S2.txt`

## T03

> An executable verifier is exact, free, and unbiased.

- Sources: `sources/S1.txt`

## T04

> Canary strings: a unique marker a benchmark embeds in its own published eval files. A corpus builder can drop any document that contains it, and the probability a model assigns to the marker lets you probe whether it trained on the set.

- Sources: `sources/S2.txt`

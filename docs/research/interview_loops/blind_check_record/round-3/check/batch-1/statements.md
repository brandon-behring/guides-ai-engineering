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

> Every company that publishes rules for an AI-allowed take-home says you will be questioned on it live.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`, `sources/S4.txt`

## T02

> Datadog's candidate AI guidelines list take-home assignments under where AI support may be used, and say that candidates who complete a take-home or give a presentation should expect to answer questions live about their work and be able to explain why they reached their recommendations.

- Sources: `sources/S1.txt`, `sources/S2.txt`, `sources/S3.txt`, `sources/S4.txt`

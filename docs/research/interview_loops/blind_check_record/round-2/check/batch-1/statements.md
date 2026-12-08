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

> People's agreement with each other is the ceiling for any judge: a judge cannot agree with people more often than people agree with each other.

- Sources: `sources/S1.txt`

## T02

> Every company that publishes rules for an AI-allowed take-home says you will be questioned on it live.

- Sources: `sources/S2.txt`, `sources/S3.txt`

## T03

> That number is the reference to read the judge's against, not a ceiling on it: it says how settled the labels are.

- Sources: `sources/S1.txt`

## T04

> Forward-deployed engineering postings share one combination: discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed.

- Sources: `sources/S4.txt`, `sources/S5.txt`, `sources/S6.txt`, `sources/S7.txt`, `sources/S8.txt`

## T05

> Several companies that allow AI on a take-home say, in different words, that you will have to speak to the work afterwards.

- Sources: `sources/S2.txt`, `sources/S3.txt`

## T06

> The titles vary (forward-deployed engineer, applied AI engineer, agent engineer), and so does the mix of advising and building. The combination this chapter practises (discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed) is this guide's synthesis from postings like these, not a description any one of them gives of a round.

- Sources: `sources/S4.txt`, `sources/S5.txt`, `sources/S6.txt`, `sources/S7.txt`, `sources/S8.txt`

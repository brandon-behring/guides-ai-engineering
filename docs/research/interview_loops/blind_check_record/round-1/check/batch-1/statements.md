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

> Several companies that allow AI on a take-home say, in different words, that you will have to speak to the work afterwards: expect to be asked why it is built this way, what you checked and what you would change.

- Sources: `sources/S2.txt`, `sources/S3.txt`

## T02

> In Greenhouse's 2026 Future of Hiring Employer Report (568 US hiring managers and recruiters, of 1,347 in five countries), 52% of US employers say they already use AI interviews. In its 2026 Candidate AI Interview Report (released 2026-05-01; 1,200 US job seekers, of 2,950), 63% of US job seekers say they have already experienced one.

- Sources: `sources/S12.txt`, `sources/S13.txt`, `sources/S14.txt`

## T03

> Anthropic replaced its coding interview with interviews in which candidates work with coding agents.

- Sources: `sources/S10.txt`, `sources/S11.txt`

## T04

> The laws on AI in hiring have in common that the candidate is told that AI is used, and what it assesses, before it is used rather than during the round.

- Sources: `sources/S15.txt`, `sources/S16.txt`, `sources/S17.txt`, `sources/S18.txt`

## T05

> People's agreement with each other is the ceiling for any judge: a judge cannot agree with people more often than people agree with each other.

- Sources: `sources/S1.txt`

## T06

> Nothing in writing does not mean anything goes. Treat it as a question, and ask it.

- Sources: `sources/S8.txt`, `sources/S9.txt`

## T07

> The Pragmatic Engineer reported, in a newsletter interview published 2026-11-25, that on the team of one engineer at Anthropic the coding interview was phased out after strong candidates kept failing it, and that the team, without a set replacement, is experimenting with interviews conducted together with coding agents. The report describes one team. Anthropic's published candidate AI guidance (last updated 2025-07-10) says live interviews are done without AI assistance unless Anthropic indicates otherwise.

- Sources: `sources/S10.txt`, `sources/S11.txt`

## T08

> First measure the two labellers against each other on the same items. That number is the reference to read the judge's against, not a ceiling on it: it says how settled the labels are.

- Sources: `sources/S1.txt`

## T09

> Where a defense round follows, each of these is something you can be asked about, and some rounds also score the artifacts themselves: the README, the documentation, the quality of the code and, time permitting, its tests.

- Sources: `sources/S4.txt`

## T10

> Tekedia reported in May 2026, citing an internal document reviewed by Business Insider, that Google was piloting an approved AI assistant in the code-comprehension round for junior to mid-level engineering candidates, initially with select US teams; in October 2026 it reported that Google says the changes remain part of a pilot programme. Google's own careers page on its hiring process (undated; read 2026-12-07) says "AI tools are not permitted to be used during your interviews."

- Sources: `sources/S19.txt`, `sources/S20.txt`, `sources/S21.txt`

## T11

> 63% of job seekers have faced an AI interview.

- Sources: `sources/S12.txt`, `sources/S13.txt`, `sources/S14.txt`

## T12

> Forward-deployed engineering postings share one combination: discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed.

- Sources: `sources/S5.txt`, `sources/S6.txt`, `sources/S7.txt`

## T13

> Published company defaults on AI in interviews treat silence as no AI unless the company says otherwise.

- Sources: `sources/S8.txt`, `sources/S9.txt`

## T14

> The titles vary (forward-deployed engineer, applied AI engineer, agent engineer), and so does the mix of advising and building. The combination this chapter practises (discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed) is this guide's synthesis from postings like these, not a description any one of them gives of a round.

- Sources: `sources/S5.txt`, `sources/S6.txt`, `sources/S7.txt`

## T15

> These texts do not share one rule, so do not carry the strongest of them in your head as "the law". They differ on exactly the questions above: whether you must be told before the tool is used, and told what it assesses;

- Sources: `sources/S15.txt`, `sources/S16.txt`, `sources/S17.txt`, `sources/S18.txt`

## T16

> Google has rolled out its AI-assisted coding interview company-wide.

- Sources: `sources/S19.txt`, `sources/S20.txt`, `sources/S21.txt`

## T17

> In an AI-allowed take-home, none of the submission is graded on its own; each part is only something you will be asked to talk about.

- Sources: `sources/S4.txt`

## T18

> Every company that publishes rules for an AI-allowed take-home says you will be questioned on it live.

- Sources: `sources/S2.txt`, `sources/S3.txt`

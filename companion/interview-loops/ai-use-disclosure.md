# AI-use disclosure note — a template

> For Guide 5, Ch 2 (`rules-of-the-round`), Ch 5 (`take-home-and-defense`) and Ch 6
> (`ai-conducted-interviews`). When a round allows AI and asks you to say how you used it, or when
> you are unsure whether it wants to know, write this note and put it where the reviewer reads
> first: the top of the take-home's README, or the answer box the platform gives you. It is short
> on purpose. Its job is to let a reviewer see what you decided and what you checked.

## The note

```markdown
## How I used AI on this task

**Tools:** <the assistant or agent, and the mode: chat, inline completion, agent with repo access>.
**Within the rules:** <the round's rule as it was given to you, quoted, and where it came from>.

**What I delegated**
- <task>: <why it was safe to delegate: well-specified, easy to check, low blast radius>.
- <task>: ...

**What I did myself, and why**
- <decision or component>: <why it needed your judgment: the core logic, the trade-off the task
  is about, anything you would have to defend line by line>.

**How I checked the AI's work**
- <check>: <tests written before the code, a property, a hand-traced case, a review against the
  spec>. Result: <what it caught, if anything>.

**What I changed after reviewing it**
- <what the assistant produced, what was wrong or weak, what you did instead>.

**What I would do with more time**
- <the next check or refactor, and why it matters>.
```

## Writing it well

- **Specific, not ritual.** "Generated the CSV parser; I wrote the property test that found it
  dropped quoted commas" says something. "Used AI to help with some parts" says nothing.
- **Your decisions lead.** The note is evidence for the defense round: every line under "What I
  delegated" is a line you can be asked about.
- **No claims you cannot back.** If you did not run a check, do not list it.
- **Quote the rule.** If the round's rule turns out to be stricter than you understood, a note
  that quotes what you were told is your record of acting in good faith.

## For an AI-conducted interview

An AI interviewer is a round format, not a rule about your own AI use: the round can still forbid
your assistant. Before the round, from the platform's or the company's written notice, find out:

- [ ] That the interview is conducted or scored by an AI system, and what it evaluates.
- [ ] Whether a person reviews the recording or transcript, and whether you may ask for one.
- [ ] How to request an accommodation or an alternative format, and by when.
- [ ] How the recording and transcript are stored, and for how long.

Some jurisdictions set rules for this, such as notice, consent and bias audits. Ch 6 quotes them
with dates and scope; this template only reminds you to read the notice.

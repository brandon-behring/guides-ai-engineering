# Transcript self-review — grading your own agentic session

> For Guide 5, Ch 3 (`agentic-coding-round`) and Ch 5 (`take-home-and-defense`). When a round lets
> you drive a coding assistant or agent, the interviewer may watch the session live, or a platform
> may save it for replay: what you asked for, what you accepted, what you checked and what you
> said. Record a practice session (your own prompts and the assistant's replies, plus what you
> said aloud), then grade it with this sheet. Score each line 0–2: **0** absent, **1** present but
> late or weak, **2** clear and unprompted. Grade only what an observer could see in the transcript
> and hear from you, not what you thought. Mark a line **n/a** only when the recording shows its
> situation never arose (the assistant was never wrong; there was no fix to re-test). An n/a line
> takes the score of the lowest other line in its dimension, so it neither raises nor lowers it.

The four dimensions are the series' own rubric (Working with AI, Ch 1), not an employer's
published one. The Working with AI companion's `review-rubric.md` grades the work; this sheet
grades the session.

## Technical Correctness — *did the code you kept do what the task needs?*

| Line | Look for in the transcript | Score |
|---|---|---|
| Read before accept | Each accepted change is followed by your reading of it: a question, a correction, a test | |
| Wrong turns caught | When the assistant was wrong, you noticed from evidence (a failing test, a trace), not by luck | |
| No unexplained code | Nothing in the final diff that you could not explain line by line | |

## Trade-off Awareness — *did you steer on purpose?*

| Line | Look for in the transcript | Score |
|---|---|---|
| Scoped first | Your first message pins the goal, the constraints and what is out of scope | |
| Right-sized steps | You split the work where the risk is, not into one giant request or fifty tiny ones | |
| Delegate or do | You said which parts you would write yourself, and why | |

## Evaluation Rigor — *did you have a standard before the code existed?*

| Line | Look for in the transcript | Score |
|---|---|---|
| Tests or invariants first | A test, a property or an example for the new behaviour appears before the code; a run of the existing suite does not count | |
| Checks run, not assumed | "It works" follows a run you can point to, not the assistant's word | |
| Regressions guarded | After a fix, you re-ran what passed before | |

## Communication — *could a listener follow you without the screen?*

| Line | Look for in the transcript | Score |
|---|---|---|
| Intent out loud | You said what you were about to ask for and why, before you asked | |
| Decisions narrated | Each accept, reject or rewrite came with a sentence of reasons | |
| Owned the result | No "the AI did that"; you speak for every line that stayed | |

## Totals

- Sum each dimension (0–6). Count the **round's weighted dimension twice**: Evaluation Rigor for
  an agentic coding round (Ch 3), Communication for a take-home defense (Ch 5), and for any other
  round the dimension its chapter weights. Total: ___ / 30.
- **Into the Ch 12 grid,** a dimension enters its 0–2 cell as its lowest line, not its sum.
- **Read the lowest line, not the total.** Find the first moment in the transcript where that line
  went wrong, and rehearse that moment: the same task, the same point, done the way a 2 would do
  it.
- **Time to first test.** Note how many minutes passed before the first test or invariant for the
  new behaviour appeared. A run of the existing suite does not count; it is the baseline, a separate
  step. If it was most of the session, Evaluation Rigor is your rehearsal target whatever the scores
  say.

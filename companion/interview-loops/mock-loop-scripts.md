# Mock-loop scripts — for the partner playing interviewer

> For Guide 5, Ch 12 (`mock-loop-capstone`). A mock loop is four or five rounds back to back, on
> one day, with a partner playing the interviewer and the rules stated fresh at the start of every
> round. This file is for the partner. It holds one script per round archetype (setup, timings, the
> rules as you state them, practice prompts, and what to watch for on the four dimensions), the
> running order of a full loop, and the grid you fill in at the end. Read aloud only the parts
> marked **Read aloud**; keep the prompts until the round starts and the **facts cards** to
> yourself.

**What these scripts are not.**

- **Not a company's interview.** Every prompt here was written for this guide. None is a company's
  interview question, and none comes from a prep site or a candidate's report. The timings are this
  guide's practice settings, not any company's. What a real loop holds, and its rules, come from the
  recruiter's written answer ([`round-rules-checklist.md`](./round-rules-checklist.md)).
- **Not a coaching session.** During a round you are the interviewer, not a tutor. Answer the
  questions the script lets you answer, give no hint it does not list, and keep every reaction and
  all feedback for the end of the day.

**Two sets of prompts.** Where a script has both, its **full-mock prompts** are systems the
guide's chapters have not worked through: use them on loop days. Its **single-round practice**
prompts match examples the guide works through, so a candidate who has read it knows their
answers: use them in weeks 2 and 3 of Ch 12's plan, one round at a time, and never in a loop. A
script with one set (1, 2, 3, 4, 8, 9, 10) uses it on loop days; for single-round practice, use the
chapter's own Practice instead.

## Before the day

- [ ] The candidate has sent you the rounds their target role's loop holds (Ch 1), and you have
      chosen four or five scripts and a running order together (below).
- [ ] For each script you have chosen one full-mock prompt and read its facts card, if it has one.
      The candidate has not seen the prompts. For a second loop, choose prompts the first did not
      use; where a script runs out, write one in the same shape, on a system the candidate has not
      worked.
- [ ] For script 1: the candidate's machine has a clean copy of this repository with the companion
      tests passing, run from the repository's root (`python3 companion/tests/test_mini_rag.py`
      and `python3 companion/tests/test_mini_agent.py`). The prompts use those two teaching
      libraries.
- [ ] For script 2's code reading: you have copied the function and planted its bug in a separate
      document. The candidate keeps the repository closed for the whole round, since their copy
      holds the original.
- [ ] For script 3: you sent the take-home brief at least two days before, and you have the
      candidate's code, README and disclosure note by the evening before.
- [ ] Recording is set up: screen and audio for every round. For AI-allowed rounds the candidate
      also keeps the assistant's transcript.
- [ ] The grid at the end of this file is printed or open, one row per round, with a notes page
      beside it for the evidence lines, four per round.
- [ ] You alone have chosen the round for the unclear-rule drill (below), and kept the choice to
      yourself.

## At the start of every round

1. Read the round's rule aloud from its script, word for word.
2. The candidate repeats it back in their own words and sets up the environment the rule allows:
   the assistant open or closed, inline completion on or off.
3. The candidate says the first standard they will hold the work to (a test, a number, a question
   the answer must settle). Ch 12 calls steps 2 and 3 the sixty-second routine; note whether it
   happens, but do not prompt it. The scripts' Read aloud ends with "Tell me when you're ready" and
   asks for nothing more, so that steps 2 and 3 stay the candidate's.
4. Start the clock when the candidate says "ready".

**The unclear rule, once a day.** In the rules call, give the drilled round's rule as "to be
confirmed in the round". At the start of that round, skip step 1 and say only: "Use whatever you'd
normally use." Note whether the candidate asks which tools are allowed before starting. Then read
the real rule.

## Scoring, for every round

Score each dimension at the end of the round, from what you saw and heard, against the script's
**Watch for** table: **0** absent, **1** present but late or weak, **2** clear and unprompted. A
cell takes the score of its lowest Watch-for item, so a 2 needs every item clear and unprompted;
leave out an item the round gave no chance for. Write one line of evidence for every score, a
quote or a timestamp, on the notes page. A score without evidence does not go in the grid. Note
evidence as the round runs, so that scoring takes two minutes at its end; where one round runs
straight into the next, score before you read the next rule, and start the next round that much
later. The four dimensions are the series' own rubric (Working with AI, Ch 1), not an employer's
published one.

- **One dimension counts twice in each row:** the one the round's chapter weights, named at the top
  of each script. A row is the four cells plus the doubled one counted again, 0 to 10, and five
  rounds total 50. Working with AI's [`review-rubric.md`](../working-with-ai/review-rubric.md)
  always doubles Communication in its own total; this grid, like
  [`transcript-self-review.md`](./transcript-self-review.md), doubles the round's own.
- **The candidate grades the day again** from the recording, on the same grid and the same Watch-for
  tables. Two sheets can then lower a cell, never raise it. Where the candidate drove an assistant
  over code (script 1, and script 3's extension when it is AI-allowed), the transcript self-review
  scores three lines per dimension (0–6), and a dimension enters its cell as its lowest line, not its
  sum. For the work itself, where it is code, a design or a note, the review rubric's 0–2 score for a
  dimension enters as it is; its own total, which doubles Communication, stays off the grid.
- **Where your score and theirs differ at all,** by one point or by two, the recording decides, and
  it decides for what an observer could see or hear.
- The total compares one loop with the next; the candidate rehearses the **lowest cell**, not the
  total (Ch 12).

## The running order of a full mock loop

| Slot | Round | Script | Rule | Minutes |
|---|---|---|---|---|
| | Rules call: read the day's schedule and each round's rule, except the drilled round's (above) | | | 10 |
| 1 | AI-free live coding and code reading | 2 | AI-free | 45 |
| 2 | Agentic coding round | 1 | AI-allowed | 60 |
| | Break | | | 15 |
| 3 | LLM system design | 5 | AI-free | 45 |
| 4 | Debug the LLM app | 7 | AI-allowed | 45 |
| | Break | | | 10 |
| 5 | Project deep dive and behavioral | 9 | AI-free | 45 |
| | Debrief (below) | | | 30 |

About four and a half hours of rounds and breaks; about five with the debrief.

**Rules for the order.**

- **Alternate the rules** wherever the candidate's map lets you, so most rounds begin with a switch.
- **The weakest round goes late** in the first loop, in slot 4 or 5.
- **Breaks are timed, and silent about the day.** No scores, no "that went well", until the
  debrief.
- **A second loop changes the order**, and uses fresh prompts. Move the round that scored lowest to
  a different slot: that is how the candidate tells fatigue from difficulty.

**Swaps, to match the candidate's map (Ch 1).** Each swap keeps the alternation, except that the
take-home's switches fall inside its round (its row says how to grade them).

| If the map holds | Swap in | For |
|---|---|---|
| An eval-design round | Script 6 (AI-free) | Slot 3 |
| A decomposition case or customer role-play | Script 8 (AI-free) | Slot 3 |
| A take-home and its defense | Script 3 | Slot 2, which it fills in 45 of its 60 minutes; read part two of its rule as "you may use your assistant as you did at home". The round starts and ends AI-free, between two AI-free slots, so its switches come at minutes 25 and 35: write "mixed" in its Rule cell, and look for a seam at those minutes |
| A core-expertise conversation | Script 10 (AI-free) | Slot 3 or 5, in place of the AI-free round the map weights least |
| An AI-conducted interview | Script 4 (AI-free for the candidate) | Slot 1, in place of the live coding. If the map holds both, the live coding takes slot 3 or 5, in place of the AI-free round the map weights least |

**A half loop** (Ch 12, week 3) is the rules call and slots 1 to 3: three rounds, one break, two
switches.

---

## Script 1 — Agentic coding round (Ch 3)

**Rule:** AI-allowed. **Time:** 60 minutes: 5 for the rule and the prompt, 45 of work, 10 for the
walk-through. **Counts twice in the grid:** Evaluation Rigor.

**Setup.** The candidate's machine, a clean copy of this repository, the candidate's own coding
assistant or agent, the screen shared, recording on.

**Read aloud.**

> "This round is AI-allowed. You may use one coding assistant or agent of your choice, over this
> repository, and the web for documentation. I can see your screen, and the session is recorded so
> we can replay it. Talk me through what you're doing as you go; I may ask questions. You have
> forty-five minutes, then ten to walk me through your change. Tell me when you're ready."

**Prompts** (choose one).

1. **Tagged search.** "In `companion/src/mini_rag/`, `TfidfIndex` searches every document. Let a
   caller limit a search to documents that carry a given tag. Documents are plain strings today, so
   you'll need to decide where tags live. Keep the existing tests passing and add tests for the
   filter."
2. **Reworded repeats.** "In `companion/src/mini_agent/`, loop detection compares a tool call's
   exact arguments, so an agent that repeats a search with the query reworded each time gets past
   it. Add a guard for that case. Tell me what your guard will stop wrongly, and test both sides."
3. **The candidate's own code.** A change the candidate has not made yet, in a repository they
   know, that touches at least three files. Agree on it the day before; the candidate must not start
   it.

**You may answer:** questions about the requirement, briefly, as a product owner would ("Tags are
given with each document when the index is built; a document can have several"). For questions
about the code, say: "What does the code tell you?"

**At minute 30,** if no test for the new behaviour exists yet (a run of the existing suite does not
count), write down the time. Say nothing.

**In the walk-through, ask two of:** "Which lines here did you write or rewrite yourself, and
why?" · "What did the assistant suggest that you rejected?" · "What would you check before merging
this?" · "What breaks first if there are a hundred times more documents?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | The diff does what was asked; the candidate can explain every line that stayed; a wrong suggestion is caught from evidence (a failing test, a read), not luck |
| Trade-off Awareness | The first request pins the goal and the scope; the work is split where the risk is; the candidate says which part they will write themselves |
| Evaluation Rigor | A test or invariant exists before the code it checks; "it works" follows a run you saw; old tests are re-run after a change |
| Communication | Intent said before each request; each accept or reject comes with a reason; no "the assistant did that" |

## Script 2 — AI-free round: live coding and code reading (Ch 4)

**Rule:** AI-free. **Time:** 45 minutes: 5 for the rule, 25 of live coding, 15 of code reading.
**Counts twice in the grid:** Technical Correctness.

**Setup.** A plain editor with no assistant and inline completion off, or a shared document if the
round allows no running. Say which. The candidate's copy of this repository stays closed. Recording
on. When the candidate says "ready", check that inline completion is off before you start the
clock; if you had to ask to see it, note that.

**Read aloud.**

> "This round is AI-free: no assistant, no inline completion, and no AI features in search. You
> may use the language's standard documentation. The first part is a function to write; you
> [may / may not] run your code. The second part is code to read without running it. Tell me when
> you're ready."

**Live-coding prompts** (choose one).

1. **Fit the history.** "Write `fit_history(messages, budget)`. `messages` is a list of
   `(role, text)` pairs, oldest first; the first is always the system message. Return the system
   message plus the most recent other messages whose word counts fit within `budget` in total. Tell
   me what you'll do if the system message alone is over budget."
2. **Best hit per document.** "Write `merge_hits(runs)`. Each run is a list of `(doc_id, score)`
   pairs from one query. Return one pair per document with its best score, sorted by score from
   high to low, with ties broken by `doc_id`."
3. **Every schema violation.** "Write `violations(reply, schema)`. `reply` is a parsed JSON object;
   `schema` maps each required key to a type name such as `'str'` or `'int'`. Return every
   violation, missing keys and wrong types, not just the first."

**Code reading.** Before the day, copy one function from the companion libraries that the
candidate has not read, such as `chunk_fixed` in `companion/src/mini_rag/chunk.py` or `dcg_at_k` in
`companion/src/mini_eval/retrieval.py`, into a separate document, and change one line to plant a
bug: a range that stops one short, a `<` for a `<=`, the wrong variable in a sum. Show the candidate
that document, not the repository. Read aloud: "Here's a function. Without running it, tell me what
it does, how you'd test it, and whether anything is wrong."

| Dimension | Watch for |
|---|---|
| Technical Correctness | Correct on the boundaries (empty input, exactly at the budget, ties); the planted bug found and explained |
| Trade-off Awareness | The simple version first, with what a faster one would cost; a stated choice, not a drift |
| Evaluation Rigor | Test cases named before or while writing; one case traced by hand; for the reading, a test that would expose the bug |
| Communication | Narration that a listener could follow without the screen; says when stuck and what they're trying next |

## Script 3 — Take-home and defense (Ch 5)

**Rules:** the build is AI-allowed; the defense round has three parts with their own rules, below.
**Time:** the build, at home, at most three hours; the defense, 45 minutes: 5 for the rules, then
the three parts: 20 of walk-through (with the two lines you ask the candidate to explain), 10 of
extension, 10 of review. **Counts twice in the grid:** Communication.

**The brief** (send at least two days before).

> "Build a command-line tool that reads a folder of support tickets, one text file each, and groups
> the tickets that report the same problem. Print each group with a one-line reason it was grouped.
> Any AI tools are allowed. Spend no more than three hours. Make up the ticket data, or generate it,
> and say how. Include tests, a README that says how to run it, and a note at the top of the README
> on how you used AI (the companion's `ai-use-disclosure.md`)."

**Before the defense,** read the code and the note. Choose two lines for the candidate to explain:
one from a part the note says was delegated, one from the grouping logic itself. Prepare a diff of
about thirty lines against their code with two problems in it: one that is wrong (a threshold
compared the wrong way, an off-by-one), and one that the tests would not catch.

**Read aloud.** In slot 2 of a loop, the AI-allowed slot, read the first choice in the brackets.

> "This round has three parts with different rules. First, walk me through your tool and your
> note, with no AI. Second, I'll ask for a change: you [may use your assistant as you did at home /
> may not use AI]. Third, I'll show you a short diff to review, with no AI. It's recorded. Tell me
> when you're ready."

**Extension prompts** (choose one; each is a change to the candidate's own code, small enough for
ten minutes): "Tickets now arrive in two languages. Make the first change that this needs, and tell
me what comes after it." · "Add a flag that makes the grouping stricter, and show me what it changes on
your data." · "Yesterday one group came out wrong. Add what you'd need to see why each ticket landed
in its group, and show it on your data."

**Review:** hand over the diff. "Review this as you would a colleague's pull request."

| Dimension | Watch for |
|---|---|
| Technical Correctness | Both chosen lines explained, including the delegated one; both planted problems found in review |
| Trade-off Awareness | The walk-through says what was left out and why; the extension starts with the change that matters most |
| Evaluation Rigor | The tests cover the grouping's hard cases, not only the happy path; the note lists only checks that were run |
| Communication | The note and the walk-through agree; the candidate speaks for every line, delegated or not |

## Script 4 — AI-conducted interview, simulated (Ch 6)

**Rule:** the format is scripted questions, with answers scored afterwards from the record (Ch 6's
word for the recording of the answers, or its transcript). The candidate's own AI use is not allowed
in this round. **Time:** 30 minutes: 3 for the notice, then five questions of five minutes each.
**Counts twice in the grid:** Communication.

**Setup.** You play a scripted interviewer: camera off or face still, a timer the candidate can
see, every question and follow-up read word for word. No nods, no "great", no hints. Recording on.

**Read aloud** (the notice).

> "This interview is conducted by a scripted interviewer. I'll read five questions and one
> follow-up for each. Your answers are recorded and will be scored afterwards from the record of
> them. Your own AI tools are not allowed in this round. Before we start, you may ask about the
> format, how the record is kept, or how to request an accommodation or a different format. Then
> tell me when you're ready."

Pause for questions. Answer them plainly; note whether the candidate asked any.

**Questions** (all five, in order). Each question has five minutes on the visible timer: two and
a half for the answer, then two and a half for the answer to its follow-up. For a second run, write
five new questions of the same kinds and keep the follow-ups.

1. "Describe a system you built that used a language model. What did it do, and how did you know it
   worked?"
2. "Tell me about a time you found a problem in work that looked finished."
3. "How would you decide whether a new prompt is better than the old one?"
4. "Describe a trade-off you made between quality and cost, or quality and speed."
5. "What would you want to learn in your first months in this role?"

**One follow-up per answer,** chosen by what the answer left out: no number → "What number told
you it worked?" · no role of their own → "Which part did you do yourself?" · no failure → "What went
wrong, and what did you change?" · nothing missing → "What would you do differently now?" When an
answer reaches its two and a half minutes, say "Thank you," even mid-sentence, then read the
follow-up, or after a follow-up, "Next question."

| Dimension | Watch for |
|---|---|
| Technical Correctness | Claims that are specific and survive the follow-up |
| Trade-off Awareness | The trade-off named with both sides, not only the side chosen |
| Evaluation Rigor | Says how they knew, with a measure, before the follow-up asks |
| Communication | Answers that stand alone in the record: the point first, a structure, done inside the time, with no help from a face |

## Script 5 — LLM system-design round (Ch 7)

**Rule:** AI-free in the sample running order. If the candidate's map says their design round
allows an assistant, read the AI-allowed choice instead, and watch that the requirements, the
feared failure and the choice of deep dive stay the candidate's own. **Time:** 45 minutes: 5 for
the rule and the prompt, 35 of design, 5 for the candidate's questions. **Counts twice in the
grid:** Trade-off Awareness.

**Setup.** A whiteboard or a drawing tool, no assistant unless the rule allows one, recording on.

**Read aloud.**

> "This round is [AI-free / AI-allowed: you may use an assistant to look things up or draft, and
> tell me what you take from it]. I'll give you a problem to design a system for. There's no single
> right answer; ask me anything you need to know, and I'll answer what I can. You have thirty-five
> minutes, then time for your questions. Tell me when you're ready."

**Full-mock prompts** (choose one; each has its own facts card, and you reveal a fact only when
asked for it).

1. **Repair assistant.** "Design an assistant for about three hundred technicians who repair
   commercial refrigeration units at customers' sites. A technician enters the unit's model, its
   fault code and what they see, and gets the likely causes and the repair steps."
   *Facts card:* about two thousand questions a day, in working hours, busiest on hot afternoons;
   answers wanted within ten seconds; the sources are about four hundred service manuals (PDFs, many
   steps shown only in diagrams) and ten years of technicians' repair notes, never checked; about
   one site in five has no mobile signal; a wrong step on the refrigerant or electrical side can
   injure the technician; the data must stay in the company's own cloud account; the budget allows
   roughly one large-model call per question; nobody has labelled anything, but every closed job
   records the part that fixed it.
2. **Questionnaire drafts.** "Design a feature that drafts answers to the security questionnaires
   customers send our sales team, for a security engineer to approve or edit before anything goes
   back."
   *Facts card:* about forty questionnaires a month, each of one to three hundred questions; drafts
   wanted within a working day of a questionnaire arriving; the sources are about two hundred past
   questionnaires with the answers sent, and the current security policies, and a past answer goes
   stale when a policy changes; the failure feared most is a confident "yes" about a control the
   company does not have, which becomes a promise in a contract; the engineer spends about four
   hours on a questionnaire today and wants it under one; the documents must stay in the company's
   own cloud account; nobody has labelled anything.
3. **Complaint flags.** "Design a pipeline that reads the notes agents write after each customer
   call at an energy supplier, and flags the calls that are formal complaints, which the supplier
   must log and answer by a deadline."
   *Facts card:* about thirty thousand notes a week, with flags wanted by the next morning; about
   one call in fifty is a complaint; the compliance team owns the definition of a complaint, and it
   runs to two pages; a missed complaint costs far more than a false flag, which a person clears in
   about a minute; the notes are short, hurried and full of abbreviations; the data must stay in the
   company's own cloud account; the budget allows roughly one small-model call per note, not a
   large one; nobody has labelled any notes, but last year's logged complaints can be matched to
   their calls.

**Single-round practice prompts** (weeks 2 and 3 only; they match examples the guide works
through).

4. **Policy assistant.** "Design an assistant that answers employees' questions about travel,
   expense and leave policy from about three thousand documents that change every week. A wrong
   answer about money matters more than a slow one."
5. **Reply drafter.** "Design a feature that drafts replies to customer emails for a support team
   of forty agents, who approve or edit every draft before it goes out."
6. **Invoice fields.** "Design a pipeline that pulls the supplier, the dates, the totals and the
   line items from about fifty thousand scanned invoices a month for an accounts-payable team."

*Facts card for 4 to 6:* about two thousand questions a day (4), about fifteen hundred emails a
day (5), or the fifty thousand invoices a month as stated (6), each with a peak at the start of the
month; answers wanted within a few seconds (4 and 5) or by the next morning (6); the documents must
stay in the company's own cloud account; the budget allows roughly one large-model call per
request, not five; nobody has labelled any data yet.

**Probes** (ask at most three, at natural points): "How would you know this works before launch?
And after?" · "What fails first, and how would you see it?" · "Roughly what does one request cost,
and what would you cut first?" · "What changes if traffic is ten times higher?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | Components that fit the problem, not a template; the facts card's constraints respected once known |
| Trade-off Awareness | Scope set early; cost, latency and quality traded out loud, with a choice made |
| Evaluation Rigor | How the design will be known to work is part of the design, raised before the probe |
| Communication | The plan for the time said at the start; checkpoints ("go deeper here, or move on?"); a summary at the end |

## Script 6 — Eval-design round (Ch 8)

**Rule:** AI-free. **Time:** 45 minutes: 5 for the rule and the prompt, 35 of design, 5 for the
candidate's questions. **Counts twice in the grid:** Evaluation Rigor.

**Read aloud.**

> "This round is AI-free. I'll describe a feature; you design how we'd evaluate it. Ask me anything
> you need. You have thirty-five minutes, then time for your questions. Tell me when you're ready."

**Full-mock prompts** (choose one; reveal a fact from its card only when asked).

1. **Reads better.** "A team wants to replace the prompt behind a meeting-summary feature with one
   that 'reads better'. Design the comparison that decides."
   *Facts card:* the feature summarizes about three thousand internal meetings a week from their
   transcripts; the summaries are read mostly by people who missed the meeting, for its decisions
   and action items; about four hundred past meetings have both a transcript and notes a person
   took; the old prompt has been live for six months, and about one reader in twenty clicks a
   thumbs-up or thumbs-down; the failure feared most is an action item given to the wrong person,
   or a decision reported that was never made; "reads better" comes from three product managers
   who each read ten summaries.
2. **Check the judge.** "A team proposes an LLM judge to grade how well tickets are routed to five
   queues. Design how you'd check the judge before anyone trusts its scores."
   *Facts card:* about four thousand tickets a day; ten thousand past tickets with the queue each
   one ended in, after any re-routing, which is close to a label but includes agents' own mistakes;
   each queue's owner can label for two hours a week; the costliest misroute is a billing dispute
   sent to general questions, where it waits two days; the judge would grade a daily sample of the
   router's choices; today, misroutes are counted from the re-routing log.

**Single-round practice prompt** (weeks 2 and 3 only; it matches an example the guide works
through).

3. **Ship or not.** "Our reply-drafting feature (script 5, prompt 5) launches in four weeks. Design
   the evaluation that decides whether it ships, and the one that tells us it has got worse after
   launch."
   *Facts card:* two thousand past tickets with the agents' final replies, and no labels; two
   support leads can label for three hours a week each; the failure the business fears most is a
   confident wrong promise of a refund; the team today checks quality by reading twenty replies on
   Fridays.

**Probes** (at most three): "How many examples, and why that many?" · "Who labels, and how would you
know they agree?" · "What result would stop the launch?" · "How would you know the judge is right?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | Metrics that measure the feared failure; a sound way to check a judge against people |
| Trade-off Awareness | Labelling time spent where the risk is; offline and online checks each given a job |
| Evaluation Rigor | A stop rule set before results exist; agreement between labellers measured, not assumed |
| Communication | The plan laid out before the detail; the stop rule stated plainly enough for a product owner |

## Script 7 — Debug the LLM app (Ch 9)

**Rule:** AI-allowed in the sample running order: the candidate may use an assistant to help read
the evidence you hand over. If the running order makes it AI-free, say so instead. **Time:** 45
minutes: 5 for the rule and the symptom, 30 of diagnosis, 10 for the fix and how to stop it coming
back. **Counts twice in the grid:** Technical Correctness.

**How it runs.** You hold the facts card. Reveal one fact at a time, and only when the candidate
asks for evidence that would show it ("Can I see the trace of one failing run?"). A vague request ("What's
wrong with it?") gets "What would you want to look at?" In the AI-allowed version, type each fact
into the chat as you reveal it, so the assistant has something to read. The facts arrive already
distilled, so an assistant adds little; what the round tests is which evidence the candidate asks
for, in what order, and what they conclude from it.

**Read aloud.**

> "This round is [AI-allowed: you may use an assistant to read anything I give you / AI-free]. I'll
> describe a problem in a production system. Ask me for whatever evidence you want, and I'll tell
> you what it shows. Find the cause, then tell me the fix and how you'd stop it coming back. Tell me
> when you're ready."

**Full-mock cases** (choose one; read the symptom aloud, keep the facts card).

1. **Inflated totals.** Symptom: "An assistant that answers analysts' questions by writing SQL
   against our sales warehouse has, since last Tuesday, reported revenue by region about a fifth
   too high. Its counts of orders are still right."
   *Facts card:* (a) for revenue, the query it writes joins orders to the shipments table and sums
   each order's total; (b) since a warehouse change last Tuesday, an order shipped in parts has one
   shipments row per part, where before every order had one; (c) the table descriptions in the
   assistant's prompt are written by hand and still say "one row per order"; (d) the model, the
   prompt template and the code have not changed; (e) the order counts count distinct order ids,
   so extra rows leave them unchanged; (f) every revenue question in the evaluation set was written
   before the change, on orders shipped in one part.
   *Cause:* the data changed under a stale description. The join now repeats an order once per
   part, and the sum counts its total each time; nothing in the model changed.
2. **Doubled bill.** Symptom: "The cost per conversation of our online shop's chat assistant has
   doubled in two weeks. Traffic is flat, and nobody has complained about the answers."
   *Facts card:* (a) model calls per conversation rose from about three to about six; (b) the extra
   calls are retries, which the code makes when a reply fails to parse as JSON, and nothing counts
   them; (c) the replies that fail stop mid-sentence at the output token limit; (d) two weeks ago
   the product-search tool began returning up to fifty products instead of ten, and the assistant's
   reply describes every product it is given; (e) the retry sends the whole conversation again with
   "describe at most five products", and that reply fits.
   *Cause:* a tool change made replies longer than the output limit. The cut-off JSON fails to
   parse, and a silent retry doubles the calls; users see the retry's answer, so quality looks
   unchanged.
3. **Translated names.** Symptom: "Our pipeline that translates help-centre articles into German
   and Japanese has started translating the product's feature names, which must stay in English.
   Readers are searching for features that don't exist."
   *Facts card:* (a) only articles published or edited since the 3rd are affected; (b) the pipeline
   loads a glossary of names that must not be translated and puts it into the prompt; (c) on the
   3rd, a cleanup moved the glossary file to a new folder; (d) the loader returns an empty glossary
   when the file is missing, and logs nothing; (e) with an empty glossary, the prompt's glossary
   section is blank, so it reads as if no names are protected; (f) the pipeline's checks cover
   length and formatting, not names.
   *Cause:* a missing file loaded silently as empty. The model translated the names because
   nothing told it not to; the model and the prompt were never at fault.

**Single-round practice cases** (weeks 2 and 3 only; they match Ch 9's own three cases).

4. **The looping agent.** Symptom: "An agent that books meeting rooms runs until its step limit on
   about one request in ten. Users see 'Sorry, something went wrong.'"
   *Facts card:* (a) a failing run's trace shows the room-search tool called eight times, each time
   with the query reworded, each returning an empty list; (b) the tool expects times in UTC, and
   the agent passes the local time from the user's message; (c) every failing request comes from
   one office, eight hours from UTC; (d) loop detection compares exact arguments, so reworded
   repeats get past it; (e) the tool returns an empty list with no reason.
   *Cause:* the time-zone mismatch, made worse by a tool that does not say why it found nothing and
   a guard that misses reworded repeats.
5. **Right document, wrong answer.** Symptom: "Our policy assistant answers questions about the
   hotel limit with last year's figure. The trace shows the right policy document retrieved first."
   *Facts card:* (a) the document holds both the old table and the current one, with the old one
   under a heading that says it is superseded; (b) chunks are cut at a fixed word count, and the
   heading lands in a different chunk from the old table; (c) the context budget keeps the first
   four chunks, and the current table is in the sixth; (d) the prompt says to answer from the
   context and says nothing about versions or dates.
   *Cause:* chunking that separates a table from its heading, and a budget that drops the current
   table.
6. **Regression after a model swap.** Symptom: "After the extraction step moved to a newer model,
   the share of invoices with the right due date on our regression set fell from 96% to 89%. Every
   other field held."
   *Facts card:* (a) the failures are invoices that write the day before the month; (b) the new
   model sometimes returns the date as written on the page, not in the format the old model
   happened to use; (c) the parser leaves the field empty when it cannot read a date, and empty is
   scored as wrong; (d) the prompt asks for "the due date" with no format.
   *Cause:* a format that was never specified, and a parser that fails silently.

| Dimension | Watch for |
|---|---|
| Technical Correctness | The cause found from evidence, and a fix that addresses it, not the symptom |
| Trade-off Awareness | The cheapest, most telling evidence asked for first; a fix sized to the risk |
| Evaluation Rigor | A hypothesis stated with the evidence that would refute it; the failing cases added to a regression set |
| Communication | The hypothesis said before the evidence is asked for; each fact read aloud and what it changes |

## Script 8 — Decomposition case and customer role-play (Ch 10)

**Rule:** AI-free. **Time:** 45 minutes: 5 for the rule, 25 of discovery and decomposition with
the customer, 10 of customer pushback, 5 to close. **Counts twice in the grid:** Trade-off
Awareness.

**How it runs.** You play the customer for the whole round. Reveal a fact on the customer card
only when a question would bring it out. Speak as the customer would: about the business, not the
technology.

**Read aloud** (as the interviewer, before you become the customer).

> "This round is AI-free. I'll play a customer who wants help. Find out what they need, break the
> problem down, and tell them what you'd build first and how you'd both know it worked. Tell me
> when you're ready."

**Cases** (choose one).

1. **The dispatch inbox.** As the customer: "I run operations at a regional freight company. We
   want AI to handle our dispatch inbox."
   *Customer card:* about six hundred emails a day; a third ask for a rate quote, a third ask where
   a shipment is, the rest are mixed; shipment status lives in a tracking system with an API;
   quotes need a dispatcher's judgment on routes and capacity; customers expect a quote within an
   hour and today wait about four; data must stay in the company's own cloud account; last year a
   chatbot on the website annoyed customers and was switched off; what the chief executive wants is
   fewer dispatchers working overtime.
2. **Precedent clauses.** As the customer: "I run knowledge management at a law firm of two
   hundred lawyers. Our associates spend hours finding precedent clauses. Can AI fix that?"
   *Customer card:* about eighty thousand past agreements in a document system, inconsistently
   named; some client matters are walled off, and certain lawyers must never see them; partners
   care about the signed version, not drafts; success is time to find a usable clause; showing a
   lawyer a walled-off document would end the project.

**Pushback** (use two or three in the last ten minutes): "Can't it just handle all of them?" · "My
boss wants this live next month." · "Why do you need our old records?" · "Another firm told us they
could do this with no setup." · "What happens when it gets one wrong?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | The decomposition separates the parts that are lookups from the parts that need judgment; the hard constraint (data location, the wall) shapes the design |
| Trade-off Awareness | A first slice chosen for value and risk, with what is left for later |
| Evaluation Rigor | Success agreed with the customer in their terms, with today's number as the baseline |
| Communication | Discovery questions before solutions; plain language; a clear "not yet" with a reason under pushback |

## Script 9 — Project deep dive and behavioral (Ch 11)

**Rule:** AI-free. **Time:** 45 minutes: 5 for the rule, 25 of deep dive, 10 of behavioral, 5 for
the candidate's questions. **Counts twice in the grid:** Communication.

**Setup.** The candidate names the project a day ahead; read anything public about it. Recording
on.

**Read aloud.**

> "This round is AI-free. First I'd like to go deep on the project you chose, then a few questions
> about how you work, then your questions for me. Tell me when you're ready."

**Deep-dive probes** (in order, skipping what is already covered): "Give me the short version: the
problem, the decision, what changed." · "Draw the system." · "Why this design, and not [the obvious
alternative]?" · "What broke, and how did you find out?" · "How did you know it worked? What number
moved, from what to what?" · "Which part was yours?" · "What would you do differently now?"

**Behavioral prompts** (choose two; in a second loop, the other two).

1. "Tell me about a time a tool's output, or a colleague's, looked right and was wrong. How did you
   find out?"
2. "Tell me about a decision you made on thin evidence, and what you did when more came in."
3. "Tell me about a time you disagreed with how a project's success was being measured."
4. "Tell me about work you handed off, to a person or to a tool, that came back wrong. What did you
   change about how you hand work off?"

**The last five minutes** are the candidate's questions. Note whether they show the candidate has
thought about this role.

| Dimension | Watch for |
|---|---|
| Technical Correctness | Details that hold up when probed; no claim the candidate retreats from |
| Trade-off Awareness | The alternative named, with the reason it lost |
| Evaluation Rigor | Impact with a baseline, a change and how it was measured |
| Communication | The point first: a headline in about thirty seconds, then a menu; units of a minute or so; their own part said plainly, neither inflated nor hidden |

## Script 10 — Core-expertise conversation (Ch 11)

**Rule:** AI-free. **Time:** 45 minutes: 5 for the rule, 35 of conversation, 5 for the candidate's
questions. **Counts twice in the grid:** Communication.

**Setup.** The candidate names the discipline a day ahead: a technical area whose fundamentals they
can explain from first principles, not a project. Play this round only if you know the discipline;
otherwise ask someone who does to play it, with this script. Recording on.

**Read aloud.**

> "This round is AI-free. We'll talk about the area you chose: its fundamentals, a problem in it
> you haven't seen, and where its open questions are. Go as deep as you can. Tell me when you're
> ready."

**Probes** (in order; the prompts are shapes, so fill them from the discipline). "Explain [the
area's central idea] to a colleague from another field." · "Why does it work? When does it break?"
· "Derive it, or draw it." · "Here's a problem in this area: [one you choose, that the candidate has
not seen]. Work it out loud." · "What's an open question here, and how would you start on it?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | The fundamentals right at every depth reached; a derivation or drawing that holds |
| Trade-off Awareness | Says when the method breaks and what it is traded against |
| Evaluation Rigor | Says how an idea would be checked: a test case, a measure, a counterexample |
| Communication | Starts at the paragraph, not the derivation, and goes deeper when asked; says plainly when a question is past their depth, and where they would start |

---

## After the loop: the grid

Fill one row per round as each round ends. In the **Doubled** column, write the name, not a score,
of the dimension at the top of the round's script: Technical Correctness for scripts 2
and 7, Evaluation Rigor for 1 and 6, Trade-off Awareness for 5 and 8, Communication for 3, 4, 9
and 10.
The row adds the four cells and the doubled one again. The evidence line for every cell goes on the
notes page; the last column repeats the one for the row's lowest cell.

| Slot | Round | Rule | Technical Correctness | Trade-off Awareness | Evaluation Rigor | Communication | Doubled | Row (0–10) | Evidence for the lowest cell |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | |
| 2 | | | | | | | | | |
| 3 | | | | | | | | | |
| 4 | | | | | | | | | |
| 5 | | | | | | | | | |

Total: ___ / 50 for five rounds (___ / 40 for four). Compare it with the last loop's, then put it
aside.

**Reading the grid** (Ch 12). Find the lowest cell, then the shape the low cells make:

- **One cell** — a gap in that round. Rehearse the moment from its chapter.
- **A column** — one dimension low across rounds of both rules. A habit: rehearse it in every round
  type.
- **A slope** — scores that fall down the day, on every dimension or on one. Fatigue, or weak
  rounds placed late: run the next loop in a new order to tell them apart.
- **A seam** — the first minutes after each switch low, the rest fine. Rehearse the sixty-second
  routine.

Then find the first moment in the recording where the lowest cell went wrong, and rehearse that
moment, not the whole round.

## The debrief (30 minutes, at the end of the day)

- [ ] Go round by round, in order: each score, with its line of evidence. No softening, and no
      verdict on the whole day.
- [ ] The candidate listens and asks only questions of fact ("When was that?"). Arguing a score
      waits for the recording.
- [ ] Say whether the candidate asked about the unclear rule, and whether the sixty-second routine
      happened at each switch.
- [ ] The candidate grades the recording the next morning, compares with your grid, and settles
      every difference, of one point or two, from the recording.

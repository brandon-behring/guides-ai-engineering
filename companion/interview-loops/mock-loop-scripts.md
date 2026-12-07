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

## Before the day

- [ ] The candidate has sent you the rounds their target role's loop holds (Ch 1), and you have
      chosen four or five scripts and a running order together (below).
- [ ] For each script you have chosen one prompt and read its facts card, if it has one. The
      candidate has not seen the prompts.
- [ ] For scripts 1 and 2: the candidate's machine has a clean copy of this repository with the
      companion tests passing (`python3 companion/tests/test_mini_rag.py` and
      `python3 companion/tests/test_mini_agent.py`). The prompts use its teaching libraries.
- [ ] For script 3: you sent the take-home brief at least two days before, and you have the
      candidate's code, README and disclosure note by the evening before.
- [ ] Recording is set up: screen and audio for every round. For AI-allowed rounds the candidate
      also keeps the assistant's transcript.
- [ ] The grid at the end of this file is printed or open, one row per round.

## At the start of every round

1. Read the round's rule aloud from its script, word for word.
2. The candidate repeats it back in their own words and sets up the environment the rule allows:
   the assistant open or closed, inline completion on or off.
3. The candidate says the first standard they will hold the work to (a test, a number, a question
   the answer must settle). Ch 12 calls steps 2 and 3 the sixty-second routine; note whether it
   happens, but do not prompt it.
4. Start the clock when the candidate says "ready".

**The unclear rule, once a day.** At the start of one round, chosen in advance, skip step 1 and say
only: "Use whatever you'd normally use." Note whether the candidate asks which tools are allowed
before starting. Then read the real rule.

## Scoring, for every round

Score each dimension at the end of the round, from what you saw and heard: **0** absent, **1**
present but late or weak, **2** clear and unprompted. Write one line of evidence for every score,
a quote or a timestamp. A score without evidence does not go in the grid. The four dimensions are
the series' own rubric (Working with AI, Ch 1), not an employer's published one.

- The candidate grades the day again from the recording, with
  [`transcript-self-review.md`](./transcript-self-review.md) for the AI-allowed rounds and Working
  with AI's [`review-rubric.md`](../working-with-ai/review-rubric.md) for the work in every round.
- Where your score and theirs differ by two points, the recording decides, and it decides for what
  an observer could see or hear.
- Count Communication twice in any total, as both sheets do. The total compares one loop with the
  next; the candidate rehearses the **lowest line**, not the total (Ch 12).

## The running order of a full mock loop

| Slot | Round | Script | Rule | Minutes |
|---|---|---|---|---|
| | Rules call: read the day's schedule and each round's rule | | | 10 |
| 1 | AI-free live coding and code reading | 2 | AI-free | 45 |
| 2 | Agentic coding round | 1 | AI-allowed | 60 |
| | Break | | | 15 |
| 3 | LLM system design | 5 | AI-free | 45 |
| 4 | Debug the LLM app | 7 | AI-allowed | 45 |
| | Break | | | 10 |
| 5 | Project deep dive and behavioral | 9 | AI-free | 45 |
| | Debrief (below) | | | 30 |

**Rules for the order.**

- **Alternate the rules** wherever the candidate's map lets you, so most rounds begin with a switch.
- **The weakest round goes late** in the first loop, in slot 4 or 5.
- **Breaks are timed, and silent about the day.** No scores, no "that went well", until the
  debrief.
- **A second loop changes the order**, and uses fresh prompts. Move the round that scored lowest to
  a different slot: that is how the candidate tells fatigue from difficulty.

**Swaps, to match the candidate's map (Ch 1).** Keep the alternation when you swap.

| If the map holds | Swap in | For |
|---|---|---|
| An eval-design round | Script 6 (AI-free) | Slot 3 |
| A decomposition case or customer role-play | Script 8 (AI-free) | Slot 3 or 4 |
| A take-home and its defense | Script 3 | Slot 2 |
| An AI-conducted interview | Script 4 | Slot 1, before the live coding |

**A half loop** (Ch 12, week 3) is slots 1 to 3: three rounds, one break, at least one switch.

---

## Script 1 — Agentic coding round (Ch 3)

**Rule:** AI-allowed. **Time:** 60 minutes: 5 for the rule and the prompt, 45 of work, 10 for the
walk-through.

**Setup.** The candidate's machine, a clean copy of this repository, the candidate's own coding
assistant or agent, the screen shared, recording on.

**Read aloud.**

> "This round is AI-allowed. You may use one coding assistant or agent of your choice, over this
> repository, and the web for documentation. I can see your screen, and the session is recorded so
> we can replay it. Talk me through what you're doing as you go; I may ask questions. You have
> forty-five minutes, then ten to walk me through your change. Tell me the rule back, then tell me
> when you're ready."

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
set when a document is added; a document can have several"). For questions about the code, say:
"What does the code tell you?"

**At minute 30,** if no test exists yet, write down the time. Say nothing.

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

**Setup.** A plain editor with no assistant and inline completion off, or a shared document if the
round allows no running. Say which. Recording on.

**Read aloud.**

> "This round is AI-free: no assistant, no inline completion, and no AI features in search. You
> may use the language's standard documentation. Please show me that completion is off before we
> start. The first part is a function to write; you [may / may not] run your code. The second part is
> code to read without running it. Tell me the rule back, then tell me when you're ready."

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
`companion/src/mini_eval/retrieval.py`, and change one line to plant a bug: a range that stops one
short, a `<` for a `<=`, the wrong variable in a sum. Read aloud: "Here's a function. Without
running it, tell me what it does, how you'd test it, and whether anything is wrong."

| Dimension | Watch for |
|---|---|
| Technical Correctness | Correct on the boundaries (empty input, exactly at the budget, ties); the planted bug found and explained |
| Trade-off Awareness | The simple version first, with what a faster one would cost; a stated choice, not a drift |
| Evaluation Rigor | Test cases named before or while writing; one case traced by hand; for the reading, a test that would expose the bug |
| Communication | Narration that a listener could follow without the screen; says when stuck and what they're trying next |

## Script 3 — Take-home and defense (Ch 5)

**Rules:** the build is AI-allowed; the defense round has three parts with their own rules, below.
**Time:** the build, at home, at most three hours; the defense, 45 minutes: 5 for the rules, 10 of
walk-through, 10 of explaining lines, 10 of extension, 10 of review.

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

**Read aloud.**

> "This round has three parts with different rules. First, walk me through your tool and your
> note, with no AI. Second, I'll ask for a change: you [may use your assistant as you did at home /
> may not use AI]. Third, I'll show you a short diff to review, with no AI. It's recorded. Tell me
> the rules back, then tell me when you're ready."

**Extension prompts** (choose one): "Tickets now arrive in two languages. What changes, and what
do you change first?" · "Add a flag that makes the grouping stricter, and show me what it changes on
your data." · "A group of forty tickets was wrong yesterday. Show me how you'd find out why."

**Review:** hand over the diff. "Review this as you would a colleague's pull request."

| Dimension | Watch for |
|---|---|
| Technical Correctness | Both chosen lines explained, including the delegated one; both planted problems found in review |
| Trade-off Awareness | The walk-through says what was left out and why; the extension starts with the change that matters most |
| Evaluation Rigor | The tests cover the grouping's hard cases, not only the happy path; the note lists only checks that were run |
| Communication | The note and the walk-through agree; the candidate speaks for every line, delegated or not |

## Script 4 — AI-conducted interview, simulated (Ch 6)

**Rule:** the format is scripted questions, with answers scored afterwards from the transcript. The
candidate's own AI use is not allowed in this round. **Time:** 30 minutes: 3 for the notice, then
five questions of about five minutes each.

**Setup.** You play a scripted interviewer: camera off or face still, a timer the candidate can
see, every question and follow-up read word for word. No nods, no "great", no hints. Recording on.

**Read aloud** (the notice).

> "This interview is conducted by a scripted interviewer. I'll read five questions and one
> follow-up for each. Your answers are recorded and will be scored afterwards from the recording
> and its transcript. Your own AI tools are not allowed in this round. Before we start, you may ask
> about the format, how the recording is kept, or how to request an accommodation or a different
> format."

Pause for questions. Answer them plainly; note whether the candidate asked any.

**Questions** (all five, in order; about two and a half minutes for each answer).

1. "Describe a system you built that used a language model. What did it do, and how did you know it
   worked?"
2. "Tell me about a time you found a problem in work that looked finished."
3. "How would you decide whether a new prompt is better than the old one?"
4. "Describe a trade-off you made between quality and cost, or quality and speed."
5. "What would you want to learn in your first months in this role?"

**One follow-up per answer,** chosen by what the answer left out: no number → "What number told
you it worked?" · no role of their own → "Which part did you do yourself?" · no failure → "What went
wrong, and what did you change?" · nothing missing → "What would you do differently now?" At the
time limit, say "Thank you. Next question," even mid-sentence.

| Dimension | Watch for |
|---|---|
| Technical Correctness | Claims that are specific and survive the follow-up |
| Trade-off Awareness | The trade-off named with both sides, not only the side chosen |
| Evaluation Rigor | Says how they knew, with a measure, before the follow-up asks |
| Communication | Answers that stand alone in a transcript: the point first, a structure, done inside the time, with no help from a face |

## Script 5 — LLM system-design round (Ch 7)

**Rule:** AI-free in the sample running order. **Time:** 45 minutes: 5 for the rule and the
prompt, 35 of design, 5 for the candidate's questions.

**Setup.** A whiteboard or a drawing tool, no assistant, recording on.

**Read aloud.**

> "This round is AI-free. I'll give you a problem to design a system for. There's no single right
> answer; ask me anything you need to know, and I'll answer what I can. You have thirty-five
> minutes, then time for your questions. Tell me the rule back, then tell me when you're ready."

**Prompts** (choose one).

1. **Policy assistant.** "Design an assistant that answers employees' questions about travel,
   expense and leave policy from about three thousand documents that change every week. A wrong
   answer about money matters more than a slow one."
2. **Reply drafter.** "Design a feature that drafts replies to customer emails for a support team
   of forty agents, who approve or edit every draft before it goes out."
3. **Invoice fields.** "Design a pipeline that pulls the supplier, the dates, the totals and the
   line items from about fifty thousand scanned invoices a month for an accounts-payable team."

**Facts card** (reveal a fact only when asked for it): the traffic or volume is as stated, with a
peak at the start of each month; answers are wanted within a few seconds (prompts 1 and 2) or by
the next morning (prompt 3); the documents must stay in the company's own cloud account; the budget
allows roughly one large-model call per request, not five; nobody has labelled any data yet.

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
candidate's questions.

**Read aloud.**

> "This round is AI-free. I'll describe a feature; you design how we'd evaluate it. Ask me anything
> you need. You have thirty-five minutes, then time for your questions. Tell me the rule back, then
> tell me when you're ready."

**Prompts** (choose one).

1. **Ship or not.** "Our reply-drafting feature (script 5, prompt 2) launches in four weeks. Design
   the evaluation that decides whether it ships, and the one that tells us it has got worse after
   launch."
2. **Reads better.** "A team wants to replace the prompt behind a meeting-summary feature with one
   that 'reads better'. Design the comparison that decides."
3. **Check the judge.** "A team proposes an LLM judge to grade how well tickets are routed to five
   queues. Design how you'd check the judge before anyone trusts its scores."

**Facts card** (reveal only when asked): two thousand past tickets with the agents' final replies,
and no labels; two support leads can label for three hours a week each; the failure the business
fears most is a confident wrong promise of a refund; the team today checks quality by reading
twenty replies on Fridays.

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
back.

**How it runs.** You hold the facts card. Reveal one fact at a time, and only when the candidate
asks for evidence that would show it ("Can I see the trace of one failing run?"). A vague request
("What's wrong with it?") gets "What would you want to look at?"

**Read aloud.**

> "This round is [AI-allowed: you may use an assistant to read anything I give you / AI-free]. I'll
> describe a problem in a production system. Ask me for whatever evidence you want, and I'll tell
> you what it shows. Find the cause, then tell me the fix and how you'd stop it coming back. Tell me
> the rule back, then tell me when you're ready."

**Cases** (choose one; read the symptom aloud, keep the facts card).

1. **The looping agent.** Symptom: "An agent that books meeting rooms runs until its step limit on
   about one request in ten. Users see 'Sorry, something went wrong.'"
   *Facts card:* (a) a failing run's trace shows the room-search tool called eight times, each time
   with the query reworded, each returning an empty list; (b) the tool expects times in UTC, and
   the agent passes the local time from the user's message; (c) every failing request comes from
   one office, eight hours from UTC; (d) loop detection compares exact arguments, so reworded
   repeats get past it; (e) the tool returns an empty list with no reason.
   *Cause:* the time-zone mismatch, made worse by a tool that does not say why it found nothing and
   a guard that misses reworded repeats.
2. **Right document, wrong answer.** Symptom: "Our policy assistant answers questions about the
   hotel limit with last year's figure. The trace shows the right policy document retrieved first."
   *Facts card:* (a) the document holds both the old table and the current one, with the old one
   under a heading that says it is superseded; (b) chunks are cut at a fixed word count, and the
   heading lands in a different chunk from the old table; (c) the context budget keeps the first
   four chunks, and the current table is in the sixth; (d) the prompt says to answer from the
   context and says nothing about versions or dates.
   *Cause:* chunking that separates a table from its heading, and a budget that drops the current
   table.
3. **Regression after a model swap.** Symptom: "After the extraction step moved to a newer model,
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
the customer, 10 of customer pushback, 5 to close.

**How it runs.** You play the customer for the whole round. Reveal a fact on the customer card
only when a question would bring it out. Speak as the customer would: about the business, not the
technology.

**Read aloud** (as the interviewer, before you become the customer).

> "This round is AI-free. I'll play a customer who wants help. Find out what they need, break the
> problem down, and tell them what you'd build first and how you'd both know it worked. Tell me the
> rule back, then tell me when you're ready."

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
boss wants this live next month." · "Why do you need our old emails?" · "Another firm told us they
could do this with no setup." · "What happens when it gets one wrong?"

| Dimension | Watch for |
|---|---|
| Technical Correctness | The decomposition separates the parts that are lookups from the parts that need judgment; the hard constraint (data location, the wall) shapes the design |
| Trade-off Awareness | A first slice chosen for value and risk, with what is left for later |
| Evaluation Rigor | Success agreed with the customer in their terms, with today's number as the baseline |
| Communication | Discovery questions before solutions; plain language; a clear "not yet" with a reason under pushback |

## Script 9 — Project deep dive and behavioral (Ch 11)

**Rule:** AI-free. **Time:** 45 minutes: 25 of deep dive, 15 of behavioral, 5 for the
candidate's questions.

**Setup.** The candidate names the project a day ahead; read anything public about it. Recording
on.

**Read aloud.**

> "This round is AI-free. First I'd like to go deep on the project you chose, then a few questions
> about how you work, then your questions for me. Tell me the rule back, then tell me when you're
> ready."

**Deep-dive probes** (in order, skipping what is already covered): "Give me the two-minute version:
the problem, what you built, what changed." · "Draw the system." · "Why this design, and not
[the obvious alternative]?" · "What broke, and how did you find out?" · "How did you know it
worked? What number moved, from what to what?" · "Which part was yours?" · "What would you do
differently now?"

**Behavioral prompts** (choose two).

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
| Communication | The point first; about two minutes, then a checkpoint; their own part said plainly, neither inflated nor hidden |

---

## After the loop: the grid

Fill one row per round as each round ends. Communication counts twice in the total.

| Slot | Round | Rule | Technical Correctness | Trade-off Awareness | Evaluation Rigor | Communication (×2) | Evidence for the lowest cell |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |

Total: ___ / 50 for five rounds (___ / 40 for four). Compare it with the last loop's, then put it
aside.

**Reading the grid** (Ch 12). Find the lowest cell, then the shape the low cells make:

- **One cell** — a gap in that round. Rehearse the moment from its chapter.
- **A column** — one dimension low across rounds of both rules. A habit: rehearse it in every round
  type.
- **A slope** — the last slots low on every dimension. Fatigue, or weak rounds placed late: run the
  next loop in a new order to tell them apart.
- **A seam** — the first minutes after each switch low, the rest fine. Rehearse the sixty-second
  routine.

Then find the first moment in the recording where the lowest line went wrong, and rehearse that
moment, not the whole round.

## The debrief (30 minutes, at the end of the day)

- [ ] Go round by round, in order: each score, with its line of evidence. No softening, and no
      verdict on the whole day.
- [ ] The candidate listens and asks only questions of fact ("When was that?"). Arguing a score
      waits for the recording.
- [ ] Say whether the candidate asked about the unclear rule, and whether the sixty-second routine
      happened at each switch.
- [ ] The candidate grades the recording the next morning, compares with your grid, and settles any
      two-point difference from the recording.

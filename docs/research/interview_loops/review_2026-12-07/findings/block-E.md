# Wave 2 review findings: block-E

Counts: **must-fix 2 · should-fix 15 · nit 9**

## must-fix

- [must-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:182 and
  companion/interview-loops/mock-loop-scripts.md:62 — **Both files misdescribe how the transcript
  self-review sheet is weighted, and the grid's units do not match it.**
  - **What is wrong.** Ch 12 says "Both sheets give a total, with Communication counted twice". The
    scripts say "Count Communication twice in any total, as both sheets do". Both statements are
    false for the transcript sheet.
  - **Evidence.**
    - companion/interview-loops/transcript-self-review.md:49-50 counts "the **round's weighted
      dimension twice**: Evaluation Rigor for an agentic coding round (Ch 3), Communication for a
      take-home defense (Ch 5)".
    - Ch 12:166-167 also says "Score each cell 0 to 2, as the companion sheets do". The transcript
      sheet scores three lines per dimension (0–6 per dimension, :49), so its numbers do not drop
      into a 0–2 grid cell.
    - The mock grid (scripts:481-491) doubles Communication in every row. That contradicts the
      canon's weighted-dimension table for Ch 3, 4, 7, 8, 9 and 10.
  - **Fix.**
    1. Correct both sentences: "Working with AI's review rubric doubles Communication; the
       transcript self-review doubles the round's own weighted dimension."
    2. Either have the grid double each row's chapter-weighted dimension, or state once in Ch 12
       that the capstone doubles Communication because Communication is the capstone's own weighted
       dimension.
    3. Say how to turn a transcript-sheet dimension (0–6) into a grid cell (0–2), for example its
       lowest line.
  - _Reviewer: pedagogy._

- [must-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:182 and
  companion/interview-loops/mock-loop-scripts.md:62 — "Both sheets give a total, with Communication
  counted twice" / "Count Communication twice in any total, as both sheets do." False for one of the two
  sheets. Evidence: companion/interview-loops/transcript-self-review.md:49-50, "Count the **round's
  weighted dimension twice**: Evaluation Rigor for an agentic coding round (Ch 3), Communication for a
  take-home defense (Ch 5). Total: ___ / 30." Only Working with AI's `review-rubric.md:35,39` doubles
  Communication. The grid's "Communication ×2 in every round" also contradicts the canon's weighted
  dimension per round (docs/guide-05-interview-loops.md:90-94: Ch 3 Evaluation Rigor, Ch 4 and 9
  Technical Correctness, Ch 7 Trade-off Awareness, …), which the self-review sheet follows. Fix,
  either (a) keep the grid's rule and say what it is: "Working with AI's rubric counts Communication
  twice and the transcript self-review counts the round's weighted dimension twice; in this grid,
  count Communication twice, the capstone's weighted dimension"; or (b) count each round's own
  weighted dimension twice. Under (b) the practice total is unchanged (9 + 8 + 7 + 6 + 4 = 34 of 50,
  Ch 12:280), the grid header at mock-loop-scripts.md:483 becomes "weighted dimension (×2)", and the
  capstone quiz `lowest-line` stays valid (its 42 of 50 fixes only the debugging row).
  - _Reviewer: demos._

## should-fix

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:182; companion/interview-loops/mock-loop-scripts.md:62 — "Both sheets give a total, with Communication counted twice" (Ch 12) and "Count Communication twice in any total, as both sheets do" (scripts) are false for one of the two sheets.
  - Evidence: companion/interview-loops/transcript-self-review.md:106-107 reads "Count the **round's weighted dimension twice**: Evaluation Rigor for an agentic coding round (Ch 3), Communication for a take-home defense (Ch 5)". Only Working with AI's review-rubric.md:35 always doubles Communication.
  - Ch 12:166 ("Score each cell 0 to 2, as the companion sheets do") is correct.
  - Fix: name which sheet doubles what, e.g. "The grid counts Communication twice, the capstone's weighted dimension; the transcript self-review sheet doubles each round's own weighted dimension instead." Correct mock-loop-scripts.md:62 to match.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:290-341 and
  12-mock-loop-capstone.mdx:212-252 — **The guide gives two methods for planning preparation, and
  they never meet.**
  - **What is wrong.**
    - Ch 1 allocates hours by weight × gap, with gap scored 0–3 from "one cold, timed attempt"
      (:300-302).
    - Ch 12 lays out a fixed four-week plan, scored 0–2 per dimension and steered by the "lowest
      line". It never mentions weight, gap or Ch 1's formula.
    - Week 3 (:224, :239-242) packs up to six rounds into one week. That includes Ch 7 and 8, which
      Ch 1's map marks **core** for AI engineers. Week 2 holds three rounds.
  - **Fix.**
    - In Ch 12 week 1, say that the baseline scores set Ch 1's gaps; give a conversion, for example
      gap = 8 − the round's grid total.
    - Size weeks 2 and 3 with Ch 1's formula.
    - Let the lowest line steer only from week 3 on.
    - Alternatively, move the formula into Ch 12, which the canon makes the owner of "a four-week
      plan", and leave Ch 1 the map.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [should-fix] src/content/interview-loops/07-llm-system-design-round.mdx:212-214 — **The chapter
  never says what to do when the design round allows an assistant.**
  - **What is wrong.** Ch 2's Meta callout (02:145-147) says "design interviews are held in CoderPad
    with Mermaid Markdown and the same assistant". Ch 12's sample order runs design AI-free
    (12:149). Ch 7 mentions AI only in the build that may follow, so a candidate whose design round
    allows the assistant gets no guidance.
  - **Fix.** Add a paragraph after 214: when the round allows an assistant, use it for what you
    would look up or draft (a diagram's syntax, a cost formula's arithmetic, a list of failure
    modes to check against). Say aloud what you take from it. Keep the requirements, the feared
    failure and the deep-dive choice as your own, because they are what is graded.
  - _Reviewer: pedagogy._
  - _Shared with block A, C: edit only your own files._

- [should-fix] src/data/loops_mock_loop_capstone_demo.json (`partner-disagrees`) — **The correct
  answer skips the chapter's own rule.**
  - **What is wrong.** The correct candidate is "Your partner's, since a check nobody could see or
    hear cannot be graded". Ch 12:176 says "Where the two of you differ by two points, the recording
    decides". The answer reaches the right score but teaches the wrong procedure.
  - **Fix.** Make the correct candidate "What the recording shows: no check is visible, so 0".
    Change the distractor "Neither, until a third person has watched the recording" so it is
    clearly different, for example "Neither: leave the cell blank until you agree".
  - _Reviewer: pedagogy._

- [should-fix] companion/interview-loops/mock-loop-scripts.md:281-287, 318-320, 359-386 — **Several
  mock prompts are the chapters' own worked examples.**
  - **What is wrong.** A candidate who read the guide has already seen the answers, so a mock that
    uses these prompts is not a fresh test.
  - **Evidence.**
    - Script 5's prompt 1 ("Policy assistant") is the Ch 7 opener and its Stretch (07:73, 07:356),
      and the worked capstone of Production AI Systems Ch 11 ("a bank's internal policy-Q&A bot").
    - Script 5's prompt 2 and script 6's prompt 1 (reply drafter) mirror the Ch 7 Practice (07:285)
      and the Ch 8 Practice (08:238).
    - Script 7's cases 1–3 are Ch 9's three sections and the Ch 8 Stretch (08:296-302).
  - **Fix.** Replace those prompts with new systems, or add a line telling the partner to choose a
    prompt the candidate has not worked in the guide. Keep the chapter-matching cases for the
    single-round practice of weeks 2–3.
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:154-159 — **The swap advice
  breaks the alternation it requires.**
  - **What is wrong.** The chapter offers "the eval-design round (Ch 8) or the decomposition case …
    (Ch 10) for slot 3 or 4", then says "Keep the alternation when you swap". Slot 4 is AI-allowed,
    and scripts 6 and 8 are AI-free (mock-loop-scripts.md:92-93 puts eval design in slot 3 only).
  - **Fix.** Use slot 3 for both. Alternatively, have the partner read script 6 or 8 under an
    AI-allowed rule when it fills slot 4.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:166-167,176 and
  companion/interview-loops/mock-loop-scripts.md:60 — the two graders score on different scales,
  and the rule for settling a difference is undefined. Ch 12 says "Score each cell 0 to 2, as the
  companion sheets do", but transcript-self-review.md:7-8,49 scores each *line* 0–2 and sums a
  dimension to 0–6; the partner's grid cell is 0–2. "Where the two of you differ by two points, the
  recording decides" then means different things on the two scales, and on a 0–2 cell it covers only
  0-against-2: a one-point difference has no rule for which score enters the grid. Fix: state how a
  0–6 sheet dimension maps to a 0–2 cell (for example its lowest line, or 0–1 → 0, 2–4 → 1, 5–6 → 2),
  and settle every difference from the recording, entering the lower score until it is settled.
  - _Reviewer: demos._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:278-279 — the practice answer
  calls Communication "a **slope**: 2, 2, 1, 1, 0 down the day", but the chapter's own shape table
  defines a slope as "the last slots low on every dimension" (Ch 12:194; mock-loop-scripts.md:499), and
  rows 4 and 5 are 1, 2, 1, 1 and 2, 1, 1, 0, not low on every dimension. The reader is graded on
  naming shapes with a definition the model answer does not meet. Fix: either widen the table's
  slope row ("the last slots low on every dimension, or one dimension falling down the day") or call
  the Communication pattern "a column that falls with the day" and keep "slope" for the all-dimension
  case.
  - _Reviewer: demos._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:287-288 — "move the deep dive
  to slot 2 and the live coding … to slot 5" leaves the agentic round in slot 1 and gives the order
  allowed, free, free, allowed, free: slots 2 and 3 are both AI-free, against Ch 12:109 ("Alternate
  AI-allowed and AI-free rounds wherever the map lets you") and :159 ("Keep the alternation when you
  swap"). Fix: "swap slots 1 and 5: the deep dive opens the day and the live coding closes it", which
  keeps free, allowed, free, allowed, free and moves only the two rounds being compared.
  - _Reviewer: demos._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:155-159 and
  companion/interview-loops/mock-loop-scripts.md:88-95 — the swap advice breaks the alternation it
  ends by requiring, and the chapter and the scripts disagree. Ch 12 puts the eval-design round or the
  decomposition case "for slot 3 or 4"; the scripts put eval design in slot 3 only. Scripts 6 and 8 are
  AI-free (mock-loop-scripts.md:307,397), and slot 4 is the AI-allowed slot, so slot 4 would give
  three AI-free rounds in a row (3, 4, 5). Script 4 (AI-free, :229-230) goes "Slot 1, before the live
  coding", which makes six rounds against "four or five" (:3-4) and puts two AI-free rounds together.
  Script 3's defense is two parts no-AI and one optional (:208-211), yet it swaps into the AI-allowed
  slot 2. Fix: eval design and decomposition swap into slot 3; Script 4 replaces slot 1 or opens the day
  with live coding moved to slot 3; Script 3 in slot 2 reads part two as "you may use your
  assistant"; make Ch 12:155-159 say the same.
  - _Reviewer: demos._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 and :326 — "Start a
  daily twenty-minute AI-free session ([Chapter 4]) … through all four weeks" contradicts the chapter
  it cites, which owns the routine: src/content/interview-loops/04-the-ai-free-round.mdx:277, "Two or
  three short unaided sessions a week. Twenty-five minutes, a timer, …". Fix: Ch 12 follows Ch 4: "keep
  Chapter 4's two or three twenty-five-minute unaided sessions a week through all four weeks".
  - _Reviewer: demos._
  - _Shared with block B: edit only your own files._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:69-70,76,288-289;
  companion/interview-loops/mock-loop-scripts.md:452,475 — three targets for the opening of a project
  story. Ch 11, which owns delivery, teaches a one-or-two-sentence headline of about thirty seconds,
  then a menu and units "of a minute or so" (11-deep-dive-and-behavioral.mdx:96-107); its quiz items
  `opening-minute` and `silence` say "first thirty seconds" and "a crisp thirty-second headline". Ch 12's
  opener times the story at "three minutes", its practice answer rehearses "with a two-minute timer",
  and Script 9's first probe asks for "the two-minute version" and watches for "about two minutes, then a
  checkpoint". A partner running Script 9 will score down a candidate who does what Ch 11 teaches. Fix:
  Ch 12:69-70 "Your project headline is timed at thirty seconds and ends with a menu"; :76 "the story
  ran nine minutes before the decision arrived"; :288-289 "a thirty-second headline and a checkpoint
  question"; Script 9 "Give me the short version: the problem, the decision, what changed" and "a
  headline in about thirty seconds, then a menu; units of a minute or so".
  - _Reviewer: demos._
  - _Shared with block D: edit only your own files._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:215 — "Four weeks, a few hours a
  week and two loop days" understates the plan the chapter then sets. Week 2 alone, at the scripts'
  timings: two agentic sessions (2 × 60 min) and their self-review grading, an AI-free session (45),
  a take-home (up to 180, mock-loop-scripts.md:190), its defense (45), and the daily AI-free session Ch
  12 sets (7 × 20 = 140): about 9–10 hours before the two back-to-back switch days. Week 4 holds two
  full loops at 305 minutes each with the debrief (mock-loop-scripts.md:69-77), a grading pass on each
  recording, three rehearsal days and the daily sessions: 13 hours or more. Fix: state the real load
  ("about eight to ten hours a week, and two loop days of about five hours each in week 4"), or cut the
  plan to fit "a few hours".
  - _Reviewer: demos._

- [should-fix] companion/interview-loops/mock-loop-scripts.md:289-292 — Script 5's facts card says
  "the traffic or volume is as stated", but prompts 1 and 2 state none: prompt 1 gives a document count
  (three thousand documents), not a question volume; prompt 2 gives forty agents, not an email volume.
  A candidate who does what Ch 7 teaches ("Who uses it, how many", 07-llm-system-design-round.mdx:155;
  quiz `before-the-boxes`, "the volume and the wait") gets no answer, and the probe "Roughly what does
  one request cost" and the cost watch line ("at the stated volume", Ch 7:174) have nothing to rest on.
  Fix: add a volume per prompt to the card, e.g. "prompt 1: about two thousand questions a day;
  prompt 2: about fifteen hundred emails a day".
  - _Reviewer: demos._
  - _Shared with block C: edit only your own files._

- [should-fix] companion/interview-loops/mock-loop-scripts.md:326-329 — Script 6's single facts card
  ("two thousand past tickets with the agents' final replies …; the failure the business fears most is a
  confident wrong promise of a refund") fits prompt 1 only. Prompt 2 is a meeting-summary feature and
  prompt 3 a judge for routing tickets to five queues; a partner asked "who reads the summaries?" or
  "how many routed tickets have a known right queue?" has nothing to reveal. Fix: label this card
  "prompt 1" and add one card each for prompts 2 and 3 (for 3: past tickets with their final queue, the
  queue owners' labelling time, the costliest misroute).
  - _Reviewer: demos._

## nit

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx — **The chapter never teaches
  the candidate's own questions to the interviewer.** Mock script 9 grades them ("Note whether they
  show the candidate has thought about this role", mock-loop-scripts.md:467-468). Add two sentences
  under "Make motivation specific".
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx — **Ch 12 does not take up one task
  the Ch 11 Stretch hands it.** That Stretch (11:376-378) asks you to assign stories to rounds so no
  two interviewers hear the same one. Ch 12 never does this. Add it to "Choose the rounds from your
  map".
  - _Reviewer: pedagogy._
  - _Shared with block D: edit only your own files._

- [nit] companion/interview-loops/mock-loop-scripts.md:189-191 and 208-211 — **Script 3's parts
  do not match its timing.** The read-aloud announces "three parts", but the timing lists four
  segments, including "10 of explaining lines". Fold the line explanations into part one in the
  timing.
  - _Reviewer: pedagogy._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 against
  04-the-ai-free-round.mdx:277-280 — **The two chapters prescribe different unaided practice.** Ch
  12 says "a daily twenty-minute AI-free session". Ch 4 says "Two or three short unaided sessions a
  week. Twenty-five minutes". Pick one, or have Ch 12 say "Chapter 4's routine, daily in the last
  four weeks".
  - _Reviewer: pedagogy._
  - _Shared with block B: edit only your own files._

- [nit] companion/interview-loops/mock-loop-scripts.md:440-441 — Script 9 budgets 25 + 15 + 5 = 45
  minutes with no time for reading the rule, which every other script reserves (5 minutes) and which
  the "At the start of every round" routine (:36-44) requires. Fix: "5 for the rule, 25 of deep dive,
  10 of behavioral, 5 for the candidate's questions", which keeps the 25-minute deep dive that Ch 11's
  opener assumes (minute fifteen, "ten minutes left", 11-deep-dive-and-behavioral.mdx:70).
  - _Reviewer: demos._
  - _Shared with block D: edit only your own files._

- [nit] companion/interview-loops/mock-loop-scripts.md:130-131 — the product owner's scripted answer,
  "Tags are set when a document is added", presumes an add operation `TfidfIndex` does not have: the
  corpus is passed once, to the constructor (companion/src/mini_rag/search.py:93-98). Fix: "Tags are
  given with each document when the index is built; a document can have several".
  - _Reviewer: demos._

- [nit] companion/interview-loops/mock-loop-scripts.md:27-29,174-177 — "For scripts 1 and 2 … a clean
  copy of this repository with the companion tests passing (`test_mini_rag.py` and
  `test_mini_agent.py`)": Script 2's code reading may use `dcg_at_k` from mini_eval, whose test is not
  named, and the clean copy on the candidate's machine holds the unaltered original of the function
  with the planted bug. Fix: name `test_mini_eval.py` too, and say the candidate keeps the repository
  closed in Script 2 while the partner shows the altered function in a separate document.
  - _Reviewer: demos._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:224,242 and
  companion/interview-loops/mock-loop-scripts.md:97 — Ch 12's half loop is "three rounds back to back
  with one switch"; the scripts' half loop is "slots 1 to 3: three rounds, one break, at least one
  switch", and slots 1–3 of the sample order (AI-free, AI-allowed, AI-free) hold two switches and a
  break. Fix: one wording in both: "slots 1 to 3: three rounds, one break, two switches".
  - _Reviewer: demos._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:143-154 — the chapter's running order
  ends at slot 5 and totals "about four and a half hours", while the scripts' order adds a 30-minute
  debrief (mock-loop-scripts.md:77), making the day about five hours. Fix: add the debrief row to Ch
  12's table and say "about five hours with the debrief".
  - _Reviewer: demos._

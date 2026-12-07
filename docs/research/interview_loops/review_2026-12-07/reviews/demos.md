# Wave 2 acceptance gate: demos

I read all 13 authored quizzes (`src/data/loops_*_demo.json`, 76 items) against CLAUDE.md's rules for
authored demos, with `src/components/ScenarioQuiz.tsx` and `src/lib/display-order.mjs` open, and read
each chapter that imports one. Mechanical checks, run on the branch as it stands: a schema check
(every item has the six keys, `correct` is first and in `candidates`, no duplicate candidate or id:
all pass); `node --test src/lib/display-order.test.mjs` (pass); the displayed position of the correct
answer, through `displayOrder` (0: 21, 1: 13, 2: 22, 3: 20, so position gives nothing away); the
length of the correct answer against its three distractors, per item; and how often wrong
candidates carry a "since/so/because" clause against correct ones. `check_dated_names.py` and
`known_false.py` both report 0 hits. I recomputed every piece of arithmetic in the 13 chapters and
the four worksheets: score totals and weights (self-review sheet, the WAI review rubric, the mock-loop
grid, Ch 12's practice grid, the capstone quiz), Ch 1's allocation formula and both worked examples,
every survey split (CoderPad, Karat, interviewing.io, Greenhouse, the Fortune/Lightcast figures,
each against its cached page), and every time budget that has to add up to a round's length. For the
mock-loop scripts I opened each file and function a prompt names and ran the tests the script tells
the partner to run: `python3 companion/tests/test_mini_rag.py` (32 passed, exit 0) and
`test_mini_agent.py` (12 passed, exit 0), plus `test_mini_eval.py` (26) and `test_mini_prod.py` (55),
on Python 3.14.4 (`requires-python >=3.10`). What holds: Ch 1's worked example (weighted gaps sum to
20; hours 4, 5, 10, 3, 3 = 25; eval design 10/25 = 40%) and practice (11 × 3/20 = 1.65 … 4.95;
rounded 2.5 + 2 + 4.5 + 6 = 15); Ch 12's practice grid (34 of 50 with Communication doubled;
Evaluation Rigor below 2 in four of five rounds); the scripts' timings (60 = 5+45+10, 45 = 5+25+15,
45 = 5+10+10+10+10, 30 ≈ 3+5×5, 45 = 5+35+5 twice, 45 = 5+30+10, 45 = 5+25+10+5, 45 = 25+15+5);
the grid's maxima (50 for five rounds, 40 for four) and the self-review's /30; Ch 12's running
order (275 min, "about four and a half hours"; round 5 starts at 3 h 50); Ch 4's sessions trace
(run: returns `[[0, 100]]` and `[]`); Ch 5's 10→16 (+60%) and 10→14 (+40%); Ch 11's 52%→81% (29
points); every survey figure matches its cached page and every split sums (34 + 29 + 17 + 20 = 100;
33 + 45 + 22 = 100). Script 1's prompts match the code: `TfidfIndex(corpus: list[str])` scores every
document (`companion/src/mini_rag/search.py:85-115`), and loop detection keys on exact arguments
(`_signature` = tool + `repr(sorted(args.items()))`, `companion/src/mini_agent/loop.py:86-87,119`);
`chunk_fixed` (`mini_rag/chunk.py:46`) and `dcg_at_k` (`mini_eval/retrieval.py:54`) exist and can
host the bugs Script 2 suggests. I did not judge the scope wording of survey callouts beyond their
numbers; that is the evidence dimension.

Severity counts: **must-fix 3 · should-fix 14 · nit 16**

## Findings, most severe first

- [must-fix] src/data/loops_*_demo.json (guide-wide; worst at loops_rules_of_the_round_demo.json,
  loops_llm_system_design_round_demo.json, loops_eval_design_round_demo.json) — the correct answer is
  the longest candidate in 52 of 76 items (68%; uniquely longest in 48, 63%), where chance is 25%, so
  "pick the longest" scores about two in three across the guide. Per quiz, correct is longest in:
  llm-system-design 5/5, rules 5/6, eval 5/6, ai-free 5/6, agentic 5/6, deep-dive 5/6, loop-map 4/5,
  debug 4/5, take-home 4/6, why 3/6, fde 3/6, ai-conducted 2/6, capstone 2/7. Items where it is
  uniquely longest by 15% or more over the mean of its distractors: rules `disclose-small-use` (69 vs
  51/52/59 characters), `any-tool-readme` (70 vs 62/54/49), `silent-schedule` (56 vs 46/40/48),
  `provided-tool-only` (64 vs 45/58/56), `flagged-paste` (56 vs 49/44/51); llm-system-design
  `last-five` (86 vs 69/70/68), `premise-moves` (84 vs 76/68/71); loop-map `unaided-gate` (81 vs
  70/64/64); ai-free `wrong-totals` (74 vs 62/59/62); eval `first-sentence` (82 vs 70/67/68),
  `after-launch` (79 vs 73/67/63). Evidence: CLAUDE.md § Demos, "Keep the correct answer about as long
  as the others. Its justification goes in `explanation`, or length becomes the cue." The
  ai-conducted and capstone quizzes show the rule can be met. Fix: per quiz, trim the correct option
  or lengthen a distractor until the correct answer is the longest in about one item in four and is
  never more than ~10% longer than its distractors' mean; e.g. `disclose-small-use` → "Mention it in
  one sentence, since the rule says any use" against "Skip it: recalling one function name is too small
  a use to count"; `last-five` → "Price a day at the stated volume, name a lever and your next step".
  Then add a check beside `src/lib/display-order.test.mjs` that reports, per file, how often the
  correct option is longest and fails above a threshold, so the next writer cannot reintroduce it.

- [must-fix] src/data/loops_eval_design_round_demo.json:28 (item `judge-agreement`), and the claim
  it rests on at src/content/interview-loops/08-eval-design-round.mdx:153-154 — the explanation says
  "Agreement between people is the ceiling for any judge … A larger judge cannot beat the ceiling".
  That is false, and the explanation may not state a misconception (CLAUDE.md § Demos). Evidence: the
  MT-Bench paper the Evaluation guide's Ch 7 cites as T1 (`src/content/evaluation/07-llm-as-judge.mdx:12`),
  cached at `~/Claude/research_cache/text/sha256/b0bc7e5198eca23061acf75c48584cdf58d8f57fffcded2950af35398d61a519.structured.txt:335`:
  "The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher
  than the agreement among humans (81%)." With two binary labellers who agree 72% of the time, a
  judge's mean agreement with them can reach 86%, not 72%. The prompt is also ambiguous: "agrees with
  the expert labels" when the two experts disagree on 28% of items. The correct answer ("fix the
  rubric") stays defensible. Fix: prompt, "your judge agrees with each expert about 70% of the time";
  explanation, "Agreement between people is the reference, not a hard ceiling. When experts agree only
  72% of the time, the labels themselves are unsettled, so a judge at 70% cannot be told apart from a
  third expert, and neither number says the judge is right. Tighten the rubric, re-label, and measure
  both agreements again. A larger judge is scored against the same unsettled labels; …"; Ch 8:154,
  "that is the reference" for "that is the ceiling". The cited paper is not in this guide's ledger;
  add it if the chapter keeps a sentence about it.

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

- [should-fix] src/data/loops_*_demo.json (worst: loops_deep_dive_and_behavioral_demo.json, all six
  items) — a wording cue. Wrong candidates carry a "since/so/because" justification in 50 of 228 (22%)
  against 2 of 76 correct answers (3%). In 24 of 76 items, two or three distractors give such a reason
  and the correct answer gives none; in the deep-dive quiz that holds for every item (`opening-minute`,
  `why-not`, `your-part`, `ai-use`, `silence`, `failure-story`), so "pick the one option without a
  'since' clause" scores 6/6 there, and 4/7 in the capstone quiz. CLAUDE.md allows a candidate its own
  reasoning; the problem is that the form now predicts the verdict. Fix: in each quiz, give some
  correct answers a reason clause ("…, since the interviewer is scoring you, not the team") and strip
  it from some distractors, so the presence of a reason stops tracking wrongness.

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:166-167,176 and
  companion/interview-loops/mock-loop-scripts.md:60 — the two graders score on different scales,
  and the rule for settling a difference is undefined. Ch 12 says "Score each cell 0 to 2, as the
  companion sheets do", but transcript-self-review.md:7-8,49 scores each *line* 0–2 and sums a
  dimension to 0–6; the partner's grid cell is 0–2. "Where the two of you differ by two points, the
  recording decides" then means different things on the two scales, and on a 0–2 cell it covers only
  0-against-2: a one-point difference has no rule for which score enters the grid. Fix: state how a
  0–6 sheet dimension maps to a 0–2 cell (for example its lowest line, or 0–1 → 0, 2–4 → 1, 5–6 → 2),
  and settle every difference from the recording, entering the lower score until it is settled.

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:278-279 — the practice answer
  calls Communication "a **slope**: 2, 2, 1, 1, 0 down the day", but the chapter's own shape table
  defines a slope as "the last slots low on every dimension" (Ch 12:194; mock-loop-scripts.md:499), and
  rows 4 and 5 are 1, 2, 1, 1 and 2, 1, 1, 0, not low on every dimension. The reader is graded on
  naming shapes with a definition the model answer does not meet. Fix: either widen the table's
  slope row ("the last slots low on every dimension, or one dimension falling down the day") or call
  the Communication pattern "a column that falls with the day" and keep "slope" for the all-dimension
  case.

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:287-288 — "move the deep dive
  to slot 2 and the live coding … to slot 5" leaves the agentic round in slot 1 and gives the order
  allowed, free, free, allowed, free: slots 2 and 3 are both AI-free, against Ch 12:109 ("Alternate
  AI-allowed and AI-free rounds wherever the map lets you") and :159 ("Keep the alternation when you
  swap"). Fix: "swap slots 1 and 5: the deep dive opens the day and the live coding closes it", which
  keeps free, allowed, free, allowed, free and moves only the two rounds being compared.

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

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:229-231 and :326 — "Start a
  daily twenty-minute AI-free session ([Chapter 4]) … through all four weeks" contradicts the chapter
  it cites, which owns the routine: src/content/interview-loops/04-the-ai-free-round.mdx:277, "Two or
  three short unaided sessions a week. Twenty-five minutes, a timer, …". Fix: Ch 12 follows Ch 4: "keep
  Chapter 4's two or three twenty-five-minute unaided sessions a week through all four weeks".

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

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:215 — "Four weeks, a few hours a
  week and two loop days" understates the plan the chapter then sets. Week 2 alone, at the scripts'
  timings: two agentic sessions (2 × 60 min) and their self-review grading, an AI-free session (45),
  a take-home (up to 180, mock-loop-scripts.md:190), its defense (45), and the daily AI-free session Ch
  12 sets (7 × 20 = 140): about 9–10 hours before the two back-to-back switch days. Week 4 holds two
  full loops at 305 minutes each with the debrief (mock-loop-scripts.md:69-77), a grading pass on each
  recording, three rehearsal days and the daily sessions: 13 hours or more. Fix: state the real load
  ("about eight to ten hours a week, and two loop days of about five hours each in week 4"), or cut the
  plan to fit "a few hours".

- [should-fix] companion/interview-loops/mock-loop-scripts.md:289-292 — Script 5's facts card says
  "the traffic or volume is as stated", but prompts 1 and 2 state none: prompt 1 gives a document count
  (three thousand documents), not a question volume; prompt 2 gives forty agents, not an email volume.
  A candidate who does what Ch 7 teaches ("Who uses it, how many", 07-llm-system-design-round.mdx:155;
  quiz `before-the-boxes`, "the volume and the wait") gets no answer, and the probe "Roughly what does
  one request cost" and the cost watch line ("at the stated volume", Ch 7:174) have nothing to rest on.
  Fix: add a volume per prompt to the card, e.g. "prompt 1: about two thousand questions a day;
  prompt 2: about fifteen hundred emails a day".

- [should-fix] companion/interview-loops/mock-loop-scripts.md:326-329 — Script 6's single facts card
  ("two thousand past tickets with the agents' final replies …; the failure the business fears most is a
  confident wrong promise of a refund") fits prompt 1 only. Prompt 2 is a meeting-summary feature and
  prompt 3 a judge for routing tickets to five queues; a partner asked "who reads the summaries?" or
  "how many routed tickets have a known right queue?" has nothing to reveal. Fix: label this card
  "prompt 1" and add one card each for prompts 2 and 3 (for 3: past tickets with their final queue, the
  queue owners' labelling time, the costliest misroute).

- [should-fix] src/data/loops_debug_the_llm_app_round_demo.json:67 (item `cost-doubled`) — the
  explanation says "A price change would raise every term in proportion, which the same breakdown
  shows". The correct answer asks for "Tokens and tool calls per conversation by stage"; a price change
  leaves tokens and calls flat, so it would raise no term of that breakdown. The breakdown does expose
  a price change, but by the opposite signature. Fix: "A price change would leave tokens and calls flat
  while the bill doubled, which the same breakdown shows".

- [should-fix] src/data/loops_loop_map_by_role_demo.json:19-28 (item `unaided-gate`) — the correct
  answer funds a gap nobody has measured ("a year of delegating **can** widen the gap"), against Ch 1's
  rule that a gap is "measured, not felt" (01-loop-map-by-role.mdx:300-302) and against the same quiz's
  item `unmeasured-strength` ("a gap you have not measured is a guess"). It is also the only hedged
  option against two absolute distractors ("is decided by", "are wasted"). Fix: put a measurement in
  the prompt ("a cold, timed attempt at a screen problem last week ran out of time") and make the correct
  answer "The unaided screen: it gates the rest, and your timed attempt showed a gap".

- [should-fix] src/data/loops_why_the_loop_changed_demo.json:51 (item `take-home-then-review`) — the
  distractor "Unaided coding: a fresh task unrelated to the take-home" is contradicted by the prompt
  ("change one component of it … explain one of your design choices"), so it is no real choice and the
  item becomes three options. Fix: a plausible distractor, e.g. "Code quality: how clean and idiomatic
  the submitted code is", or "Unaided coding: whether you can write a change without an assistant".

- [should-fix] src/data/loops_agentic_coding_round_demo.json:20 (item `agent-says-done`);
  src/data/loops_ai_conducted_interviews_demo.json:7, :59, :72 (items `thin-follow-up`, `canvas-accept`,
  `ambiguous-question`) — each prompt quotes words attributed to a model: the agent's report "Done. All
  tests pass.", and the AI interviewer's 'You said the migration went smoothly. …', 'Why did you keep
  the assistant's version …?' and 'Tell me about scaling.' The notes say "none contains model output"
  (agentic) and "no line is model output" (ai-conducted), and CLAUDE.md § House conventions rules out
  fabricated model output anywhere. Fix: report it rather than quote it: "The agent reports that it has
  finished and that all tests pass"; "The AI interviewer follows up by asking what 'smoothly' means and
  how you knew"; or keep the quotes and say in the note that the interviewer's questions were written
  for this guide.

- [nit] src/data/loops_eval_design_round_demo.json:20 (item `judge-agreement`) — "On sixty labelled
  items … The two experts agree with each other 72% of the time": 72% of 60 is 43.2 items, so the figure
  is a rounding of 43/60 = 71.7%. Fix: fifty items (35/50 = 70%, 36/50 = 72%), or "43 of 60".

- [nit] src/data/loops_ai_conducted_interviews_demo.json:10 (item `thin-follow-up`) — the distractor
  "Give a round figure, such as 99.9% uptime, since a precise number reads as credible" calls the same
  number round and precise. Fix: "Give a figure, such as 99.9% uptime, since a precise number reads as
  credible".

- [nit] src/data/loops_llm_system_design_round_demo.json:61,66-67 (item `last-five`) — "Price a request
  at the stated volume": a per-request price does not depend on volume; Ch 7:173-174 says "Cost per
  request and per day at the stated volume". Fix: "Price a day at the stated volume, …" in the
  candidate and the explanation.

- [nit] src/data/loops_eval_design_round_demo.json:58-66 (item `ship-or-not`) — the correct answer is
  the only hedged option ("three points **may** be noise") against distractors that say "a clear
  improvement" and "any change … is noise by default"; hedge-versus-absolute is a cue. Fix: give one
  distractor a hedge ("Ship it: a three-point gain is probably real on a hundred items").

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:427 — the practice asks for "a
  60-to-90-second answer", and the model rewrite that follows is 93 words, about 37–43 seconds at
  130–150 words a minute. Fix: ask for "a 30-to-45-second answer", or lengthen the model answer.

- [nit] src/content/interview-loops/05-take-home-and-defense.mdx:336-338 — the change is a price that
  "moves more than 50%", but the tests named are both increases (10→16 rejected, 10→14 accepted), and
  "a product with no previous price is accepted" is decided in a test before the next sentence asks "do
  new products count?". Fix: add a decrease (10→4 rejected) and move the new-product case after the
  question ("if they count as unchanged, a product with no previous price is accepted").

- [nit] companion/interview-loops/mock-loop-scripts.md:440-441 — Script 9 budgets 25 + 15 + 5 = 45
  minutes with no time for reading the rule, which every other script reserves (5 minutes) and which
  the "At the start of every round" routine (:36-44) requires. Fix: "5 for the rule, 25 of deep dive,
  10 of behavioral, 5 for the candidate's questions", which keeps the 25-minute deep dive that Ch 11's
  opener assumes (minute fifteen, "ten minutes left", 11-deep-dive-and-behavioral.mdx:70).

- [nit] companion/interview-loops/mock-loop-scripts.md:130-131 — the product owner's scripted answer,
  "Tags are set when a document is added", presumes an add operation `TfidfIndex` does not have: the
  corpus is passed once, to the constructor (companion/src/mini_rag/search.py:93-98). Fix: "Tags are
  given with each document when the index is built; a document can have several".

- [nit] companion/interview-loops/mock-loop-scripts.md:27-29,174-177 — "For scripts 1 and 2 … a clean
  copy of this repository with the companion tests passing (`test_mini_rag.py` and
  `test_mini_agent.py`)": Script 2's code reading may use `dcg_at_k` from mini_eval, whose test is not
  named, and the clean copy on the candidate's machine holds the unaltered original of the function
  with the planted bug. Fix: name `test_mini_eval.py` too, and say the candidate keeps the repository
  closed in Script 2 while the partner shows the altered function in a separate document.

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:224,242 and
  companion/interview-loops/mock-loop-scripts.md:97 — Ch 12's half loop is "three rounds back to back
  with one switch"; the scripts' half loop is "slots 1 to 3: three rounds, one break, at least one
  switch", and slots 1–3 of the sample order (AI-free, AI-allowed, AI-free) hold two switches and a
  break. Fix: one wording in both: "slots 1 to 3: three rounds, one break, two switches".

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx:143-154 — the chapter's running order
  ends at slot 5 and totals "about four and a half hours", while the scripts' order adds a 30-minute
  debrief (mock-loop-scripts.md:77), making the day about five hours. Fix: add the debrief row to Ch
  12's table and say "about five hours with the debrief".

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:322 — the worked example gives LLM system
  design weight 2 for an applied AI candidate, while the chapter's map marks that round **core** for the
  applied AI family (:230), and the weight rule gives 3 "to a round the posting's work centres on"
  (:297-299). The arithmetic is right; the reason is missing. Fix: add "(needed, but this posting
  centres on evaluation, not architecture)" to the row.

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:108-111 — the CoderPad callout lists "AI
  platform engineer (40%), LLM apps engineer (22%) and evaluation engineer (7%)", skipping the page's
  second answer, "Data/ML roles" at 38% (cached CoderPad page, table "Which AI-oriented roles are you
  hiring for in 2026?"). Read in order, 22% looks like the runner-up. Fix: include "data and ML roles
  (38%)", or say "among the answers were …".

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:326 — the model follow-up answer
  drops the questions the two labellers disagreed on ("we kept the question out of the set"), which
  removes the hard tenth from the measure behind "52% to 81%" and departs from Ch 8:116 ("where
  labellers disagree, success has not been defined yet"). Fix: "we settled the rule with the policy
  owner, relabelled them, and logged why".

- [nit] src/data/loops_agentic_coding_round_demo.json:45-54 (item `fix-on-fix`) — the scenario has
  already sent two failed fix prompts, while Ch 3 teaches reverting once "one fix prompt has not cleared
  it" (03-agentic-coding-round.mdx:257) and its practice reverts "after one fix attempt" (:333-334). The
  explanation ("Two failed fixes suggest …") reads as if two were the threshold. Fix: "Step two failed,
  and your one fix prompt changed the failure without clearing it."

- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:317,325 — the practice
  asks each sub-problem for "the cost of a wrong answer", and *Bed-status updates* gives none; and the
  decomposition marks pharmacy reconciliation "model, no", while the "Not yet" answer offers "The model
  can flag mismatches". Fix: add "cost of error, low: a bed shows free late" and mark pharmacy "model,
  possibly later (flagging mismatches for the pharmacist)".

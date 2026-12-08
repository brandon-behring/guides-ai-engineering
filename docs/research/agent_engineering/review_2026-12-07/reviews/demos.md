# Wave 3 acceptance gate: demos

I read the 7 authored quizzes (`src/data/agents_*_demo.json`, 52 items) in full and checked them against CLAUDE.md § Demos. For each item I checked whether the answer is defensible against its chapter and the ledger, looked for misconceptions in the explanation and principle, for candidates that carry a verdict, for give-aways (length, absolutes, hedging, wording echoed from the prompt), for names, and for fabricated output. I also ran a script that counts absolute words in correct and wrong candidates, and computed each correct answer's displayed position with `src/lib/display-order.mjs`. Every position (1 to 4) gets a roughly fair share across the 52 items.

I regenerated the six computed demos with `python3 scripts/build_demo_data.py` (exit 0). `git status --short src/data` printed nothing afterwards, so the JSON has not drifted from the code. I traced every number that Ch 0, 1, 2, 3, 7, 10, 11 and 12 quote from a demo or companion run back to the JSON and to `companion/src/mini_harness/*.py`. That covers the spend formula, the cache percentages, the context multiples, the clearing and compaction events, the isolation totals, pass@k and pass^k, the seed spread, and the Ch 12 scoring arithmetic. I re-ran Ch 4's `ToolSpec` and `error_observation` examples and Ch 10's `trifecta` excerpt: each prints what the chapter shows (`(109, 60)`, the error text verbatim, `['refund_order', 'order_status']`, `True True ('external_comms',)`). All 12 names the chapters import from `mini_harness` exist.

For the islands, I read `ContextBudgetExplorer.tsx` (350 lines) and `AgentReliabilityExplorer.tsx` (268 lines) in full, plus `git diff da130ad cda59f6 -- src/components/AgentTraceExplorer.tsx`. The diff only adds optional fields, so the old `agent_loop_demo.json` that LLM App Eng Ch 8 uses renders as before, except that the dark-mode text is now readable.

Gates I ran:
- `companion/tests/test_mini_harness.py`: 28 tests passed.
- Package doctests: 228 run, 0 failed.
- `known_false.py`: 0 matches.
- `check_dated_names.py`: 0 hits.
- `check_chapter_sources.py`: 0 problems.
- `check_chapter_shape.py --all`: 65 files, 0 problems.
- `check_mdx.mjs`: 13/13 compiled.

All 13 MDX chapters import their data statically and mount each island with `client:visible`. I found no vendor, product or model name in any demo JSON, and no fabricated model output.

**Not checked:** I did not render the islands in a browser, so contrast and focus findings below are judged from the code and the CSS tokens. `npm run build` is forbidden by the brief, so it was not run.

Severity counts: **must-fix 0 · should-fix 8 · nit 9**

## Findings, most severe first

- [should-fix] src/components/ContextBudgetExplorer.tsx:170-185 — The bars are focusable widgets placed inside an SVG marked `role="img"`, and their focus outline is suppressed.
  - **Evidence:** line 170: `<svg … role="img" aria-label={…}>`. Lines 183-185: `<g key={i} tabIndex={0} role="button" aria-label={ariaFor(p)} onMouseEnter={…} onFocus={…} onClick={…} style={{ cursor: 'pointer', outline: 'none' }}>`.
  - **What goes wrong:** children of `role="img"` are presentational. A screen reader announces one image and never reaches the per-turn `aria-label`s, yet a keyboard user still has to tab through up to 16 stops. With `outline: 'none'`, the only focus cue is the band fill `var(--color-bg-subtle,#f4f4f4)`, which is close to the page background, most of all in dark mode.
  - **Already covered:** the range slider at lines 237-243, with its aria-live readout, does the same selection accessibly.
  - **Fix:** remove `tabIndex`, `role` and `onFocus` from the `<g>` and keep the bars mouse-only, as `AgentReliabilityExplorer` does; the slider remains the keyboard path. Otherwise, drop `role="img"` from the `<svg>` and draw a visible focus ring, for example a `stroke` on the active band.

- [should-fix] src/components/ScenarioQuiz.tsx:34-35 (existed before this wave, but all 7 new quizzes inherit it) — After a pick, the revealed answer is unreadable in dark mode.
  - **Evidence:** `if (isAnswer) { bg = '#dcfce7'; … } else if (isPick) { bg = '#fee2e2'; … }`, and the candidate's text colour is inherited. In dark mode the inherited text is the light page ink, so light text sits on a pale green or pink background (about 1.2:1 by my estimate).
  - **Precedent:** this wave already fixed the same problem in `AgentTraceExplorer` with `BOX_INK = '#1a1a19'`, pinned on its coloured boxes.
  - **Fix:** in the two coloured branches, set `color: '#1a1a19'` (or a shared ink constant) next to `bg`.

- [should-fix] src/content/agent-engineering/12-agent-design-capstone.mdx:211, 233-237 — The weak design's Communication score contradicts the scoring grid.
  - **Evidence:** the grid's 0 cell for Communication (line 211) reads "No structure the interviewer can follow; requirements never stated". The 1 cell reads "A structure, but the clock lost on one step, or a cue from the interviewer missed". The critique (line 233) scores **1** although "no requirements were stated", and line 237 then totals "1 + 0 + 0 + 2 = 3 of 10".
  - **Why it matters:** a reader who applies the grid as printed gets 0 for Communication and a total of 1 of 10. The chapter exists to teach scoring against this grid.
  - **Fix:** either score Communication 0 and change line 237 to "1 + 0 + 0 + 0 = 1 of 10", or move "requirements never stated" out of the 0 cell (say, "No structure the interviewer can follow") and add "requirements unstated" to the 1 cell.

- [should-fix] src/data/agents_why_agent_engineering_demo.json item `invoice-mismatch` (line 32) — The quiz gives away the Practice that follows it.
  - **Evidence:** the item's scenario is an invoice pipeline where mismatches need lookups "in an order that depends on what each one shows". Its correct answer is "A workflow with one agent step, entered only when the totals disagree".
  - Practice `ap-desk-agent-or-workflow` sits at `00-why-agent-engineering.mdx:369`, five lines after the quiz (line 364). It poses the same accounts-payable scenario ("resolving those means looking up the purchase order … in an order that depends on what each lookup shows"). Its answer at line 382 opens "a workflow with one agent step".
  - **Fix:** move the quiz item to another domain with the same shape, such as insurance claims that need an adjuster's lookups only when a damage estimate and a policy limit disagree. Alternatively, change the Practice's domain.

- [should-fix] src/data/agents_why_agent_engineering_demo.json item `forgot-constraint` (line 84) — The item uses "cleared" for removing turns. The guide's term "clearing" means replacing old tool results only, and leaves user messages in place.
  - **Evidence:** the correct answer reads "Context: how the early turns were kept, summarized or cleared". The explanation reads "the first message can be summarized away by compaction or dropped when older turns are cleared".
  - **Canon:** Ch 3 line 127 defines "**Tool-result clearing** replaces old tool results in the context with a short placeholder". `clear_tool_results` keeps user turns. Under the guide's own definition, clearing cannot drop the user's first message.
  - **Fix:** in the answer, write "how the early turns were kept, summarized or dropped". In the explanation, write "or dropped when the harness truncates older turns".

- [should-fix] Quiz-wide (absolute words act as an elimination cue): in 18 of 52 items, the correct answer has no absolute word while two or three distractors carry "always", "never", "every", "only ever", "exactly", "whatever" or "any". A test-wise reader can rule distractors out without the chapter.
  - **Evidence**, worst first, items where all three distractors are absolute or straw men:
    - `agents_skills_and_instructions_demo.json` `nested-precedence` (line 45): "sets the baseline for every directory", "two instruction files always cancel each other", "the latest text in a session always wins".
    - `repository-tour` (line 84): "any new contributor", "at the start of every single task", "only ever read locally".
    - `agents_mcp_in_depth_demo.json` `annotation-trust` (line 19): "annotations must be accurate", "no annotation from any server", "since two signals agree".
    - `must-hold-rule` (line 6): "before every push", "every session … overrides every file".
    - `evidence-reading` (line 71): "settles the question for every repository and every agent", "the study must be flawed", "Double the file's length".
  - **Answers themselves are sound:** `nested-precedence` is supported by the ledger ("the closest AGENTS.md to the edited file wins", claims.yml:4868; the Codex and Copilot entries at 3234 and 3316). The problem is the distractors.
  - **Fix:** in each listed item, rewrite at least two distractors as qualified, plausible errors. For `nested-precedence`, for example: "The root file's rule, since a repository-wide rule is the one reviewers will check against". For `evidence-reading`: "Keep the file: the study's tasks were public benchmarks, and your repository has conventions a benchmark lacks". In a few items, put a qualifier into a wrong answer and keep the correct answer plain.

- [should-fix] src/data/agents_agent_design_capstone_demo.json item `more-agents` (line 97) — The correct answer is the only qualified candidate.
  - **Evidence:** the correct answer is "Only if the work splits into parts needing their own context; one loop fits here, at lower cost". The distractors are "Yes: a specialist agent for each step is more accurate…", "Yes, because each specialist can run on a smaller model…" and "No: systems of several agents are never worth their cost, whatever the task turns out to be".
  - **Fix:** replace one "Yes" with a qualified wrong answer, for example "Only if eligibility and drafting the reply need different models; then split them, since a smaller model handles the reply".

- [should-fix] src/data/agents_agent_design_capstone_demo.json item `trifecta` (line 58) — The distractors are not plausible security answers, and the term itself points to the key.
  - **Evidence:** the prompt names all three legs ("reads customers' messages, can see their orders and home addresses, and can send them email"). Only the correct answer uses the guide's term ("All three trifecta legs in one agent…"). The distractors are "Tone…", "Speed…" and "Length…", none of which a reader of Ch 10 would take for the risk being asked about.
  - **Fix:** use security-shaped distractors that Ch 10 refutes. For example: "Prompt injection: add a classifier that screens each customer message before the model sees it"; "Data at rest: encrypt the addresses in the orders store"; "Spam: rate-limit outgoing email per customer". Drop the word "trifecta" from the correct answer ("Private data, untrusted messages and outbound email in one agent: …").

- [nit] src/data/agents_agent_design_capstone_demo.json item `the-close` (line 110) — "Minute 44. Two minutes remain." does not fit the chapter's 45-minute clock (descriptions at lines 6, 34 and 69; line 265: "reached minute 45 mid-sentence"). Fix: "Minute 43. Two minutes remain." or "Minute 44. One minute remains."

- [nit] scripts/build_demo_data.py:2197-2200 → src/data/reliability_demo.json:13 and src/content/agent-engineering/11-agent-evals-in-practice.mdx:281-282 — "the flaky agent's pass@1 on the same 80 trials ranges from 0.637 to 0.825" has two problems.
  - Each seed draws 80 different trials of the same 8-task × 10-trial suite, so they are not "the same 80 trials".
  - The minimum is 0.6375 (`flaky_pass1_min` in the JSON). `f"{0.6375:.3f}"` prints `0.637` because of float representation, where conventional rounding gives 0.638.
  - Fix: write "over 80 fresh trials of the same suite per seed", and format with `:.2f` ("0.64 to 0.83") or `:.4f`. Update the Ch 11 line to match.

- [nit] src/data/reliability_demo.json `note` — The note names an internal JSON key: "(seed_spread reports how far one seed's result moves from that)". The island renders the note to readers. Fix: "(the seed-to-seed spread below shows how far one seed's result moves from that)".

- [nit] src/data/harness_demo.json `note` — The note states what is computed ("Every trace is real mini_harness.run_harness output…") and what is authored ("Authored: the world, the policies…"). It does not label its assumptions. In particular, it omits that each scenario's step and token limits were chosen so that the stop condition it illustrates fires. Fix: add "Assumed: the limits of each scenario, chosen so that its stop condition fires; the token proxy stands in for a tokenizer."

- [nit] src/data/agents_computer_use_and_voice_demo.json item `downscaled-clicks` (line 19) — The prompt rules out the distractor "Shrinking the image changed its aspect ratio…", because it says each screenshot is shrunk "to half its width and height", which keeps the ratio. Fix: replace it with a plausible wrong mechanism, for example "The screen scrolled between the screenshot and the click, so each target had moved".

- [nit] src/data/agents_computer_use_and_voice_demo.json item `checked-speech` (line 97) — The explanation ends "The bank pays for this in latency, which it buys back elsewhere." Neither Ch 9 nor the item says where the latency is bought back. Fix: end at "The bank pays for this in latency." or name the lever Ch 9 gives, such as streaming the checked text to speech sentence by sentence, if the ledger supports it.

- [nit] src/data/agents_tool_design_demo.json item `event-log-flood` (line 19) — The distractor "Truncate every result at a fixed size, with no marker, so it never exceeds the budget" flags its own flaw with "with no marker". Fix: "Truncate every result at a fixed size so it never exceeds the budget". The explanation already says "A silent cut hides that anything is missing".

- [nit] src/data/agents_why_agent_engineering_demo.json item `hidden-instruction` (line 97) — The distractor "The fetch tool, which should strip every sentence from pages" is a straw man. Fix: "The fetch tool, which should drop any sentence phrased as an instruction before returning the page". This is a real, insufficient defence, and the explanation already answers it.

- [nit] src/data/agents_why_agent_engineering_demo.json item `whole-table` (line 58) — The answer blames "The tool executor: its results had no size bound or pagination", but Ch 4 puts pagination in the tool's own design (`paginate`, Ch 4 lines 338-345). Ch 0's harness table can be read either way, so the answer is defensible. Fix: "The tool layer: neither the tool nor its executor bounded or paginated the result".

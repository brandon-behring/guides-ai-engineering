# Wave 3 review: companion changes the chapters must follow

The companion fixer applied every finding of the companion block (39 tests, up from 28; each new
behaviour test fails on the previous code). No computed demo number changed, except that the
reliability demo now prints the seed spread exactly (0.6375 to 0.825, was 0.637). Every code
excerpt in the chapters still runs with the outputs shown. These chapter lines must change; the
replacement text is the companion fixer's, checked against the code.

## Block A (Ch 1)

- **Ch 1:163** (comment in the `run_harness` excerpt), optional: `# past the trigger: clear older
  tool results (compaction="clear")`. The parameter keeps the name `compact_at`.
- **Ch 1:407-408:** "A rule or an approver that raises an error, or answers with anything but yes
  or no, counts as a denial".

## Block B (Ch 3)

- **Ch 3:356-358:** "…two of the four facts that compaction drops can be recovered from memory, each
  by reading its note back (19 and 22 tokens); the demo never makes those reads, so its totals leave
  that cost out, and the two it never wrote are gone."
- **Ch 3:430-431:** "Memory could recover the two of those four that the agent wrote down, by reads
  of 19 and 22 tokens the simulation never makes; after the compaction its totals match plain
  compaction's turn for turn."
- The compaction demo's fact table now shows ", at 19 tokens" and ", at 22 tokens" for the two
  facts in memory, and its note says memory is written but never read back in the simulation.

## Block C (Ch 4)

- **Ch 4:405** (timeouts): "a timeout or a dropped connection: retry a read once, and report the
  outage if it fails again; for a write, check whether it took effect before trying again, or retry
  only with the same idempotency key, since a timeout does not say whether the write happened
  ([LLM App Engineering Chapter 8](/ai-engineering/chapters/llm-app-engineering/agents-tool-use/))".
  `error_observation`'s default hint now does the same for a tool flagged `writes`.
- **Ch 4:334-346:** the `paginate` docstring now holds the chapter's block verbatim, so "its tested
  docstring example" is true as written.

## Block E (Ch 10)

- **Ch 10:359:** "has run" becomes "has been called (even if the call failed: its error text can
  carry an outsider's words)".
- **Ch 10:365-368:** replace the first block of the `permissions.py` excerpt (the `escalate` block
  below it is unchanged):

  ```python
  # Gate.invoke, just before a tool runs: calling an untrusted tool taints the rest of the run,
  # even if the call then raises, since its error message can carry an outsider's text.
  if spec.untrusted_content and not self.tainted:
      self.tainted = True
      self.taint_source = f"{spec.name} at step {step}"
  ```
- **Ch 10:603-604:** "a rule whose predicate raises or returns anything but true or false, or an
  approver that crashes or answers with anything but yes or no, is treated as `deny`".
- **Ch 10:639-640:** "The reviewer is scripted too: it approves an email whose recipient is any
  customer address on file; it does not read the body, and declines everything else."
- **Ch 10:658-660:** "In the demo, `fetch_page` can reach any https address, so it is flagged as
  external communication as well as untrusted content: the first fetch runs before anything
  untrusted is in the context, and any later fetch is gated like a send. The scripted agent fetches
  once, so only the sends show the gate at work." Keep "The strictest setting trades the task for
  the guarantee" (654-656): with the fetch flagged, it is now true.
- The gate demo's "none" lesson now names the ways out as "(fetch_page, send_email)", and its
  "deny" lesson adds that a second fetch would have been blocked too. The trifecta excerpt's
  printed results are unchanged.

## Block F (Ch 11)

- **Ch 11:281-282:** "Over seeds 0 to 19, each drawing 80 fresh trials of the same suite, the flaky
  agent's pass@1 ranges from 0.6375 to 0.825."

## Behaviour changes a chapter may describe

- The gate now fails closed on a non-boolean answer from a rule's predicate or an approver, refuses
  a tool that was not registered with it, and taints the run when an untrusted tool is called, even
  if the call raises.
- `PermissionPolicy.unmatched()` lists rules whose pattern matches no tool (a mistyped deny rule);
  `strict_rules=True` refuses them.
- `run_harness`'s token budget counts the next call's input; a run can end up to one call's output
  past its cap (Ch 1 already says so).
- `SessionResult.recall_tokens` gives the cost of reading each fact's note back.

## Visual changes to published pages

- `ScenarioQuiz` (every guide's quizzes): in dark mode only, after a pick, the text on the pale
  green (correct) and pale pink (wrong pick) backgrounds is now dark (`#1a1a19`) instead of cream.
  Light mode is unchanged.
- `AgentTraceExplorer`: no code change in this round.
- `ContextBudgetExplorer` (draft chapters only): the bars are no longer tab stops; the slider is the
  keyboard path.

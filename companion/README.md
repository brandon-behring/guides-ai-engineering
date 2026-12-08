# companion — `mini_eval`

The **build-your-own** companion library for the AI Engineering guides. Deliberately
minimal, stdlib-only, **for learning, not production** — you build it
chapter-by-chapter to see the mechanism, then bridge to the production tools
(`eval-toolkit`, RAGAS, scikit-learn).

## Modules

- `mini_eval.metrics` — confusion matrix, precision/recall/F1/accuracy, the
  threshold sweep, average precision (Evaluation Ch 2).
- `mini_eval.judge` — a mock-model LLM-as-judge harness with position/verbosity
  bias and the swap-and-aggregate debias (Evaluation Ch 7).

Future guides add modules to the same package (`mini_rag`, `mini_agent`, ...).

### `mini_harness` (Agent Engineering, Guide 6)

The harness around an agent loop. It extends `mini_agent` (its `Tool`, `Action`, `Finish`,
`Step` and `run_agent`) and measures with `mini_eval.agent` (`pass_at_k`, `pass_hat_k`), rather
than rebuilding either.

- `mini_harness.tokens`: `count_tokens`, a declared proxy and not any tokenizer. Compare
  quantities it measures with each other; never read its counts as a model's.
- `mini_harness.context`: segments, a context with a budget and per-role totals, a generic
  prefix-cache model (`cached_prefix_tokens`) and `assemble` (slots in a stated order).
- `mini_harness.compaction`: clearing old tool results, compaction with a scripted summarizer
  that keeps only lines marked `FACT:`, `DECISION:` or `TODO:`, a memory store, a handoff note,
  and `simulate_session` over four policies (memory is written, never read back; its
  `recall_tokens` give what each read would cost).
- `mini_harness.tools`: tool specs with capability flags, a catalog with keyword search,
  pagination of long results, and error observations that say what to try next.
- `mini_harness.subagents`: `run_subagent` (a fresh context that returns a condensed result)
  and `compare_isolation` (the parent's context against the tokens across all contexts).
- `mini_harness.permissions`: rules where the first match wins, a default for tools that write,
  the taint rule for untrusted content, a check for the private-data, untrusted-content and
  outbound combination, and `run_gated_agent`. The gate fails closed: a rule or an approver that
  raises or answers with anything but a bool denies, an unregistered tool is refused, and
  `PermissionPolicy.unmatched` (or `strict_rules=True`) reports a rule that matches no tool.
- `mini_harness.trials`: seeded repeated trials, an outcome grade and a trajectory grade,
  pass@k against pass^k, and the runs where the two grades disagree.
- `mini_harness.harness`: `run_harness`, the loop with context accounting, a compaction
  trigger, the permission gate and five stop conditions.
- `mini_harness.scenarios`: the authored worlds and scripted policies the tests and demos use.

Every policy, summarizer and approver in it is scripted (deterministic or seeded), so each
trace is real output and reproducible; in a deployed agent a model holds those seats.

## Workflow artifacts

Two guides teach a practice rather than a system, so their companions are worksheets, not code:

- [`working-with-ai/`](./working-with-ai/README.md): the AI-assisted working loop (Guide 4).
- [`interview-loops/`](./interview-loops/README.md): per-round preparation for AI-era interview
  loops (Guide 5).

## Use

```bash
python3 tests/test_mini_eval.py          # run the correctness tests (no pytest needed)
python3 tests/test_mini_harness.py       # likewise for each package
pip install -e .                          # or install editable (hatchling, src-layout)
```

```python
from mini_eval import threshold_sweep, PairwiseJudge, position_flip_rate
from mini_harness import run_harness, simulate_session, run_trials
```

It is also the engine behind the guides' interactive demos: `scripts/build_demo_data.py`
runs these functions offline and dumps JSON the browser islands read.

"""mini_harness: the build-your-own harness companion for the Agent Engineering guide.

Deliberately minimal, stdlib-only, **for learning, not production**. It *extends* ``mini_agent``
(its ``Tool``, ``Action``, ``Finish``, ``Step`` and ``run_agent``) and *measures* with
``mini_eval.agent`` (``pass_at_k``, ``pass_hat_k`` and their means) rather than rebuilding
either. Module map:

- ``mini_harness.tokens``      - ``count_tokens``, a declared proxy (not any vendor's tokenizer):
  ratios between quantities it measures are meaningful, absolute counts are not.
- ``mini_harness.context``     - Segment, Context (budget, per-role totals, headroom, overflow),
  ``cached_prefix_tokens`` (a generic prefix-cache model) and ``assemble`` (stated slot order).
- ``mini_harness.compaction``  - clearing tool results, compaction with a scripted extractive
  summarizer, MemoryStore, HandoffNote, and ``simulate_session`` over four policies.
- ``mini_harness.tools``       - ToolSpec (definition tokens, capability flags), ToolCatalog with
  keyword search, ``paginate`` and actionable ``error_observation``.
- ``mini_harness.subagents``   - ``run_subagent`` (fresh context, condensed result) and
  ``compare_isolation`` (the parent's context against the total across contexts).
- ``mini_harness.permissions`` - Rule, PermissionPolicy (first match wins, a write default, the
  taint rule), ``trifecta``, Gate, and ``run_gated_agent``.
- ``mini_harness.trials``      - ``run_trials`` for seeded stochastic policies, outcome and
  trajectory grades, ``reliability_table`` (pass@k, pass^k) and ``disagreements``.
- ``mini_harness.harness``     - ``run_harness``: the loop with context accounting, a compaction
  trigger, the gate, and five stop conditions.
- ``mini_harness.scenarios``   - the authored worlds and scripted policies the tests and demos use.

Every policy, summarizer and approver here is scripted (deterministic, or seeded) so every trace
is honest and reproducible; in production a model holds those seats.
"""

from .tokens import count_tokens
from .context import (
    ROLES,
    Segment,
    Context,
    cached_prefix_tokens,
    assemble,
    render_action,
    step_segments,
    agent_prefix,
)
from .compaction import (
    MARKERS,
    POLICIES,
    FACT_PLACES,
    Edit,
    is_placeholder,
    clear_tool_results,
    extractive_summary,
    compact,
    MemoryStore,
    HandoffNote,
    ToolExchange,
    Turn,
    SessionEvent,
    TurnRecord,
    SessionResult,
    simulate_session,
)
from .tools import (
    ToolSpec,
    ToolCatalog,
    Page,
    paginate,
    error_observation,
)
from .subagents import (
    SubagentResult,
    Subtask,
    CallPoint,
    IsolationReport,
    run_subagent,
    delegate_tool,
    compare_isolation,
)
from .permissions import (
    DECISIONS,
    Rule,
    Verdict,
    PermissionPolicy,
    Trifecta,
    trifecta,
    deny_all,
    approve_all,
    GateEvent,
    Gate,
    GatedTrace,
    run_gated_agent,
)
from .trials import (
    DISAGREEMENT_KINDS,
    Task,
    Grade,
    grade_outcome,
    grade_trajectory,
    TrialRecord,
    TrialReport,
    run_trials,
    reliability_table,
    Disagreement,
    disagreements,
)
from .harness import (
    STOP_REASONS,
    COMPACTIONS,
    HarnessStep,
    HarnessTrace,
    run_harness,
)

__all__ = [
    "count_tokens",
    "ROLES",
    "Segment",
    "Context",
    "cached_prefix_tokens",
    "assemble",
    "render_action",
    "step_segments",
    "agent_prefix",
    "MARKERS",
    "POLICIES",
    "FACT_PLACES",
    "Edit",
    "is_placeholder",
    "clear_tool_results",
    "extractive_summary",
    "compact",
    "MemoryStore",
    "HandoffNote",
    "ToolExchange",
    "Turn",
    "SessionEvent",
    "TurnRecord",
    "SessionResult",
    "simulate_session",
    "ToolSpec",
    "ToolCatalog",
    "Page",
    "paginate",
    "error_observation",
    "SubagentResult",
    "Subtask",
    "CallPoint",
    "IsolationReport",
    "run_subagent",
    "delegate_tool",
    "compare_isolation",
    "DECISIONS",
    "Rule",
    "Verdict",
    "PermissionPolicy",
    "Trifecta",
    "trifecta",
    "deny_all",
    "approve_all",
    "GateEvent",
    "Gate",
    "GatedTrace",
    "run_gated_agent",
    "DISAGREEMENT_KINDS",
    "Task",
    "Grade",
    "grade_outcome",
    "grade_trajectory",
    "TrialRecord",
    "TrialReport",
    "run_trials",
    "reliability_table",
    "Disagreement",
    "disagreements",
    "STOP_REASONS",
    "COMPACTIONS",
    "HarnessStep",
    "HarnessTrace",
    "run_harness",
]

__version__ = "0.1.0"

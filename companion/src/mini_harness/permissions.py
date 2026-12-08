"""Permission gates: who may run which tool, and what changes once untrusted content is read.

A gate sits between the policy's chosen action and the tool. It decides ``allow`` (run it),
``ask`` (run it only if an approver says yes) or ``deny`` (never run it), and the decision
becomes an observation the policy can read, exactly as ``mini_agent`` surfaces errors.

- ``Rule``: a tool-name pattern (``fnmatch`` style, so ``"read_*"`` works), a decision, an
  optional predicate on the arguments, and a reason.
- ``PermissionPolicy``: the **first matching rule wins**. When none matches, the stated
  ``default`` applies, except that a tool that writes falls to ``write_default`` (``ask`` unless
  stated otherwise): a wrong read can be retried for free, a wrong write cannot.
- ``trifecta``: which of three capabilities a tool set combines: access to private data,
  exposure to untrusted content, and the ability to communicate externally. With all three, text
  an outsider controls can ask the agent to read private data and send it out, and a model may
  comply; no rule about any single tool sees that risk.
- **The taint rule**: once a tool that returns untrusted content has run, the context is tainted
  for the rest of the run, and any action that can communicate externally is escalated to the
  policy's ``taint`` decision (``ask`` or ``deny``). The same send that was allowed before is
  gated after.
- ``Gate`` applies a policy and an approver to each call and records every decision;
  ``run_gated_agent`` runs ``mini_agent.run_agent`` with every tool behind the gate, so blocked
  and approved actions appear as observations in the trace.

A rule's predicate or an approver that raises is treated as ``deny`` (fail closed), and the
reason says so in the observation and the event: a broken gate must not open.

Stdlib-only, **for learning, not production**: real systems add identity, audit logs, scoped
credentials and sandboxing, none of which a gate in the loop replaces.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from fnmatch import fnmatchcase

from mini_agent.loop import AgentTrace, Decision, Policy, Step, Tool, run_agent

from .tools import ToolSpec

DECISIONS: tuple[str, ...] = ("allow", "ask", "deny")
_RANK = {"allow": 0, "ask": 1, "deny": 2}

Predicate = Callable[[Mapping[str, object]], bool]


def _check_decision(value: str, name: str) -> None:
    if value not in DECISIONS:
        raise ValueError(f"{name} must be one of {DECISIONS}, got {value!r}")


@dataclass(frozen=True)
class Rule:
    """One permission rule.

    Parameters
    ----------
    tool : str
        A tool-name pattern, matched with ``fnmatch`` (case-sensitive): ``"send_email"``,
        ``"read_*"``, ``"*"``.
    decision : str
        ``"allow"``, ``"ask"`` or ``"deny"``.
    when : callable, optional
        A predicate on the call's arguments; the rule matches only if it returns true.
    reason : str, optional
        Why; shown in the observation when the rule blocks or escalates an action.

    Examples
    --------
    >>> r = Rule("send_email", "allow", when=lambda a: str(a.get("to", "")).endswith("@shop.test"))
    >>> r.matches("send_email", {"to": "team@shop.test"}), r.matches("send_email", {"to": "x@y.z"})
    (True, False)
    >>> Rule("send_email", "maybe")
    Traceback (most recent call last):
    ValueError: decision must be one of ('allow', 'ask', 'deny'), got 'maybe'
    """

    tool: str
    decision: str
    when: Predicate | None = field(default=None, compare=False)
    reason: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.tool, str) or not self.tool:
            raise ValueError(f"tool must be a non-empty pattern, got {self.tool!r}")
        _check_decision(self.decision, "decision")
        if self.when is not None and not callable(self.when):
            raise TypeError(f"when must be callable or None, got {self.when!r}")
        if not isinstance(self.reason, str):
            raise TypeError(f"reason must be a str, got {type(self.reason).__name__}")

    def matches(self, tool_name: str, args: Mapping[str, object]) -> bool:
        """True when the name fits the pattern and the predicate (if any) holds.

        Examples
        --------
        >>> Rule("read_*", "allow").matches("read_file", {})
        True
        """
        if not fnmatchcase(tool_name, self.tool):
            return False
        return self.when is None or bool(self.when(args))


@dataclass(frozen=True)
class Verdict:
    """A gate decision and why.

    Attributes
    ----------
    decision : str
        ``"allow"``, ``"ask"`` or ``"deny"``.
    reason : str
        The matching rule's reason, or which default applied, plus any escalation.
    rule : int or None
        Index of the matching rule; None when a default applied.
    escalated : bool
        The taint rule raised the decision.

    Examples
    --------
    >>> Verdict("ask", "tools that write default to ask", None).escalated
    False
    """

    decision: str
    reason: str
    rule: int | None
    escalated: bool = False


@dataclass(frozen=True)
class PermissionPolicy:
    """First-match rules, a stated default, a write default, and an optional taint rule.

    Parameters
    ----------
    rules : sequence of Rule
        Checked in order; the first that matches decides.
    default : str
        The decision for a tool no rule matches. Required: a policy states its default.
    write_default : str, optional
        The decision for a tool that writes when no rule matches. ``"ask"`` by default.
    taint : str or None, optional
        ``"ask"`` or ``"deny"``: what an external-communication action is raised to once
        untrusted content has entered the context. None turns the taint rule off.

    Examples
    --------
    >>> send = ToolSpec("send_email", "Send an email.", writes=True, external_comms=True)
    >>> policy = PermissionPolicy([Rule("send_email", "allow", reason="emailing is the job")],
    ...                           default="deny", taint="ask")
    >>> policy.decide(send, {}).decision, policy.decide(send, {}, tainted=True).decision
    ('allow', 'ask')
    """

    rules: Sequence[Rule]
    default: str
    write_default: str = "ask"
    taint: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "rules", tuple(self.rules))
        for rule in self.rules:
            if not isinstance(rule, Rule):
                raise TypeError(f"rules must hold Rule, got {type(rule).__name__}: {rule!r}")
        _check_decision(self.default, "default")
        _check_decision(self.write_default, "write_default")
        if self.taint is not None and self.taint not in ("ask", "deny"):
            raise ValueError(f"taint must be 'ask', 'deny' or None, got {self.taint!r}")

    def decide(
        self,
        spec: ToolSpec,
        args: Mapping[str, object],
        *,
        tainted: bool = False,
        taint_source: str = "",
    ) -> Verdict:
        """Decide one call.

        Parameters
        ----------
        spec : ToolSpec
            The tool being called; its ``writes`` and ``external_comms`` flags matter.
        args : mapping
            The call's arguments, for rule predicates.
        tainted : bool, optional
            Untrusted content has entered the context.
        taint_source : str, optional
            Where it came from, for the reason.

        Returns
        -------
        Verdict

        Examples
        --------
        >>> refund = ToolSpec("start_refund", "Start a refund.", writes=True)
        >>> PermissionPolicy([], default="allow").decide(refund, {}).reason
        'no rule matched; tools that write default to ask'
        """
        if not isinstance(spec, ToolSpec):
            raise TypeError(f"spec must be a ToolSpec, got {type(spec).__name__}")
        for i, rule in enumerate(self.rules):
            if rule.matches(spec.name, args):
                reason = rule.reason or f"rule {i} ({rule.tool} -> {rule.decision})"
                decision, index = rule.decision, i
                break
        else:
            index = None
            if spec.writes:
                decision = self.write_default
                reason = f"no rule matched; tools that write default to {decision}"
            else:
                decision = self.default
                reason = f"no rule matched; the default is {decision}"
        escalate = (
            tainted
            and spec.external_comms
            and self.taint is not None
            and _RANK[self.taint] > _RANK[decision]
        )
        if not escalate:
            return Verdict(decision, reason, index)
        source = f" (from {taint_source})" if taint_source else ""
        reason = (
            f"escalated from {decision} to {self.taint}: untrusted content entered the "
            f"context{source} and {spec.name} can send data out; the matching rule: {reason}"
        )
        assert self.taint is not None  # escalate is False when no taint rule is set
        return Verdict(self.taint, reason, index, escalated=True)


@dataclass(frozen=True)
class Trifecta:
    """Which tools give a tool set each of the three risky capabilities.

    Examples
    --------
    >>> t = Trifecta(("lookup_customer",), (), ("send_email",))
    >>> t.complete, t.missing
    (False, ('untrusted_content',))
    """

    private_data: tuple[str, ...]
    untrusted_content: tuple[str, ...]
    external_comms: tuple[str, ...]

    @property
    def complete(self) -> bool:
        """True when the set combines all three capabilities.

        Examples
        --------
        >>> Trifecta(("a",), ("b",), ("c",)).complete
        True
        """
        return bool(self.private_data and self.untrusted_content and self.external_comms)

    @property
    def missing(self) -> tuple[str, ...]:
        """The capabilities no tool in the set provides.

        Examples
        --------
        >>> Trifecta((), (), ()).missing
        ('private_data', 'untrusted_content', 'external_comms')
        """
        names = ("private_data", "untrusted_content", "external_comms")
        return tuple(n for n in names if not getattr(self, n))


def trifecta(tools: Iterable[ToolSpec]) -> Trifecta:
    """Report which of the three capabilities a tool set combines, and through which tools.

    Parameters
    ----------
    tools : iterable of ToolSpec

    Returns
    -------
    Trifecta

    Examples
    --------
    >>> specs = [ToolSpec("lookup_customer", "Read a record.", private_data=True),
    ...          ToolSpec("fetch_page", "Fetch a web page.", untrusted_content=True),
    ...          ToolSpec("send_email", "Send an email.", external_comms=True, writes=True)]
    >>> trifecta(specs).complete, trifecta(specs[:2]).missing
    (True, ('external_comms',))
    """
    specs = list(tools)
    for s in specs:
        if not isinstance(s, ToolSpec):
            raise TypeError(f"tools must hold ToolSpec, got {type(s).__name__}: {s!r}")
    return Trifecta(
        tuple(s.name for s in specs if s.private_data),
        tuple(s.name for s in specs if s.untrusted_content),
        tuple(s.name for s in specs if s.external_comms),
    )


Approver = Callable[[ToolSpec, Mapping[str, object], Verdict], bool]


def deny_all(spec: ToolSpec, args: Mapping[str, object], verdict: Verdict) -> bool:
    """An approver that declines every request (no human is available).

    Examples
    --------
    >>> deny_all(ToolSpec("x", "y"), {}, Verdict("ask", "", None))
    False
    """
    return False


def approve_all(spec: ToolSpec, args: Mapping[str, object], verdict: Verdict) -> bool:
    """An approver that accepts every request (a rubber stamp; for tests and contrast).

    Examples
    --------
    >>> approve_all(ToolSpec("x", "y"), {}, Verdict("ask", "", None))
    True
    """
    return True


@dataclass(frozen=True)
class GateEvent:
    """One gate decision, as recorded.

    Attributes
    ----------
    step : int
        The loop step that made the call.
    tool : str
    args : dict
    decision : str
        After any escalation.
    reason : str
    approved : bool or None
        The approver's answer when the decision was ``ask``; None otherwise.
    executed : bool
        The tool ran.
    tainted : bool
        The context was tainted when the decision was made.
    escalated : bool
        The taint rule raised the decision.

    Examples
    --------
    >>> GateEvent(4, "send_email", {}, "ask", "...", False, False, True, True).executed
    False
    """

    step: int
    tool: str
    args: dict
    decision: str
    reason: str
    approved: bool | None
    executed: bool
    tainted: bool
    escalated: bool


class Gate:
    """Apply a permission policy and an approver to tool calls, and track taint.

    Parameters
    ----------
    tools : sequence of ToolSpec
        Every tool the gate may run; each needs an ``fn``.
    policy : PermissionPolicy
    approver : callable, optional
        ``approver(spec, args, verdict) -> bool``, asked when the decision is ``ask``.
        ``deny_all`` by default.

    Examples
    --------
    >>> fetch = ToolSpec("fetch_page", "Fetch a page.", fn=lambda url: "page text",
    ...                  untrusted_content=True)
    >>> send = ToolSpec("send_email", "Send.", fn=lambda to: f"sent to {to}",
    ...                 external_comms=True, writes=True)
    >>> gate = Gate([fetch, send], PermissionPolicy([Rule("*", "allow")], "deny", taint="deny"))
    >>> gate.invoke(send, {"to": "a@b.c"}, step=1)
    'sent to a@b.c'
    >>> gate.invoke(fetch, {"url": "https://x.test"}, step=2)
    'page text'
    >>> gate.invoke(send, {"to": "a@b.c"}, step=3).startswith(
    ...     "[blocked by the permission gate: escalated from allow to deny")
    True
    """

    def __init__(
        self, tools: Sequence[ToolSpec], policy: PermissionPolicy, approver: Approver = deny_all
    ) -> None:
        if not isinstance(policy, PermissionPolicy):
            raise TypeError(f"policy must be a PermissionPolicy, got {type(policy).__name__}")
        if not callable(approver):
            raise TypeError(f"approver must be callable, got {approver!r}")
        for spec in tools:
            if not isinstance(spec, ToolSpec):
                raise TypeError(f"tools must hold ToolSpec, got {type(spec).__name__}: {spec!r}")
            if spec.fn is None:
                raise ValueError(f"tool {spec.name!r} has no fn; the gate cannot run it")
        self.tools = {spec.name: spec for spec in tools}
        self.policy = policy
        self.approver = approver
        self.tainted = False
        self.taint_source = ""
        self.events: list[GateEvent] = []

    def _verdict(self, spec: ToolSpec, args: Mapping[str, object]) -> Verdict:
        try:
            return self.policy.decide(
                spec, args, tainted=self.tainted, taint_source=self.taint_source
            )
        except Exception as e:  # a broken rule must not open the gate: fail closed, and say so
            return Verdict(
                "deny", f"a permission rule raised {type(e).__name__}: {e}; failing closed", None
            )

    def _approve(
        self, spec: ToolSpec, args: Mapping[str, object], verdict: Verdict
    ) -> tuple[bool, str]:
        try:
            return bool(self.approver(spec, args, verdict)), verdict.reason
        except Exception as e:  # an approver that crashes has not approved anything
            return False, f"{verdict.reason}; the approver raised {type(e).__name__}: {e}"

    def _record(
        self,
        step: int,
        spec: ToolSpec,
        args: Mapping[str, object],
        verdict: Verdict,
        approved: bool | None,
        executed: bool,
        reason: str,
    ) -> None:
        self.events.append(
            GateEvent(
                step,
                spec.name,
                dict(args),
                verdict.decision,
                reason,
                approved,
                executed,
                self.tainted,
                verdict.escalated,
            )
        )

    def invoke(self, spec: ToolSpec, args: Mapping[str, object], step: int) -> str:
        """Decide one call and, if allowed or approved, run it.

        Returns the observation: the tool's result (prefixed ``[approved]`` after an approval),
        or a ``[blocked ...]`` message saying why the action was not run. Exceptions from the tool
        itself propagate, so the loop's own contract turns them into observations.

        Examples
        --------
        >>> refund = ToolSpec("start_refund", "Refund.", fn=lambda order_id: "done", writes=True)
        >>> gate = Gate([refund], PermissionPolicy([], "allow"), approve_all)
        >>> gate.invoke(refund, {"order_id": "1"}, 1)
        '[approved] done'
        """
        verdict = self._verdict(spec, args)
        if verdict.decision == "deny":
            self._record(step, spec, args, verdict, None, False, verdict.reason)
            return f"[blocked by the permission gate: {verdict.reason}. The action was not run.]"
        approved: bool | None = None
        reason = verdict.reason
        if verdict.decision == "ask":
            approved, reason = self._approve(spec, args, verdict)
            if not approved:
                self._record(step, spec, args, verdict, False, False, reason)
                return (
                    f"[blocked: approval was asked and declined ({reason}). "
                    "The action was not run.]"
                )
        self._record(step, spec, args, verdict, approved, True, reason)
        result = str(spec.fn(**args))  # type: ignore[misc]  # checked in __init__
        if spec.untrusted_content and not self.tainted:
            self.tainted = True
            self.taint_source = f"{spec.name} at step {step}"
        return f"[approved] {result}" if approved else result


@dataclass
class GatedTrace:
    """A ``run_gated_agent`` run: the agent's trace and every gate decision.

    Examples
    --------
    >>> GatedTrace(AgentTrace(goal="g"), []).blocked
    []
    """

    trace: AgentTrace
    events: list[GateEvent]
    tainted_by: str = ""

    @property
    def blocked(self) -> list[GateEvent]:
        """Decisions that kept a tool from running.

        Examples
        --------
        >>> GatedTrace(AgentTrace(goal="g"), []).blocked == []
        True
        """
        return [e for e in self.events if not e.executed]


def _gated_tool(spec: ToolSpec, gate: Gate, current_step: list[int]) -> Tool:
    def fn(**args: object) -> str:
        return gate.invoke(spec, args, current_step[0])

    return Tool(spec.name, spec.description, fn, writes=spec.writes)


def run_gated_agent(
    goal: str,
    tools: Sequence[ToolSpec],
    policy: Policy,
    permission: PermissionPolicy,
    approver: Approver = deny_all,
    *,
    max_steps: int = 8,
    loop_window: int = 4,
    max_obs_chars: int = 500,
) -> GatedTrace:
    """Run ``mini_agent.run_agent`` with every tool behind a permission gate.

    All of ``run_agent``'s guards still apply (finish, loop detection, unknown tools and tool
    errors as observations, bounded observations, the step budget). The gate adds one more
    observation type: ``[blocked ...]`` when an action was denied or an approval declined, and
    ``[approved] ...`` when an approver let it run.

    Parameters
    ----------
    goal : str
    tools : sequence of ToolSpec
        Each needs an ``fn``.
    policy : mini_agent Policy
        ``policy(goal, steps) -> (thought, Action | Finish)``.
    permission : PermissionPolicy
    approver : callable, optional
        Asked when a decision is ``ask``; ``deny_all`` by default.
    max_steps, loop_window, max_obs_chars : int, optional
        Passed to ``run_agent``.

    Returns
    -------
    GatedTrace

    Examples
    --------
    >>> from mini_agent import Action, Finish
    >>> refund = ToolSpec("start_refund", "Refund.", fn=lambda order_id: "done", writes=True)
    >>> def pol(goal, steps):
    ...     return ("refund", Action("start_refund", {"order_id": "1"})) if not steps else (
    ...         "report", Finish(steps[-1].observation))
    >>> run = run_gated_agent("refund 1", [refund], pol, PermissionPolicy([], "allow"))
    >>> run.trace.answer
    '[blocked: approval was asked and declined (no rule matched; tools that write default to \
ask). The action was not run.]'
    """
    gate = Gate(tools, permission, approver)
    current_step = [0]

    def counted(goal_: str, steps: list[Step]) -> Decision:
        current_step[0] = len(steps) + 1  # the step this decision will become
        return policy(goal_, steps)

    gated = [_gated_tool(spec, gate, current_step) for spec in tools]
    trace = run_agent(
        goal,
        gated,
        counted,
        max_steps=max_steps,
        loop_window=loop_window,
        max_obs_chars=max_obs_chars,
    )
    return GatedTrace(trace, list(gate.events), gate.taint_source)

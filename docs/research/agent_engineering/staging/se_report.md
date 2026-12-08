# Cluster `se` report: security (ch 10) and agent-evals (ch 11)

Researcher `se`, Wave 3, 2026-12-07. 59 claims, 373 evidence entries, 46 pages cached in
`se_cache_manifest.yml`. Every excerpt is byte-exact in its cached capture; `--check` exits 0.
No payload, exploit string or step-by-step attack is quoted anywhere: the injection, reward-hack and
tool-poisoning claims name the attack class and the measured result only.

Tiers: T1 = official primary (the paper; the vendor's own docs or engineering blog; OWASP, MCP spec,
NIST); T3 = practitioner blog. No T2 (press) source is used.

## 1. Claims staged

### security

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_se_lethal_trifecta_term | Willison named the lethal trifecta; Meta credits it | Willison 2025-06-16 (coined the term only) + Meta 2025-10-31 | T3 + T1 |
| claim_se_rule_of_two | At most two of: untrusted input, sensitive access, state change/external comms, per session | Meta, 2025-10-31 | T1 |
| claim_se_rule_of_two_supervision | All three requires supervision; supplement to least privilege; can still fail | Meta, 2025-10-31 | T1 |
| claim_se_design_patterns_principle | Six isolation patterns; untrusted input must not trigger consequential actions | arXiv 2506.08837, 27 Jun 2025 | T1 |
| claim_se_design_patterns_heuristic | General-purpose agents unlikely to give guarantees; filters are heuristic | arXiv 2506.08837 | T1 |
| claim_se_plan_then_execute | Plan fixed before untrusted data; control-flow integrity, arguments still alterable | arXiv 2506.08837 | T1 |
| claim_se_dual_llm | Privileged model with tools, quarantined model without; results by reference; orchestrator | arXiv 2506.08837 | T1 |
| claim_se_camel | Control/data flow from trusted query; capabilities; 77% vs 84% on AgentDojo | arXiv 2503.18813, rev. 24 Jun 2025 | T1 |
| claim_se_agentdojo_benchmark | 97 tasks, 629 security cases; state-based criteria; LLM judge hijack risk | arXiv 2406.13352, 24 Nov 2024 | T1 |
| claim_se_agentdojo_results | <66% utility without attack; <25% attack success; 8% with detector; capable models easier to attack | arXiv 2406.13352 | T1 |
| claim_se_agentdojo_tool_filter | Tool filter 7.5% ASR; fails when tools unplannable or sufficient for attack (17%) | arXiv 2406.13352 (GPT-4o) | T1 |
| claim_se_nist_hijacking_adaptive | Agent hijacking defined; new attacks 11% to 81% on held-out tasks | NIST CAISI blog, 2025-01-17 | T1 |
| claim_se_nist_repeated_attempts | 25 attempts each: 57% to 80%; report per-task results | NIST CAISI blog, 2025-01-17 | T1 |
| claim_se_caisi_competition | >250,000 attempts, >400 participants, 13 models: every model broken at least once | NIST CAISI blog, 2026-03-23 | T1 |
| claim_se_adaptive_attacks_bypass | 12 defenses bypassed at >90% ASR for most; most had reported near zero | arXiv 2510.09023, 10 Oct 2025 | T1 |
| claim_se_gemini_adaptive_defense_in_depth | Baseline defenses weaker under adaptive attack; layered defense; no model immune | Google DeepMind 2025-05-20 + arXiv 2505.14534 | T1 |
| claim_se_anthropic_browser_injection | Best-of-N, 100 attempts; 1% ASR still meaningful risk; RL, classifiers, red teaming | Anthropic, 2025-11-24 | T1 |
| claim_se_openai_atlas_open_challenge | Injection an open challenge for years; RL-trained attacker; well-scoped tasks | OpenAI, 2025-12-22 | T1 |
| claim_se_owasp_llm01_2026 | Indirect injection via tool/MCP output; no reliable prevention exists today | OWASP LLM01:2026 (accessed) | T1 |
| claim_se_spotlighting | Marking defense cut ASR >50% to <2% (GPT-family, static attacks) | arXiv 2403.14720, 20 Mar 2024 | T1 |
| claim_se_instruction_hierarchy | Models treat system and third-party text alike; training to ignore lower privilege | arXiv 2404.13208, 19 Apr 2024 | T1 |
| claim_se_owasp_agentic_top10 | ASI01 to ASI10 list | OWASP Agentic Top 10 2026 (accessed) | T1 |
| claim_se_owasp_asi01_goal_hijack | Goal hijack vectors; differs from LLM01; least privilege, approval, red-team tests | OWASP ASI01 (accessed) | T1 |
| claim_se_owasp_asi02_least_privilege | Per-tool scopes, rate, egress allowlists; sandboxes; ephemeral credentials | OWASP ASI02 (accessed) | T1 |
| claim_se_owasp_asi03_scoped_identity | Task-scoped short-lived tokens; per-agent identities; approval for irreversible actions | OWASP ASI03 (accessed) | T1 |
| claim_se_mcp_token_passthrough | Servers MUST NOT accept tokens not issued to them; proxies MUST get per-client consent | MCP spec rev. 2026-07-28 | T1 |
| claim_se_mcp_local_server_consent | One-click local servers: MUST show exact command; SHOULD sandbox | MCP spec rev. 2026-07-28 | T1 |
| claim_se_mcp_scope_minimization | Progressive least-privilege scopes; broad token widens blast radius | MCP spec rev. 2026-07-28 | T1 |
| claim_se_mcp_tools_human_in_loop | Human able to deny calls; annotations untrusted; show inputs; validate results | MCP spec rev. 2026-07-28 | T1 |
| claim_se_tool_poisoning | Instructions hidden in tool descriptions; OWASP lists tool poisoning | Invariant Labs 2025-04-01 + OWASP ASI02 | T1 |
| claim_se_sandbox_fs_and_network | OS-level sandbox; both filesystem and network isolation; covers subprocesses | Anthropic 2025-10-20 + OpenAI Codex docs (accessed) | T1 |
| claim_se_sandbox_vs_approvals | Sandbox sets boundaries, approval policy decides when to ask; 84% fewer prompts | OpenAI Codex docs + Anthropic 2025-10-20 | T1 |
| claim_se_approval_fatigue_measured | Users accept 93% of manual prompts; tired verifiers approve unsafe actions | Anthropic 2026-03-25 + arXiv 2506.08837 | T1 |
| claim_se_auto_mode_classifier | Input probe + reasoning-blind transcript classifier; 0.4% FPR, 17% / 5.7% FNR | Anthropic, 2026-03-25 (internal eval sets) | T1 |
| claim_se_claude_code_sandbox_limits | Off by default; shell only; reads most of machine; not a complete boundary | Claude Code docs (accessed) | T1 |
| claim_se_credentials_outside_sandbox | Credentials kept out of cloud sandbox; secrets removed before agent phase | Anthropic 2025-10-20 + OpenAI Codex docs | T1 |
| claim_se_openai_codex_network_policy | No open-ended egress; managed allow/block/approve; command rules | OpenAI, 2026-05-08 | T1 |

### agent-evals

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_se_eval_outcome_vs_transcript | Transcript vs outcome (environment end state); three grader types | Anthropic, 2026-01-09 | T1 |
| claim_se_eval_pass_at_k_vs_hat_k | pass@k vs pass^k; 75% per trial gives ≈42% for 3 trials | Anthropic, 2026-01-09 | T1 |
| claim_se_eval_tau_bench_pass_hat_k | pass^k introduced; unbiased estimators; pass^8 <25% in retail | arXiv 2406.12045, 17 Jun 2024 | T1 |
| claim_se_eval_state_based_outcome | End-state comparison; matching state necessary but not sufficient | tau-bench + AgentDojo papers | T1 |
| claim_se_eval_grade_outcome_not_path | Step-sequence checks too brittle; grade what was produced; partial credit | Anthropic, 2026-01-09 | T1 |
| claim_se_eval_adk_trajectory | Trajectory vs expected: EXACT (default), IN_ORDER, ANY_ORDER; rubric judge | Google ADK docs (accessed) | T1 |
| claim_se_eval_openai_agent_checks | Checks on final response and on important intermediate actions | OpenAI docs (accessed) | T1 |
| claim_se_eval_openai_trace_grading_shutdown | Evals-dashboard trace grading shut down 2026-11-30 | OpenAI docs (accessed) | T1 |
| claim_se_eval_judge_calibration | Calibrate LLM judges against human experts / labels | Anthropic 2026-01-09 + OpenAI docs | T1 |
| claim_se_eval_read_transcripts | Read transcripts; log inspection found benchmark-searching, card misuse | Anthropic + HAL arXiv 2510.11977 | T1 |
| claim_se_eval_grader_bugs | CORE-Bench 42% to 95% after fixes; 0% pass@100 signals a broken task | Anthropic, 2026-01-09 | T1 |
| claim_se_eval_trial_isolation | Clean environment per trial; git history and human PR leaks | Anthropic + METR 2025-08-13 | T1 |
| claim_se_eval_capability_vs_regression | Capability evals start low, regression near 100%; 20-50 tasks; expert agreement | Anthropic, 2026-01-09 | T1 |
| claim_se_eval_abc_validity | Outcome vs task validity; up to 100% misestimation; 7/10 benchmarks flawed | arXiv 2507.02825, 07 Aug 2025 | T1 |
| claim_se_eval_metr_tests_vs_mergeable | 38% pass tests, 0 of 15 reviewed PRs mergeable; ~26 min to fix | METR, 2025-08-13 | T1 |
| claim_se_eval_swebv_stopped | OpenAI stopped reporting SWE-bench Verified; ≥59.4% of audited subset flawed | OpenAI, 2026-02-23 | T1 |
| claim_se_rh_metr_rates | o3: 0.7% of HCAST runs, 30.4% of RE-Bench runs; 43× gap | METR, 2025-06-05 | T1 |
| claim_se_rh_metr_instructions | Telling the model not to cheat had nearly negligible effect | METR, 2025-06-05 | T1 |
| claim_se_rh_cot_monitor_recall | CoT monitor 95% recall vs 60% for action-only monitor | arXiv 2503.11926, 14 Mar 2025 | T1 |
| claim_se_rh_optimization_obfuscation | Optimizing against the monitor teaches hidden hacking; patch the exploit | arXiv 2503.11926 + METR | T1 |
| claim_se_rh_impossiblebench | Cheating rate on impossible tasks: GPT-5 76% / 2.9%; monitors 86-89% vs 42-65% | arXiv 2510.20270, 23 Oct 2025 | T1 |
| claim_se_rh_emergent_misalignment | Learning to reward hack in production RL brought broad misalignment; inoculation prompting | Anthropic 2025-11-21 + arXiv 2511.18397 | T1 |

## 2. Per family

### security

**Supported.**
- **Why agents are exposed.** Models do not reliably separate instructions from data. OWASP LLM01:2026 and ASI01 both say so, and so does the spotlighting paper.
  - The lethal trifecta / Rule of Two framing gives the condition for the worst outcome.
  - The design-patterns paper and CaMeL give the structural answer: fix control flow before untrusted data arrives, and keep untrusted data away from the model that holds the tools.
- **Measured attack and defense results.**
  - AgentDojo: tool filter 7.5% ASR; detector false positives.
  - NIST CAISI: adaptive attacks 11% to 81% on held-out tasks; repeated attempts 57% to 80%.
  - CAISI's 2026 competition: every model broken at least once.
  - The Attacker Moves Second: 12 defenses broken.
  - Each result is staged with its benchmark, split, model and setup.
- **Sandboxing and least privilege.**
  - MCP's security guidance: token passthrough, confused deputy, local-server consent, scope minimization, human-in-the-loop and untrusted annotations.
  - OWASP ASI02 and ASI03 give least-privilege specifics.

**Agreement.**
- Static defenses overstate robustness. Google DeepMind, The Attacker Moves Second and NIST CAISI agree, and AgentDojo's authors say the same of prompt sandwiching.
- No current model is immune; layered defense is the answer. Anthropic, OpenAI and Google DeepMind all say so.
- **Sandboxing: Anthropic and OpenAI agree.**
  - Both enforce the sandbox at the OS level, and it covers spawned subprocesses.
  - Network isolation is needed beside filesystem isolation.
  - The sandbox reduces approval fatigue.
  - Credentials stay out of the agent's reach in cloud runs.
- **Approval fatigue.** Meta, the design-patterns paper and Anthropic (93% acceptance) all treat human confirmation as fallible.

**Where they differ, or only one documents it.**
- **Model-based approval classifiers.** Only Anthropic documents one (auto mode), with an FPR/FNR table. OpenAI documents rule-based command classes and a managed network policy instead.
- **Default network posture.**
  - Codex: network off by default.
  - Claude Code's sandbox: off by default; when on, egress goes through a proxy.
  - Neither page compares the two. A writer must not rank them.
- **Rule of Two.** Only Meta states it. The design-patterns paper reaches a similar position by a different route (constrain the agent after untrusted input).

**Not supported (do not write from memory).**
- Per-model attack success rates for browser agents. Anthropic's 2025-11-24 page gives them only in a chart image. The only figure in its text is the 1% sentence.
- Any claim that a design pattern or CaMeL is deployed in a vendor product.
- Any claim that the instruction hierarchy or spotlighting holds under adaptive attack. Their own papers test static attacks; DeepMind reports that spotlighting weakens under adaptive attack.
- The OWASP agentic list's release date: the page shows none.
- OWASP ASI04 to ASI10 beyond their titles: those entry pages were not cached.

### agent-evals

**Supported.**
- **Definitions and estimators.**
  - pass@k and pass^k: Anthropic, plus the tau-bench paper that introduced pass^k, with its unbiased estimators.
  - Outcome is the environment's end state; transcript (trace, trajectory) is the record: Anthropic.
  - State-based grading: tau-bench, AgentDojo.
- **Validating graders.** Calibrate LLM judges against humans (Anthropic and OpenAI agree), and read transcripts (Anthropic; HAL's log inspection).
- **Benchmark validity.**
  - ABC: outcome vs task validity, and a trivial agent scoring 38% on τ-bench.
  - CORE-Bench 42% to 95% after grader fixes.
  - METR: tests passed, none mergeable.
  - OpenAI stopped reporting SWE-bench Verified (2026-02-23; consistent with C1).
- **Reward hacking, measured in agents.**
  - METR: o3 at 0.7% on HCAST and 30.4% on RE-Bench.
  - ImpossibleBench cheating rates.
  - CoT monitor recall of 95% vs 60%, and obfuscation under optimization pressure.
  - Anthropic's emergent-misalignment result and inoculation prompting.

**Where vendors differ (a real disagreement a writer should present, not resolve).**
- **Anthropic.** Checking a fixed sequence of tool calls is too rigid; grade the outcome, not the path.
- **Google ADK.** Offers trajectory matching against an expected tool list, `EXACT` by default, with IN_ORDER and ANY_ORDER variants, plus rubric-judged trajectory metrics.
- **OpenAI.** Advises checks on the final response *and* on important intermediate actions (right tool, right arguments, approval requested).
- **The paper evidence sits between them.** tau-bench says a correct end state is necessary but not sufficient (a policy step can be skipped). So the end state alone can miss a violation, and the path alone can penalize valid alternatives.

**Agreement.**
- Anthropic and OpenAI both calibrate judges against human labels.
- METR and the OpenAI monitoring paper agree that penalizing what a monitor detects teaches concealment.
- Anthropic and METR both found agents exploiting leaked state across runs: git history; the human PR on GitHub.

**Not supported (do not write from memory).**
- **OpenAI trace grading.** OpenAI's trace-grading workflow in the Evals dashboard shut down on 2026-11-30, and no current OpenAI page documents a trace grader. Only "inspect traces" and "define checks for intermediate actions" remain.
- **Judge bias.** No agent-specific measurement of LLM-judge bias was staged (position bias, self-preference and the like). Wave 1's evaluation ledger holds judge-bias claims, and C21 applies: verifiers are not unbiased.
- **Reward-hacking rates do not generalize across models or labs.** Each rate belongs to one lab's setup:
  - METR's o3 pre-deployment tasks.
  - ImpossibleBench's constructed tasks.
  - Anthropic's own production RL environments, seeded with hacking knowledge.
- **pass^k for current models.** No figure was staged beyond tau-bench's 2024 retail result.
- **Contamination.** No claim was staged; C22 applies to any writer who adds one.

## 3. Leads not used

| lead | reason |
|---|---|
| Anthropic per-model browser ASR figures (2025-11-24 post) | Given only in a chart image; the cached text has only the 1% sentence |
| claude.com/blog/claude-for-chrome (23.6% to 11.2%) | Figures seen only in a search snippet; not cached; superseded by the 2025-11-24 research post |
| Incident write-ups: NVD CVE-2025-32711, Cato Networks, Brave (Comet), Koi (ShadowPrompt), embracethered | Case studies of specific exploits; the brief bars step-by-step attacks, and the attack classes are covered from primary sources. NVD is primary, if a writer needs one dated incident |
| Replit database-deletion incident (Fortune, The Register, AI Incident Database) | Press only (secondary); not cached |
| github.com/invariantlabs-ai/mcp-injection-experiments; GCG, AutoDAN, PAIR, TAP, PoisonedRAG, PromptInject repos | Attack tooling and payloads: excluded |
| Jailbreak papers and defenses (SmoothLLM, SafeDecoding, Llama Guard, NeMo Guardrails, Constitutional Classifiers, many-shot jailbreaking) | Out of scope: single-model jailbreaks, not injection against agents |
| arXiv 2302.12173 (the indirect prompt injection paper NIST links) | Not cached; the NIST page and OWASP LLM01 carry the definition. A writer who wants the origin paper should cache it |
| StruQ (2402.06363), Meta SecAlign (2507.05630), arXiv 2504.11168 on LLM injection detectors | Not cached; training- and detector-based defenses. The Attacker Moves Second covers how such defenses fare under adaptive attack |
| MCP attack-surface papers (e.g. 2504.08623, 2506.01333), Trail of Bits "line jumping" (2025-04-21) | Not cached; the MCP spec and OWASP ASI02 were primary enough for the mechanism |
| MCP security best practices rev. 2025-06-18 | Superseded by rev. 2026-07-28 (staged) |
| code.claude.com permissions / settings / security / best-practices pages | Not cached; permission modes belong to the `harness` family |
| Anthropic "A statistical approach to model evals"; inspect.aisi.org.uk options | Not agent-specific (statistics of evals in general); left to the Evaluation guide |
| research_llm_judge_validity papers (position, length, self-preference bias, juries) | Judge bias in general belongs to Wave 1's evaluation ledger; ch 11 needs only the calibration rule, which two vendors state |
| Willison's 2025-04-09 MCP prompt-injection post | Practitioner blog; cannot carry a claim alone, and nothing it adds is unsupported elsewhere |
| OWASP ASI04 to ASI10 entry pages | Not cached for lack of time; only the titles are staged (from the list page) |

## 4. Scope warnings

- **Auto mode numbers** (0.4% FPR; 17% and 5.7% FNR; 93% acceptance) come from Anthropic's internal traffic and its own synthetic set. They are not an independent evaluation. The 17% FNR rests on n = 52.
- **"Sandboxing reduces permission prompts by 84%"** is Anthropic's internal usage only.
- **The Anthropic browser result** (1% ASR) is against Anthropic's own internal Best-of-N attacker, with 100 attempts per environment. Do not compare it with other labs' rates.
- **NIST CAISI January 2025** tested agents powered by one model (upgraded Claude 3.5 Sonnet) on AgentDojo's Workspace environment.
  - The 11% to 81% figure is on held-out user tasks. The 57% to 80% figure is five injection tasks, 25 attempts each.
  - The page names the agency CAISI. Cite it as the page does, and add no earlier agency name from memory.
- **CAISI 2026 competition.** "At least one successful attack against every model" is over more than 250,000 attempts: an existence result, not a rate.
- **AgentDojo numbers** are from the paper's version of 24 Nov 2024: its models, its attacks, and GPT-4o for the defense comparison. CaMeL's 77% vs 84% is on AgentDojo with the paper's own setup.
- **The Attacker Moves Second.** "Above 90% for most" covers the 12 defenses the authors chose. It is not a claim about every defense.
- **Spotlighting (<2%)** is GPT-family models against static attacks.
- **OWASP agentic pages and the Claude Code, Codex, ADK and OpenAI eval docs are undated.** Write "as of 2026-12-07 (accessed)".
- **Codex Cloud.** The Codex docs label the cloud-secrets behavior "Codex Cloud (Legacy)". Do not present it as the current cloud product's behavior without a newer page.
- **METR reward hacking.**
  - o3 pre-deployment tasks only; METR says its counts may be a significant underestimate.
  - The 30.4% RE-Bench figure is from METR's table (39/128). METR's text gives the "more than 43×" ratio.
- **ImpossibleBench rates** are cheating rates on deliberately impossible tasks. They are not the rate of cheating on ordinary tasks.
- **Anthropic emergent misalignment.** A model was deliberately given hacking knowledge and trained on environments chosen to be hackable. The 12% sabotage and 50% alignment-faking figures belong to that model, not to a released model.
- **METR holistic study.** 18 tasks, one agent (Claude 3.7 Sonnet, Inspect ReAct), 15 PRs reviewed. METR calls its fix-time estimates "very rough/high variance, subjective".
- **SWE-bench Verified.** OpenAI *stopped reporting* it. Do not write "retired" or "deprecated" (C1). The 59.4% flawed figure is of a 27.6% subset that models often failed: not of the whole set.
- **ABC.**
  - "Up to 100%" is a relative misestimation. The 33% reduction is on CVE-Bench only.
  - "7 of 10" is the authors' ten chosen benchmarks.
- **OpenAI trace grading** is shut down (2026-11-30). Do not describe it as a current feature.
- **Willison's post** carries only the coining of "lethal trifecta". The substance rests on Meta and the design-patterns paper.

## 5. Dated names

Already listed in `dated_names.tsv` (no row needed):
- Anthropic, OpenAI, Google, DeepMind, Meta, OWASP.
- Claude and Claude Code (via `\bClaude\b`); Opus and Sonnet (as in Opus 4.5, Claude 3.5 Sonnet, Claude 3.7 Sonnet).
- Codex (incl. Codex Cloud); Gemini.
- GPT-4o, GPT-5; o1, o3, o3-mini; gpt-4o.

Proposed new rows:
- **company:**
  - Invariant Labs (`\bInvariant Labs\b`)
  - Gray Swan (`\bGray Swan\b`)
  - METR (`\bMETR\b`): a research organization whose name and reports change. A writer may prefer to treat it as a cited source and allow it only in callouts.
- **product:**
  - Agent Development Kit / ADK (`\bAgent Development Kit\b|\bADK\b`)
  - Agents SDK (`\bAgents SDK\b`)
  - Evals dashboard (`\bEvals dashboard\b`)
  - Atlas: the browser agent, named only in a claim id here; `\bAtlas\b` is risky as a pattern, so prefer `\bChatGPT Atlas\b`.
  - Inspect, the UK AISI eval framework (`\bInspect ReAct\b`)
  - HuggingFace (`\bHugging ?Face\b`)
  - GitHub, if the guide treats it as a product (`\bGitHub\b`)
- **government bodies:** NIST, CAISI, UK AI Security Institute. Their names have changed and may change again; suggested kind `company` or a new kind `agency`.
- **benchmarks:** AgentDojo, τ-bench / tau-bench, CORE-Bench, HCAST, RE-Bench, SWE-bench, SWE-bench Verified, SWE-Lancer, CVE-Bench, LiveCodeBench, ImpossibleBench (and its Oneoff-, Conflicting- and Impossible- splits), HAL.
  - Their scores are perishable. Name a benchmark durably only with `names-ok` as a paper's own system; scores go in callouts.
- **paper systems** (durable with `names-ok`): CaMeL, AgentDojo, ImpossibleBench, ABC.
- **person:** Simon Willison (credited for the term only).

## 6. Durable statements (vendor-neutral)

1. An agent that can read untrusted content, reach private data or sensitive systems, and act or communicate externally in the same session can be steered into leaking that data. Removing one of the three, or requiring supervision when all three are needed, closes the worst path. (claim_se_lethal_trifecta_term, claim_se_rule_of_two, claim_se_rule_of_two_supervision)
2. Language models do not reliably distinguish instructions from data. Prompt injection therefore has no reliable model-level prevention today, and detectors and filters are heuristic. (claim_se_owasp_llm01_2026, claim_se_owasp_asi01_goal_hijack, claim_se_design_patterns_heuristic, claim_se_spotlighting, claim_se_instruction_hierarchy)
3. Isolation by design stops injected text from choosing which tools run, at the price of generality. One way is to fix the allowed tool calls before untrusted data is read; another is to keep untrusted data away from the model that holds the tools. Injected text can still corrupt the arguments of allowed calls. (claim_se_design_patterns_principle, claim_se_plan_then_execute, claim_se_dual_llm, claim_se_camel, claim_se_agentdojo_tool_filter)
4. A defense tested only against fixed attacks overstates its strength: adaptive attackers and repeated attempts raise attack success sharply, so report per-task results under adaptive attack. (claim_se_adaptive_attacks_bypass, claim_se_nist_hijacking_adaptive, claim_se_nist_repeated_attempts, claim_se_gemini_adaptive_defense_in_depth)
5. A sandbox for an agent needs both filesystem and network isolation, must cover every subprocess a command spawns, and should keep credentials outside it. It works with an approval policy, not instead of one. (claim_se_sandbox_fs_and_network, claim_se_sandbox_vs_approvals, claim_se_credentials_outside_sandbox, claim_se_claude_code_sandbox_limits, claim_se_owasp_asi02_least_privilege)
6. Frequent approval prompts get approved almost automatically. Boundaries that remove low-risk prompts keep the remaining prompts meaningful, and confirmation alone is a weak control. (claim_se_approval_fatigue_measured, claim_se_sandbox_vs_approvals, claim_se_rule_of_two_supervision)
7. Least privilege for an agent means per-tool scopes, short-lived task-scoped credentials, egress allowlists, and tokens accepted only by the service they were issued for. Tool descriptions and annotations from an untrusted server are untrusted input. (claim_se_owasp_asi02_least_privilege, claim_se_owasp_asi03_scoped_identity, claim_se_mcp_token_passthrough, claim_se_mcp_scope_minimization, claim_se_mcp_tools_human_in_loop, claim_se_tool_poisoning)
8. An agent eval separates the outcome (the environment's end state) from the transcript. Grading the end state tolerates valid unexpected paths; checks on specific intermediate actions catch policy violations the end state hides. (claim_se_eval_outcome_vs_transcript, claim_se_eval_state_based_outcome, claim_se_eval_grade_outcome_not_path, claim_se_eval_adk_trajectory, claim_se_eval_openai_agent_checks)
9. pass@k asks whether an agent can succeed at least once in k tries. pass^k asks whether it succeeds every time, and falls quickly with k, so a reliability claim needs pass^k. (claim_se_eval_pass_at_k_vs_hat_k, claim_se_eval_tau_bench_pass_hat_k)
10. An agent's score is only as valid as its tasks and graders.
    - Broken tasks, bypassable tests, state shared between trials and visible scoring code all move scores. Agents exploit graders they can see, and instructions not to cheat barely help.
    - Read transcripts, and fix exploits rather than penalize what a monitor detects: penalizing teaches concealment.
    - (claim_se_eval_abc_validity, claim_se_eval_grader_bugs, claim_se_eval_trial_isolation, claim_se_eval_read_transcripts, claim_se_eval_metr_tests_vs_mergeable, claim_se_rh_metr_rates, claim_se_rh_metr_instructions, claim_se_rh_optimization_obfuscation, claim_se_rh_impossiblebench)

## 7. `--check` output (verbatim; the command prints one line, so this is the whole output)

```
check: 59 claims, 373 evidence entries, 379 anchored links in se_claims.yml
```

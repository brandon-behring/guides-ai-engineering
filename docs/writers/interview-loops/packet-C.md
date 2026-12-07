# Packet C: AI-engineering rounds (Ch 7–9)

Read `COMMON.md` first; it binds you. Your files, and only these:

- `src/content/interview-loops/07-llm-system-design-round.mdx` and `src/data/loops_llm_system_design_round_demo.json`
- `src/content/interview-loops/08-eval-design-round.mdx` and `src/data/loops_eval_design_round_demo.json`
- `src/content/interview-loops/09-debug-the-llm-app-round.mdx` and `src/data/loops_debug_the_llm_app_round_demo.json`

The sections below are the integrator's plan for each chapter. The section ideas are a starting
point: change a heading or an example if the chapter teaches better, but keep the scope, the
boundaries, the weighted dimension and the handoff. Say in your report what you changed and why.

## Ch 7 `llm-system-design-round` (weighted: Trade-off Awareness)

- **Opener.** A candidate draws a retrieval diagram in five minutes, spends the next thirty-five on
  the vector store, and never mentions evaluation, cost or failure. Predict.
- **Sections.**
  - The prompt archetypes: kinds of system these rounds ask for, described as archetypes and not
    as any company's question (anchor `prompt-archetypes`).
  - Running the clock: requirements, a baseline, evals, failure modes, cost and latency, then
    iteration (anchor `running-the-clock`).
  - First-class concerns a strong answer covers unprompted (anchor `first-class-concerns`).
  - Link LLM App Engineering Ch 11 and Production AI Systems Ch 11 for design depth.
- **Callouts.** Only official descriptions of such rounds, if the evidence holds any.
- **Quiz.** Where the next five minutes should go at each stage of a design round.
- **Stretch.** Hand off to Ch 8: when the whole round is the evaluation.

## Ch 8 `eval-design-round` (weighted: Evaluation Rigor)

- **Opener.** Asked how they would evaluate an assistant, a candidate names an overlap metric and
  an LLM judge, with no labelled set and no check of the judge. Predict.
- **Sections.**
  - Eval-first: define success with the user, build a small labelled set, decide what would change
    the decision (anchor `eval-first`).
  - Judges and their calibration: agreement with people, bias checks, when not to use one (anchor
    `calibrated-judges`).
  - From offline to online: regression suites, sampling production, monitoring (anchor
    `offline-to-online`).
  - Link Evaluation Ch 7 and Ch 12.
- **Quiz.** Eval-design moments.
- **Stretch.** Hand off to Ch 9: when the eval shows a regression and you must find why.

## Ch 9 `debug-the-llm-app-round` (weighted: Technical Correctness)

- **Opener.** Handed logs of an agent that loops, a candidate rewrites the prompt at once. Predict.
- **Sections.**
  - A method: reproduce, find the stage (retrieval, context assembly, generation, tool call),
    form one hypothesis, run the smallest test (anchor `localize-the-stage`).
  - The looping agent (anchor `looping-agent`).
  - The right document, the wrong answer (anchor `right-doc-wrong-answer`).
  - A regression after a model swap (anchor `post-swap-regression`).
  - Link Production AI Systems Ch 5 and 9 and Evaluation Ch 10.
- **Quiz.** Which evidence to ask for next in each scenario.
- **Stretch.** Hand off to Ch 10: when the bug is in the problem statement.

## Evidence granted

You may cite these claims and no others. Each line is the claim id and the start of its `text`; read
the full `text` and its evidence in `docs/research/interview_loops/claims.yml` before you use it, and
say no more than the full text says. Read the cluster reports (`staging/*_report.md`) for the gaps.

Chapters and the families they draw on: Ch 7: design-eval-debug; Ch 8: design-eval-debug; Ch 9: design-eval-debug.

### `design-eval-debug` (20 claims)

- `claim_plat_coderpad_multifile_design`: CoderPad's guidance on cheating in live interviews (last updated 2026-10-16) tells interviewers to use a multi-file project rather than a ...
- `claim_role_fde_palantir_customer_problem_interview`: First Round Review (2026-02-24, a secondary source) quotes a former Palantir FDE who went on to lead FDE recruiting there: Palantir oriented FDE ...
- `claim_role_perplexity_system_design_format`: As of 2026-12-07 (accessed), Perplexity's portal says its system design interviews typically last 45 to 60 minutes, live, with one or two ...
- `claim_role_perplexity_system_design_criteria`: As of 2026-12-07 (accessed), Perplexity's portal lists the dimensions on which it evaluates system design interviews, among them problem framing, ...
- `claim_role_perplexity_system_design_scope`: Perplexity's system design guidance (accessed 2026-12-07) tells candidates that covering the full scope of a question is not required, and that ...
- `claim_role_perplexity_core_expertise`: As of 2026-12-07 (accessed), Perplexity's portal says that for candidates who have not yet worked closely on large-scale production systems it ...
- `claim_role_perplexity_methodical_debugging`: Perplexity's hands-on coding guidance (accessed 2026-12-07) says it highly values a methodical approach to problem solving and debugging, and ...
- `claim_role_openai_engineering_criteria`: OpenAI's interview guide (accessed 2026-12-07) says that in engineering interviews it generally looks for well-designed solutions, high-quality ...
- `claim_role_sierra_system_design_screen`: In a 2026-04-22 post, Sierra says it replaced its coding phone screen with a system design interview, because the harder and more relevant problem ...
- `claim_role_sierra_debugging_pilot`: In a 2026-04-22 post, Sierra says it is piloting a debugging interview: candidates get a medium-sized codebase and a colleague's draft PR ...
- `claim_role_sierra_review_stage`: In Sierra's AI-native onsite (2026-04-22 post), the review stage reviews the candidate's code for technical judgment (data model, abstractions, ...
- `claim_role_applied_intuition_design_then_build`: In a 2026-07-22 post, Applied Intuition says its onsite now opens with a 45-minute system design question, usually derived from a problem the ...
- `claim_role_applied_intuition_phone_screen_design`: Applied Intuition (2026-07-22 post) kept its 45-minute no-AI coding phone screen. When it asked interviewers in its trial of the new onsite to ...
- `claim_role_databricks_architecture_round`: Databricks's engineering interview-prep guide (PDF filed April 2025, back-end section) describes its Architecture interview as high-level design ...
- `claim_role_anthropic_perf_debug_tooling`: In the 2026-01-21 Anthropic engineering post about one team's take-home, the author writes that the original version included a bug candidates had ...
- `claim_role_anthropic_perf_work_hard_to_test`: In the same 2026-01-21 post, the Anthropic performance-team lead writes that the team's work now looks more like tough debugging, systems design, ...
- `claim_role_cerebras_verification_production`: In a 2026-07-09 post on adapting its interviews to AI use, Cerebras says verification has become one of the strongest signals in an interview, and ...
- `claim_role_tolan_review_conversation`: A 2026-02-25 post on Tolan's site describes an onsite morning in San Francisco where candidates are encouraged to use AI on a small problem, ...
- `claim_role_databricks_domain_deep_dive`: Databricks's engineering interview-prep guide (PDF filed April 2025, back-end section) describes the Domain Deep Dive as a conversational ...
- `claim_role_cerebras_design_behavioral_remain`: In a 2026-07-09 post on its AI-assisted interviews, Cerebras says system design and behavioral interviews continue to examine what a coding ...

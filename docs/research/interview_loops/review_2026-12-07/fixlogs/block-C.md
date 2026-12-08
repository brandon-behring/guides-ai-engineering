# Wave 2 fix log: block C (Ch 7, 8, 9)

Fixer report, 2026-12-07. Integrator check: shape, mdx, both lints and chapter sources pass; the
quizzes pass the length check (correct answer longest in 1/5, 1/6, 1/5, by at most 3 characters).

## Findings
- Answer-length cue (must-fix): fixed in all three quizzes.
- "Agreement between people is the ceiling" (must-fix; quiz judge-agreement, Ch 8:154): fixed. People's
  agreement is now a reference to read the judge against; no result is stated. MT-Bench not cited:
  its ledger claims (claim_eval_judge_biases, claim_eval_mtbench) say nothing about agreement.
- Applied Intuition and Cerebras callouts in Ch 7 and Ch 8: cut per the canon's homes; durable
  sentences link to Ch 5, Ch 11 (from Ch 7) and Ch 3, Ch 4 (from Ch 8).
- Ch 9 presented an LLM debugging round as an existing format: fixed (description "likely to be
  judged on method"; the method labelled the guide's synthesis).
- Off-topic callouts cut: Databricks (Ch 7), Cerebras and its lead-in (Ch 8), OpenAI criteria (Ch 9).
- Durable prose leaning on callouts: fixed at Ch 8:99, 178, 194; Ch 9:184; Ch 7:138.
- Ch 7: new paragraph for a design round that allows an assistant; ML design note linking LLM App
  Engineering's capstone.
- Ch 9 links back to Ch 4's debug-by-hypothesis method. LOS 7.3 bloom: design.
- Nits: cost-doubled explanation, judge-agreement item count, last-five wording, ship-or-not hedge,
  Perplexity source strings harmonized. CoderPad source string left for the integrator (Ch 2 vs Ch 9).
- Format of "How this is graded" set to the canon's.

## Claims
| Chapter | Cites | No longer cites |
|---|---|---|
| Ch 7 | claim_role_perplexity_system_design_criteria, claim_role_perplexity_system_design_format, claim_role_perplexity_system_design_scope, claim_role_sierra_system_design_screen | claim_role_databricks_architecture_round, claim_role_applied_intuition_design_then_build, claim_role_cerebras_verification_production, claim_role_cerebras_design_behavioral_remain |
| Ch 8 | claim_role_sierra_review_stage | claim_role_cerebras_verification_production, claim_role_applied_intuition_phone_screen_design |
| Ch 9 | claim_role_sierra_debugging_pilot, claim_plat_coderpad_multifile_design, claim_role_perplexity_methodical_debugging, claim_role_anthropic_perf_debug_tooling, claim_role_anthropic_perf_work_hard_to_test | claim_role_openai_engineering_criteria |

## Gaps and ambiguities
- No claim supports "a judge can agree with people more than people agree with each other"; none
  describes a debugging, eval-design or ML-design round; none says design rounds allow an assistant.
- Ch 7's link to Ch 11 relies on Ch 11 keeping the Cerebras "cannot replace" callout (canon home).
- Ch 9 has four YouWillLearn bullets (four LOS); CLAUDE.md says three. Precedent: Production AI
  Systems Ch 4. Left for the acceptance report.

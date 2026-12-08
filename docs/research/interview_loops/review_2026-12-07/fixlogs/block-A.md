# Wave 2 fix log: block A (Ch 0, 1, 2)

Fixer report, 2026-12-07. Shape, mdx, both lints and chapter sources pass; quizzes pass the length
check (correct answer longest in 1/6, 1/5, 1/6, by at most 5 characters).

## Findings
- Must-fix: "defaults treat silence as no AI" (Ch 2) rewritten (published defaults differ; a take-home
  can be open to AI unless the assignment forbids it). Quiz length cue fixed in all three quizzes.
- Ch 0: "what stayed" section reframed ("What stays, and what it is read from"; anchor unchanged);
  Sonar adds the recruiter stage; Elicit qualifiers ("for some of its roles", "early in the
  process", "tend to be"); "one answer per respondent"; "may watch live, or a platform may save it".
- Ch 1: CoderPad role-figures callout cut; GitLab adds the global-recruiter screen, asOf 2026-10-30
  (URL kept; migration deferred to Wave 5); Anthropic careers callout reminder="source"; Palantir
  kept per the canon (in Chicago); opener question answered in the Pitfall; core-expertise map row
  ("likely" for ML and research engineers, "ask" otherwise; links Ch 11); gap defined as 2 minus the
  lowest cell, or 3; Ch 12's baseline supplies it.
- Ch 2: Meta scoped to "many"; flag treated as a question (heading, LOS 2.3, quiz principle);
  "No one to ask" rule for timed assessments (links Ch 4; LOS 2.2); Codility shortened (~70 words);
  CoderPad prep-guide and Datadog callouts cut; durable prose between callouts; disclosure note kept
  (Ch 2 owns it) with the template's "What I would do with more time"; Practice answer applies the
  no-one-to-ask rule; "most candidates have practised least" removed; Big tech segment renamed
  "High-volume hiring".
- Declined: Amazon (goes to Ch 3); CoderPad model list (callout cut); GitLab URL (Wave 5); Elicit
  footnote and Amazon consent line (no claim holds them).
- Integrator follow-ups (done 2026-12-07): HackerRank claim widened to the AI Add-on and
  company/test-level switch, and the Ch 2 callout says so; Elicit and Perplexity claim texts carry
  the qualifiers; CoderPad survey callout moved to `accessed` (its date is metadata only).

## Claims
- Ch 0 cites: claim_pol_sonar_stages, claim_surv_coderpad_ai_allowed, claim_pol_elicit_ai_free_rounds,
  claim_plat_codility_candidate_ai_rules.
- Ch 1 cites: claim_role_perplexity_mts_round_subsets, claim_role_perplexity_nontechnical_round,
  claim_role_anthropic_applied_ai_engineer, claim_role_openai_fde_posting,
  claim_role_palantir_fdse_posting, claim_role_gitlab_ml_engineer, claim_role_anthropic_engineers_research,
  claim_role_databricks_backend_panel, claim_role_openai_assessment_formats,
  claim_role_mistral_engineering_loop, claim_role_mistral_role_play_gtm_only.
  No longer: claim_surv_coderpad_ai_roles.
- Ch 2 cites: claim_pol_perplexity_hands_on_no_ai, claim_pol_meta_tools_inside_environment,
  claim_pol_meta_ai_assistant_expected (new), claim_pol_applied_intuition_loop,
  claim_pol_redhat_stages, claim_pol_anthropic_candidate_guidance, claim_pol_openai_varies_by_interview,
  claim_pol_newrelic_stages, claim_plat_codility_integrity_signals,
  claim_plat_codility_no_automatic_rejection, claim_plat_hackerrank_proctor_mode,
  claim_plat_coderpad_interview_integrity_guidance, claim_pol_perplexity_integrity,
  claim_pol_wayfair_consequence, claim_pol_gitlab_stages.
  No longer: claim_plat_coderpad_candidate_ask_interviewer, claim_pol_datadog_ai_coding_interview,
  claim_pol_datadog_consequence, claim_plat_codility_proctoring_notice_retention.

## Ambiguities raised, and rulings
- Metadata-only dates: ruled in the canon (a date must be visible on the page; else `accessed`).
- One source string per URL: ruled in the canon; harmonized by the integrator across blocks.

# Wave 2 fix log: block D (Ch 6, 10, 11)

Fixer report, 2026-12-07. Shape, mdx, both lints and chapter sources pass on all three chapters; Ch
11's quiz failed the length check before (longest in 5 of 6) and passes now. Correct answer longest
in 1 of 7, 1 of 6 and 1 of 6 items, never more than 6 characters past the longest other candidate.

| Chapter | Callouts before → after | Callout words before → after |
|---|---|---|
| Ch 6 | 20 → 17 | 1,609 → 1,394 |
| Ch 10 | 10 → 4 | 546 → 297 |
| Ch 11 | 10 → 6 | 435 → 324 |

## Findings
- Must-fix, all fixed:
  - Ch 6 "what the texts have in common" now names only the questions on which the texts differ;
    each callout states its own text's answers (C48).
  - Ch 10 "what the postings share" is labelled this guide's synthesis (C49).
  - Ch 10's description, Pitfall and role-play section label what a forward-deployed loop tests as
    the guide's synthesis (C50).
- Ch 6 law section, rebuilt per the integrator's rulings:
  - in force now: Illinois (the video act and the Human Rights Act's notice in one callout), New York
    City (page and FAQ merged), Maryland §3-717, EU Article 50(1) with Article 111(2) and GDPR Article
    22 with Recital 71, EU Article 5(1)(f) with the Commission's non-binding guidelines;
  - from a later date: Colorado SB 26-189, California's rules on automated decisionmaking, EU Annex
    III with Article 26 and Article 111(2);
  - cut: the HackerRank audit callout, the separate Human Rights Act callout, the HireVue format and
    TechCrunch callouts; the two HackerRank, the two New York City and the two Greenhouse callouts
    merged;
  - partly fixed: law callouts run 74–133 words (about 105 on average) against the ruling's ~70,
    because California's three human-involvement conditions and GDPR's limits do not fit in 70;
  - left out by choice: the Colorado stipulation (keeping its exact scope cost ~45 words).
- Ch 6, other: Greenhouse blog dated 2026-04-29 with the page's own title; "may be scored"; "may
  decide, or strongly shape"; micro1 and Mercor scoped as platforms screening their own pools; the
  record term, heading and anchor `answering-for-the-record`, LOS 6.2 narrowed; delivery framed as the
  case of a reader who cannot steer you, with a link to Ch 11; six checklist items matching the
  round-rules checklist, in the list and the Practice answer; new quiz item `law-scope` (LOS 6.3).
- Ch 10: OpenAI, Palantir, Anthropic Applied AI, Mistral and Fortune callouts cut with one pointer to
  Ch 1; Anthropic FDE posting kept (Munich, Germany); OpenAI's trade-offs line kept; Palantir First
  Round callout follows the corrected claim; First Round callouts use `reminder="source"`; Ironclad
  moved to Ch 11; rates with no source cut; heading "Show ownership past the prototype".
- Ch 11: Mistral's values conversation kept without the reference-check sentence; Cerebras kept; the
  other values callouts cut; new passages on the core-expertise conversation (choosing the
  discipline; three depths) and on the candidate's own questions; a link to Ch 6 for the one-way case.
- Declined: P.A. 104-793 (no claim); the NYC Comptroller audit and Connecticut (ruling); the Chicago
  label (that callout is cut from Ch 10; its home is Ch 1).

## Integrator follow-ups (done)
- Gap 1: `claim_role_perplexity_core_expertise` gains the page's sentence on experienced candidates
  with specialized expertise (two excerpts).
- Gap 2: micro1's self-description came only from the page's JSON-LD; the sentence is cut, and the
  callout scopes micro1 by its own certification criteria, which the visible page states.
- Gap 3: `claim_plat_mercor_ai_interview` gains "Mercor uses AI to efficiently match experts with
  projects at scale." (its FAQ, question 25).
- Ambiguity 7: GDPR, Recital 71, CCPA, CPPA, California Privacy Protection Agency, ADMT, SB 26-189
  and §3-717 join the `hiring-law` row of `dated_names.tsv` (0 hits repository-wide). MCP is a
  protocol, durable under CLAUDE.md rule 3.
- Ambiguity 5: one source string per URL across the guide (the Mistral careers page was the last).
- Ambiguity 1, accepted: the durable paragraph names no statute (rule 3); the callouts carry the
  per-text answers.

## Claims
- Ch 6 cites: plat_codesignal_ai_interviewer, plat_coderpad_qualify_ai_scored_prescreen,
  plat_hackerrank_chakra_what, plat_hackerrank_chakra_flags, plat_codility_not_ai_interviewer,
  plat_micro1_zara, surv_greenhouse_employers_ai_interviews, surv_greenhouse_us_63_sample,
  plat_mercor_ai_interview, surv_greenhouse_disclosure, surv_greenhouse_withdrawn,
  cur_hirevue_opt_out_paths, plat_illinois_video_interview_consent,
  plat_illinois_video_sharing_deletion, plat_illinois_ihra_ai_notice, cur_illinois_idhr_rules_page,
  plat_nyc_ll144_rule, plat_nyc_ll144_aedt_scope, plat_nyc_ll144_notice, plat_nyc_ll144_bias_audit,
  cur_maryland_facial_recognition_interview, cur_eu_art50_interaction_notice,
  cur_eu_art50_application_date, cur_eu_art111_2_legacy_high_risk, cur_gdpr_art22_automated_decisions,
  cur_gdpr_recital71_erecruiting, plat_eu_emotion_recognition_ban, cur_eu_art113a_chapter2_exceptions,
  cur_eu_guidelines_workplace_candidates, plat_eu_annex3_recruitment, plat_eu_high_risk_dates,
  plat_eu_deployer_inform, cur_colorado_sb26_189_scope, cur_colorado_sb26_189_materially_influence,
  cur_colorado_sb26_189_notice, cur_colorado_sb26_189_adverse_outcome_explanation,
  cur_colorado_sb26_189_human_review, cur_colorado_sb26_189_effective_date,
  cur_cppa_admt_compliance_date, cur_cppa_admt_hiring_significant_decision,
  cur_cppa_admt_definition_human_involvement, cur_cppa_admt_preuse_notice,
  cur_cppa_admt_opt_out_and_exceptions, cur_ccpa_consumer_definition,
  cur_ccpa_applicant_exemption_inoperative.
  No longer: plat_hirevue_ai_interviewer, plat_techcrunch_chakra_ga, plat_techcrunch_chakra_ceo_claims,
  plat_hackerrank_chakra_fairness_claims, plat_illinois_video_demographics,
  plat_eu_right_to_explanation. Granted, not used: cur_cppa_admt_consolidated_notice_example,
  cur_colorado_xai_weiser_stipulation.
- Ch 10 cites: role_fde_palantir_customer_problem_interview, role_fde_palantir_same_loops,
  role_openai_fde_judgment, role_anthropic_fde_posting, role_sierra_agent_engineer.
  No longer: role_openai_fde_posting, role_anthropic_applied_ai_engineer, role_palantir_fdse_posting,
  role_mistral_role_play_gtm_only, surv_fortune_lightcast_fde, role_fde_ironclad_present_problem.
- Ch 11 cites: role_databricks_domain_deep_dive, role_databricks_cross_functional_round,
  role_fde_ironclad_present_problem, role_perplexity_core_expertise,
  role_cerebras_design_behavioral_remain, role_databricks_behavioral_examples,
  role_mistral_engineering_loop.
  No longer: role_openai_motivation_values, role_anthropic_interview_setup, role_elevenlabs_process,
  role_perplexity_nontechnical_round.

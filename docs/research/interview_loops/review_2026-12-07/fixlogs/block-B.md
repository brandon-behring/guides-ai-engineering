# Wave 2 fix log: block B (Ch 3, 4, 5)

Fixer report, 2026-12-07. Shape, mdx, both lints and chapter sources pass; quizzes pass the length
check (correct answer longest in 1, 1 and 2 of 6 items, by at most 2 characters).

## Findings
- Must-fix (Ch 5): "the reviewer reads the submission as prompts … none of it is graded alone" now
  reads "a reviewer who will question you reads the submission as…", and "some rounds also score the
  artifacts themselves". "Companies that publish rules … say" narrowed to "Several companies that
  allow AI on a take-home say … you will have to speak to the work afterwards".
- Ch 3: Meta FAQ cut (canon home Ch 2); Google callout ends with Google's own rule
  (claim_pol_google_careers_no_ai); new Amazon callout scoped to "SDE technical assessments"; step 0
  "practise in the round's own environment"; checkpoints no longer assume git; Codility November
  callouts merged; CoderPad dated 2026-07-02; Karat default reminder; "may watch … or a platform may
  keep it for replay"; quoted agent output turned into reported speech. 12 callouts/945 words → 11/746.
- Ch 4: repeated callouts cut (Perplexity, Sonar stages, Codility candidates page, Sierra, Applied
  Intuition onsite) with durable sentences and links; Anthropic callout moved beside its paragraph;
  new "### Timed assessments with no one to ask" (the checklist's rule verbatim; LOS 4.2 extended);
  Karat reduced to the US cohorts. 11/820 → 10/549.
- Ch 5: disclosure note cut to two sentences and a link to Ch 2 (note at the top of the README); GitLab
  cut; three long callouts shortened to ~60–72 words; Practice answer fixed (exactly 50%, the decrease
  case). 11/776 → 10/576.
- Declined: Microsoft URL (Wave 5); Tekedia reminder (the callout now carries Google's rule for
  candidates, the canon's case for the default reminder).
- Integrator follow-up (done): claim_pol_perplexity_spike_round_recorded_graded now includes code
  quality, documentation and tests; Ch 5's prose and Spike Round callout name them.

## Claims
- Ch 3 cites: datadog_ai_coding_interview; codility_ai_skills_evidence (November part),
  codility_interviewer_shares_terminal, codility_agentic_interview_record; coderpad_ai_assist_interview;
  amazon_assessment_ai_assistant (new); karat_candidate_rules; canva_interviewer_guide;
  cerebras_designated_rounds; elicit_agentic_criteria; surv_coderpad_ai_signals, surv_coderpad_ai_allowed;
  anthropic_one_team_agent_interviews, anthropic_candidate_guidance; google_pilot_may_secondary,
  google_pilot_oct_secondary, google_careers_no_ai (new).
  No longer: meta_ai_assistant_expected, meta_tools_inside_environment, cerebras_question_design.
- Ch 4 cites: applied_intuition_loop, applied_intuition_signal_split, perplexity_ai_free_calibration,
  sonar_ai_free_reason_and_take_home, anthropic_live_question_not_ai_resistant, snowflake_no_ai,
  codility_posture_question, surv_karat_us_cohorts, microsoft_code_of_conduct,
  surv_iio_algorithmic_stay, jane_street_campus_trial.
  No longer: perplexity_hands_on_no_ai, perplexity_mixed_loop, sonar_stages, codility_candidate_ai_rules,
  sierra_screen_and_debugging, surv_karat_ai_prohibited, karat_candidate_rules (the fixer listed it as
  cited; the chapter no longer links its page, checked by the integrator). (anthropic_perf_take_home_allows_ai
  never cited by Ch 4.)
- Ch 5 cites: datadog_take_home_defense, sonar_ai_free_reason_and_take_home,
  anthropic_perf_take_home_allows_ai, anthropic_perf_take_home_redesign, elicit_take_home_treadmill,
  perplexity_spike_round_rules, perplexity_spike_round_recorded_graded, sierra_ai_native_onsite,
  role_sierra_review_stage, role_applied_intuition_design_then_build, role_tolan_review_conversation,
  surv_iio_startups, mercury_stages.
  No longer: gitlab_stages, sierra_calibration.

## Date rulings asked for
- Snowflake 2026-01-20 kept: the page displays it (createdDisplayDate, drawn by script).
- interviewing.io 2025-09-18 kept: the "EDIT 2" note is a dated note, not a last-updated date.
- Karat 2026-05-27 kept: the link is a JSON record whose updated_at is what a reader of it sees.
- Hidden tests in timed assessments: stated only as a possibility (no claim).

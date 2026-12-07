# Citation Audit Report — existing_guides_refresh

Generated: 2026-12-07

## Summary

- Total support links: 66
- Strongly grounded (verbatim_match + user_asserted): 66/66 (100%)
- Partially grounded (paraphrase + manual_override): 0/66 (0%)
- Weakly grounded (llm_inferred + propagated_from_child): 0/66 (0%)
- Substring check pass rate: 66/66 (100%)

## Per-method breakdown

| extraction_method | count | avg link_confidence |
|---|---|---|
| verbatim_match | 66 | 0.95 |

## Per-claim grounding strength

| claim_id | strongest_method_bucket |
|---|---|
| claim_anthropic_team_level | strong |
| claim_forced_tool_choice_opus | strong |
| claim_google_pilot_not_rollout | strong |
| claim_gqa_definition | strong |
| claim_greenhouse_us_63 | strong |
| claim_llama3_8b_shape | strong |
| claim_lost_in_the_middle | strong |
| claim_mcp_current_revision | strong |
| claim_mcp_deprecated_not_removed | strong |
| claim_metr_doubling | strong |
| claim_mla_kv_reduction | strong |
| claim_pagedattention_waste | strong |
| claim_pass_hat_k | strong |
| claim_price_tier_ratio_80x | strong |
| claim_prompt_cache_pricing | strong |
| claim_reasoning_billed_as_output | strong |
| claim_reasoning_carryover_varies | strong |
| claim_ruler_effective_context | strong |
| claim_sampling_params_effort | strong |
| claim_swebench_pro_v2_repaired | strong |
| claim_swebench_pro_v2_saturation | strong |
| claim_swebv_flawed_tests | strong |
| claim_swebv_stopped_reporting | strong |
| claim_wai_ai_assistant_overconfidence | strong |
| claim_wai_anthropic_ai_unless_indicated | strong |
| claim_wai_canva_ai_expected | strong |
| claim_wai_canva_assesses | strong |
| claim_wai_google_75_new_code | strong |
| claim_wai_google_code_comprehension_pilot | strong |
| claim_wai_jane_street_campus_trial | strong |
| claim_wai_preregistration_definition | strong |

## Relevance warnings (heuristic — review manually)

These flag support links where the excerpt shares few salient keywords with the claim it supports — a possible sign of an off-topic excerpt ("quote-mining"). This is a HEURISTIC for human review, NOT a correctness verdict, and does NOT affect the audit's pass/fail. Short, technical, or differently-phrased excerpts may flag while still being on-topic.

- Links flagged: 29 (overlap threshold 0.2)
- ev_existing_guides_refresh_0004.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['model', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0005.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['omit', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0006.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['ignores', 'model', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0010.supports[claim=claim_mcp_deprecated_not_removed]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['deprecation', 'twelve', 'window'] (claim_id='claim_mcp_deprecated_not_removed') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0011.supports[claim=claim_mcp_deprecated_not_removed]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['available', 'client', 'remains'] (claim_id='claim_mcp_deprecated_not_removed') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0013.supports[claim=claim_anthropic_team_level]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['assistance', 'unless'] (claim_id='claim_anthropic_team_level') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0013.supports[claim=claim_wai_anthropic_ai_unless_indicated]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['assistance', 'otherwise', 'unless'] (claim_id='claim_wai_anthropic_ai_unless_indicated') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0019.supports[claim=claim_price_tier_ratio_80x]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_price_tier_ratio_80x') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0020.supports[claim=claim_price_tier_ratio_80x]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['prompts', 'tokens'] (claim_id='claim_price_tier_ratio_80x') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0021.supports[claim=claim_price_tier_ratio_80x]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_price_tier_ratio_80x') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0021.supports[claim=claim_prompt_cache_pricing]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_prompt_cache_pricing') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0022.supports[claim=claim_price_tier_ratio_80x]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_price_tier_ratio_80x') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0024.supports[claim=claim_prompt_cache_pricing]: low claim-excerpt overlap 0.05 (< 0.2); shared salient terms: ['025x'] (claim_id='claim_prompt_cache_pricing') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0025.supports[claim=claim_prompt_cache_pricing]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_prompt_cache_pricing') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0034.supports[claim=claim_mla_kv_reduction]: low claim-excerpt overlap 0.11 (< 0.2); shared salient terms: ['cache'] (claim_id='claim_mla_kv_reduction') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0037.supports[claim=claim_pass_hat_k]: low claim-excerpt overlap 0.19 (< 0.2); shared salient terms: ['agent', 'pass', 'trials'] (claim_id='claim_pass_hat_k') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0042.supports[claim=claim_ruler_effective_context]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['32k', 'half', 'length', 'only'] (claim_id='claim_ruler_effective_context') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0043.supports[claim=claim_wai_anthropic_ai_unless_indicated]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['claude', 'otherwise', 'unless', 'without'] (claim_id='claim_wai_anthropic_ai_unless_indicated') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0044.supports[claim=claim_wai_anthropic_ai_unless_indicated]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['challenge', 'claude', 'coding'] (claim_id='claim_wai_anthropic_ai_unless_indicated') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0048.supports[claim=claim_wai_canva_ai_expected]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['prompt', 'single', 'solved'] (claim_id='claim_wai_canva_ai_expected') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0051.supports[claim=claim_wai_canva_assesses]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['code', 'critical', 'skill'] (claim_id='claim_wai_canva_assesses') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0052.supports[claim=claim_wai_canva_assesses]: low claim-excerpt overlap 0.08 (< 0.2); shared salient terms: ['code', 'reading'] (claim_id='claim_wai_canva_assesses') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0053.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['campus', 'interviews', 'kinds', 'new', 'onsites', 'summer', 'trialing'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0054.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['code', 'intention', 'llms', 'produce', 'quality', 'structure', 'verifying'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0055.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['assistance', 'coding', 'interviews', 'llm', 'rounds', 'traditional', 'without'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0056.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['built', 'correct', 'got', 'making', 'matter', 'sure'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0058.supports[claim=claim_wai_google_code_comprehension_pilot]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['assistant', 'candidates', 'gemini', 'interview'] (claim_id='claim_wai_google_code_comprehension_pilot') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0059.supports[claim=claim_wai_google_code_comprehension_pilot]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['changes', 'part', 'pilot', 'remain'] (claim_id='claim_wai_google_code_comprehension_pilot') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0061.supports[claim=claim_wai_preregistration_definition]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['data', 'generating', 'hypothesis', 'same'] (claim_id='claim_wai_preregistration_definition') — possible off-topic excerpt, review manually

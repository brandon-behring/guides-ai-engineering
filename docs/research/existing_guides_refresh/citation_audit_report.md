# Citation Audit Report — existing_guides_refresh

Generated: 2026-12-07

## Summary

- Total support links: 238
- Strongly grounded (verbatim_match + user_asserted): 238/238 (100%)
- Partially grounded (paraphrase + manual_override): 0/238 (0%)
- Weakly grounded (llm_inferred + propagated_from_child): 0/238 (0%)
- Substring check pass rate: 238/238 (100%)

## Per-method breakdown

| extraction_method | count | avg link_confidence |
|---|---|---|
| verbatim_match | 238 | 0.95 |

## Per-claim grounding strength

| claim_id | strongest_method_bucket |
|---|---|
| claim_anthropic_team_level | strong |
| claim_eval_arena_bradley_terry | strong |
| claim_eval_arena_renamed | strong |
| claim_eval_canary_strings | strong |
| claim_eval_gdpval_scope | strong |
| claim_eval_goodhart_original | strong |
| claim_eval_gpqa_scope | strong |
| claim_eval_helm_scope | strong |
| claim_eval_hle_scope | strong |
| claim_eval_humaneval_scope | strong |
| claim_eval_intrinsic_extrinsic | strong |
| claim_eval_judge_biases | strong |
| claim_eval_length_control | strong |
| claim_eval_livebench | strong |
| claim_eval_mmlu_label_errors | strong |
| claim_eval_mmlu_saturated | strong |
| claim_eval_mmlu_scope | strong |
| claim_eval_mtbench | strong |
| claim_eval_neural_mt_metrics | strong |
| claim_eval_osworld_scope | strong |
| claim_eval_paraphrase_contamination | strong |
| claim_eval_pass_estimators | strong |
| claim_eval_position_swap | strong |
| claim_eval_self_preference | strong |
| claim_eval_swebench_scope | strong |
| claim_eval_swebv_contaminated | strong |
| claim_eval_tau2_dual_control | strong |
| claim_eval_temperature_scaling | strong |
| claim_eval_terminal_bench | strong |
| claim_forced_tool_choice_opus | strong |
| claim_forward_pass_flops | strong |
| claim_google_pilot_not_rollout | strong |
| claim_gqa_definition | strong |
| claim_greenhouse_us_63 | strong |
| claim_lae_adaptive_rag | strong |
| claim_lae_beir_rerank | strong |
| claim_lae_cascades_cut_cost | strong |
| claim_lae_chunking_recall_spread | strong |
| claim_lae_context_window_1m | strong |
| claim_lae_crag | strong |
| claim_lae_distillation_small_model | strong |
| claim_lae_exact_search_recall | strong |
| claim_lae_finetune_knowledge | strong |
| claim_lae_forced_tool_choice_models | strong |
| claim_lae_graphrag | strong |
| claim_lae_hnsw_ef_tradeoff | strong |
| claim_lae_hnsw_log_scaling | strong |
| claim_lae_hnsw_memory | strong |
| claim_lae_hyde | strong |
| claim_lae_long_context_vs_rag | strong |
| claim_lae_lora_qlora | strong |
| claim_lae_mcp_aaif | strong |
| claim_lae_mcp_stateless_requests | strong |
| claim_lae_mteb_no_winner | strong |
| claim_lae_orchestrator_workers | strong |
| claim_lae_persona_effect | strong |
| claim_lae_preference_bias | strong |
| claim_lae_prompt_cache_latency | strong |
| claim_lae_rag_provenance_update | strong |
| claim_lae_rag_reduces_not_removes | strong |
| claim_lae_ragas | strong |
| claim_lae_react | strong |
| claim_lae_reasoning_models_no_cot_prompt | strong |
| claim_lae_reflexion_lats | strong |
| claim_lae_rrf_k60 | strong |
| claim_lae_self_rag | strong |
| claim_lae_seven_failure_points | strong |
| claim_lae_sft_example_counts | strong |
| claim_lae_strict_tool_arguments | strong |
| claim_lae_structured_outputs_constrain | strong |
| claim_lae_structured_outputs_still_validate | strong |
| claim_lae_tool_descriptions_matter | strong |
| claim_lae_tool_poisoning | strong |
| claim_lae_tuned_models_tied_to_base | strong |
| claim_llama3_8b_shape | strong |
| claim_lost_in_the_middle | strong |
| claim_mcp_current_revision | strong |
| claim_mcp_deprecated_not_removed | strong |
| claim_metr_doubling | strong |
| claim_mla_kv_reduction | strong |
| claim_pagedattention_waste | strong |
| claim_pas_control_flow_isolation | strong |
| claim_pas_draft_heads | strong |
| claim_pas_instruction_hierarchy | strong |
| claim_pas_latest_alias_hot_swapped | strong |
| claim_pas_mla_latent_vector | strong |
| claim_pas_model_retirement_schedules | strong |
| claim_pas_orca_iteration_scheduling | strong |
| claim_pas_otel_signals | strong |
| claim_pas_owasp_llm01 | strong |
| claim_pas_owasp_llm08 | strong |
| claim_pas_pinned_model_ids | strong |
| claim_pas_prefill_decode_phases | strong |
| claim_pas_prefix_kv_reuse | strong |
| claim_pas_reasoning_before_answer | strong |
| claim_pas_single_stream_injection | strong |
| claim_pas_speculative_exact | strong |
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

- Links flagged: 73 (overlap threshold 0.2)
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
- ev_existing_guides_refresh_0026.supports[claim=claim_prompt_cache_pricing]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_prompt_cache_pricing') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0035.supports[claim=claim_mla_kv_reduction]: low claim-excerpt overlap 0.13 (< 0.2); shared salient terms: ['67b', 'deepseek'] (claim_id='claim_mla_kv_reduction') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0036.supports[claim=claim_mla_kv_reduction]: low claim-excerpt overlap 0.07 (< 0.2); shared salient terms: ['cache'] (claim_id='claim_mla_kv_reduction') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0039.supports[claim=claim_pass_hat_k]: low claim-excerpt overlap 0.19 (< 0.2); shared salient terms: ['agent', 'pass', 'trials'] (claim_id='claim_pass_hat_k') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0044.supports[claim=claim_ruler_effective_context]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['32k', 'half', 'length', 'only'] (claim_id='claim_ruler_effective_context') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0045.supports[claim=claim_wai_anthropic_ai_unless_indicated]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['claude', 'otherwise', 'unless', 'without'] (claim_id='claim_wai_anthropic_ai_unless_indicated') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0046.supports[claim=claim_wai_anthropic_ai_unless_indicated]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['challenge', 'claude', 'coding'] (claim_id='claim_wai_anthropic_ai_unless_indicated') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0050.supports[claim=claim_wai_canva_ai_expected]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['prompt', 'single', 'solved'] (claim_id='claim_wai_canva_ai_expected') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0053.supports[claim=claim_wai_canva_assesses]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['code', 'critical', 'skill'] (claim_id='claim_wai_canva_assesses') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0054.supports[claim=claim_wai_canva_assesses]: low claim-excerpt overlap 0.08 (< 0.2); shared salient terms: ['code', 'reading'] (claim_id='claim_wai_canva_assesses') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0055.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['campus', 'interviews', 'kinds', 'new', 'onsites', 'summer', 'trialing'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0056.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['code', 'intention', 'llms', 'produce', 'quality', 'structure', 'verifying'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0057.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['assistance', 'coding', 'interviews', 'llm', 'rounds', 'traditional', 'without'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0058.supports[claim=claim_wai_jane_street_campus_trial]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['built', 'correct', 'got', 'making', 'matter', 'sure'] (claim_id='claim_wai_jane_street_campus_trial') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0060.supports[claim=claim_wai_google_code_comprehension_pilot]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['assistant', 'candidates', 'gemini', 'interview'] (claim_id='claim_wai_google_code_comprehension_pilot') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0061.supports[claim=claim_wai_google_code_comprehension_pilot]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['changes', 'part', 'pilot', 'remain'] (claim_id='claim_wai_google_code_comprehension_pilot') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0063.supports[claim=claim_wai_preregistration_definition]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['data', 'generating', 'hypothesis', 'same'] (claim_id='claim_wai_preregistration_definition') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0070.supports[claim=claim_eval_neural_mt_metrics]: low claim-excerpt overlap 0.05 (< 0.2); shared salient terms: ['human'] (claim_id='claim_eval_neural_mt_metrics') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0085.supports[claim=claim_eval_gpqa_scope]: low claim-excerpt overlap 0.06 (< 0.2); shared salient terms: ['diamond'] (claim_id='claim_eval_gpqa_scope') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0087.supports[claim=claim_eval_humaneval_scope]: low claim-excerpt overlap 0.00 (< 0.2); shared salient terms: none (claim_id='claim_eval_humaneval_scope') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0088.supports[claim=claim_eval_paraphrase_contamination]: low claim-excerpt overlap 0.11 (< 0.2); shared salient terms: ['decontamination', 'test'] (claim_id='claim_eval_paraphrase_contamination') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0089.supports[claim=claim_eval_paraphrase_contamination]: low claim-excerpt overlap 0.06 (< 0.2); shared salient terms: ['humaneval'] (claim_id='claim_eval_paraphrase_contamination') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0090.supports[claim=claim_eval_swebench_scope]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['codebase', 'issue', 'model'] (claim_id='claim_eval_swebench_scope') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0091.supports[claim=claim_eval_swebench_scope]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['github', 'problems', 'real'] (claim_id='claim_eval_swebench_scope') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0101.supports[claim=claim_eval_arena_bradley_terry]: low claim-excerpt overlap 0.05 (< 0.2); shared salient terms: ['pairwise'] (claim_id='claim_eval_arena_bradley_terry') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0102.supports[claim=claim_eval_arena_bradley_terry]: low claim-excerpt overlap 0.14 (< 0.2); shared salient terms: ['bradley', 'coefficients', 'terry'] (claim_id='claim_eval_arena_bradley_terry') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0103.supports[claim=claim_eval_arena_bradley_terry]: low claim-excerpt overlap 0.19 (< 0.2); shared salient terms: ['elo', 'interface', 'reported', 'scores'] (claim_id='claim_eval_arena_bradley_terry') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0112.supports[claim=claim_eval_livebench]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['ground', 'objective', 'truth'] (claim_id='claim_eval_livebench') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0117.supports[claim=claim_eval_pass_estimators]: low claim-excerpt overlap 0.14 (< 0.2); shared salient terms: ['chance', 'pass'] (claim_id='claim_eval_pass_estimators') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0119.supports[claim=claim_eval_pass_estimators]: low claim-excerpt overlap 0.14 (< 0.2); shared salient terms: ['pass', 'unbiased'] (claim_id='claim_eval_pass_estimators') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0123.supports[claim=claim_pas_latest_alias_hot_swapped]: low claim-excerpt overlap 0.11 (< 0.2); shared salient terms: ['notice', 'week'] (claim_id='claim_pas_latest_alias_hot_swapped') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0133.supports[claim=claim_pas_reasoning_before_answer]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['answer', 'before'] (claim_id='claim_pas_reasoning_before_answer') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0134.supports[claim=claim_pas_reasoning_before_answer]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['before', 'model'] (claim_id='claim_pas_reasoning_before_answer') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0139.supports[claim=claim_pas_prefix_kv_reuse]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['processing', 'time'] (claim_id='claim_pas_prefix_kv_reuse') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0145.supports[claim=claim_pas_owasp_llm01]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['2025', 'injection', 'llm01', 'prompt'] (claim_id='claim_pas_owasp_llm01') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0150.supports[claim=claim_pas_single_stream_injection]: low claim-excerpt overlap 0.09 (< 0.2); shared salient terms: ['llm', 'prompt'] (claim_id='claim_pas_single_stream_injection') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0151.supports[claim=claim_pas_single_stream_injection]: low claim-excerpt overlap 0.09 (< 0.2); shared salient terms: ['spotlighting', 'success'] (claim_id='claim_pas_single_stream_injection') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0152.supports[claim=claim_pas_single_stream_injection]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['family', 'gpt', 'models', 'spotlighting'] (claim_id='claim_pas_single_stream_injection') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0156.supports[claim=claim_forward_pass_flops]: low claim-excerpt overlap 0.19 (< 0.2); shared salient terms: ['forward', 'pass', 'roughly', 'transformer'] (claim_id='claim_forward_pass_flops') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0158.supports[claim=claim_lae_context_window_1m]: low claim-excerpt overlap 0.16 (< 0.2); shared salient terms: ['claude', 'context', 'window'] (claim_id='claim_lae_context_window_1m') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0162.supports[claim=claim_lae_prompt_cache_latency]: low claim-excerpt overlap 0.11 (< 0.2); shared salient terms: ['processing', 'time'] (claim_id='claim_lae_prompt_cache_latency') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0164.supports[claim=claim_lae_rag_reduces_not_removes]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['hallucination', 'knowledge', 'substantially'] (claim_id='claim_lae_rag_reduces_not_removes') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0165.supports[claim=claim_lae_rag_reduces_not_removes]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['research', 'time', 'tools'] (claim_id='claim_lae_rag_reduces_not_removes') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0173.supports[claim=claim_lae_structured_outputs_constrain]: low claim-excerpt overlap 0.14 (< 0.2); shared salient terms: ['json', 'schema'] (claim_id='claim_lae_structured_outputs_constrain') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0175.supports[claim=claim_lae_structured_outputs_still_validate]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['match', 'output', 'schema'] (claim_id='claim_lae_structured_outputs_still_validate') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0176.supports[claim=claim_lae_structured_outputs_still_validate]: low claim-excerpt overlap 0.12 (< 0.2); shared salient terms: ['application', 'output'] (claim_id='claim_lae_structured_outputs_still_validate') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0177.supports[claim=claim_lae_strict_tool_arguments]: low claim-excerpt overlap 0.13 (< 0.2); shared salient terms: ['schema', 'tool'] (claim_id='claim_lae_strict_tool_arguments') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0180.supports[claim=claim_lae_forced_tool_choice_models]: low claim-excerpt overlap 0.18 (< 0.2); shared salient terms: ['claude', 'haiku', 'models', 'opus'] (claim_id='claim_lae_forced_tool_choice_models') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0195.supports[claim=claim_lae_reasoning_models_no_cot_prompt]: low claim-excerpt overlap 0.08 (< 0.2); shared salient terms: ['effort'] (claim_id='claim_lae_reasoning_models_no_cot_prompt') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0199.supports[claim=claim_lae_rrf_k60]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['fixed', 'pilot'] (claim_id='claim_lae_rrf_k60') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0200.supports[claim=claim_lae_rrf_k60]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['near', 'optimal'] (claim_id='claim_lae_rrf_k60') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0205.supports[claim=claim_lae_crag]: low claim-excerpt overlap 0.14 (< 0.2); shared salient terms: ['retrieval', 'web'] (claim_id='claim_lae_crag') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0210.supports[claim=claim_lae_cascades_cut_cost]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['cases', 'certain', 'quality'] (claim_id='claim_lae_cascades_cut_cost') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0216.supports[claim=claim_lae_tool_descriptions_matter]: low claim-excerpt overlap 0.05 (< 0.2); shared salient terms: ['function'] (claim_id='claim_lae_tool_descriptions_matter') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0222.supports[claim=claim_lae_orchestrator_workers]: low claim-excerpt overlap 0.08 (< 0.2); shared salient terms: ['simplest', 'solution'] (claim_id='claim_lae_orchestrator_workers') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0231.supports[claim=claim_lae_sft_example_counts]: low claim-excerpt overlap 0.04 (< 0.2); shared salient terms: ['starting'] (claim_id='claim_lae_sft_example_counts') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0232.supports[claim=claim_lae_sft_example_counts]: low claim-excerpt overlap 0.13 (< 0.2); shared salient terms: ['examples', 'needed', 'thousands'] (claim_id='claim_lae_sft_example_counts') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0233.supports[claim=claim_lae_sft_example_counts]: low claim-excerpt overlap 0.13 (< 0.2); shared salient terms: ['100', 'examples', 'start'] (claim_id='claim_lae_sft_example_counts') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0234.supports[claim=claim_lae_sft_example_counts]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['dataset', 'far', 'quality', 'quantity'] (claim_id='claim_lae_sft_example_counts') — possible off-topic excerpt, review manually

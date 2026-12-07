# Citation Audit Report — existing_guides_refresh

Generated: 2026-12-07

## Summary

- Total support links: 18
- Strongly grounded (verbatim_match + user_asserted): 18/18 (100%)
- Partially grounded (paraphrase + manual_override): 0/18 (0%)
- Weakly grounded (llm_inferred + propagated_from_child): 0/18 (0%)
- Substring check pass rate: 18/18 (100%)

## Per-method breakdown

| extraction_method | count | avg link_confidence |
|---|---|---|
| verbatim_match | 18 | 0.95 |

## Per-claim grounding strength

| claim_id | strongest_method_bucket |
|---|---|
| claim_anthropic_team_level | strong |
| claim_forced_tool_choice_opus | strong |
| claim_google_pilot_not_rollout | strong |
| claim_greenhouse_us_63 | strong |
| claim_mcp_current_revision | strong |
| claim_mcp_deprecated_not_removed | strong |
| claim_metr_doubling | strong |
| claim_sampling_params_effort | strong |
| claim_swebench_pro_v2_repaired | strong |
| claim_swebv_flawed_tests | strong |
| claim_swebv_stopped_reporting | strong |

## Relevance warnings (heuristic — review manually)

These flag support links where the excerpt shares few salient keywords with the claim it supports — a possible sign of an off-topic excerpt ("quote-mining"). This is a HEURISTIC for human review, NOT a correctness verdict, and does NOT affect the audit's pass/fail. Short, technical, or differently-phrased excerpts may flag while still being on-topic.

- Links flagged: 6 (overlap threshold 0.2)
- ev_existing_guides_refresh_0004.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['model', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0005.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['omit', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0006.supports[claim=claim_sampling_params_effort]: low claim-excerpt overlap 0.15 (< 0.2); shared salient terms: ['ignores', 'model', 'temperature'] (claim_id='claim_sampling_params_effort') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0010.supports[claim=claim_mcp_deprecated_not_removed]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['deprecation', 'twelve', 'window'] (claim_id='claim_mcp_deprecated_not_removed') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0011.supports[claim=claim_mcp_deprecated_not_removed]: low claim-excerpt overlap 0.17 (< 0.2); shared salient terms: ['available', 'client', 'remains'] (claim_id='claim_mcp_deprecated_not_removed') — possible off-topic excerpt, review manually
- ev_existing_guides_refresh_0013.supports[claim=claim_anthropic_team_level]: low claim-excerpt overlap 0.10 (< 0.2); shared salient terms: ['assistance', 'unless'] (claim_id='claim_anthropic_team_level') — possible off-topic excerpt, review manually

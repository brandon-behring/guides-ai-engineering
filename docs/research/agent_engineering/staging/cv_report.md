# Research report — cluster cv (computer-use, voice), Wave 3

Researcher `cv`, 2026-12-07. Families: `computer-use` and `voice` (chapter 9). 54 claims staged in
`staging/cv_claims.yml`, 38 pages cached and cited in `staging/cv_cache_manifest.yml`. Every
excerpt was resolved with `scripts/research/find_excerpt.py` and anchored by `build_ledger.py --check`.
Undated vendor docs carry "as of 2026-12-07 (accessed)" in the claim text.

Tiers: T1 = vendor docs, a vendor's own post or system card, a paper, a benchmark's own page;
framework docs (LiveKit, Pipecat) are T1 for what the framework itself does.

## 1. Claims staged

### computer-use: the loop and the interface

| id | claim, in brief | source, date | tier |
|---|---|---|---|
| claim_cv_cu_loop_anthropic | Agent loop: model emits tool calls, app executes them, returns results, calls again | Anthropic computer use tool docs, accessed | T1 |
| claim_cv_cu_loop_openai | Three-step exchange: task, execute ordered `actions`, return screenshot | OpenAI computer use guide, accessed | T1 |
| claim_cv_cu_loop_google | Same loop: screenshot in, function call out, new screenshot back | Google Gemini computer use docs, accessed | T1 |
| claim_cv_batched_actions | Several actions per turn, run in order, not concurrently | Anthropic + OpenAI docs, accessed | T1 |
| claim_cv_coordinate_spaces | Screenshot-pixel coordinates (Anthropic, OpenAI) vs normalized 1000x1000 grid (Google); rescale after downscaling | three vendors' docs, accessed | T1 |
| claim_cv_openai_code_execution_path | Two paths: model writes Playwright/PyAutoGUI code, or structured computer actions; code execution recommended for one model | OpenAI guide, accessed | T1 |
| claim_cv_browser_tool_accessibility_tree | Browser tool acts on accessibility-tree refs plus screenshots; refs survive layout shifts; tree reads often cheaper | Anthropic browser use tool docs, accessed | T1 |
| claim_cv_screenshot_context_cost | ~1,000–1,800 tokens per screenshot; toolset ~4,500 tokens; prune in batches or the cache breaks | Anthropic docs, accessed | T1 |
| claim_cv_state_separation_openai | API conversation and environment hold separate state | OpenAI guide, accessed | T1 |
| claim_cv_verify_each_step | Model may assume success; verify with a screenshot after each step or group; check the real outcome | Anthropic + OpenAI docs, accessed | T1 |
| claim_cv_anthropic_limitations | Latency, coordinate and tool-selection errors, lower reliability in niche or multi-app work | Anthropic docs, accessed | T1 |
| claim_cv_operator_visual_failures | Reads values visually instead of copying (OCR errors); best on short repeatable tasks | OpenAI Operator system card, 2025-01-23 | T1 |

### computer-use: risks and defenses

| id | claim, in brief | source, date | tier |
|---|---|---|---|
| claim_cv_anthropic_cu_precautions | Dedicated VM/container, no credentials, domain allowlist, human confirmation; model may follow on-screen instructions | Anthropic docs, accessed | T1 |
| claim_cv_openai_run_safely | Isolate, treat screen content as untrusted, confirm consequential actions, bound and verify the run | OpenAI guide, accessed | T1 |
| claim_cv_google_cu_safety | Sandbox, allowlists, logging, clean start; sanitization no substitute for isolation | Google docs, accessed | T1 |
| claim_cv_google_safety_decision | `safety_decision` allowed / require_confirmation / blocked; policy categories; app must always handle it | Google docs, accessed | T1 |
| claim_cv_openai_confirmation_levels | Model's request is not permission; hand-off, confirm-at-action-time, pre-approval levels; confirm at the point of risk | OpenAI integration guide, accessed | T1 |
| claim_cv_injection_classifiers_defaults | Anthropic scans tool output by default (opt-out via support); Google screenshot detection opt-in, default false | Anthropic + Google docs, accessed | T1 |
| claim_cv_browser_tool_hardening | Fresh profile, network-layer allowlist re-checked after redirects, reads from rendered page not raw DOM, confirmation check per call | Anthropic browser tool docs, accessed | T1 |
| claim_cv_browser_attack_surface | Browser agents widen the surface and the reachable actions | Anthropic 2025-11-24; OpenAI 2025-12-22 | T1 |
| claim_cv_anthropic_browser_asr | Internal adaptive Best-of-N attacker, 100 attempts/env; "1% ASR still meaningful risk"; RL training, classifiers, red teaming | Anthropic post, 2025-11-24 | T1 (internal eval) |
| claim_cv_openai_social_engineering | Effective injections resemble social engineering; input classifiers usually miss them; source–sink framing; confirm-or-block on exfiltration | OpenAI post, 2026-03-11 | T1 |
| claim_cv_openai_rl_attacker | RL-trained LLM attacker finds long-horizon injections; adversarially trained checkpoint; "unlikely ever fully solved" | OpenAI post, 2025-12-22 | T1 |
| claim_cv_openai_user_guidance | Limit logged-in access, review confirmations, give scoped tasks | OpenAI post, 2025-12-22 | T1 |
| claim_cv_operator_three_actors | Misaligned user, model or website; layered mitigations | Operator system card, 2025-01-23 | T1 |
| claim_cv_operator_mistakes_confirmations | 13 errors/100 prompts (5 severe); confirmations cut risk ~90%; 92% confirmation recall; pause when user inactive | Operator system card, 2025-01-23 | T1 (internal eval) |
| claim_cv_operator_injection_monitor | 23% susceptibility (62% none, 47% prompt-only); monitor 99% recall / 90% precision; 46/13,704 false flags | Operator system card, 2025-01-23 | T1 (internal eval) |

### computer-use: benchmarks

| id | claim, in brief | source, date | tier |
|---|---|---|---|
| claim_cv_osworld_scope | 369 tasks, execution-based checkers; humans 72.36%, best model 12.24% at publication | OSWorld, arXiv v1 2024-04-11 | T1 |
| claim_cv_osworld_verified | 300+ issues fixed; reliable rewards cost more labor than expected; decentralized evals drift | XLANG Lab blog, 2025-07-28 | T1 |
| claim_cv_osworld2_long_horizon | 108 workflows, median ~1.6 h for humans, 318 vs ~30 tool calls; best 20.6% at 500 steps; failure modes | OSWorld 2.0, arXiv v1 2026-06-28, v2 2026-07-13 | T1 |
| claim_cv_webarena_scope | Functional sites in four domains; functional-correctness grading; 14.41% vs 78.24% human at publication | WebArena, arXiv v1 2023-07-25 | T1 |
| claim_cv_online_mind2web | Earlier web-agent results over-optimistic; 300 tasks, 136 sites; judge ~85% agreement | arXiv v1 2025-04-02 | T1 |
| claim_cv_wasp_security_by_incompetence | Low-effort injections deceive top models; partial success up to 86% but goals rarely completed | WASP, arXiv v1 2025-04-22 | T1 |
| claim_cv_redteamcua | 864 hybrid web-OS cases; attempt rate up to 92.5%; most secure agent 7.6% ASR; 60% end-to-end for one agent | RedTeamCUA, arXiv v5 2026-03-01, ICLR 2026 | T1 |
| claim_cv_agentdojo | Extensible injection environment, 97 tasks, 629 security cases; attacks break some properties | AgentDojo, arXiv v1 2024-06-19 | T1 |

### voice

| id | claim, in brief | source, date | tier |
|---|---|---|---|
| claim_cv_voice_architectures_openai | Three architectures: full-duplex live model + backend, single speech-to-speech model, chained STT–agent–TTS | OpenAI voice agents guide, accessed | T1 |
| claim_cv_chained_controls | Chained: store transcript, policy-check before replying, speak only approved answers | OpenAI voice agents guide, accessed | T1 |
| claim_cv_moshi_pipeline_limits | Pipelines: several-second latency, lost paralinguistics, rigid turns; Moshi 160 ms theoretical / 200 ms practical | Moshi, arXiv v1 2024-09-17 | T1 |
| claim_cv_talk_while_tools_run | Keep talking while tools run: OpenAI delegation, Google background reasoning, Amazon async tools | three vendors' docs, accessed | T1 |
| claim_cv_voice_app_owns_permissions | App checks permissions and confirmations; verify spoken confirmations match actions | OpenAI GPT-Live and voice guides, accessed | T1 |
| claim_cv_openai_vad_modes | `server_vad` (silence) vs `semantic_vad` (classifier on words; waits longer on trailing speech) | OpenAI VAD guide, accessed | T1 |
| claim_cv_gemini_vad_silence | Silence duration 500–800 ms recommended (~800 ms default); too low fragments, too high lags; hybrid VAD | Google Live API docs, accessed | T1 |
| claim_cv_nova_endpointing | Endpointing sensitivity trades latency against interrupting users; 1.5 / 1.75 / ~2 s | Amazon Nova 2 Sonic docs, accessed | T1 |
| claim_cv_turn_detector_models | End-of-turn models on top of VAD: context- and prosody-aware (LiveKit), audio-native and run only in silences (Pipecat) | LiveKit, Pipecat docs, accessed | T1 (framework docs) |
| claim_cv_interruption_truncation | Barge-in: server stops the response; truncate unplayed audio (OpenAI); keep only what was sent (Google); clear client buffer (Google, Amazon) | three vendors' docs, accessed | T1 |
| claim_cv_backchannels_false_interruptions | Backchannels vs true interruptions; resume after false interruption; backchannel/interruption policies in a prompt | LiveKit docs; OpenAI GPT-Live prompting, accessed | T1 |
| claim_cv_stivers_turn_gaps | 10 languages, polar questions: mode 0–200 ms, mean +208 ms, language means +7 to +469 ms | Stivers et al., PNAS 2009-06-24 | T1 |
| claim_cv_stivers_projection_and_meaning | Speakers project turn ends from grammar, prosody, pragmatics; delays carry meaning (non-answers up to 1 s later) | Stivers et al., PNAS 2009-06-24 | T1 |
| claim_cv_measure_voice_latency | Measure wait for a useful spoken answer, median and p95, backend separately, acknowledgments separately | OpenAI voice agents guide, accessed | T1 |
| claim_cv_session_limits | Google: 15 min audio / 2 min audio+video without compression, ~10 min connections, ~25 tokens/s; Amazon: 8 min connections | Google, Amazon docs, accessed | T1 |
| claim_cv_realtime_cost_growth | Whole conversation re-sent each response; audio token rates; truncation busts the cache | OpenAI Realtime cost guide, accessed | T1 |
| claim_cv_tau_voice | 278 tasks: text 85% vs voice 31–51% clean, 26–38% realistic; 79–90% of failures from agent behavior | tau-Voice, arXiv v1 2026-03-14 | T1 |
| claim_cv_tau_bench_voice_v2 | tau-bench 2.0 voice-v2: six languages, 900 calls; judges do not change reward | tau2-bench README, accessed | T1 |
| claim_cv_voice_eval_practice | Test conversation and outcome; separate failed runs from agent failures; synthetic → recorded → simulated caller | OpenAI voice agents guide, accessed | T1 |

## 2. Per family: what the evidence supports, and what it does not

### computer-use

**Supported, two or more vendors agree.**
- The loop. Anthropic, OpenAI and Google each document a client-run loop of screenshot, then model action, then execution, then a new screenshot, with the model never touching the environment directly (`cu_loop_*`).
- Batched actions run in order (Anthropic, OpenAI).
- Coordinates must be mapped back after downscaling (all three).
- Verifying after actions (Anthropic, OpenAI).
- Isolation in a VM, container or fresh browser profile; allowlists; human confirmation before consequential or consent-requiring actions; treating screen content as untrusted (all three).
- Browser agents widen the prompt-injection surface and what an injection can reach (Anthropic, OpenAI).
- Neither vendor claims prompt injection is solved: Anthropic's 2025-11-24 post and OpenAI's 2025-12-22 post both say so.

**Where they differ.**
- Coordinate space: screenshot pixels (Anthropic, OpenAI) versus a normalized 1000x1000 grid (Google).
- Interface: OpenAI recommends code execution (the model writes Playwright or PyAutoGUI code) for one model. Anthropic offers a separate browser tool built on the accessibility tree. Google has three environments.
- Screen-level injection detection: on by default with opt-out through support (Anthropic) versus opt-in, default `false` (Google). OpenAI's Operator card describes a monitor that pauses execution.
- Confirmation: Google returns a server-side `safety_decision`. OpenAI publishes a three-level confirmation policy for the application to enforce. Anthropic's guidance is a precaution list.

**One vendor only.**
- The accessibility-tree browser tool and the token figures for screenshots (Anthropic).
- The confirmation levels, and the API conversation and environment holding separate state (OpenAI).
- The source–sink framing and the social-engineering argument (OpenAI, 2026-03-11).
- The RL-trained automated attacker (OpenAI, 2025-12-22).
- The 1% figure under an internal Best-of-N attacker (Anthropic).
- `safety_decision` and its policy categories (Google).

**Benchmarks.**
- OSWorld, OSWorld-Verified, OSWorld 2.0, WebArena and Online-Mind2Web support teaching what these benchmarks measure: execution-based or functional checkers, live versus frozen sites, long horizons.
- They also support teaching why scores drift: web changes, ambiguous instructions, too-narrow ground truth, locally modified tasks, and over-optimism in earlier results.
- WASP, RedTeamCUA and AgentDojo measure prompt injection against web and computer-use agents. Two of them find that agents often *attempt* the attacker's task but fail to complete it ("security by incompetence"). That finding is perishable: it weakens as agents get more capable.

**Not supported. A writer must not fill these from memory.**
- No current, cross-vendor, comparable prompt-injection rate for computer-use agents. Each vendor figure is internal, with its own attacker and set.
- No current OSWorld-Verified or OSWorld 2.0 leaderboard ranking was cached. Only the papers' own at-publication figures are staged.
- No page claims a vendor's computer-use model is reliable enough for unsupervised high-stakes use. All three say the opposite.
- No measured comparison of accessibility-tree agents against pixel agents. Anthropic says tree reads are "often" cheaper; that is not a measurement.
- No Google or Anthropic system-card-style mistake rates comparable to the Operator card's.

### voice

**Supported, two or more vendors agree.**
- Turn detection by silence-based VAD, with tunable silence duration and prefix padding (OpenAI, Google). Amazon exposes one endpointing sensitivity.
- The latency-versus-cutting-off trade-off of the silence threshold (Google, Amazon, and OpenAI's "shorter values … detected more quickly").
- Barge-in: the server stops generating, and the client must drop audio it has queued but not played (OpenAI over WebSocket, Google, Amazon). OpenAI and Google both keep only what the user heard or was sent in the history.
- Keeping the conversation alive while slow tools run (OpenAI delegation, Google background reasoning with spoken fillers, Amazon async tools).
- Session and connection limits exist (Google, Amazon).
- Semantic or model-based end-of-turn detection beyond silence: OpenAI's `semantic_vad`, and the LiveKit and Pipecat turn detectors.

**Architectures.**
- Only OpenAI's guide names the speech-to-speech versus chained choice explicitly, and it now lists a third option: a full-duplex live model delegating to a backend.
- The Moshi paper (2024) gives the primary argument against pipelines: latency, lost paralinguistic information, rigid turns.
- Google's Live API pages read here describe native audio models but do not frame a chained alternative.
- Amazon's Nova 2 Sonic is documented as speech-to-speech.

**Human latency.**
- Stivers et al. (PNAS 2009) is the primary source: polar-question responses across 10 languages, with mode 0–200 ms, overall mean +208 ms and language means from +7 to +469 ms.
- The paper also supports "people project turn ends rather than wait for silence" and "a delay carries meaning". Both are useful for explaining semantic turn detection.

**Evaluation.**
- OpenAI's guide gives the method: separate task outcome from conversational timing; median and p95 of time to a useful answer; synthetic, then recorded, then simulated callers.
- tau-Voice (2026-03-14) quantifies the gap between voice and text on one benchmark. tau-bench 2.0's README documents six-language voice runs whose judges do not change the task reward.

**Not supported. Do not fill from memory.**
- No vendor page gives a numeric end-to-end latency *target* for a voice agent (for example "respond within N ms"). Stivers gives human gaps, not a product requirement.
- No measured head-to-head of speech-to-speech against chained latency or task success from a vendor. tau-Voice compares voice agents with a text model, not the two voice architectures.
- Anthropic documents no realtime voice or speech API: its `llms.txt` lists no voice, audio or speech page as of 2026-12-07. The voice material covers OpenAI, Google and Amazon only.
- No source for the security of voice agents (for example audio prompt injection). Not researched.

## 3. Leads not used

| lead | reason |
|---|---|
| anthropic.com/news/claude-for-chrome | JS-shell stub, no text; its substance is superseded by the 2025-11-24 prompt-injection post, which is cached |
| openai.com/index/chatgpt-agent-system-card/ | Cached, but the page only summarizes. The full card is a PDF I did not fetch, so its mitigations are not staged (a gap) |
| GPT-5.6 system card prompt-injection figures | Found only in secondary press (TechRepublic); the primary card was not opened. Not used |
| ai.google.dev/gemini-api/docs/computer-use (HTML) | JS stub; used the `.md.txt` copy of the same page instead |
| developers.openai.com/.../tools-computer-use (HTML) | 1 MB of HTML; used the `.md` copy instead |
| developers.openai.com/.../realtime-audio.md | 404; the content moved to `realtime-conversations.md` and `voice-agents.md`, both cached |
| learn.microsoft.com Azure Voice Live how-to | JS stub; not used. Amazon Nova 2 Sonic serves as the third voice vendor |
| www.pnas.org DOI page for Stivers et al. | HTTP 403; used the PubMed Central copy (PMC2705608) of the same article |
| BrowseSafe (arXiv 2511.20597) | Search result only; not opened. Not needed for the benchmark class |
| ST-WebAgentBench (2410.06703), TRAP (2512.23128), MUZZLE (2602.09222) | From the v3 lead list; not opened. WASP, RedTeamCUA and AgentDojo already cover the class |
| research_agent_guardrails lead list | Its URLs (Claude Code sandboxing, the Replit database incident) belong to the security or coding-agents families, not chapter 9 |
| Gemini Live API overview, OpenAI audio overview, GPT-Live session management | Cached, then dropped from the manifest as redundant with the pages cited |
| OSWorld-Verified leaderboard numbers | Not cached; the brief forbids undated leaderboard numbers, and none was needed |

## 4. Scope warnings a writer must keep

- **Anthropic's "1% attack success rate"** is from its own internal adaptive Best-of-N attacker (100 attempts per environment) against its browser extension. The quoted sentence does not say which model or configuration scored 1%; the chart does. It is not a benchmark result; say "in Anthropic's internal evaluation".
- **Operator system card numbers** date from 2025-01-23, before a research-preview launch. They come from small internal sets: 100 prompts, 31 injection scenarios, 77 red-team attempts, 607 confirmation tasks. The 38.1% OSWorld figure there is not staged.
- **OSWorld 12.24% and WebArena 14.41%** are at-publication results (2024 and 2023) with old models. Teach them as the baseline at launch, never as current.
- **OSWorld 2.0's 20.6%** is binary completion at 500 steps for one model configuration (maximum thinking, batched tool calls). The 318 average tool calls is for another named configuration.
- **RedTeamCUA percentages** are from the v5 abstract (2026-03-01) and are per named agent. "60%" is one agent in "realistic end-to-end settings". **WASP's "up to 86%"** is *partial* success.
- **tau-Voice** covers 278 tasks at pass@1, with named models, a simulated caller, and clean versus noisy conditions (2026-03-14). It compares voice agents with a *text* model, not chained against speech-to-speech.
- **Stivers et al.** covers polar questions only, from video recordings of informal conversation in 10 languages, between humans. Keep mode, median and mean distinct, and do not call it a target for machines.
- **Moshi's 160 ms / 200 ms** is the paper's own model (theoretical versus practical). Its "several seconds" is the paper's description of pipelines in 2024.
- **Vendor VAD numbers** are each vendor's own settings: Google's 500–800 ms recommendation and ~800 ms default, Amazon's 1.5 / 1.75 / ~2 s, OpenAI's example 500 ms (not staged). Never generalize one vendor's default.
- **Defaults are product settings as of 2026-12-07:** Anthropic's injection classifiers on, Google's detection off. So are session limits (15 min / 2 min / ~10 min connections for Google; 8 min for Amazon) and token rates.
- **OpenAI's claims that AI firewalling does not usually catch attacks** and that **prompt injection is unlikely ever to be fully solved** are a vendor's experience and opinion, not measurements. Attribute them.
- **"Security by incompetence"** (WASP) and RedTeamCUA's attempt-versus-success gap are capability-dependent. Do not teach them as protection.
- **GPT-Live, the Realtime API, Gemini Live and Nova 2 Sonic** are products as of 2026-12-07. GPT-Live in particular is new, and its "three architectures" table is OpenAI's framing.
- **LiveKit and Pipecat** claims come from the frameworks' own docs. Their accuracy statements (for example "state-of-the-art end-of-turn accuracy") were deliberately not staged.

## 5. Dated names used in the claims (for `scripts/freshness/dated_names.tsv`)

Already covered by existing rows: Anthropic, OpenAI, Google, Amazon/AWS, Claude, ChatGPT, GPT-n
(GPT-4, GPT-5, GPT-6), GPT-Live (matches `gpt-bare`), Gemini, Opus, Sonnet, xAI.

New names a chapter would need rows for:

- **product:**
  - Operator: case-sensitive and common as a word; anchor it, for example `\bOperator\b(?= system card| model|’s)`, or note that it needs review.
  - ChatGPT Atlas / Atlas (`\bAtlas\b` is ambiguous; prefer `ChatGPT Atlas`).
  - Realtime API.
  - Live API (Gemini Live API).
  - Nova Sonic / Nova 2 Sonic (`\bNova\b`).
  - Computer-Using Agent / CUA (when it names OpenAI's model).
  - `computer_toolset_20260801` and `browser_toolset_20260801` (tool versions).
  - GPT-Live (already caught by `gpt-bare`).
- **framework (product):**
  - LiveKit (LiveKit Agents, LiveKit turn detector).
  - Pipecat (Smart Turn).
- **borderline, writer's call:**
  - Playwright and PyAutoGUI: long-lived open automation libraries; rule 3 may allow them in durable prose.
  - XLANG Lab: the lab behind OSWorld.
- **model:** Gemini 3.5 Flash-Lite, Claude Opus 4.7 and 4.8, Claude 3.7 Sonnet, Claude 4.5 Sonnet, GPT-6 Astra and GPT-5 are all covered by the existing Claude/Opus/Sonnet/GPT/Gemini patterns.
- **benchmarks and papers' own systems**, durable under rule 3: OSWorld, OSWorld-Verified, OSWorld 2.0, WebArena, Online-Mind2Web, WASP, RedTeamCUA / RTC-Bench, AgentDojo, Moshi, tau-bench / tau2-bench / tau-Voice. Their scores and version dates stay in callouts.

## 6. Durable statements (no vendor, model or version)

1. A computer-use agent is a loop the application runs. The model sees a screenshot and returns UI actions; the application executes them in its own environment and returns a new observation; the model never touches the environment directly. (claim_cv_cu_loop_anthropic, claim_cv_cu_loop_openai, claim_cv_cu_loop_google)
2. Model-emitted coordinates live in the space of the image the model saw: pixel or normalized. If you resize screenshots, you must map coordinates back before you execute an action. (claim_cv_coordinate_spaces)
3. GUI agents can report success they did not achieve. Return an observation after each action group, and check the real end state rather than the model's final message. (claim_cv_verify_each_step, claim_cv_openai_run_safely, claim_cv_osworld2_long_horizon)
4. Everything on screen is untrusted input that can redirect the agent. Defenses are layered: isolation, allowlists, no standing credentials, detectors on observations, and human confirmation at the point of a consequential or irreversible action. None is sufficient alone, and no vendor claims the problem is solved. (claim_cv_anthropic_cu_precautions, claim_cv_openai_run_safely, claim_cv_google_cu_safety, claim_cv_openai_confirmation_levels, claim_cv_anthropic_browser_asr, claim_cv_openai_rl_attacker)
5. The dangerous combination is an untrusted source meeting a capable sink, such as sending data to a third party. Constraining the sink limits the damage even when the injection succeeds. (claim_cv_openai_social_engineering, claim_cv_browser_attack_surface)
6. Agent benchmarks on live software decay. Sites change, instructions turn out ambiguous, checkers miss valid solutions and local copies drift, so a score is only comparable on the same verified task set. (claim_cv_osworld_verified, claim_cv_online_mind2web, claim_cv_osworld2_long_horizon)
7. A chained voice pipeline (speech-to-text, agent, text-to-speech) buys inspection and control between stages. A single speech-to-speech model buys lower latency and keeps tone and overlap that text drops. (claim_cv_voice_architectures_openai, claim_cv_chained_controls, claim_cv_moshi_pipeline_limits)
8. Silence-based end-of-turn detection trades latency against cutting the speaker off. Models that read the words, prosody and the question being answered wait longer for unfinished speech and less for finished speech. (claim_cv_openai_vad_modes, claim_cv_gemini_vad_silence, claim_cv_nova_endpointing, claim_cv_turn_detector_models)
9. On an interruption, the server stops generating, but audio already queued on the client keeps playing unless the client drops it. The conversation record should keep only what the user actually heard. (claim_cv_interruption_truncation)
10. In human conversation, gaps between question and answer cluster near zero to a few hundred milliseconds, because people project when a turn will end. Longer delays carry meaning to the listener. Using this human baseline as a latency goal for an agent is the writer's inference; no staged source states a product target. (claim_cv_stivers_turn_gaps, claim_cv_stivers_projection_and_meaning, claim_cv_measure_voice_latency)

## 7. `--check` output (verbatim, last 5 lines)

```
$ python3 scripts/research/build_ledger.py docs/research/agent_engineering --check docs/research/agent_engineering/staging/cv_claims.yml --extra-manifest docs/research/agent_engineering/staging/cv_cache_manifest.yml --content-root src/content
check: 54 claims, 294 evidence entries, 303 anchored links in cv_claims.yml
```

Exit status 0. The command prints one line.

# Researcher report — cluster `tm` (tools, mcp, skills), Wave 3

64 claims staged in `staging/tm_claims.yml`, 338 evidence entries, from 55 of the 71 pages cached in
`staging/tm_cache_manifest.yml` (all cached 2026-12-07). `--check` exits 0 (section 7).

Tiers: T1 = a vendor's own docs or engineering blog, a specification or its official blog, a
standards body's page, a paper. No T2, T3 or T4 source carries any claim. arXiv entries are
preprints (primary, not peer-reviewed).

## 1. Claims staged

**Tools (Chapter 4)**

| # | id | claim, in a few words | source, date | tier |
|---|---|---|---|---|
| 1 | claim_tm_tool_descriptions_three_vendors | detailed descriptions, incl. when (not) to use; 3 vendors | Anthropic docs, OpenAI docs, Gemini docs; accessed 2026-12-07 | T1 |
| 2 | claim_tm_tool_typed_parameters | enums / specific types / unambiguous names | OpenAI docs, Gemini docs (accessed); Anthropic blog Sep 11, 2025 | T1 |
| 3 | claim_tm_tool_consolidation | fewer, consolidated tools; not one wrapper per endpoint | Anthropic docs, OpenAI docs (accessed); Anthropic blog Sep 11, 2025 | T1 |
| 4 | claim_tm_tool_namespacing | prefix by service; prefix vs suffix matters per model; MCP SHOULD disambiguate | Anthropic docs; Anthropic blog Sep 11, 2025; MCP spec 2026-07-28 | T1 |
| 5 | claim_tm_tool_count_soft_limits | <20 (OpenAI), 10–20 (Google), degrades past 30–50 (Anthropic) | three vendors' docs, accessed | T1 |
| 6 | claim_tm_tool_definitions_billed | tool definitions billed as input; tool-use system prompt 286 tokens on one model | three vendors' docs, accessed | T1 |
| 7 | claim_tm_mcp_definitions_token_load | 58 tools ≈ 55K tokens; 134K before optimization | Anthropic blog Nov 24, 2025; Nov 4, 2025 | T1 |
| 8 | claim_tm_tool_search_anthropic_internal | tool search 49→74%, 79.5→88.1%; 85% fewer tokens; latency trade-off | Anthropic blog Nov 24, 2025 (internal testing) | T1 |
| 9 | claim_tm_tool_search_three_vendors | deferred loading + search in three APIs; what a deferred tool still shows differs | Anthropic, OpenAI, Gemini docs, accessed | T1 |
| 10 | claim_tm_tool_lists_and_prompt_cache | changing tools breaks the cache; deferred tools appended / kept out of prefix; MCP deterministic order | Anthropic, Gemini, OpenAI docs; MCP changelog 2026-07-28 | T1 |
| 11 | claim_tm_when_to_defer_tools | thresholds: 10+ tools or >10k tokens; 20–30 tools; namespaces <10 | three vendors' docs, accessed | T1 |
| 12 | claim_tm_github_fewer_tools | 40 → 13 core tools; −2–5 pp with full toolset; 94.5% coverage | GitHub blog November 19, 2025 (own system) | T1 |
| 13 | claim_tm_high_signal_tool_responses | high-signal responses; semantic IDs over UUIDs; concise ≈ ⅓ tokens | Anthropic docs; Anthropic blog Sep 11, 2025 | T1 |
| 14 | claim_tm_bounded_tool_outputs | paginate/filter/truncate; 25,000-token default cap; overflow to file | Anthropic blog Sep 11, 2025; Claude Code docs, accessed | T1 |
| 15 | claim_tm_errors_as_tool_results | errors as results: MCP isError, is_error, SDK default error function; cap retries | MCP spec 2026-07-28; Anthropic docs; OpenAI Agents SDK docs | T1 |
| 16 | claim_tm_actionable_error_messages | actionable errors, not tracebacks; validate before executing | Anthropic blog Sep 11, 2025; Gemini docs | T1 |
| 17 | claim_tm_tool_use_examples | examples 72→90% (internal); ~100–200 tokens each; may hurt reasoning models | Anthropic blog Nov 24, 2025; Anthropic docs; OpenAI docs | T1 |
| 18 | claim_tm_tool_eval_loop | held-out sets, runtime/calls/tokens/errors; description fixes | Anthropic blog Sep 11, 2025 | T1 |
| 19 | claim_tm_ptc_anthropic | programmatic tool calling: 37% fewer tokens; small accuracy gains | Anthropic blog Nov 24, 2025 | T1 |
| 20 | claim_tm_ptc_openai | programmatic tool calling in isolated V8; when to prefer direct calls | OpenAI docs, accessed | T1 |
| 21 | claim_tm_code_execution_with_mcp | MCP servers as code APIs; 150,000 → 2,000 tokens in one example; needs sandbox | Anthropic blog Nov 4, 2025 | T1 |
| 22 | claim_tm_cloudflare_code_mode | MCP tools as a TypeScript API behind one execute tool | Cloudflare blog September 26, 2025 (own system) | T1 |
| 23 | claim_tm_strict_schema_limits | strict mode recommended; constrained decoding; 400 on over-complex schemas | OpenAI docs; Gemini docs, accessed | T1 |
| 24 | claim_tm_tool_annotations_are_hints | annotations untrusted, hints not enforcement; risk depends on session | MCP spec 2026-07-28; MCP blog Mar 16, 2026 | T1 |
| 25 | claim_tm_tool_consent | tools = arbitrary code execution; consent; human able to deny; OpenAI approval default | MCP spec 2026-07-28; OpenAI docs | T1 |

**MCP (Chapter 5)**

| # | id | claim, in a few words | source, date | tier |
|---|---|---|---|---|
| 26 | claim_tm_mcp_current_revision | current revision 2026-07-28; date = last breaking change | MCP versioning page (accessed); MCP blog Jul 28, 2026 | T1 |
| 27 | claim_tm_mcp_stateless_core | no initialize handshake, no sessions; server/discover; round-robin LB | MCP changelog 2026-07-28; MCP blog Jul 28, 2026 | T1 |
| 28 | claim_tm_mcp_state_handles | state via explicit handles the model sees; handle is a name, not a capability | MCP spec; MCP blog Jul 28, 2026 | T1 |
| 29 | claim_tm_mcp_mrtr | Multi Round-Trip Requests replace server-initiated requests | MCP changelog 2026-07-28 | T1 |
| 30 | claim_tm_mcp_deprecated_not_removed | Roots/Sampling/Logging, HTTP+SSE, DCR deprecated not removed; 12-month window | MCP changelog, versioning page; MCP blog Jul 28, 2026 | T1 |
| 31 | claim_tm_mcp_primitives | JSON-RPC 2.0; resources, prompts, tools; elicitation | MCP spec 2026-07-28 | T1 |
| 32 | claim_tm_mcp_structured_results | structured results conform to output schema; text fallback; result-form ambiguity | MCP spec; MCP blog Aug 22, 2026 | T1 |
| 33 | claim_tm_mcp_http_workload | ttlMs/cacheScope; deterministic order; Mcp-Method / Mcp-Name headers | MCP changelog; MCP blog Jul 28, 2026 | T1 |
| 34 | claim_tm_mcp_authorization | auth OPTIONAL; OAuth 2.1 resource server; RFC 9728, RFC 8707; audience; no token passthrough | MCP spec 2026-07-28; MCP security best practices; MCP blog Jul 28, 2026 | T1 |
| 35 | claim_tm_mcp_extensions | extensions official since 2026-07-28; opt-in; Apps Stable, Tasks Beta, Skills Beta | MCP extensions page (accessed); MCP spec | T1 |
| 36 | claim_tm_mcp_tasks | tasks moved to an extension; durable handle, poll | MCP changelog; MCP Tasks page | T1 |
| 37 | claim_tm_mcp_apps | interactive UI in a sandboxed iframe; works across several clients | MCP extensions pages; MCP blog Nov 24, 2026 | T1 |
| 38 | claim_tm_mcp_skills_extension | Skills over MCP (Beta); SDK/host support still being implemented | MCP extension pages, accessed | T1 |
| 39 | claim_tm_mcp_registry | registry in preview; public only; not for direct host use; no code scanning | MCP registry page, accessed | T1 |
| 40 | claim_tm_mcp_governance | LF Projects series; Lead Maintainers' veto; individuals not companies | MCP governance page, accessed | T1 |
| 41 | claim_tm_aaif_founding | AAIF formed with MCP, goose, AGENTS.md; Anthropic donating MCP | Linux Foundation release Dec. 9, 2025; MCP blog Dec 9, 2025 | T1 |
| 42 | claim_tm_mcp_release_cadence | six-month releases; next targeted 2027-03-30 (target only) | MCP blog Nov 11, 2026 | T1 |
| 43 | claim_tm_mcp_roadmap_progressive_discovery | 100-tool servers cost context; progressive-discovery effort started | MCP blog Aug 22, 2026 | T1 |
| 44 | claim_tm_mcp_vendor_apis | all three model APIs connect to remote MCP servers; transports differ | OpenAI, Gemini, Anthropic docs, accessed | T1 |
| 45 | claim_tm_why_a_protocol | implement once, uniform way to learn an API; design for agents | Anthropic blog Nov 4, 2025 and Sep 11, 2025; Cloudflare blog September 26, 2025 | T1 |

**Skills and instruction files (Chapter 6)**

| # | id | claim, in a few words | source, date | tier |
|---|---|---|---|---|
| 46 | claim_tm_skill_format | directory with SKILL.md; name ≤64 chars; description ≤1024 chars | agentskills.io specification, accessed | T1 |
| 47 | claim_tm_skill_progressive_disclosure_spec | ~100 tokens metadata / <5000-token body / files on need | agentskills.io specification, accessed | T1 |
| 48 | claim_tm_skill_progressive_disclosure_anthropic | progressive disclosure as core principle; scripts' output only | Anthropic blog Oct 16, 2025; Anthropic docs | T1 |
| 49 | claim_tm_skill_open_standard | format developed by Anthropic, released as open standard | agentskills.io; Anthropic blog update Dec 18, 2025 | T1 |
| 50 | claim_tm_skill_adopter_openai | Codex/ChatGPT skills build on the standard; 2% / 8,000-char list budget | OpenAI Codex docs, accessed | T1 |
| 51 | claim_tm_skill_adopter_gemini_cli | Gemini CLI skills on the standard; activate_skill with confirmation | Gemini CLI docs, accessed | T1 |
| 52 | claim_tm_skill_adopter_github | Copilot skills; .github/.claude/.agents skill folders; VS Code | GitHub docs; VS Code docs, accessed | T1 |
| 53 | claim_tm_skill_description_triggers | description is the trigger; front-load keywords | agentskills.io; Anthropic blog Oct 16, 2025; Codex docs | T1 |
| 54 | claim_tm_skill_trust | skills only from trusted sources; malicious skill risk | Anthropic docs; Anthropic blog Oct 16, 2025; VS Code docs | T1 |
| 55 | claim_tm_skillsbench | curated skills 33.9→50.5% over 18 configs; focused skills better | arXiv 2602.12670 v4, 14 Jun 2026 (preprint) | T1 |
| 56 | claim_tm_always_loaded_vs_on_demand | rules/context files every session vs skills on demand | Claude Code docs; Gemini CLI docs, accessed | T1 |
| 57 | claim_tm_agentsmd_format | README for agents; nearest file wins; user prompt overrides; AAIF steward | agents.md, accessed | T1 |
| 58 | claim_tm_agentsmd_adoption_lf | released Aug 2025; >60,000 projects (self-reported) | Linux Foundation release Dec. 9, 2025 | T1 |
| 59 | claim_tm_codex_instruction_chain | root-to-cwd walk; one file per dir; later overrides; 32 KiB cap | OpenAI Codex docs, accessed | T1 |
| 60 | claim_tm_claude_code_instruction_loading | ancestor CLAUDE.md at launch, subdirs lazily; AGENTS.md fallback; context not enforcement | Claude Code docs, accessed | T1 |
| 61 | claim_tm_copilot_gemini_instruction_files | repo-wide / path-specific / nearest AGENTS.md; GEMINI.md scanning | GitHub docs; Gemini CLI docs, accessed | T1 |
| 62 | claim_tm_context_files_not_generally_helpful | context files: no general gain, >20% cost | arXiv 2602.11988 v3, 29 Sep 2026 (preprint) | T1 |
| 63 | claim_tm_agentsmd_efficiency | AGENTS.md: −28.64% median runtime, −16.58% output tokens | arXiv 2601.20404 v2, 30 Mar 2026 (preprint) | T1 |
| 64 | claim_tm_config_mechanisms_survey | 2,853 repos: context files dominate; few use skills | arXiv 2602.14690 v5, 30 Jun 2026 (preprint) | T1 |

## 2. Per family

### `tools` (Chapter 4)

**What the evidence supports**

- **Descriptions.** Anthropic, OpenAI and Google all say descriptions should be detailed and say when
  to use a tool (1). All three favour typed or enumerated parameters (2). Anthropic and OpenAI both
  advise consolidating tools (3).
- **Tool definitions cost input tokens on every request.** All three vendors say so (6).
- **Selection worsens as the tool list grows.**
  - Google says so in its docs (6).
  - Anthropic's tool-search docs say so (5).
  - The MCP roadmap says so (43).
  - GitHub measured it on its own agent (12).
- **Deferred loading and tool search.** All three vendors document it (9). Changing the tool list
  breaks the prompt cache: Anthropic, Google, OpenAI and the MCP changelog agree (10).
- **Errors go back to the model as results.** The MCP spec, Anthropic's API and OpenAI's Agents SDK
  agree (15).
- **Code as the tool interface.**
  - Two vendors ship programmatic tool calling: Anthropic, and OpenAI in JavaScript (19, 20).
  - Two vendors argue for presenting MCP tools as code: Anthropic and Cloudflare (21, 22).
- **Strict and constrained schemas.** OpenAI and Google both document them (23).

**Where vendors differ**

- **How many tools.** The thresholds disagree (5, 11):
  - OpenAI: fewer than 20, "a soft suggestion".
  - Google: 10–20 active; consider tool retrieval at roughly 20–30.
  - Anthropic: degradation past 30–50; turn on tool search at 10 or more tools or more than 10k
    tokens of definitions.

  None of the three publishes the curve behind its number.
- **What a deferred tool still costs (9).**
  - Anthropic keeps deferred tools out of context entirely.
  - OpenAI and Google keep each deferred tool's name and description, so they defer the schema only.
- **How searched tools enter context (10).**
  - OpenAI appends loaded tools at the end of the context.
  - Anthropic keeps deferred tools out of the cached prefix.
- **Examples in tool definitions (17).**
  - Anthropic reports an internal gain from tool-use examples.
  - OpenAI warns that examples may hurt reasoning models.

**Documented by one vendor only**

- **Output cap and overflow to file (14).** Only Anthropic and Claude Code document a default cap on
  tool output (25,000 tokens) and the overflow-to-file behaviour. Among the pages read, pagination and
  truncation advice is also Anthropic's alone, from its blog.
- **Semantic IDs over UUIDs, and response-format controls (13).** Anthropic only.
- **Tool-design evaluation method (18).** Anthropic only: held-out sets and runtime, call and token
  metrics.
- **Rejecting over-complex schemas (23).** Only Google documents an HTTP 400 for an over-complex
  schema set.

**What it does not support (a writer must not fill these from memory)**

- **No independent study.** No third-party or cross-vendor measurement of accuracy against tool count
  was found. Every number is a vendor measuring its own system:
  - Anthropic's internal evaluations (8, 17, 19);
  - GitHub's offline benchmarks (12);
  - Cloudflare's qualitative report (22).
- **The model figures are old.** Anthropic's tool-search accuracy figures are for Opus 4 and Opus 4.5.
  Nothing covers current models.
- **Code mode has no numbers.** Code-mode gains have no published numbers beyond one illustrative
  example (21: 150,000 → 2,000 tokens) and Anthropic's research-task average (19).

### `mcp` (Chapter 5)

**What the evidence supports**

- **Current revision.**
  - The current revision is **2026-07-28** (26).
  - The next release is a **target** of 2027-03-30, not a shipped revision (42).
- **What 2026-07-28 changed:**
  - a stateless core, with no `initialize` and no sessions (27);
  - explicit state handles (28);
  - Multi Round-Trip Requests (29);
  - deprecations that keep features working (30): Roots, Sampling and Logging, the HTTP+SSE transport,
    and Dynamic Client Registration;
  - cache hints and routing headers (33);
  - output schemas with a text fallback (32);
  - extensions made official (35), and tasks moved out of the core into an extension (36).
- **Primitives (31).**
- **Authorization (34).** An OAuth 2.1 resource-server model with RFC 9728 and RFC 8707, audience
  validation, and a ban on token passthrough. Authorization is OPTIONAL, and STDIO implementations
  SHOULD NOT follow it.
- **Extension status, as of 2026-12-07 (35, 37, 38):**
  - Apps: Stable.
  - Tasks: Beta, headed to Core.
  - Skills over MCP: Beta, with SDK and host support "still being implemented".
- **Registry (39).** In preview and public-only. It does not scan server code.
- **Governance (40, 41).** MCP is an LF Projects series with individual membership. The AAIF was
  announced on Dec. 9, 2025. The C3 wording is kept: the MCP blog says Anthropic "is donating" MCP to
  the AAIF, a directed fund under the Linux Foundation.
- **Vendor APIs (44).** All three vendors' model APIs connect to remote MCP servers. Their transport
  support differs:
  - Google: Streamable HTTP only.
  - OpenAI: Streamable HTTP or HTTP/SSE.
  - Anthropic: a beta connector in its Messages API. Its transports were read but not staged.

**What it does not support**

- **No guidance on when to build a server.** No primary page gives decision guidance on when an MCP
  server is worth building rather than a direct API or tool. Only arguments exist (45): "implement
  once", "a uniform way to learn an API", "design for agents". A writer must frame this as judgment,
  not as a cited rule.
- **No adoption or quality data for the registry.**
- **Contributor and download figures are self-reported.** The MCP blog's figures (more than 2,500
  contributors, 5 billion SDK downloads) were found but **not staged**.
- **Attack classes are out of this cluster's scope.** Tool poisoning, rug pulls and cross-server
  shadowing belong to `security`. Only the spec's trust rules (24, 25) and token passthrough (34) are
  staged here.

**Only the MCP project documents** the stateless core, handles, MRTR and extensions. These are
protocol facts, not cross-vendor ones, so one source is correct here.

### `skills` (Chapter 6)

**What the evidence supports**

- **The format (46).** A skill is a directory with `SKILL.md`. Its frontmatter requires `name` and
  `description`, with their limits.
- **Progressive disclosure.** It is stated in three tiers (47, 48):
  - by the specification;
  - by Anthropic (blog and docs);
  - by OpenAI Codex (50) and VS Code (52), each on its own page.

  Token figures: about 100 tokens of metadata per skill, and a body of under 5,000 tokens.
- **Origin.** Anthropic developed the format, and it was released as an open standard (49).
- **Adopters, each quoted from its own page:**
  - OpenAI Codex and ChatGPT (50);
  - Gemini CLI (51);
  - GitHub Copilot and VS Code (52).

  Copilot also reads `.claude/skills` and `.agents/skills`.
- **The description is the trigger (53).** The spec, Anthropic and Codex agree.
- **Trust (54).** Anthropic and VS Code agree: install skills only from trusted sources.
- **Measured effect (55).** One preprint, SkillsBench: curated skills, +16.6 points on average across
  18 configurations; focused skills beat large bundles.
- **Instruction files:**
  - AGENTS.md: the nearest file wins (57); stewarded by the AAIF (57, 41).
  - Codex: a root-to-cwd walk with a 32 KiB cap (59).
  - Claude Code: launch-time ancestors, lazy subdirectories, AGENTS.md as a fallback (60).
  - Copilot: path-specific instructions and the nearest AGENTS.md (61).
  - Gemini CLI: `GEMINI.md`, concatenated and sent with every prompt (56, 61).
- **Always-loaded instructions versus on-demand skills (56).** Two vendors draw the distinction:
  Claude Code and Gemini CLI.

**Vendors agree** that the nearest instruction file takes precedence: agents.md, Codex, Copilot.
**They differ** on mechanics:

- **Codex concatenates** with a byte cap.
- **Claude Code ignores AGENTS.md** when a CLAUDE.md exists.
- **Copilot accepts a root CLAUDE.md or GEMINI.md** instead.

**What it does not support**

- **The evidence on instruction files is contested.**
  - arXiv 2602.11988 finds no general gain in success and more than 20% higher cost (62).
  - arXiv 2601.20404 finds lower runtime and output tokens, with comparable completion (63).

  The two differ in setup: SWE-bench tasks with LLM-generated files, versus 10 repositories and 124
  PRs. Neither generalizes alone. Both are preprints.
- **Adoption counts are self-counted.** "60k" comes from agents.md's own GitHub-search link, and
  "more than 60,000" from the LF release.
- **No adopter list from the standard.** The agentskills.io clients page did not render (a 282-byte
  stub). No adopter is claimed beyond the four quoted on their own pages. Cursor, Amp, Devin,
  Factory and Jules appear only in the LF's AGENTS.md list, not as Skills adopters.
- **No measured comparison** of skills against always-loaded instructions.

## 3. Leads not used

| lead | reason |
|---|---|
| agentskills.io/clients.md | stub without text (282 bytes); the adopter list on it is uncached |
| agentskills.io/, /specification, /llms.txt, /client-implementation/adding-skills-support.md | cached; superseded by `specification.md` and `home.md` (same content, cleaner text) |
| ai.google.dev/gemini-api/docs/function-calling | superseded by aistudio.google.com/docs/function-calling (newer page, same guidance) |
| modelcontextprotocol.io/docs/2026-07-28/learn/versioning | same bytes as /specification/versioning; that one is cited |
| platform.claude.com …/programmatic-tool-calling.md | cached; claim 19 uses the engineering blog; docs not needed for the staged wording |
| code.claude.com/docs/en/skills.md | cached; the loading statements staged come from memory.md |
| Claude Code MCP tool search ("Only tool names and server instructions load at session start") | read but not verified with find_excerpt; not staged |
| developers.openai.com …/tools.md | cached; overview only, nothing beyond the specific guides |
| aaif.io, openai.com/index/agentic-ai-foundation, anthropic.com/news (MCP donation) | cached; the LF release and MCP blog carry the claim with C3 wording |
| blog.modelcontextprotocol.io/ (index), posts/2026-01-26-mcp-apps | cached; superseded by the extensions page (Apps is now Stable) |
| MCP blog "turns two" figures (5 billion downloads, 2,500 contributors) | self-reported project metrics; not needed |
| arXiv 2601.18341 ("Agentic Much? Adoption of Coding Agents on GitHub") | out of scope (coding-agent adoption; `coding-agents` cluster) |
| Gemini strict-schema flattening advice beyond the 400 error | not needed beyond claim 23 |
| Vercel, Block, humanlayer, alexop posts on tools/skills | T3 practitioner posts; not opened, cannot carry a claim alone |
| Claude MCP connector transport line ("supports both Streamable HTTP and SSE") | read; claim 44 uses the connector's own description and beta status instead |

## 4. Scope warnings

- **Vendor-internal measurements.**
  - Anthropic: 49→74% and 79.5→88.1% (8); 72→90% (17); 43,588→27,297 tokens, 25.6→28.5% and
    46.5→51.2% (19). These are internal testing on Opus 4 and 4.5 era models. Say "Anthropic's
    internal testing".
  - GitHub (12): its own agent and offline benchmarks, SWE-Lancer among them.
  - Cloudflare (22): its own system, qualitative, and its explanation is hedged ("Perhaps").
- **One illustrative example, not a benchmark.** 150,000 → 2,000 tokens (21); 58 tools ≈ 55K
  tokens (7); concise ≈ ⅓ tokens (13); 85% fewer tokens (8).
- **Preview and beta status.**
  - Gemini tool retrieval is in **preview** (9).
  - OpenAI tool search: **gpt-5.4 and later** only (9).
  - Anthropic's MCP connector is **beta** (44).
  - The MCP Registry is in **preview** (39).
  - Skills over MCP is **Beta**, with SDK and host support incomplete (38).
- **Announced, not shipped.**
  - The MCP release of 2027-03-30 is a target (42).
  - The progressive-discovery effort has only started (43).
- **Two corrections bind.**
  - **C3:** say "the current revision is 2026-07-28" and "Anthropic is donating MCP to the AAIF, a
    directed fund under the Linux Foundation". Never say "being standardized".
  - **C13:** deprecated is not removed. Roots, Sampling and Logging keep working for at least twelve
    months. DCR is deprecated but remains available. HTTP+SSE is reclassified as Deprecated.
- **Gemini CLI's replacement is scoped.** Gemini CLI was replaced by Antigravity CLI on June 18th,
  2026 **for unpaid-tier and Google One users** only (51). Do not widen this to all users.
- **Self-reported adoption.** AGENTS.md's 60k and 60,000 figures come from its own site and the LF
  release (57, 58).
- **Preprints.** All four arXiv papers are preprints with revision dates (55, 62, 63, 64). 62 and 63
  point in different directions under different setups. 62 uses SWE-bench tasks: do not present
  SWE-bench Verified as trustworthy (C1/C11).
- **Soft limits.** OpenAI's under-20 figure is "just a soft suggestion" (5).
- **Version-specific figure.** The 286-token tool-use system prompt is for Claude Opus 5.5 only (6).
- **"Accessed" dates.** Undated docs pages are "as of 2026-12-07 (accessed)". Blog posts carry their
  own dates, quoted as they appear: "Sep 11, 2025", "Jul 28, 2026" and so on.

## 5. Dated names

Names used in claim text, for `scripts/freshness/dated_names.tsv`:

- **company:** Anthropic, OpenAI, Google, GitHub, Cloudflare, Block, Linux Foundation, Agentic AI
  Foundation (AAIF), Amp, Cursor, Devin, Factory, Jules.
- **product:**
  - Anthropic and Claude: Claude, Claude Code, the MCP connector, the Messages API.
  - OpenAI: ChatGPT, Codex, Responses API, Agents SDK, Programmatic Tool Calling.
  - Google: Gemini, Gemini API, Interactions API, Gemini CLI, Antigravity CLI, Google One.
  - GitHub and Microsoft: GitHub Copilot, Copilot Chat, VS Code (Visual Studio Code).
  - Other: goose / Goose, Code Mode, MCP Registry.
- **model:** Claude Opus 5.5, Opus 4, Opus 4.5, gpt-5.4.
- **benchmark:** SWE-Lancer, SWE-bench, SkillsBench, GIA (no `benchmark` kind exists in the tsv; the
  integrator decides).
- **Open protocols and formats.** These may stay in durable prose under the constitution's rule for
  "a protocol": Model Context Protocol (MCP), Agent Skills, AGENTS.md, SKILL.md, JSON-RPC 2.0,
  OAuth 2.1, RFC 9728, RFC 8707, JSON Schema, V8, TypeScript.
- **Product-specific file names.** CLAUDE.md and GEMINI.md are product-specific: treat them as dated.
- **MCP extension names.** MCP Apps, MCP Tasks and Skills over MCP carry a dated status. Name the
  extension in durable prose if needed, but its status only in a callout.

## 6. Durable statements

Each statement names no vendor, model or version.

1. **Tool definitions cost input tokens on every request, and selection accuracy tends to fall as
   the number of tools offered at once grows.**
   — 5, 6, 7, 12, 43
2. **A tool's description and parameter names are its interface to the model.** Say what it does
   and when to use it and not use it. Use unambiguous, typed or enumerated parameters, and refine
   the wording against an evaluation.
   — 1, 2, 18
3. **Design tools around the agent's task, not around existing endpoints.** Fewer, consolidated
   tools reduce selection ambiguity better than a thin wrapper per API call.
   — 3, 12, 45
4. **Deferred loading puts only a small set of tools in context and lets the model search for the
   rest.** It trades a search step for context, and how much of a deferred tool stays visible
   depends on the implementation. Tool definitions sit in the cached prompt prefix, so a stable,
   deterministic tool list protects the cache.
   — 8, 9, 10, 11, 33
5. **Bound what a tool returns.** Use pagination, filtering or truncation with guidance, and return
   only high-signal, human-meaningful fields, since every result spends context.
   — 13, 14
6. **Return tool failures to the model as results, with actionable messages, and cap retries.**
   Protocol-level errors are the ones a model is unlikely to fix.
   — 15, 16
7. **Letting the model write code that calls tools keeps intermediate results out of context.** It
   needs a sandboxed runtime, and it is not a default win: compare it with direct calls on your own
   tasks.
   — 19, 20, 21, 22
8. **Metadata a tool server declares about itself is a hint, not a guarantee.** Enforcement comes
   from human approval, network controls and sandboxing, and a tool's risk depends on what else is
   in the session.
   — 24, 25, 34, 54
9. **Skills rely on progressive disclosure.** A short name and description are always in context,
   the instructions load on activation, and bundled files load only when needed. The description is
   what makes a skill trigger.
   — 46, 47, 48, 50, 52, 53
10. **Repository instruction files are context, not enforced configuration.** Agents read them by
    directory, with the nearest file taking precedence. Their measured effect on task success is
    mixed, so evaluate them before relying on them.
    — 56, 57, 59, 60, 61, 62, 63

## 7. `--check` output (verbatim, last 5 lines)

Command:
`python3 scripts/research/build_ledger.py docs/research/agent_engineering --check docs/research/agent_engineering/staging/tm_claims.yml --extra-manifest docs/research/agent_engineering/staging/tm_cache_manifest.yml --content-root src/content`
(exit 0; the command prints a single line)

```
check: 64 claims, 338 evidence entries, 365 anchored links in tm_claims.yml
```

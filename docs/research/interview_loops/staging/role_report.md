# Research cluster `role`: report (Wave 2, 2026-12-07)

Families: `role-map`, `fde`, `design-eval-debug`, `behavioral`.
Staged: 44 claims, 135 evidence excerpts, 23 cached pages (all cited, none uncited).
Files: `staging/role_claims.yml`, `staging/role_cache_manifest.yml`, this report.

Tiers: **T1** = the company's own page (careers or interview page, engineering blog, job posting,
handbook). **T2** = secondary (First Round Review, an editorial publication that quotes named
practitioners). No T3 or T4 source carries any claim.

## 1. Claims staged

### role-map
| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_role_perplexity_mts_round_subsets | One title (Member of Technical Staff); each role's loop is a different subset of the round types (Hands-on Coding, Agentic Coding, System Design, Core Expertise, …) | Perplexity interviewing portal, accessed 2026-12-07 | T1 |
| claim_role_perplexity_nontechnical_round | Most technical loops include at least one non-technical round (manager or cross-functional collaborator) | same | T1 |
| claim_role_openai_assessment_formats | Assessment formats vary by team (pair coding, take-homes, technical tests); finals typically 4–6 h, 4–6 people, 1–2 days, focused on the candidate's area of expertise | OpenAI interview guide, undated, accessed 2026-12-07 | T1 |
| claim_role_anthropic_engineers_research | Engineers do research and researchers do engineering; apply as an engineer if that is your background; about half of technical staff had no prior ML experience | Anthropic careers page, accessed 2026-12-07 | T1 |
| claim_role_anthropic_interview_setup | Google Meet; Colab and CodeSignal for technical roles; asks about experience and motivation | same | T1 |
| claim_role_databricks_loop_stages | Recruiter call, pre-onsite screen, onsite of 4–6 interviews; assessed on role-specific competencies and culture principles | Databricks interview-prep page, accessed 2026-12-07 | T1 |
| claim_role_databricks_backend_panel | Back-end SWE panel: 4–6 one-hour interviews from Coding, Algorithms, System Programming, Architecture, Domain Deep Dive, Cross-Functional | Databricks engineering prep PDF, filed April 2025 | T1 |
| claim_role_mistral_engineering_loop | Science, product and engineering roles: intro, 2–5 technical exercises, values conversation; reference checks always | Mistral AI careers page, accessed 2026-12-07 | T1 |
| claim_role_cohere_process | Application review, recruiter, possibly a take-home, hiring manager, final round with team members | Cohere careers FAQ, accessed 2026-12-07 | T1 |
| claim_role_elevenlabs_process | Pre-screen, virtual interviews (sometimes take-home or case study), hiring manager, final round with a founder or Bar Raiser | ElevenLabs careers FAQ, accessed 2026-12-07 | T1 |
| claim_role_gitlab_ml_engineer | ML engineers build models for GitLab's AI features; IC hiring process: questionnaire, recruiter screen, 90-min technical interview with a backend engineer, two 60-min interviews | GitLab ML Engineering job-family page, accessed 2026-12-07 | T1 |
| claim_role_anthropic_applied_ai_engineer | Applied AI Engineer (Startups): technical advisor; builds custom evaluation frameworks and architectures; pre-sales or customer-facing experience | Anthropic posting, accessed 2026-12-07 | T1 (posting) |
| claim_role_sierra_agent_engineer | Agent engineers design, build and ship agents with customers; strong SWEs, but agents are nondeterministic | Sierra blog, 2024-07-11 | T1 |
| claim_role_sierra_previous_loop | Old loop: two coding + algorithms, system design, culture fit, references | Sierra blog, 2026-04-22 | T1 |
| claim_role_anthropic_perf_team_take_home | One team (performance engineering) has used a simulated-accelerator take-home since early 2024 | Anthropic engineering blog, 2026-01-21 | T1 |

### fde
| id | claim | source, date | tier |
|---|---|---|---|
| claim_role_openai_fde_posting | FDEs own discovery, scoping, system design, build, rollout; success = adoption, workflow impact, eval-driven feedback; travel up to 50% | OpenAI FDE (SF) posting, accessed 2026-12-07 | T1 (posting) |
| claim_role_openai_fde_judgment | Duties include scope/speed/quality trade-offs; fit includes having shipped LLM systems and understanding model behaviour | same | T1 (posting) |
| claim_role_anthropic_fde_posting | Embeds with customers; ships MCP servers, sub-agents, agent skills; travel 25–50%; asks for evaluation-framework experience and customer discovery skills | Anthropic FDE posting, accessed 2026-12-07 | T1 (posting) |
| claim_role_palantir_fdse_posting | Palantir pioneered the role by embedding engineers with customers; engages stakeholders from technical teams to executives | Palantir FDSE posting, accessed 2026-12-07 | T1 (posting) |
| claim_role_fde_palantir_customer_problem_interview | A former Palantir FDE recruiting lead recalls FDE interviews built on real customer problems (the insider-trading example: what data, what questions for the customer, what to look for) | First Round Review, 2026-02-24 | T2 |
| claim_role_fde_palantir_same_loops | First Round's head of talent (ex-Palantir recruiter): early Palantir FDEs passed the same loops as SWEs | same | T2 |
| claim_role_fde_ironclad_present_problem | Ironclad's former head of legal engineering: candidates presented a problem from their career and taught how they used technology to solve it | same | T2 |
| claim_role_mistral_role_play_gtm_only | Business case or role play is listed for GTM and corporate roles; engineering roles get technical exercises | Mistral AI careers page, accessed 2026-12-07 | T1 |

### design-eval-debug
| id | claim | source, date | tier |
|---|---|---|---|
| claim_role_perplexity_system_design_format | 45–60 min, live, 1–2 interviewers, premise given and details filled in together, no single correct solution | Perplexity portal, accessed 2026-12-07 | T1 |
| claim_role_perplexity_system_design_criteria | Graded on problem framing, fitting the architecture to the problem rather than a memorized template, quantitative scaling, adaptability (and more) | same | T1 |
| claim_role_perplexity_system_design_scope | Full coverage not required; complexity ≠ quality | same | T1 |
| claim_role_perplexity_core_expertise | Early-career candidates get a depth interview in place of system design (noisy signal); experienced candidates may discuss their own work in detail | same | T1 |
| claim_role_perplexity_methodical_debugging | A methodical approach to problem solving and debugging is valued | same | T1 |
| claim_role_openai_engineering_criteria | Looks for well-designed solutions, high-quality code, optimal performance, good test coverage; communication and reasoning | OpenAI interview guide, accessed 2026-12-07 | T1 |
| claim_role_sierra_system_design_screen | Coding phone screen replaced by a system design interview (production at scale is the harder problem) | Sierra blog, 2026-04-22 | T1 |
| claim_role_sierra_debugging_pilot | Piloting a debugging interview: a draft PR in a medium codebase, reviewed and improved with coding agents; AI level undecided | same | T1 |
| claim_role_sierra_review_stage | Review stage: code read for data model, abstractions, extensibility; path to production; how AI was used; build-agnostic criteria; paired interviewers | same | T1 |
| claim_role_applied_intuition_design_then_build | Onsite: 45-min system design, 2-h build of that design with any AI, demo to a panel | Applied Intuition blog, 2026-07-22 | T1 |
| claim_role_applied_intuition_phone_screen_design | No-AI 45-min phone screen kept; code elegance and design was the signal interviewers rated lower in the new onsite | same | T1 |
| claim_role_databricks_architecture_round | Architecture round: end-to-end design, trade-offs, requirements defined collaboratively | Databricks prep PDF, April 2025 | T1 |
| claim_role_anthropic_perf_debug_tooling | One team's take-home: a bug to debug first; building debugging tools is tested; tooling judgment is signal | Anthropic engineering blog, 2026-01-21 | T1 |
| claim_role_anthropic_perf_work_hard_to_test | That team's work is now debugging, systems design, verification, simplification, all hard to test objectively; 50-min interviews can't test comprehension and tooling | same | T1 |
| claim_role_cerebras_verification_production | Verification is one of the strongest signals; the production discussion probes reliability, security, observability, scale, maintainability | Cerebras blog, 2026-07-09 | T1 |
| claim_role_tolan_review_conversation | After an AI-allowed build, a 20–30 min talk: what to improve, what to change before review and before shipping | Tolan site, 2026-02-25 | T1 |

### behavioral
| id | claim | source, date | tier |
|---|---|---|---|
| claim_role_databricks_behavioral_examples | Real-life examples of past experience; every candidate assessed against the same core competencies | Databricks interview-prep page, accessed 2026-12-07 | T1 |
| claim_role_databricks_cross_functional_round | Hiring-manager behavioral round: significant projects and their alignment with company goals, explained with technical depth and no internal jargon | Databricks prep PDF, April 2025 | T1 |
| claim_role_databricks_domain_deep_dive | Conversational deep dive into architectural and scaling challenges the candidate solved | same | T1 |
| claim_role_openai_motivation_values | Discuss experience, motivations, goals; values collaboration, communication, openness to feedback, alignment with mission and values | OpenAI interview guide, accessed 2026-12-07 | T1 |
| claim_role_cerebras_design_behavioral_remain | System design and behavioral rounds still test leadership, collaboration, ownership, depth, decisions in context | Cerebras blog, 2026-07-09 | T1 |

Behavioral evidence also sits in claims filed above under a second family: Perplexity's
non-technical round, Anthropic's question about motivation, Mistral's values conversation,
ElevenLabs's founder or Bar Raiser round, Perplexity's Core Expertise discussion of the
candidate's own work, and Ironclad's "present a problem from your career".

## 2. Per family: what the evidence supports, and what it does not

**role-map.** *Supported:*
- Companies publish loop shapes, not role taxonomies. The shapes are a recruiter or
  hiring-manager screen, a technical screen or practical assessment, an onsite of 4–6
  interviews, and usually one non-technical or values round. Sources: OpenAI, Databricks,
  Mistral, Cohere, ElevenLabs, Perplexity, GitLab.
- Perplexity and Anthropic play down the line between engineer and researcher: Perplexity has
  one title, and Anthropic says engineers do research and researchers do engineering.
- Applied AI Engineer and FDE postings describe customer-facing builders whose work includes
  evaluation frameworks.

*Not supported. Writers must not fill these from memory:*
- An official, company-published loop for a role titled "AI engineer", "applied AI engineer",
  "ML engineer" or "research engineer" at a frontier lab. OpenAI's guide is generic, and
  Anthropic's careers page gives tools and topics, not rounds.
- Any claim that "AI engineer" loops differ systematically from SWE loops.
- Google's, Meta's and Amazon's role-specific loops (see §3).

**fde.** *Supported:*
- How OpenAI, Anthropic and Palantir postings describe the role: embedding, discovery,
  scoping, eval-driven feedback, travel.
- One secondary account, by a former Palantir FDE recruiting lead, of Palantir FDE interviews
  built around a customer problem (business and technical reasoning).
- One secondary account of Ironclad's "present a problem from your career" round.

*Not supported:*
- **No company publishes its FDE loop.** No official page describes a "decomposition" round,
  a customer or stakeholder role-play for engineers, or what such a round grades. The only
  official role-play I found is Mistral's, and it is listed for GTM and corporate roles, not
  engineering.
- Every source describing Palantir's "decomposition" or "learning" rounds, or FDE role-play
  rubrics, is a prep site or forum: Exponent/Aced, Educative, DesignGurus, techinterview.org,
  Glassdoor, Blind. None was used.

**design-eval-debug.** *Supported:*
- **System design.** Perplexity publishes format, criteria and tips. Sierra moved system design
  to the phone screen. Applied Intuition runs system design, then a build of that design.
  Databricks publishes its Architecture round. OpenAI publishes generic engineering criteria.
- **Debugging.** Sierra is piloting a draft-PR debugging round with coding agents. Perplexity
  values methodical debugging in its coding rounds. Anthropic's performance team built a bug
  and debugging tooling into its take-home.
- **Review and defense of built work.** Sierra, Applied Intuition, Tolan, Cerebras.

*Not supported:*
- **No official page describes an evaluation-design round** ("design an eval for this
  feature"). Evaluation appears only in role descriptions: Anthropic's Applied AI Engineer
  posting ("develop custom evaluation frameworks"), the Anthropic FDE posting ("evaluation
  frameworks"), and the OpenAI FDE posting ("eval-driven feedback"). The whole chapter on
  eval-design rounds must be the guide's own synthesis, labelled as such, or cite nothing.
- **No official page describes an "LLM system design" round** as distinct from general system
  design. Perplexity's questions "cover one or more technical domains relevant to Perplexity",
  but the page names no LLM-specific content.
- Stripe's "bug squash" and "integration" rounds appear only in candidate reports; no Stripe
  page was found.

**behavioral.** *Supported:*
- Databricks publishes its behavioral round (real-life examples of past experience, the same
  core competencies for every candidate), its hiring-manager project round and its
  domain deep dive.
- Mistral has a values conversation, ElevenLabs a founder or Bar Raiser final round,
  Perplexity a non-technical round, and OpenAI and Anthropic ask about motivation.
- Perplexity's experienced-candidate Core Expertise round may require discussing papers,
  systems or open-source work in precise detail.

*Not supported:*
- An official description of a project-presentation or deep-dive round at OpenAI or
  Anthropic. Prep sites claim both ask for one; no primary page says so.
- Any frontier lab's values-round rubric.

## 3. Leads not used

| Lead | Reason |
|---|---|
| Google, `google.com/about/careers/applications/how-we-hire/` | Cached, but a JS shell: only the meta description has text. Not quoted. |
| Meta, `metacareers.com/swe-prep-onsite` | Cached; the page has one paragraph and links its "Full Loop Interview Guide" PDF through a signed `fbcdn.net` URL that expires, so it cannot serve as a ledger URL. Meta's AI-enabled coding round and ML system design round are known only from prep sites and press (CoderPad blog, 404 Media). |
| Amazon, `amazon.jobs/.../applied-scientist-interview-prep` (redirects to `atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist`) | The cache tool stored the gzip-compressed body undecoded, so there is no text to quote. Not staged and not in the manifest. Worth a retry with a decoding fetch: it is the likeliest official source for an applied-scientist loop (ML design, Leadership Principles). |
| Google DeepMind, "Applying for technical roles" (`deepmind.google/discover/blog/applying-for-technical-roles`) | HTTP 404; the old `deepmind.com` URL redirects to another 404. |
| Perplexity, `perplexity.ai/hub/careers/interview-guide` | HTTP 403. The interviewresources portal was used instead. |
| Pragmatic Engineer, "Forward deployed engineers" | JS stub, and paywalled beyond the preview. |
| Palantir "Dev versus Delta" blog post | Not found at a primary URL; only third-party quotes of it. |
| Stripe Bug Squash / Integration rounds | Candidate reports and prep sites only. |
| Scale AI loop and "credos" values round | Prep sites only; the Scale postings found were closed (job-list page). |
| Cursor (Anysphere) two-day onsite | Prep sites, and a Business Insider article syndicated on AOL. Secondary and not opened at the primary press URL. |
| OpenAI and Anthropic FDE loops (take-home, use-case screen, customer brief) | Prep sites only: Exponent/Aced, theforwarddeployed.io, Educative. |
| Anthropic and OpenAI project-presentation rounds | Prep sites (alexeygrigorev field guide, Sundeep Teki) only. |
| Omnea, Eightfold engineering posts | Cached in scratch only, not staged: their content is about AI-assisted coding rounds (`agentic-round`, another cluster), and Omnea's page is a JS stub. |
| Anthropic Applied AI Engineer, Enterprise (France) posting | Used the Startups posting instead (not limited to one country). |
| Mistral GTM-role steps | Used only to scope the role-play claim; GTM loops are out of scope. |
| Dozens of Glassdoor, Blind, 1point3acres, tryexponent, interviewquery, techinterview.org pages | Forum or prep sites; never a source. |

## 4. Scope warnings for writers

- **Anthropic's performance-engineering take-home is one team's** (a team lead's post), not
  Anthropic's process. Keep CORRECTIONS C9 in mind: the careers page and the candidate AI
  guidance still describe the general process.
- **Postings are ephemeral.** Each posting claim says "a posting accessed 2026-12-07 for
  <role>". Do not turn a posting's duties into what "FDEs do" across the industry.
- **First Round Review is secondary**, and it quotes one person's recollection of Palantir
  "in the early days" and "during her time". Say "a former Palantir FDE recruiting lead
  recalls…", never "Palantir's FDE interview is…".
- **Mistral's role play is for GTM and corporate roles.** It is not evidence of engineering
  role-play rounds.
- **Sierra's debugging interview is a pilot**, and its AI level is "still TBD".
- **Applied Intuition's trial** was over 30 onsite interviews with 15 interviewers. Its figures are
  interviewer opinions; the staged claim uses only the qualitative "code elegance and design
  scored lower".
- **Perplexity's Core Expertise substitution** applies to candidates without large-scale
  production experience; for specialized senior roles it is an extra depth round.
- **The Databricks PDF covers back-end, front-end and database SWE and engineering managers,
  not ML or AI roles**, and it was filed April 2025. Say "for back-end software engineers".
- **The GitLab hiring steps are for individual contributors in the ML Engineering job family**,
  as of the access date. There is also an earlier global-recruiter screen.
- **OpenAI's guide is undated and generic.** Cite the access date, and "may include", not
  "includes".
- **Tolan's post is written by one hiring engineer** in the first person; say "a 2026-02-25
  post on Tolan's site".

## 5. Dated names (for `scripts/freshness/dated_names.tsv`)

- **Companies:** Perplexity, OpenAI, Anthropic, Databricks, Mistral AI, Cohere, ElevenLabs,
  GitLab, Sierra, Palantir, Ironclad, First Round (First Round Review), Applied Intuition,
  Cerebras, Tolan (Portola).
- **Products and tools:** CodeSignal, Colab (Google Colab), Google Meet, CoderPad (in Databricks
  excerpts), Claude Developer Platform, Agent OS (Sierra), MCP (as an artifact type in a
  posting), Claude (model family, in Anthropic excerpts), Claude Code (named in the Anthropic
  post, not in staged text).
- **Role titles:** Member of Technical Staff (Perplexity); Forward Deployed Engineer / Forward
  Deployed Software Engineer (FDSE); Applied AI Engineer; agent engineer (Sierra); Bar Raiser
  (ElevenLabs).
- **Models named in cached pages:** Claude Opus 4, Claude Opus 4.5, Claude 3.7 Sonnet, Claude 3
  Opus (Anthropic post); GPT-4o, Claude 3.5 Sonnet, Gemini (Sierra 2024 post). None appears in
  staged claim text.

## 6. `--check` output (verbatim; the command prints one line)

```
$ python3 scripts/research/build_ledger.py docs/research/interview_loops \
    --check docs/research/interview_loops/staging/role_claims.yml \
    --extra-manifest docs/research/interview_loops/staging/role_cache_manifest.yml \
    --content-root src/content
check: 44 claims, 135 evidence entries, 136 anchored links in role_claims.yml
```

Exit status 0. I also ran every row of `scripts/freshness/known_false.tsv` against the staged
claims file: 0 hits.

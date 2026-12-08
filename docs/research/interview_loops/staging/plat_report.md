# Research cluster `plat` — report (Wave 2, AI Interview Loops)

Families: `platform`, `ai-interviewer`, and the platform and legal side of `integrity`. All pages
were fetched and cached on 2026-12-07. 61 claims staged, 40 sources cached (every cached source is
cited by at least one claim). Files: `staging/plat_claims.yml`, `staging/plat_cache_manifest.yml`.

Tiers: **T1** = the vendor's own page or docs, or the official legal text or regulator page;
**T2** = press (TechCrunch), used only for what the article reports and labelled secondary.

## 1. Claims staged

Codility (vendor pages; T1)

- `claim_plat_codility_codex_next_to_claude_code`: Codex CLI next to Claude Code in VS Code since 2026-10-19, open preview; conversations saved. Codility Nov 2026 update (2026-11-04). T1
- `claim_plat_codility_interviewer_shares_terminal`: interviewer shares the live terminal; hidden agent instructions can "slip in a bug". Codility (2026-11-04). T1
- `claim_plat_codility_ai_skills_evidence`: five AI skills in reports, quotes must match the transcript, never change the score; GA since 2026-11-06. Codility (2026-11-04, 2026-12-03). T1
- `claim_plat_codility_ai_skill_levels`: AI-model-rated proficiency levels, apart from the score; open preview, selected accounts. Codility (2026-12-03). T1
- `claim_plat_codility_codex_chatgpt_interviews`: Codex in the ChatGPT app in live interviews, closed preview; interviewers watch each prompt. Codility (2026-12-03). T1
- `claim_plat_codility_agentic_interview_record`: shared VS Code with Claude Code or Codex; every prompt, command and change kept; a human scores against the rubric. Codility agentic-interview page (accessed). T1
- `claim_plat_codility_ai_posture_per_task`: AI on or off per task (Screen) or per session (Interview); prompts saved; signals when AI is off. Codility integrity page (accessed). T1
- `claim_plat_codility_posture_question`: AI off tests unassisted skill, AI on tests directing the tool. Codility Lab article (2026-09-11, updated 2026-12-03). T1
- `claim_plat_codility_integrity_signals`: ID verification, proctoring, behavioral signals, external-agent flag, similarity check. Codility integrity page (accessed). T1
- `claim_plat_codility_no_automatic_rejection`: deterministic risk rating; never rejects automatically; reviewer judges against stated rules. Codility integrity page (accessed). T1
- `claim_plat_codility_hidden_tool_high`: a hidden tool surfaced by the desktop app moves risk to at least High; no automatic rejection. Codility Lab (2026-09-11). T1
- `claim_plat_codility_external_agent_signal`: flags an outside AI agent controlling an assessment, open preview; a person reviews. Codility (2026-12-03). T1
- `claim_plat_codility_proctoring_notice_retention`: records only when proctoring is enabled; candidates told first; 30-day retention. Codility integrity page (accessed). T1
- `claim_plat_codility_candidate_ai_rules`: intro page states AI rules before the timer; prompts saved; the hiring team decides. Codility candidates page (accessed). T1
- `claim_plat_codility_candidate_survey_ai_instructions`: 90% of Codility candidates say AI instructions were clear (Oct 2025 to Apr 2026, 34,532 responses). Codility page (accessed). T1, vendor survey
- `claim_plat_codility_not_ai_interviewer`: Codility says it is not an AI interviewer; no AI makes hiring decisions. Codility AI-info page (accessed). T1

CoderPad (vendor docs; T1)

- `claim_plat_coderpad_ai_assist_interview`: AI Assist on all pads by default, per-pad toggle, prompts saved for playback, private interviewer mode, Claude Code and Codex only on Enterprise. CoderPad docs (accessed). T1
- `claim_plat_coderpad_ai_fluency_environment`: AI Fluency environment for non-coding work; what reviewers look at; rubric in advance. CoderPad docs (updated 2026-07-06). T1
- `claim_plat_coderpad_screen_ai_projects`: Screen AI Assist only on Project questions; prompts saved in the report. CoderPad docs (updated 2026-04-17). T1
- `claim_plat_coderpad_playback_flags`: keystroke playback, paste and left-IDE markers; "does not always equal cheating". CoderPad docs (updated 2026-02-25). T1
- `claim_plat_coderpad_interview_integrity_guidance`: alerts as prompts for clarification, not disqualification; keep AI use inside AI Assist. CoderPad docs (updated 2026-10-16). T1
- `claim_plat_coderpad_multifile_design`: use multi-file projects; CoderPad's view that LLMs do worse across interdependent files. CoderPad docs (updated 2026-10-16). T1
- `claim_plat_coderpad_screen_detection_consequence`: plagiarism and geolocation detection; "Candidate cheated" box removes the exercise's points. CoderPad docs (updated 2026-04-17). T1
- `claim_plat_coderpad_ai_follow_up_question`: AI-generated follow-up asks the candidate to explain their code and validates the answer. CoderPad docs (updated 2026-04-17). T1
- `claim_plat_coderpad_no_photo_id`: no photo ID verification; webcam proctoring with consent on custom plans; not recommended for everyone. CoderPad page (accessed). T1
- `claim_plat_coderpad_candidate_ask_interviewer`: candidates told to ask the interviewer what AI use is acceptable. CoderPad candidate guide (updated 2026-10-16). T1
- `claim_plat_coderpad_qualify_ai_scored_prescreen`: one-way video pre-screen scored by AI; no rejection without recruiter sign-off; flags. CoderPad Qualify page (accessed). T1

HackerRank (vendor pages and knowledge base; T1) and TechCrunch (T2)

- `claim_plat_hackerrank_chakra_what`: agentic AI interviewer; canvas, follow-ups, scores on talk and hands-on work. HackerRank Chakra page (updated December 2026). T1
- `claim_plat_hackerrank_chakra_fairness_claims`: human-AI agreement threshold; third-party bias analyses "in compliance with" NYC LL144 (HackerRank's statement). HackerRank (December 2026). T1
- `claim_plat_hackerrank_chakra_flags`: integrity is following the rules; flags unauthorized apps, external devices, another person. HackerRank (December 2026). T1
- `claim_plat_techcrunch_chakra_ga`: Chakra GA after about six months in beta; HackerRank says more than 500,000 interviews in testing. TechCrunch (2026-10-05). T2
- `claim_plat_techcrunch_chakra_ceo_claims`: the CEO says one interview replaces three rounds, Chakra scores but does not decide, and flags were 70 to 80% lower. TechCrunch (2026-10-05). T2
- `claim_plat_hackerrank_guarded_unguarded`: guarded assistant in take-homes, unguarded in interviews; complete chat transcript. HackerRank KB (accessed). T1
- `claim_plat_hackerrank_ai_evaluation_features`: Advanced evaluation of how the candidate worked with AI; Scorecard Assist. HackerRank KB (accessed). T1
- `claim_plat_hackerrank_proctor_mode`: consent to prohibited-action rules; webcam, screen and monitor checks; flags; copy-paste off; report and replay. HackerRank KB (accessed). T1
- `claim_plat_hackerrank_identity_match`: Screen-to-Interview identity match. HackerRank KB (accessed). T1

Karat (vendor pages; T1)

- `claim_plat_karat_nextgen_launch`: NextGen, human-led, AI-enabled, multi-file projects with an AI assistant. Karat press release (2025-12-10). T1
- `claim_plat_karat_report_prohibit_ai`: "almost two-thirds of companies still prohibit AI use in interviews" (Karat's report; population not stated). Karat (2025-12-10). T1, vendor survey
- `claim_plat_karat_candidate_rules`: live 1:1, on camera, AI assistant expected, no outside tools or AI, about 50 minutes, employer decides. Karat candidate guide (updated 2026-05-27). T1
- `claim_plat_karat_nextgen_skills`: "directs, evaluates, and refines AI-generated code"; external AI prohibited. Karat NextGen page (accessed). T1
- `claim_plat_karat_content_and_evidence`: problems became AI-solvable before launch and were rebuilt; skill scores, write-ups, timestamped markers. Karat post (undated; accessed). T1
- `claim_plat_karat_model_switch_and_weighting`: ChatGPT replaced by Claude within months; one partner weighted AI proficiency more; agentic evaluation rolling out. Karat post (undated; accessed). T1

CodeSignal, HireVue, Mercor, micro1 (vendor pages; T1)

- `claim_plat_codesignal_ai_assisted_modes`: Cosmo Full Co-Pilot or Guided Support; full transcript and replay. CodeSignal post (accessed). T1
- `claim_plat_codesignal_ai_interviewer`: AI agent runs a 15-minute structured interview, probes thin answers, humans decide. CodeSignal page (accessed). T1
- `claim_plat_codesignal_identity_proctoring`: government photo ID matched on camera; recorded proctoring with human review. CodeSignal page (accessed). T1
- `claim_plat_hirevue_ai_interviewer`: AI agents ask and probe, AI scores against criteria, recruiters decide; opt-out, consent, non-AI pathways. HireVue page (accessed). T1
- `claim_plat_mercor_ai_interview`: AI interviewer, transcript, about 20 minutes, three retakes visible to hiring managers, no LLM-written answers. Mercor docs (accessed). T1
- `claim_plat_micro1_zara`: every micro1 candidate interviews with the AI recruiter Zara; real-time certification result. micro1 guide (accessed). T1

Law and regulators (official texts; T1)

- `claim_plat_illinois_video_interview_consent`: notice, explanation and consent before AI analysis of recorded video interviews; Illinois-based positions. 820 ILCS 42/5 (effective 2020-01-01). T1
- `claim_plat_illinois_video_sharing_deletion`: limited sharing; deletion within 30 days on request. 820 ILCS 42/10, 42/15. T1
- `claim_plat_illinois_video_demographics`: race and ethnicity reporting when relying solely on AI to pick in-person interviewees. 820 ILCS 42/20 (effective 2022-01-01). T1
- `claim_plat_illinois_ihra_ai_notice`: discriminatory AI use or zip-code proxies are civil rights violations; notice to the employee is required. 775 ILCS 5/2-102(L) (effective 2026-01-01). T1
- `claim_plat_nyc_ll144_rule`: AEDT use only after a bias audit within one year, public audit information and notices; enforced since 2023-07-05. NYC DCWP page. T1
- `claim_plat_nyc_ll144_aedt_scope`: AEDT definition; screening counts; "in the city". DCWP FAQ (2023-06-29). T1
- `claim_plat_nyc_ll144_notice`: notice to NYC residents 10 business days before use, with accommodation instructions. DCWP FAQ (2023-06-29). T1
- `claim_plat_nyc_ll144_bias_audit`: independent auditor, impact ratios, no required action on results, public summary, the employer (not the vendor) is responsible. DCWP FAQ (2023-06-29). T1
- `claim_plat_eu_annex3_recruitment`: recruitment and selection AI is high-risk (Annex III 4(a)). EU AI Act Service Desk (accessed). T1
- `claim_plat_eu_high_risk_dates`: as amended by the Digital Omnibus, the Annex III high-risk chapter applies from 2027-12-02; Chapters I and II have applied since 2025-02-02. EU AI Act Art. 113, Service Desk text (consolidated version of 2026-07-27). T1
- `claim_plat_eu_deployer_inform`: employers inform workers' representatives and affected workers; deployers inform the persons subject to the system. EU AI Act Art. 26(7), 26(11). T1
- `claim_plat_eu_emotion_recognition_ban`: emotion inference in workplace and education prohibited, except for medical or safety reasons. EU AI Act Art. 5(1)(f). T1
- `claim_plat_eu_right_to_explanation`: right to an explanation of an Annex III system's role in a decision. EU AI Act Art. 86(1). T1

## 2. Per family: what the evidence supports, and what it does not

**`platform`.** The evidence supports, for each named platform and as that platform's own
description:
- An AI-assisted environment exists, the hiring team switches it on or off, and the full AI
  transcript or replay goes to reviewers (Codility, CoderPad, HackerRank, CodeSignal, Karat).
- Real coding agents now run inside some interviews: Claude Code and Codex in Codility; Claude Code
  and Codex in CoderPad, on Enterprise plans only; agent, plan and ask modes in HackerRank.
- Codility, HackerRank and Karat name what they measure. Codility names five AI skills; HackerRank
  names judgment, critical thinking and "AI fluency"; Karat names "directs, evaluates, and refines
  AI-generated code".
- Platforms separate AI-skill evidence from the score. Codility says AI skills "never change the
  score"; Codility, Karat and CodeSignal say a human scores or decides.

It does **not** support:
- How many employers use these modes, or which companies do. No platform page gives adoption
  counts. Codility's 90% and Karat's "two-thirds prohibit" are vendor-survey figures with narrow or
  unstated populations.
- That any AI-skill score predicts job performance. No validation study was cached.
- How CoderPad's AI Fluency applies to engineers: it is documented for non-coding roles.
- Anything about Karat's agentic evaluation beyond "rolling out".

**`ai-interviewer`.** The evidence supports what each vendor says its AI interviewer does:
- HackerRank Chakra runs a hands-on canvas with follow-ups.
- CodeSignal's runs a structured interview of about 15 minutes that probes thin answers.
- HireVue's probes and scores against role criteria.
- CoderPad Qualify is an AI-scored one-way video pre-screen.
- Mercor and micro1 run AI interviews of their own talent pools.
- Each vendor says humans make the decision, except micro1, whose guide gives a "real-time result"
  against its certification criteria.

On the legal side, the evidence supports:
- the Illinois video-interview notice, consent, sharing, deletion and reporting rules;
- the Illinois Human Rights Act's AI notice and anti-discrimination rule (effective 2026-01-01);
- NYC Local Law 144's audit and notice rules as DCWP's FAQ states them;
- the EU AI Act's high-risk listing of recruitment AI, the deployer duties to inform, the
  emotion-inference ban, the right to explanation, and the amended dates.

It does **not** support:
- Any statistic on how many employers use AI interviewers, or on candidates' acceptance of them.
  HackerRank's 4.8 rating and HireVue's "78% prefer" were not staged as facts.
- That any vendor's bias audit exists or what it found. HackerRank only states compliance.
- What candidates are told in practice. Only HireVue's feature list (consent options, AI opt-out)
  and the statutes speak to it.
- Statutory penalty amounts (not cached).
- Colorado, California, Maryland or other jurisdictions (not researched).
- Whether the EU emotion-recognition ban reaches recruitment interviews.

**`integrity` (platform and legal side).** The evidence supports what each platform says it checks:
- identity (Codility's photo ID, CodeSignal's government ID, HackerRank's Screen-to-Interview image
  match; CoderPad says it does not use photo ID);
- proctoring (webcam, screen and monitors in HackerRank's Proctor Mode; Codility; CodeSignal's
  recorded sessions);
- behavioral signals (paste, tab and IDE exits, typing patterns);
- similarity and plagiarism;
- an external-agent flag (Codility, open preview).

It also supports the stated consequences:
- Codility never rejects automatically; a hidden tool raises the risk level to at least High; a
  reviewer decides against the stated rules.
- CoderPad: marking "Candidate cheated" removes the exercise's points; alerts are prompts for
  clarification, not disqualification.
- CoderPad Qualify: no rejection without a recruiter's sign-off.
- Karat: outside tools and AI are not permitted.
- Mercor: no LLM-written answers.

It does **not** support:
- Any detection accuracy, false-positive rate, or count of candidates flagged or rejected. The only
  number is the HackerRank CEO's "70% to 80% lower" flags, via TechCrunch.
- What happens to a candidate after a flag at a given employer. That is the employer's policy, not
  the platform's.

## 3. Leads not used

- **Codility seed "2026-11-04 announcement".** Found: the November 2026 product update, dated
  2026-11-04, and used it.
- **`https://app.codility.com/candidate-faq/`.** A JavaScript application with no text, a stub
  without text. Used `https://www.codility.com/candidates/` instead.
- **Codility pages superseded by permalinks or fuller pages.** The `/lab/product-updates/` index
  (its content changes monthly) and the landing pages `/ai-technical-assessment/`,
  `/1p/codility-technical-assessments-with-full-ai-control/` and `/ai-native-tasks/` were cached
  in scratch and not used.
- **Karat seed "2026-01-07".** No Karat page or announcement dated 2026-01-07 was found. The NextGen
  launch is a press release dated 2025-12-10. Unresolved.
- **Karat candidate FAQ, HTML page.** HTTP 403. Used the Zendesk Help Center API JSON of the same
  article (`/api/v2/help_center/en-us/articles/40486716461079.json`), which is Karat's own text.
- **HackerRank's own Chakra launch announcement.** None found. The launch is grounded only on
  TechCrunch, which is secondary. Product Hunt, Dealroom, NewsBytes and aiweekly are aggregators
  and were not used.
- **HackerRank `/features/hiring/ai-add-on`.** Duplicates the knowledge-base article; not used.
- **CoderPad `/ai-fluency/` and `/features/ai-fluency/`.** Marketing pages; the documentation page
  was used instead.
- **HireVue explainability statement.** The web page is thin and links to a PDF. The short-form PDF
  (2026-01 upload) extracts with two columns interleaved, so it gives no clean excerpt, and it
  carries "COPYRIGHT 2022". Not used.
- **micro1 knowledge base `kb.micro1.ai/kb/interviews/what-is-proctoring`.** DNS failure from this
  machine; uncached. `micro1.ai/ai-interviewer` redirects to the homepage.
- **Mercor `/how-to/prepare-for-ai-interview`.** Returned the same bytes as the support page; not
  used separately.
- **NYC Local Law 144 statute text and penalties.** Legistar timed out, and the American Legal
  Publishing code library returned a Cloudflare challenge. The final rule at
  `rules.cityofnewyork.us` is cached in scratch but shows mostly public comments. Penalties are
  uncached.
- **Illinois DCEO 2024 AI video report.** Per a search snippet only, it says no demographic data was
  reported. Not opened; a lead for the integrator.
- **EU AI Act.** EUR-Lex was not tried; the Commission's AI Act Service Desk was used. The
  Commission's guidelines on prohibited practices, which may settle whether recruitment counts as
  "workplace" for the emotion ban, were not cached.
- **Other jurisdictions.** The Colorado AI Act, California Civil Rights Council rules on automated
  decision systems and Maryland's facial-recognition interview law were not researched.
- **Out of scope.** Prep and "how to pass or cheat" sites (linkjob, vervecopilot, finalroundai,
  aitrainer, a dev.to "stealth setup" post) were excluded as prep sites and evasion material.
  Glassdoor, Blind and LinkedIn posts are T3 and were excluded. CDT's critique of HireVue and a
  CIO op-ed are secondary and were not used.

## 4. Scope warnings a writer must keep

- **Vendor claims are the vendor's.** Every platform claim describes the vendor's own product, as of
  its page date. Write "Codility says…", never "platforms now…".
- **Preview and plan tiers.**
  - Codility's AI skill levels: open preview, selected accounts.
  - Codex in the ChatGPT app: closed preview.
  - External-agent flag: open preview.
  - Codex next to Claude Code: open preview.
  - CoderPad's Claude Code and Codex: Enterprise plans only.
  - CoderPad webcam proctoring: custom plans.
- **CoderPad AI Fluency** is documented for **non-coding** roles.
- **Narrow or unstated survey populations.**
  - Codility's 90%: Codility candidates on Codility assessments, Oct 2025 to Apr 2026, 34,532
    responses to that question.
  - Karat's "almost two-thirds of companies still prohibit AI use in interviews": the release does
    not state the population.
- **HackerRank figures are claims.** The 500,000+ interviews and the 70 to 80% fewer flags are
  company or CEO claims reported by TechCrunch, which is secondary. The 70 to 80% figure varies by
  geography and seniority.
- **LL144 binds employers, not vendors.** HackerRank's "in compliance with the NYC Bias audit law"
  is HackerRank's statement. DCWP's FAQ says the employer or employment agency, not the vendor, is
  responsible for the audit.
- **Mercor and micro1** run AI interviews of the pools they hire for AI-training work. They are not
  examples of employers' engineering loops.
- **Illinois AI Video Interview Act.** It covers recorded video interviews analysed by AI, for
  positions based in Illinois. Demographic reporting applies only when an employer relies solely on
  AI to choose who gets an in-person interview.
- **Illinois Human Rights Act 2-102(L).**
  - The text says "employee"; the Act's definitions, which were not cached, set who that covers.
  - The section leaves the circumstances, timing and means of notice to Department rules.
  - The compiled section also lists P.A. 104-793, effective 2027-01-01, whose change was not
    reviewed.
- **NYC Local Law 144.**
  - Notice is owed to NYC residents.
  - "In the city" turns on job location, as the FAQ defines it.
  - The FAQ is dated 2023-06-29 and the enforcement date is 2023-07-05.
  - A tool must "substantially assist or replace" discretionary decision-making to be an AEDT.
- **EU AI Act.**
  - As of December 2026, the Article 26 deployer duties for Annex III recruitment systems **do not
    yet apply**. Under the Digital Omnibus amendment they apply from 2027-12-02.
  - The Article 5 bans apply since 2025-02-02.
  - The Service Desk text is the Commission's display of the consolidated version as at
    2026-07-27; the Official Journal is the authority.
  - Do not write that the emotion ban covers interviews; the quoted text says "workplace".
- **Codility's "slip in a bug" feature** is an interviewer-side tool Codility describes. It is not
  evidence that any company uses it.

## 5. Dated names

Names the staged claim texts use:
- **Already covered by `dated_names.tsv`:**
  - Codility, CoderPad, HackerRank and Karat (row `hiring-platforms`).
  - OpenAI (row `openai`; once, in "OpenAI's Codex CLI").
  - Claude and Claude Code (row `claude`) and ChatGPT (row `gpt`).
  - Codex (row `coding-products`).
- **Not named in claim texts:** Anthropic, and the testers Snowflake, Snorkel and Capgemini, which
  appear only in the cached TechCrunch page.

**New, proposed rows:**
- Companies: `CodeSignal`, `HireVue` (the vendor writes "Hirevue"; match both), `Mercor`,
  `micro1`.
- Products:
  - `Chakra` (HackerRank)
  - `Cosmo` (CodeSignal)
  - `Zara` (micro1)
  - `NextGen` (as "Karat NextGen"; a bare `NextGen` may false-match)
  - `Proctor Mode` (HackerRank)
  - `Skills Intelligence` (Codility)
  - `Qualify` (as "CoderPad Qualify"; a bare "Qualify" is a common verb)
  - `AI Assist` (CoderPad)
- Press: `TechCrunch`, for the `press-secondary` row.
- **Do not add:** "AI fluency". It is a durable phrase as well as CoderPad's environment name.
- **Laws:** Local Law 144, the Artificial Intelligence Video Interview Act, the Illinois Human
  Rights Act section 2-102(L), the EU AI Act and its Digital Omnibus amendment. These are not
  company or model names, but they are perishable (amended dates, pending rules). The integrator may
  want a `law` kind, or to keep them inside `<DatedCallout reminder="source">`.

## 6. `--check` output (verbatim, last 5 lines)

```
Check: 61 claims, 247 evidence entries, 260 anchored links in plat_claims.yml
```

Command: `python3 scripts/research/build_ledger.py docs/research/interview_loops --check
docs/research/interview_loops/staging/plat_claims.yml --extra-manifest
docs/research/interview_loops/staging/plat_cache_manifest.yml --content-root src/content` (exit 0;
the command prints one line).

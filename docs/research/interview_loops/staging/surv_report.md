# Research cluster `surv` — report (Wave 2, AI Interview Loops)

Family: `survey` (published numbers on how technical hiring and interviewing are changing with AI).
All pages fetched 2026-12-07. 38 claims staged in `staging/surv_claims.yml`; 22 sources cached in
`staging/surv_cache_manifest.yml`, every one cited by at least one claim. Five captures are flagged
`stub` (interviewing.io, Blind, PR Wire, Indeed Hiring Lab, Dice); each was read and its article
text is present in the capture, and every excerpt from them anchors.

## 1. Claims staged

Tier: T1 = the publisher's own page or report; T2 = press or a wire copy (labelled in the claim).

| id | claim, in a few words | source, date | tier |
|---|---|---|---|
| claim_surv_karat_ai_prohibited | 62% of orgs / leaders don't allow AI in interviews (400 leaders, US/India/China) | Karat post 2026-01-07 + 2025-2026 report PDF | T1 |
| claim_surv_karat_leaders_estimate_ai_use | leaders *estimate* over half of candidates use AI despite instructions | Karat, same | T1 |
| claim_surv_karat_harder_to_assess | 71% of leaders say AI makes technical skills harder to assess | Karat post 2026-01-07 | T1 |
| claim_surv_karat_us_cohorts | US orgs: 33% live + AI allowed, 45% live + AI prohibited, 22% code tests/take-homes with no human | Karat 2025 highlights PDF + report PDF | T1 |
| claim_surv_karat_china_take_home | China ~2x likelier to allow AI in live interviews; Karat argues take-home signal degrades fastest | Karat post 2026-01-07 | T1 |
| claim_surv_karat_cheating_detection | Karat says its cheating detection rate rose five-fold in two years | Karat post 2026-01-21 | T1 (vendor, no method) |
| claim_surv_coderpad_ai_allowed | 34% ban AI / 29% allow with constraints / 17% broadly / 20% case by case | CoderPad State of Tech Hiring 2026 (page modified 2026-02-12) | T1 |
| claim_surv_coderpad_cheating_concern | top cheating concern: agent-generated solutions 52%, identity fraud 20% | CoderPad 2026 | T1 |
| claim_surv_coderpad_ai_signals | if AI allowed, signals of skill: catches & fixes AI mistakes 66%, explains trade-offs 56% | CoderPad 2026 | T1 |
| claim_surv_coderpad_formats | formats that best reflect the job, developers vs recruiters: take-home 33% vs 12%, live coding 43% vs 60% | CoderPad 2026 | T1 |
| claim_surv_coderpad_exercise_types | what tests include: algorithmic 43%, real-world scenario 38%, system design 38%, pair programming 30% | CoderPad 2026 | T1 |
| claim_surv_coderpad_ai_roles | AI roles hired for: AI platform eng 40%, LLM apps eng 22%, evaluation eng 7%; hardest to fill AI/ML specialist 26% | CoderPad 2026 | T1 |
| claim_surv_greenhouse_us_63_sample | 63% of US job seekers have had an AI interview; n = 2,950 in 5 countries, 1,200 US | Greenhouse blog + release 2026-05-01 | T1 |
| claim_surv_greenhouse_withdrawn | 38% of US candidates withdrew because of an AI interview; +12% would | Greenhouse 2026 candidate report | T1 |
| claim_surv_greenhouse_disclosure | 70% not clearly told beforehand; 1 in 5 found out at the start; 46% want a human option | Greenhouse 2026 candidate report | T1 |
| claim_surv_greenhouse_employers_ai_interviews | 52% of US employers use AI interviews; 73% use or plan to within a year (n=568 US) | Greenhouse release 2026-11-19 | T1 |
| claim_surv_greenhouse_added_human_interview | 90% think they turned away real candidates; of the 86% who changed process, 57% added a human interview | Greenhouse release 2026-11-19 | T1 |
| claim_surv_greenhouse_candidates_refuse_ai_interview | only 7% of US job seekers would refuse an AI interview outright | Greenhouse release 2026-11-19 (citing its candidate report) | T1 |
| claim_surv_greenhouse_2025_in_person | 39% of US hiring managers doing more in-person interviews to verify authenticity | Greenhouse release 2025-11-19 | T1 |
| claim_surv_greenhouse_2025_ai_led_and_use | 54% of US job seekers had an AI-led interview; 74% use AI; 65% of HMs caught deceptive AI use | Greenhouse release 2025-11-19 | T1 |
| claim_surv_iio_algorithmic_stay | 0 of 52 FAANG respondents moved away from algorithmic questions; 58% adjusted them | interviewing.io post 2025-09-18 | T1 (own survey) |
| claim_surv_iio_cheating | ~1/3 of FAANG interviewers caught cheating; 81% suspect AI cheating; 11% have detection software | interviewing.io 2025-09-18 | T1 |
| claim_surv_iio_in_person_prediction | 50% FAANG vs 29% FAANG-adjacent interviewers *predict* a return to in-person | interviewing.io 2025-09-18 | T1 |
| claim_surv_iio_startups | 67% of startup respondents say AI changed their process (AI-assisted onsite round; take-homes dropped) | interviewing.io 2025-09-18 | T1 |
| claim_surv_checkr_virtual_trust | 60% say AI made virtual interviews harder to trust; 67% suspected AI misrepresentation | Checkr Hiring Hoax 2026, 2026-10-15 | T1 |
| claim_surv_checkr_proxy_identity | 67% encountered interview proxies (34% confirmed); 40% interviewed a fake identity | Checkr 2026-10-15 | T1 |
| claim_surv_checkr_checks | ID checks used by 61%; real-time video interviews 55% → 42% | Checkr 2026-10-15 | T1 |
| claim_surv_fabric_flag_rate | vendor's detector flagged 38.5% of 19,368 AI interviews; technical 48% vs sales 12% | Fabric post 2026-01-14 | T1 (vendor's own detector) |
| claim_surv_blind_secret_ai_use | 20% (503/2,510) have "secretly used AI tools during interviews"; 55% call it the new norm | Blind post 2025-04-30 | T1 (own survey) |
| claim_surv_gartner_candidates_ai_use | 39% of 3,290 candidates (4Q24) used AI in applications; 29% of those for assessment answers | Gartner release via PR Wire, 2025-08-01 | T2 (wire copy) |
| claim_surv_gartner_fraud_in_person | 6% admit interview fraud (2Q25, n=3,000); 62% likelier to apply if in-person required; 2028 prediction | Gartner release via PR Wire, 2025-08-01 | T2 (wire copy) |
| claim_surv_so_daily_ai | 73% of AI coding-assistant users use them daily (30,000+ respondents) | Stack Overflow 2026 survey, 2026-10-06 | T1 |
| claim_surv_fortune_lightcast_fde | FDE postings +1000% Jan–Aug 2026 YoY (Lightcast data); median advertised pay >$188k vs ~$145k | Fortune 2026-09-03 | T2 (press) |
| claim_surv_lightcast_ai_skills_postings | 2.5% of US postings mention AI skills (+55% YoY); agentic-AI skills 0.06% → 0.23% | Lightcast post 2026-04-13 | T1 |
| claim_surv_indeed_swe_rebound | 71% of the SWE-postings rise from senior roles, 37% from AI-titled jobs; still ~27.5% below pre-pandemic | Indeed Hiring Lab 2026-07-08 | T1 |
| claim_surv_linkedin_jobs_on_the_rise | AI engineer is #1 on LinkedIn's US Jobs on the Rise 2026 | LinkedIn 2026-01-07 | T1 |
| claim_surv_linkedin_ai_engineer_hires | AI Engineers' share of hires 14x 2019, 10x 2022 | LinkedIn Economic Graph, Feb 2026 | T1 |
| claim_surv_dice_aiml_postings | AI/ML postings +72% YoY, 8x overall tech growth (Nov 2026) | Dice tech job report, data pulled 2026-12-03 | T1 |

## 2. Per family: what the evidence supports, and what it does not

**Employers allowing or banning AI in interviews.** Supported: two vendor surveys with different
populations and different wording. Karat: 400 engineering leaders (US/India/China), "62% of leaders
don't allow candidates to use AI in interviews". CoderPad: recruiters and hiring leaders in a ~650
global sample, "is AI allowed during your interviews and assessments?" — 34% no, 46% yes (with
constraints or broadly), 20% case by case. **Not supported:** a single industry-wide share; a US-only
figure (Karat's 62% is the three-country total); a trend over time (no earlier comparable wave was
found). Do not average the two surveys or present one as "the industry".

**How many candidates use AI.** Supported: four different measures — Karat leaders' *estimate*
(over half, despite instructions); Blind's self-report (20% "secretly used AI tools during interviews",
Blind's own platform, April 2025); Gartner's candidate survey (39% used AI *in the application
process*, 4Q24, wire copy); Greenhouse 2025 (74% of US job seekers "personally using AI", not
interview-specific). Stack Overflow 2026 measures AI use at work, not in interviews. **Not
supported:** any measured rate of AI use *in technical interviews* by candidates; any software-
engineer-only candidate figure. Fabric's 38.5% is a vendor detector's flag rate, not a usage rate.

**AI-conducted interviews.** Supported: Greenhouse only, both sides — 63% of US job seekers
(n=1,200, release 2026-05-01) and 54% half a year earlier (2025-11-19); 52% of US employers use them,
73% use or plan to (n=568, 2026-11-19); 38% of US candidates withdrew from a process over one; 70%
were not clearly told beforehand. **Not supported:** any independent (non-Greenhouse) adoption
figure; any figure specific to technical or engineering roles — all Greenhouse numbers are all-role
job seekers and employers. Greenhouse sells AI interviews (its releases promote "Voice AI").

**Take-homes.** Supported: Karat's US cohort split (22% rely on code tests and take-homes with no
human interviewer); CoderPad's view question (33% of developers vs 12% of recruiters say take-homes
best reflect the job); interviewing.io startup respondents listing "getting rid of take-home
assignments"; Karat's *argument* that take-home signal degrades fastest. **Not supported:** how many
employers use take-homes in 2026, whether take-home use is falling, or how many pair them with a
follow-up defense round. No survey found measures the "AI-allowed take-home plus defense" format.

**Cheating concerns and integrity checks.** Supported: CoderPad (agent-generated solutions the top
concern, 52%); interviewing.io (81% of FAANG interviewers suspect AI cheating; 11% have detection
software); Checkr (60% find virtual interviews harder to trust; 67% met proxy fraud; ID checks 61%);
Greenhouse 2025 (65% of US hiring managers caught deceptive AI use); Gartner (6% of candidates admit
interview fraud); Karat's own five-fold detection-rate rise (no method given). **Not supported:** a
measured cheating rate across the industry; anything on what detection catches or misses (left out
by design).

**In-person rounds.** Supported: Greenhouse 2025 (39% of US hiring managers doing *more* in-person
interviews); Greenhouse 2026 employers (57% of process-changers *added a human interview* — not
necessarily in person); interviewing.io (interviewers' *predictions*); Checkr (real-time video
interview use 55% → 42%, which Checkr *reads* as a shift to in-person); Gartner (62% of candidates
likelier to apply where in-person interviews are required). **Not supported:** how many employers
*require* an in-person round. The Gartner "72%" stays out (C16).

**Hiring demand for AI roles.** Supported: LinkedIn (AI engineer #1 on Jobs on the Rise 2026; AI
Engineer share of hires 14x 2019); Lightcast's own AI Index post (2.5% of US postings mention AI
skills); Indeed Hiring Lab (SWE posting rebound concentrated in senior and AI-titled roles); Dice's
monthly report (AI/ML postings +72% YoY, Nov 2026); CoderPad (AI roles hired for); Fortune on
Lightcast FDE data (secondary). **Not supported:** a Lightcast primary page for the FDE figures
(see leads); interview-loop length or format by role from any survey.

## 3. Leads not used

| lead | reason |
|---|---|
| Lightcast's own release behind Fortune 2026-09-03 (FDE +1000%) | no primary page: Lightcast's press room lists no AI-jobs release between July and December 2026; Fortune says the data was shared by Dice's president. Fortune staged as secondary. |
| CNBC (Oct 2026) "7,300 U.S. FDE postings", Lightcast | secondary only, not opened |
| Gartner newsroom page (gartner.com, 2025-07-31) | HTTP 403 to the fetcher; the release text was cached from PR Wire's reproduction instead (labelled T2) |
| Gartner "72% of recruiting leaders require in-person rounds" | do not cite (C16); appears on the Checkr page next to the staged sentence |
| Karat Business Wire release (2025-12-10) | fetch timed out twice; uncached |
| Karat 2026-2027 AI Workforce Transformation Report | landing page only ("early preview"); sample given as 150 leaders on Karat's page and as 157 in a search summary of press coverage (not opened); no interview figures found |
| Karat "only 30% / 25%" (full report) vs "33% / 27%" (highlights) on updating assessments and training interviewers | contradicted between Karat's own two documents; not staged |
| Karat blog 2025-12-17 "60%+ of companies still prohibit AI" | rounding of the staged 62%; redundant |
| Resume Genius "AI impact on hiring 2026" (18% conduct AI-assisted video interviews; 46% saw AI-answered interview questions) | sample stated as 1,500 in the text and 1,000 in the methodology on the same page; career-advice site (T3) |
| interviewing.io 2024 ChatGPT cheating experiment (pass rates 73/67/25%, no interviewer suspected cheating) | out of scope: a "what slips through" result (brief, Integrity); also 2024 and n=32 |
| Fabric figures on cheating tools, overlays and pass-through ("61% of cheaters would advance") | out of scope: evasion and "what slips through" |
| Checkr "only 29% verify identity at application; 49% after a live interview" | framed by Checkr as why fraud "slips through"; left out under the integrity rule |
| HR Dive "candidates' AI usage obscuring viability" (2026) | 403; secondary |
| HackerRank Developer Skills Report | 2025 edition only (2025-03-27); no 2026 edition found; not opened |
| HackerRank blog 2026-06-10 (Orchestrate hackathon) | a platform description, not a survey; belongs to `plat` |
| Interview Query "AI in technical interviews 2026 data" (AI mentions in interview reports 1.6% → 7.2%) | prep site (T3), may not carry a claim alone |
| Pragmatic Engineer coverage of the interviewing.io survey | secondary of a staged primary |
| Dice Trust Gap 2025 (212 US tech pros) and Tech Sentiment 2026 | not opened; 2025 sample small |
| Novoresume (22.4% used AI live in a video interview) | career site (T3), not opened |
| Stack Overflow survey methodology page | not cached; the claim gives only the results post's own description (30,000+, seven weeks) |

## 4. Scope warnings a writer must keep

- **Greenhouse dates.** The candidate report's news release is dated **2026-05-01**. The blog page
  is dated **2026-04-29**: its visible posted date reads "April 29, 2026" and its metadata gives
  `"datePublished": "Apr 29, 2026"` (modified Nov 11, 2026); the "November 12, 2026" in the page
  source sits in a hidden element. A callout uses the date of the page it links. The 63% is **US**
  job seekers, n=1,200 (C12). (Corrected 2026-12-07 at the Wave 2 review; this note first said
  2026-04-29 appeared on no cached page.)
- **Greenhouse trend mismatch.** The May 2026 release says 63% is "up 13 percentage points from six
  months ago", but Greenhouse's own Nov 2025 release gives 54% for US job seekers (9 points). Do not
  state a growth figure.
- **Greenhouse 38% vs 7%.** "38% have withdrawn because of an AI interview" (candidate report, May
  2026) and "only 7% would refuse an AI interview outright" (Future of Hiring candidate report, cited
  Nov 2026) are different reports with different wording; do not set them against each other as one
  survey.
- **Greenhouse employer fieldwork** is "September 24 to October 12" with no year in the release; the
  release is dated 2026-11-19. All Greenhouse figures are all-role, not engineering.
- **Karat**: three countries (US, India, China), 400 leaders, 300 of them SVPs/CXOs; the report gives
  no fieldwork dates. "Over half of candidates" is the leaders' *estimate*. The cohort split
  (33/45/22) is **US** organizations only. The PDF text is column-interleaved; the highlights PDF
  has cleaner fragments.
- **CoderPad**: ~650 participants globally, developers and recruiters together; the size of the
  recruiter/hiring-leader subsample behind the 34/29/17/20 split is not given. Recruiter profile
  includes 43% "Other / Not Specified". CoderPad sells assessment and interview tooling.
- **interviewing.io**: 67 responses from its own interviewer roster and some users; 52 from FAANG;
  "a few" startups (count not given) — the 67% startup figure rests on a handful of people. The
  in-person numbers are predictions. Published 2025-09-18, over a year old.
- **Checkr**: 3,000 US managers involved in hiring, all industries, online panel, September 11–16,
  2026. The "real-time video interviews 55% → 42%" is a share of organizations using that tool; the
  "shift toward in-person rounds" is Checkr's reading. The next sentence on the same page cites the
  Gartner 72%: do not carry it over.
- **Fabric**: a vendor's own detector on its own platform's AI interviews; "flagged" is not
  "confirmed". Do not present 38.5% as a cheating rate for the industry.
- **Blind**: verified users of Blind's own app, self-selected, April 2025; 20% is of the 2,510 who
  answered that question, not of the 3,617 surveyed. Blind's headline says "U.S. professionals".
- **Gartner**: a wire reproduction (PR Wire, Australia) of Gartner's release; the 39% is about the
  *application* process (4Q24), not interviews; "one in four profiles fake by 2028" is a prediction.
  Candidate population and country are not stated.
- **Stack Overflow**: self-selected respondents; the figure is about AI use at work, not hiring.
- **Fortune**: secondary; the FDE growth is from a small 2025 base (no absolute counts in the
  article). The salary figures are advertised medians, and prices/pay go only in a dated callout.
- **Indeed**: postings on Indeed in the US, May 2025–May 2026; senior and AI-titled shares overlap,
  so they do not add. The 27.5% gap is as of June 2026.
- **Dice**: the URL is a monthly report that is overwritten each month; the cached capture is the
  November 2026 edition (data pulled 2026-12-03). Re-fetching will return a different month.
- **LinkedIn Jobs on the Rise**: ranks growth in jobs *started by LinkedIn members* (2023-01-01 to
  2025-07-31), not postings; the "#1" is in the page's image label ("1. AI Engineers"), which is the
  excerpt.

## 5. Dated names used by these claims

Companies and publishers: Karat, CoderPad, Greenhouse, interviewing.io, Checkr, Fabric, Blind,
Gartner, PR Wire, Stack Overflow, Fortune, Lightcast, Dice, Indeed (Indeed Hiring Lab), LinkedIn
(LinkedIn Economic Graph), Stanford (Stanford AI Index), FAANG (as a group label).
Products and frameworks: LangChain, PyTorch (in the LinkedIn skills claim).
Report titles: AI Workforce Transformation Report; State of Tech Hiring; Candidate AI Interview
Report; Future of Hiring Employer Report; Future of Hiring Candidate Report; AI in Hiring Report;
Hiring Hoax; Jobs on the Rise; Developer Survey.
No model names are used.

## 6. Check output (verbatim)

```
$ python3 scripts/research/build_ledger.py docs/research/interview_loops --check docs/research/interview_loops/staging/surv_claims.yml --extra-manifest docs/research/interview_loops/staging/surv_cache_manifest.yml --content-root src/content
check: 38 claims, 146 evidence entries, 146 anchored links in surv_claims.yml
```

Exit status 0. The command prints one line; that line is the whole output.

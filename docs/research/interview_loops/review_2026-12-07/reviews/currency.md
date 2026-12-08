# Wave 2 acceptance gate: currency

On 2026-12-07 I opened the live primary page behind every consequential callout in the 13 chapters and
compared it with what the callout says. That covered company AI rules (Anthropic, Meta, OpenAI, Google,
Perplexity, Datadog, Sonar, Red Hat, New Relic, GitLab, Mercury, Wayfair, Microsoft), platform features
(Codility, CoderPad, HackerRank, CodeSignal, HireVue, Karat, Mercor, micro1), the Greenhouse survey
pages, the four job postings, and every legal text in Chapter 6. For the laws I read the official text
itself: the EU AI Act Service Desk (Articles 5, 26, 50, 86, 111, 113 and Annex III, consolidated as at
2026-07-27), the Commission's prohibited-practices guidelines, GDPR on EUR-Lex, the live ILCS pages,
the text of P.A. 104-793, NYC DCWP's AEDT and rules pages, the signed text of Colorado SB 26-189 and the
Colorado AG's page, the CPPA's approved ADMT regulations, Connecticut P.A. 26-15 and Maryland's §3-717.
I then searched for changes from September to December 2026 and opened the primary page behind each
lead. A search result is cited below only as a lead, and is labelled so. Pages that render with
JavaScript I re-fetched with `curl` and searched the raw HTML. A statement that one fetch tool returned
but the raw page did not contain is left out: a Meta "Select roles" sentence is the only case. I edited
nothing but this file.

**The brief's Illinois question:** P.A. 104-793, effective 2027-01-01, does not change §2-102(L). It is
the Illinois Menopause Equity and Care Act. The page the chapter cites prints the section before and
after that amendment; a diff of the two shows changes only to the list of pregnancy accommodations in
(J) and to the poster text in (K). Subdivision (L) is identical, so no chapter needs to change for it.

Severity counts: **must-fix 0 · should-fix 10 · nit 8**

No callout is false today. The live page of every company, platform and survey callout says what the
callout says, apart from the dating slip in finding 9. Every finding below is about a callout that is
weaker than the current evidence, or about rules that are in force now, or start within the guide's
90-day review window, and that no chapter mentions.

## Findings, most severe first

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:409 — The callout says
  "Whether a given recruitment use falls under 'workplace' is not settled by this text." That is true
  of the article's text. But the Commission's guidelines on prohibited practices answer the question,
  and they include candidates. An EU candidate facing an AI video interview that infers emotions is
  told the question is open, when the regulator's own reading says the use is banned. (The `plat`
  research report listed these guidelines as not cached; they are now checked.)
  Evidence: Commission Guidelines on prohibited AI practices, C(2025) 5052 final, 29.7.2025, para.
  (254), p. 80 ([library page](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-prohibited-artificial-intelligence-ai-practices-defined-ai-act),
  document `https://ec.europa.eu/newsroom/dae/redirection/document/112367`):
  - "The notion of ’workplace’ in Article 5(1)(f) AI Act should also be understood to apply to
    candidates during the selection and hiring process … since there is an imbalance of powers and
    the intrusive nature of emotion recognition may already apply at the recruitment stage."
  - Among the examples: "Using emotion recognition AI systems during the recruitment process is
    prohibited."

  Fix: cache the guidelines and add them to the ledger. Then replace the sentence with: "The
  Commission's guidelines on prohibited practices (July 2025) read 'workplace' as covering candidates
  in selection and hiring, and give emotion recognition during recruitment as a prohibited example.
  The guidelines are not binding; the Court of Justice has the final word." Add the guidelines to the
  chapter's `sources:`.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:389-416 (and the section
  intro at :321-328) — The EU callouts quote only rules that do not yet apply to recruitment systems
  (Article 26) and leave out two rules that apply now. The callout ends "so on this callout's date they
  do not yet apply to recruitment systems". A reader can take from this that EU law asks nothing of an
  AI interviewer today. The two missing rules:
  - **AI Act Article 50(1)** has applied since 2026-08-02. It is the AI Act's own "you are talking to
    an AI" rule.
  - **GDPR Article 22** has applied since 2018. Its recital names e-recruiting, and it carries the right
    to human intervention. Article 86, which the chapter quotes, defers to it.

  Evidence:
  - [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50): "Providers shall
    ensure that AI systems intended to interact directly with natural persons are designed and
    developed in such a way that the natural persons concerned are informed that they are interacting
    with an AI system, unless this is obvious from the point of view of a natural person who is
    reasonably well-informed". Paragraph 5 adds: "at the latest at the time of the first interaction
    or exposure".
  - [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113): "It shall apply
    from 2 August 2026." Article 50 is not among its exceptions.
  - [Article 111](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111): its new paragraph 4
    gives a transition for Article 50(2) only.
  - [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679), Recital 71:
    "such as automatic refusal of an online credit application or e-recruiting practices without any
    human intervention".
  - GDPR Article 22(1): "The data subject shall have the right not to be subject to a decision based
    solely on automated processing, including profiling, which produces legal effects concerning him
    or her or similarly significantly affects him or her".
  - GDPR Article 22(3): "at least the right to obtain human intervention on the part of the controller,
    to express his or her point of view and to contest the decision".
  - [Article 86](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-86)(3): "This Article
    shall apply only to the extent that the right referred to in paragraph 1 is not otherwise provided
    for under Union law."
  - Lead only, not opened: law-firm and EDRi pages report that the separate Digital Omnibus on data
    would amend GDPR Article 22. They report a Council position of 2026-10-21 and a Parliament draft
    report, with no trilogue agreement yet. Read the Council and Parliament pages before writing
    anything about it.

  Fix: cache and add these to the ledger, then add one `reminder="source"` callout. It should say that
  Article 50(1) has applied since 2026-08-02, is a duty on the provider, and has an "obvious" exception.
  It should also give GDPR Article 22(1) and (3) and Recital 71's "e-recruiting" phrase, and note that
  Article 86(3) defers to rights that other Union law already provides. Change "so on this callout's
  date they do not yet apply to recruitment systems" to "so on this callout's date these Chapter III
  duties do not yet apply to recruitment systems". If Article 22 is still in trilogue at writing time,
  say that an amendment is pending.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:321-387 — Two US rules that
  reach job applicants start on 2027-01-01, 25 days after this review and well inside the chapter's
  90-day review window. Neither is mentioned. The chapter's own test (where, what tool, what is
  required, from when) fits both, and each adds rights the chapter's three US texts lack: notice before
  use, and human review or an opt-out.
  - **Colorado, SB 26-189**, the Automated Decision-Making Technology Act. It replaces the 2024
    Colorado AI Act. Evidence from the [signed act](https://leg.colorado.gov/bill_files/116489/download)
    ([bill page](https://leg.colorado.gov/bills/SB26-189), signed 2026-05-14):
    - "'CONSUMER' INCLUDES AN EMPLOYEE, A JOB APPLICANT WHO IS A COLORADO RESIDENT, AND ANY INDIVIDUAL
      WHOSE ACCESS TO, ELIGIBILITY FOR, OR OPPORTUNITY IN COLORADO IS EVALUATED IN A CONSEQUENTIAL
      DECISION BY A PERSON DOING BUSINESS IN COLORADO".
    - The covered domains include "EMPLOYMENT OR AN EMPLOYMENT OPPORTUNITY".
    - §6-1-1704(1): "PRIOR TO A DEPLOYER USING A COVERED ADMT TO MATERIALLY INFLUENCE A CONSEQUENTIAL
      DECISION, THE DEPLOYER SHALL PROVIDE A CLEAR AND CONSPICUOUS NOTICE TO A CONSUMER".
    - §6-1-1704(3): after an adverse outcome, a plain-language description of the decision and the
      tool's role, due "WITHIN THIRTY DAYS".
    - §6-1-1705(1)(a)(II): "AN OPPORTUNITY FOR MEANINGFUL HUMAN REVIEW AND RECONSIDERATION OF THE
      CONSEQUENTIAL DECISION, TO THE EXTENT COMMERCIALLY REASONABLE".
    - Section 5: "this act takes effect January 1, 2027" and "applies to consequential decisions made
      on or after January 1, 2027".
    - The [Colorado AG](https://coag.gov/ai/): "On November 19, 2026, the Department adopted the ADMT
      & Chatbot Safety Act Rules".
    - Enforcement is held back by litigation. In the parties' [joint stipulation in xAI v.
      Weiser](https://storage.courtlistener.com/recap/gov.uscourts.cod.253513/gov.uscourts.cod.253513.22.0.pdf)
      (D. Colo., Doc. 22, filed 2026-04-24), the AG "agrees not to initiate enforcement … for alleged
      violations of SB24-205 (or any legislation replacing or amending SB24-205 enacted during this
      legislative session) that occurred or may occur on or before 14 days after the date this Court
      issues a ruling on xAI's forthcoming motion for a preliminary injunction". Press reports say the
      court gave effect to it on 2026-04-27; I did not open that order.
  - **California, CPPA regulations on automated decisionmaking technology (ADMT).** Evidence from the
    [approved text](https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf)
    ([page](https://cppa.ca.gov/regulations/ccpa_updates.html): "Effective Date: January 1, 2026"):
    - §7200(b): "A business that uses ADMT for a significant decision prior to January 1, 2027, must be
      in compliance with the requirements of this Article no later than January 1, 2027."
    - §7001(ddd)(4)(A): a significant decision includes "Hiring".
    - §7220: a Pre-use Notice "at or before the point when the business collects the consumer's
      personal information that the business plans to process using ADMT".
    - §7221(a): an opt-out. §7221(b): the opt-out can be replaced by a human appeal, and for hiring it
      is not required where "the business uses the ADMT solely for the business's assessment of the
      consumer's ability to perform at work" and the tool "does not unlawfully discriminate".
    - §7001(e): ADMT is technology that replaces, or "substantially replace[s]", human decision-making.
      That means a decision made "without human involvement", so a tool whose output a qualified
      person reviews falls outside it.
    - §7220(e)(2) gives as its example "software to evaluate applicants' vocal intonation, facial
      expression, and gestures to determine which applicants to hire".

  Fix: cache both texts, add them to the ledger, and add one `reminder="source"` callout for each,
  quoting the provisions above with their scope:
  - Colorado: Colorado-resident applicants; enforcement subject to the stipulated stay.
  - California: businesses the CCPA covers. Quote the CCPA's definition of "consumer" from the statute
    for who is protected; do not write it from memory. Include the human-involvement carve-out, which
    matters because several vendors in this chapter say a person decides.

  Then extend the "Notice what the texts have in common" paragraph (:418-421) to name opt-out and
  human review.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:321-387 — No callout gives
  Maryland's law on facial recognition in job interviews. It is in force now, and it is the one US
  statute written specifically for the interview itself, the subject of this chapter.
  Evidence: [Md. Code, Lab. & Empl. §3-717](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gle&section=3-717&enactments=false):
  "(b) An employer may not use a facial recognition service for the purpose of creating a facial
  template during an applicant's interview for employment unless an applicant consents under
  subsection (c) of this section. (c) (1) An applicant may consent to the use of facial recognition
  service technology during an interview by signing a waiver." The waiver must state "(i) the
  applicant's name; (ii) the date of the interview; (iii) that the applicant consents to the use of
  facial recognition during the interview; and (iv) whether the applicant read the consent waiver."
  Fix: cache the page and add it to the ledger. Then add a short callout after the Illinois video-act
  callout, scoped to employers using a facial recognition service during an interview, and give the
  waiver's four contents. It is another case of consent before the round.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:286-296;
  companion/interview-loops/ai-use-disclosure.md:51-54 — The pre-round checklist (five items in the
  chapter, four in the companion) never asks whether the candidate can opt out, ask for a person
  instead, or have the result reviewed by a person. Current law and the vendors' own pages make all
  three askable, and candidates want them.
  Evidence:
  - [HireVue](https://www.hirevue.com/solutions/ai-interviewer) lists "Accommodation requests & AI opt
    out paths" and "equivalent non-AI pathways".
  - [Greenhouse](https://www.greenhouse.com/blog/2026-candidate-ai-interview-report): "46% of US
    candidates want the option to request a human interview instead".
  - The law: GDPR Article 22(3), "the right to obtain human intervention"; CPPA §7221, an opt-out or a
    human appeal from 2027-01-01; Colorado §6-1-1705, human review after an adverse outcome from
    2027-01-01. All are quoted in the findings above.

  Fix: add a sixth item to the chapter list and a fifth to the companion: "Whether you can opt out of
  the AI-conducted format, ask for a person instead, or ask for a person to review the result, and how."
  Tie it to the accommodation paragraph at :310-314.

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:350-351 — The callout says
  "who that covers is set by the Act's definitions, which are not quoted here". The definition is one
  page away and decides whether a job candidate is owed the notice. Leaving it unquoted leaves the
  reader unable to apply the chapter's own "what kind of person" test.
  Evidence:
  - [775 ILCS 5/2-101](https://www.ilga.gov/Documents/legislation/ilcs/documents/077500050K2-101.htm),
    live today: "'Employee' includes: (a) Any individual performing services for remuneration within
    this State for an employer; (b) An apprentice; (c) An applicant for any apprenticeship."
  - Subdivision (L)(1) itself covers "recruitment, hiring".
  - IDHR has adopted no implementing rule. Its [rules page](https://dhr.illinois.gov/about-us/rules-and-regulations.html)
    lists only Subparts A–H of Part 2520.
  - Lead only, not opened: law-firm posts (Seyfarth, Baker) report that IDHR proposed AI-notice rules
    in May 2026, which would have covered applicants, and withdrew them on 2026-06-02.

  Fix: cache 2-101 and add it to the ledger. Replace the last sentence with the quoted definition and:
  "The notice duty in (L)(2) is written for 'employees', and the Department has adopted no rule saying
  how it applies to job applicants."

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:376-386 — The Google callout
  gives only secondary reports of a pilot. It leaves out Google's own careers page, which still says
  no AI. The Anthropic callout just above pairs the secondary report with the company's published rule;
  this one should too, or a reader expects to use Gemini in any Google round.
  Evidence: [Google, How we hire](https://www.google.com/about/careers/applications/how-we-hire/),
  live today, raw HTML (the text is rendered by script; `curl` shows it): "We know how great AI can be,
  trust us. But we want you to engage with the interviewer and our teams authentically and honestly,
  so AI tools are not permitted to be used during your interviews." The ledger already holds this as
  `claim_pol_google_careers_no_ai`.
  Fix: end the callout with "Google's own How we hire page (accessed 2026-12-07) says 'AI tools are not
  permitted to be used during your interviews.'" Add the page to `sources:`.

- [should-fix] src/content/interview-loops/02-rules-of-the-round.mdx:252-256 — The callout quotes
  CoderPad's candidate guide, which says the AI Assist tab gives access to ChatGPT. CoderPad's own
  current AI Assist documentation offers several model families, and Meta's FAQ (Ch2:145) lists four.
  A candidate who reads this callout expects one model.
  Evidence:
  - [Candidate guide](https://coderpad.io/resources/docs/for-candidates/interview-preparation-guide/)
    (`dateModified` 2026-10-16): "you'll have access to ChatGPT for use during the interview under the
    AI Assist tab".
  - [AI Assist docs](https://coderpad.io/resources/docs/interview/pads/interview-ai-assist/)
    (`dateModified` 2026-07-02): "You and your candidates now have access to current large language
    models to utilize as a tool in your interviews, including: GPT Claude Gemini Llama".

  Fix: keep the guide's sentence and add: "CoderPad's AI Assist documentation for interviewers lists
  GPT, Claude, Gemini and Llama models, so the candidate guide's 'ChatGPT' may not be the model you
  get; ask."

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:301 (and the `sources:`
  label at :21) — The callout cites the Greenhouse blog page with `asOf="2026-05-01"`. The blog page's
  own date is 2026-04-29; 2026-05-01 is the date of the separate news release, cited at :191. The
  `surv` report's note that "2026-04-29" appears on no cached page is wrong: the cached blog page shows
  it.
  Evidence:
  - [Blog](https://www.greenhouse.com/blog/2026-candidate-ai-interview-report), live and in the cache:
    `<div class="blog-posted-date">April 29, 2026</div>`; JSON-LD `"datePublished": "Apr 29, 2026"`,
    `"dateModified": "Nov 11, 2026"`. The visible-looking "November 12, 2026" sits in a
    `w-condition-invisible` element.
  - [Release](https://www.greenhouse.com/newsroom/63-of-job-seekers-have-faced-an-ai-interview-most-havent-had-a-good-one-yet):
    "NEW YORK, May 1, 2026".
  - The canon (`docs/guide-05-interview-loops.md`, Callout reminders): "`asOf` is the page's own date".

  Fix: set `asOf="2026-04-29"` at :301, and change the label at :21 to "(2026-04-29)".

- [should-fix] src/content/interview-loops/03-agentic-coding-round.mdx:209-232 (or
  00-why-the-loop-changed.mdx:287) — Amazon's own January 2026 page puts an AI assistant into its SDE
  technical assessments. The ledger holds it as `claim_pol_amazon_assessment_ai_assistant`, but no
  chapter uses it. The Big-tech guidance, then, rests on Meta, plus Google through secondary reports.
  Evidence: [About Amazon, 2026-01-22](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon):
  "we've reimagined our technical assessments to better reflect how SDEs are actually working. This new
  experience allows candidates to work with an interactive AI assistant on a real coding platform".
  The same page: "We require explicit consent from candidates before any interview recording begins"
  (an interview-transcription pilot).
  Fix: add a dated callout scoped to "SDE technical assessments". The page names no level and does not
  say AI is allowed in interviews. Optionally add the consent-before-recording line to Ch2's
  integrity section.

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:407-408 — "Chapter II, which
  contains it, has applied since 2025-02-02" is no longer exact for Chapter II as a whole. The Omnibus
  added Article 5 points that apply from 2026-12-02. Point (f) is unaffected.
  Evidence: [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)(a), as
  amended: "Chapters I and II shall apply from 2 February 2025, with the exception of Article 5(1),
  first subparagraph, points (ba) and (bb), and Article 5(1a) and (1b) which shall apply from
  2 December 2026".
  Fix: "Article 5(1)(f) has applied since 2025-02-02 (Article 113)."

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:399-401 — From 2027-12-02, Chapter
  III covers an AI interviewer already on the market only if its design changes significantly. A
  reader may take 2027-12-02 as the date every recruitment system is covered.
  Evidence: [Article 111](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111)(2): "this
  Regulation shall apply to operators of high-risk AI systems … that have been placed on the market or
  put into service before the date of application of Chapter III referred to in Article 113, only if,
  as from that date, those systems are subject to significant changes in their designs."
  Fix: add one clause: "and to systems already in use before that date only if their design changes
  significantly (Article 111(2))".

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:344-352 — The cited ILCS page now
  prints §2-102 twice, "(Text of Section before amendment by P.A. 104-793)" and "after". A reader who
  clicks through may think the AI rule is about to change.
  Evidence:
  - [P.A. 104-793](https://www.ilga.gov/Documents/legislation/publicacts/104/PDF/104-0793.pdf):
    "This Act may be referred to as the Illinois Menopause Equity and Care Act."
  - A diff of the two versions on the [cited page](https://www.ilga.gov/Documents/legislation/ilcs/documents/077500050K2-102.htm)
    changes only (J), which adds "flexible scheduling or modified work hours; temperature or
    climate-adjusted workspace", and (K), the poster text. (L) is word-for-word the same.
  - The live page's sha256, b2f7b65b…, equals the cached copy's.

  Fix (optional): add "(A later amendment, P.A. 104-793, effective 2027-01-01, does not change
  subdivision (L).)"

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:354-360 — The NYC rule is current:
  the DCWP page and its rules list show nothing on AEDTs since the 2023 rules. One later primary source
  bears on what a candidate can expect from a complaint, and could be added.
  Evidence: [NY State Comptroller audit, 2025-12-02](https://www.osc.ny.gov/state-agencies/audits/2025/12/02/enforcement-local-law-144-automated-employment-decision-tools):
  - "Despite receiving only two AEDT complaints during the audit's scope, DCWP did not investigate"
    whether its intake process worked.
  - "DCWP surveyed websites and bias audits of 32 companies and identified just a single issue of
    non-compliance."
  - "We reviewed the same companies and identified at least 17 instances of potential non-compliance
    under LL144."

  Fix (optional): a one-sentence `reminder="source"` callout after the FAQ callout.

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:321-387 — Connecticut's 2026 act
  will require a deployer to tell an applicant they are interacting with an automated employment
  decision tool, which is exactly the AI-interviewer case. It starts on 2027-10-01, after the next
  90-day review, so it can wait for that review.
  Evidence: [Public Act 26-15](https://prdext2.cga.ct.gov/2026/ACT/PA/PDF/2026PA-00015-R00SB-00005-PA.PDF)
  (the `cga.ct.gov` host fails certificate validation; this mirror serves the same PDF):
  - §9(a): "a deployer who, on or after October 1, 2027, deploys one or more automated
    employment-related decision technologies that are intended to interact with an employee or
    applicant for employment in the state shall ensure that it is disclosed to each such employee or
    applicant who interacts with such technology or technologies that such employee or applicant is
    interacting with such technology".
  - §10 requires a written notice "before such employment-related decision is made", listing among
    other things "the trade name of the automated employment-related decision technology".

  Fix: note it in the plan's next refresh, or add a callout dated as a future rule.

- [nit] src/content/interview-loops/01-loop-map-by-role.mdx:178 — The GitLab handbook page has a date
  of its own, and its URL has moved.
  Evidence: the page shows "Last modified October 30, 2026", both live and in the cache. The URL
  `handbook.gitlab.com/job-families/…/machine-learning/` now redirects (HTTP 301→200) to
  `https://handbook.gitlab.com/job-description-library/engineering/development/data-science/machine-learning/`;
  its content is unchanged. The canon says `accessed` is for undated pages.
  Fix: `asOf="2026-10-30"` without `accessed`, and the new URL in the callout, `sources:` and ledger.

- [nit] src/content/interview-loops/04-the-ai-free-round.mdx:297 — `careers.microsoft.com/us/en/interviewtips`
  now redirects to `https://careers.microsoft.com/v2/global/en/hiring-tips`. The quoted Code of Conduct
  text is still there: "During assessments and interviews, candidates should demonstrate their own
  skills without outside assistance unless explicitly permitted."
  Fix: update the href, the `sources:` row and the ledger URL.

- [nit] src/content/interview-loops/02-rules-of-the-round.mdx:144-148 — Unlike Ch3:210, this Meta
  callout drops the FAQ's scope word, so it reads as if every Meta interview has the assistant.
  Evidence: [Meta hiring process](https://www.metacareers.com/hiring-process/), live: "Yes, many of
  Meta's interviews now include an AI assistant built into the interview environment."
  Fix: start with "Meta's hiring-process FAQ says many of its interviews now include a built-in AI
  assistant; candidates use it in CoderPad …".

## Checked and current (no change needed)

Live pages match the callouts for:
- **Company rules:**
  - Anthropic candidate AI guidance ("Last updated Jul 10, 2025", wording unchanged).
  - Meta FAQ (models, Mermaid, "No outside AI tools or assistance are authorized").
  - OpenAI interview guide; Perplexity overview, hands-on, system-design and Spike Round pages (9 h,
    $750, "absolutely no restrictions").
  - Datadog ("Last updated May 13, 2026"); Sonar, New Relic, GitLab, Red Hat, Mercury and Wayfair;
    Microsoft (text intact behind the redirect).
  - Mistral, ElevenLabs, Anthropic careers.
- **Job postings:** the Anthropic Applied AI Engineer and FDE, OpenAI FDE and Palantir FDSE postings
  are live.
- **Platforms:**
  - Codility: agentic page, candidates page, integrity page, AI-info page, and the December update of
    2026-12-03 (AI skills evidence "Live since November 6, 2026"; external-agent flag "Open preview").
  - CoderPad: AI Assist (Claude Code and Codex "currently only available for Enterprise plans"),
    cheating-prevention guide (dateModified 2026-10-16), Qualify (last modified 2026-11-20, wording
    unchanged).
  - HackerRank: Chakra ("Last updated: December 2026"), Proctor Mode.
  - CodeSignal ("Typically 15 minutes"); HireVue; Mercor (about 20 minutes, three retakes); micro1.
  - Karat NextGen guide (updated 2026-05-27).
- **Surveys:** both Greenhouse pages' figures and samples.
- **Laws:**
  - EU: Articles 5(1)(f), 26(7), 26(11) and 86(1) and Annex III 4(a) carry no NEW/AMENDED mark;
    Article 113(c)(i) reads "2 December 2027 as regards AI systems classified as high-risk pursuant to
    Article 6(2) and Annex III"; the Service Desk is still based on the consolidated text "as at
    27 July 2026".
  - Illinois: the video-interview act's source lines are unchanged since P.A. 102-47.
  - NYC: the DCWP AEDT page and its new-laws list show no change since 2023.

**Recent developments looked for:** no major company changed its interview AI rule, and no platform
launched or retired an AI interview format, between September and December 2026 beyond what the
chapters already carry:
- Jane Street, 2026-11-02; The Pragmatic Engineer, 2026-11-25; Codility, 2026-11-04 and 2026-12-03;
  HackerRank Chakra GA, 2026-10-05; Greenhouse employer report, 2026-11-19.
- Karat's "2026-27 AI Workforce Transformation Report" page is an "early preview" (150 leaders, US and
  China), with no interview-policy figure yet.
- No report later than October 2026 of Google's pilot expanding was found.

## Could not check

- **Coinbase**, "Interviewing Engineers in the AI Era: Lessons from a Year of Rebuilding" (reported as
  dated 2026-07-13): HTTP 403 again. Only secondary summaries exist, and they disagree on the figures.
  Not usable until a browser fetch caches it.
- **California Civil Rights Council** regulations on automated-decision systems under FEHA (reported
  effective 2025-10-01): calcivilrights.ca.gov returned 403; law-firm summaries only.
- **California SB 947** ("No Robo Bosses Act", signed 2026-09-30): leginfo returned 403. The
  [Governor's release](https://www.gov.ca.gov/2026/09/30/californias-nation-leading-ai-framework-just-got-stronger/)
  describes it as about "disciplinary action or termination", not hiring, so it seems outside this
  chapter. I have not confirmed this from the bill text.
- **The xAI v. Weiser order:** I read the parties' stipulation, not the court's order giving effect
  to it.
- **Mobley v. Workday**, UK automated-decision rules, and any state not named above: not researched.

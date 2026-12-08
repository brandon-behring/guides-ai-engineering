# Wave 2 review findings: block-D

Counts: **must-fix 3 · should-fix 34 · nit 23**

## must-fix

- [must-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:418-421 — The text says "Notice what the texts have in common, because that is the durable part: the candidate is told that AI is used, and what it assesses, before it is used rather than during the round." That is not what all four texts require.
  - Evidence: Illinois Human Rights Act 2-102(L) requires only failing "to notify an employee that the employer is using artificial intelligence". It leaves "the circumstances, timing and means of notice to rules the Department is to adopt" (claim_plat_illinois_ihra_ai_notice), and says nothing about what is assessed.
  - Evidence: EU Article 26 requires informing persons "that they are subject to the system". The chapter's own callout (:396-399) says those duties "do not yet apply to recruitment systems".
  - Only the Illinois AI Video Interview Act and NYC Local Law 144 require both the fact of AI use and what it assesses, before use.
  - Fix: "Two of these texts (Illinois's video-interview act and New York City's rule) require telling the candidate, before the tool is used, that AI is used and what it assesses. Illinois's Human Rights Act requires notice and leaves its timing to rules. The EU duties to inform do not yet apply to recruitment systems." Drop "in common" and "the durable part".
  - _Reviewer: facts._

- [must-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:276-279 — "What the postings share is the combination this chapter's rounds probe: discovery with a customer, scoping under trade-offs, and evaluation as the evidence that the work landed." The cited postings do not share it.
  - Evidence: the cached Palantir posting has zero matches for "evaluat", "scop", "measur" or "metric". Its duties are working "side by side with our customers, rapidly understanding their toughest issues" and "Engaging directly with customer stakeholders".
  - Evidence: the Sierra source (:269) is a 2024 blog post, not a posting, and has no "evaluat".
  - Only OpenAI's FDE posting ("eval-driven feedback") and Anthropic's two postings ("evaluation frameworks") carry evaluation.
  - Fix: "Three of these postings (OpenAI's and Anthropic's two) name discovery, scoping and evaluation together; Palantir's stresses working side by side with customers on their toughest issues." Or state the combination as this guide's synthesis.
  - _Reviewer: facts._

- [must-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:6, 79, 165, 337 — Four places state as fact what forward-deployed loops and the customer role-play test, though no source describes such a round:
  - :6 (the `description`) "Loops for forward-deployed and other customer-facing engineering roles test whether you find the problem before you solve it".
  - :79 "The customer role-play is built to see whether you find the problem before you solve it".
  - :165 "It tests whether a customer would trust you in a room".
  - :337 "these rounds exist to see how you choose".

  Evidence: the chapter's own :89-94 says "No company in this guide's evidence publishes its loop for forward-deployed roles", and :211-212 says "for engineering roles, the evidence here is the emphasis postings place on customer discovery, not a published role-play round". `staging/role_report.md` §2 (fde) says no official page describes a decomposition round or an engineering role-play. The `description` is what card listings show, without the body's hedge.

  Fix: description "…are likely to probe whether you find the problem before you solve it (this guide's synthesis from role postings; no company publishes the loop)". Mark :79, :165 and :337 as the guide's reading ("A role-play, if your loop has one, is a chance to show…").
  - _Reviewer: facts._

## should-fix

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:301 (frontmatter label :21) — The callout cites the Greenhouse blog page with `asOf="2026-05-01"`, which is the date of the separate newsroom release, not the page's own date. The label "2026 Candidate AI Interview Report (released 2026-05-01)" is not the page's title.
  - Evidence: the cached blog page shows the byline "April 29, 2026", `"datePublished": "Apr 29, 2026"` and `"dateModified": "Nov 11, 2026"`. Its `<title>` is "AI interviews in hiring: What candidates actually want – and how to get it right".
  - `staging/surv_report.md` §4 says 2026-04-29 "appears on no cached page", which is wrong. CORRECTIONS C12 cites "report of 2026-04-29".
  - Fix: either set `asOf="2026-04-29"` and relabel :21 with the page's title and date, or point the callout at the newsroom release. The release carries every figure quoted (70%, 21%, 46%, 38%, 12%, 33%).
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:241-242 (also :129, :480-481; src/data/loops_ai_conducted_interviews_demo.json:67) — "In a hands-on canvas, what you say is scored alongside the work" states one vendor's claim as a fact about a format, in durable prose and in the quiz.
  - Evidence: the only source is claim_plat_hackerrank_chakra_what: "HackerRank says it scores candidates on what they say and on the hands-on work". `staging/plat_report.md` §4: "Vendor claims are the vendor's … Write 'Codility says…', never 'platforms now…'."
  - Fix: "The one vendor quoted here that describes a canvas format says it scores what you say as well as the work, so narrate…". At :480 and in the quiz, "may be scored".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:477-479 — "its score decides who reaches a person" is stated as fact against the chapter's own callouts:
  - CodeSignal: "Humans review and make the decision—always".
  - CoderPad: "No candidate in Screen out is rejected until a recruiter signs off".
  - HireVue: "recruiters decide next steps".
  - TechCrunch on HackerRank: Chakra "is designed to score candidates rather than make the final hiring decision".

  Fix: "its score may decide, or strongly shape, who reaches a person".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:485-486 — "where a law applies, a written notice, and sometimes a consent step, is the employer's duty". "Written" is not in the laws quoted.
  - Evidence: the Illinois video act says "Notify each applicant", and the Human Rights Act leaves "the means for providing notice" to the Department's rules (claim_plat_illinois_ihra_ai_notice).
  - Fix: drop "written".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:180-184, 260-266 — The micro1 and Mercor callouts leave out the scope warning in `staging/plat_report.md` §4: "Mercor and micro1 run AI interviews of the pools they hire for AI-training work. They are not examples of employers' engineering loops."
  - Evidence: the cached micro1 page says it exists to "vet human intelligence … into the highest-quality AI training data".
  - Fix: add the talent-marketplace scope to each callout, and tie both to the "Talent marketplaces" segment at :482.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:117-118 (also LOS-6.1 at :52) — "The vendors quoted here describe scoring each answer, or each skill, against criteria the hiring team set" is not true of all the vendors quoted.
  - Evidence: micro1 scores against "micro1's global certification criteria", and Codility says it is not an AI interviewer.
  - Fix: "most of the vendors quoted here…". In the LOS, "against set criteria".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:43, 58, 224-241 — The heading "What a forward-deployed engineer owns", LOS-10.3 and the YouWillLearn bullet turn posting duties into what FDEs do across the industry. The handover and monitoring bullets appear in no cited posting.
  - Evidence: `role_report.md` §4: "Do not turn a posting's duties into what 'FDEs do' across the industry."
  - Fix: heading "Show ownership past the prototype". LOS and bullet: "what the cited postings say a forward-deployed engineer owns".
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:96-101 — The callout widens the quote ("Palantir oriented FDE interviews around real problems its customers faced") and drops "design a solution". Line :107-108 ("Not an architecture") then contradicts the quote.
  - Evidence (cache): "lots of our questions at Palantir were oriented around really high-level problem solving … So the FDE hiring manager would say, 'Here's something that one of our customers is working on…'".
  - Evidence (cache): "We would explain insider trading to the candidate and ask them to design a solution: What data would they need, what questions would they ask the customer, what would they look for?"
  - claim_role_fde_palantir_customer_problem_interview carries the same widening.
  - Fix: "she recalls that many of Palantir's interview questions were oriented around high-level problem solving, with the FDE hiring manager describing something a customer was working on…". Keep "ask them to design a solution". At :107, "what that recollection asks for when it asks for a solution: data, questions for the customer, what to look for, before any architecture". Correct the claim text too.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:254-256 (label :14), 204-205 (label :16) — The Anthropic FDE posting is for Munich and the Palantir posting for Chicago, and neither callout says where. The OpenAI callouts name San Francisco.
  - Evidence (cache): "Forward Deployed Engineer Munich, Germany", with "Fluent in German and English" required. The Palantir posting's `addressLocality` is "Chicago, IL".
  - CLAUDE.md rule 2 says to keep "where". claim_role_anthropic_fde_posting omits Munich too.
  - Fix: add "in Munich" and "in Chicago" to the callouts and labels.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:96, 365; src/content/interview-loops/11-deep-dive-and-behavioral.mdx:182 — The three First Round Review callouts use the default `recruiter` reminder. They report one former recruiting lead's memory of Palantir "in the early days" and a former Ironclad team's tactic, which are not rules binding the reader's round.
  - Evidence: the canon reserves the default for "a rule or a round that binds the candidate, as an employer or the platform running the interview for it states it". The cache reads "why Palantir was so successful with their FDEs in the early days".
  - Fix: `reminder="source"` on all three.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:80-82, 123-124, 158-159 (also src/data/loops_fde_decomposition_and_customer_sim_demo.json:54) — Rates with no source, the pattern C17 removed:
  - "The customer's real problem is often a workflow…"
  - "rarely the first … usually has the most dependencies"
  - "This round rarely has time for it", about a round the chapter says is undocumented
  - "often set the first slice's timeline more than any model does"

  Fix: state the possibility, not the rate ("can be a workflow…", "may have the most dependencies").
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:134-140 — The Perplexity callout drops who the experienced-candidate Core Expertise interview is for.
  - Evidence (cache): "Experienced candidates with specialized expertise: we administer Core Expertise interviews to assess candidates (including very senior candidates) for specialized roles that require particularly sharp mastery of a particular domain." The "no detailed study syllabi" line is only in that section.
  - Fix: "For experienced candidates applying to specialized roles, it adds a Core Expertise interview … and for these it provides no detailed study syllabus."
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:363-364 — The Industry variation bullet "Frontier labs and research-heavy teams: … deep discussion of your own body of work (papers, systems, open-source contributions) in precise detail" turns one company's portal text into a segment claim.
  - Evidence: the parenthesis and "in precise detail" are copied from the Perplexity portal (callout :134). `role_report.md` §2 found no frontier-lab research-engineer loop.
  - Fix: "Research-heavy teams: expect to discuss your own body of work at depth", without the copied list.
  - _Reviewer: facts._

- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:191-193 — "at least one employer describes these as the rounds that examine what an assistant cannot do for you": "these" are behavioral and values rounds, but the employer names system design and behavioral, not values.
  - Evidence (cache, Cerebras): "System design and behavioral interviews continue to examine dimensions that a coding assistant cannot substitute for".
  - Fix: "at least one employer describes its behavioral interviews (with system design) as…".
  - _Reviewer: facts._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

- [should-fix] Callouts repeated across chapters — **one quote, several homes.**
  - **What is wrong.** A reader going straight through meets the same quote two to five times.
    Twenty-two callouts restate one in another chapter almost word for word.
  - **Evidence.**
    - **Applied Intuition** (screen kept AI-free; build-then-demo onsite; "code elegance"):
      02:157-163, 04:131-139, 05:286-291, 07:216-222, 08:187-192.
    - **Sonar** per-stage rules: 00:109-115 and 04:153-160.
    - **Perplexity hands-on rule:** 02:129-135 and 04:141-151.
    - **Codility candidates page:** 00:207-212 and 04:221-223.
    - **Meta** FAQ sentence: 02:144-149 and 03:213-216.
    - **Datadog:** 02:387-394 and 03:134-139.
    - **GitLab:** 02:379-385 and 05:209-215.
    - **Codility's November update**, twice in one chapter: 03:146-150 and 03:268-274.
    - **Sierra:**
      - debugging pilot: 04:256-260 and 09:106-111;
      - phone screen replaced: 04:256-258 and 07:268-272.
    - **Cerebras:**
      - "verification … one of the strongest signals": 03:280-281 and 08:138-141;
      - "what a coding assistant cannot substitute for": 07:263-265 and 11:196-198.
    - **OpenAI FDE posting:** 01:153-158 and 10:246-252, verbatim.
    - **Palantir:** 01:160-165 and 10:204-209.
    - **Anthropic Applied AI (Startups):** 01:138-143 and 10:262-267.
    - **Mistral:** 01:278-284, 10:214-217 and 11:248-253.
    - **Perplexity "non-technical round":** 01:118-119 and 11:261-264.
    - **First Round / Ironclad:** 10:365-369 and 11:182-186.
  - **Fix.**
    - Give each quote one home: the chapter that owns the topic in the canon's "Who owns what" table.
      Elsewhere, use one durable sentence and a link.
    - Homes:
      - Applied Intuition: the AI-free screen goes to Ch 4, the build and demo to Ch 5, and one
        short "any tool" example stays in Ch 2.
      - The posting callouts stay in Ch 1.
      - The Sierra and Cerebras facts each go to their topic's chapter: the debugging pilot to Ch 9,
        system design to Ch 7, the onsite to Ch 5, the pairing to Ch 8, and behavioral to Ch 11.
      - First Round goes to Ch 11.
  - _Reviewer: pedagogy._
  - _Shared with block A, B, C: edit only your own files._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:131-202, 260-272,
  301-416 — **Ch 6 is the most callout-heavy chapter: 20 callouts, 1,609 words, 37% of the
  chapter.**
  - **What is wrong.**
    - The six legal callouts alone run 855 words: 330-342 (171 words), 344-352 (115), 354-360 (67),
      362-376 (200), 389-402 (142) and 404-416 (160).
    - Two of them end by saying the text may not apply: 351 "who that covers … not quoted here";
      409 "not settled by this text"; 415 "does not say from when". A candidate cannot act on these.
    - The durable prose already teaches the skill: read each law for where, what tool, what duty and
      from when (323-328), and the summary at 418-421.
  - **Fix.**
    - **Product callouts.** Keep one per shape: CodeSignal (conversational), CoderPad Qualify
      (one-way) and HackerRank Chakra (canvas).
      - Cut HireVue at 138-142. It repeats CodeSignal's parts.
      - Cut TechCrunch at 160-168, or reduce it to one sentence.
      - Merge HackerRank 268-272 into 152-158.
      - Merge the two Greenhouse prevalence callouts at 191-202 into one of about 50 words.
    - **Legal callouts.**
      - Shorten Illinois AIVI to about 70 words: who is covered, notice, explanation, consent,
        deletion on request, effective date.
      - Cut the Illinois HRA callout at 344-352.
      - Merge the NYC page and FAQ at 354-376 into about 90 words: AEDT, audit within a year,
        notice 10 business days ahead to NYC residents, accommodation instructions, the employer is
        responsible.
      - Cut the HackerRank audit callout at 382-387.
      - Shorten the EU Annex III callout to about 60 words: high-risk, deployer informs the person,
        applies from 2027-12-02.
      - Cut, or reduce to about 40 words, the Article 5 and Article 86 callout at 404-416.
    - **Result.** About 12 callouts and about 800 words.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:204-217,
  246-285 — **Ch 10 has 10 callouts; four repeat Ch 1 verbatim or nearly so.**
  - **What is wrong.**
    - The four repeats are Palantir (204-209), Mistral (214-217), OpenAI (246-252) and Anthropic
      Applied AI (262-267).
    - The section "What a forward-deployed engineer owns" ends in five consecutive callouts
      (246-285).
    - The Fortune callout on posting growth (281-285) teaches nothing about the round.
  - **Fix.**
    - Cut the four repeats and Fortune. Point back to Ch 1's role-family callouts in one sentence.
    - Keep OpenAI's "trade-offs between scope, speed and quality" (150-155) and the Anthropic FDE
      posting (254-260). Their content is new.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:234-264 — **Five
  callouts in a row (237-264) only list which companies hold a values or manager conversation.**
  - **What is wrong.** The prose before them (234-235) already says this durably. The Anthropic
    callout (243-246, 15 words) says only that interviewers ask about experience and motivation. The
    Perplexity callout (261-264) repeats Ch 1.
  - **Fix.** Keep at most one: Mistral's final values conversation, without the reference-check
    sentence, which Ch 1 has. Cut the other four.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:204-249 and
  11-deep-dive-and-behavioral.mdx:89-116 — **Two chapters teach one delivery habit, and neither
  links the other.**
  - **What is wrong.**
    - Ch 6 teaches the headline first, checkable specifics, the boundary between your part and the
      team's, and answering the gap a follow-up names. LOS 6.2 matches.
    - Ch 11 owns "concise two-way delivery" in the canon and teaches the same headline and the same
      line between "I" and "we" (LOS 11.1).
    - Both open with a thin claim of "made it faster".
  - **Fix.**
    - Present Ch 6's section as the special case, a reader who cannot steer you, and link Ch 11 for
      the general habit.
    - In Ch 11's two-way delivery section, add that a one-way AI round is the case with no steering
      (Ch 6).
    - Narrow LOS 6.2 to what is specific to the record: answer at the gap, fit the habit to the
      shape.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:2, 53, 68, 204-205; and
  src/data/loops_ai_conducted_interviews_demo.json (`name`) — **"Transcript" is used against the
  canon's definition.**
  - **What is wrong.** The canon (lines 59-63) defines "Transcript" as "the record of a session with
    an assistant". Ch 6 itself draws the distinction at 104-106: "In this chapter the record means
    the interview's own recording or transcript … It is not the assistant transcript". Yet the
    title, LOS 6.2, the anchor, the YouWillLearn bullet and the quiz name all say "answering for a
    transcript".
  - **Fix.** Use "the record":
    - title "AI-conducted interviews: answering for the record";
    - heading "Answering for the record", with anchor `answering-for-the-record` (update LOS 6.2);
    - quiz `name` "Answering for the record".
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/06-ai-conducted-interviews.mdx:286-296 and
  companion/interview-loops/ai-use-disclosure.md:46-57 — **The checklist for an AI-conducted round
  sits in the wrong worksheet, and the two lists differ.**
  - **What is wrong.**
    - Ch 6 says the disclosure note "carries them as a checklist". The canon defines the disclosure
      note as "the candidate's written account of AI use". An employer's notice is not the
      candidate's account.
    - The worksheet has 4 items. Ch 6 lists 5: the worksheet lacks item 5, "Whether your own AI use
      is allowed". Their item 2 also differs: "whether you may ask for one" against "who makes the
      decision".
  - **Fix.** Move the block into `round-rules-checklist.md`, which already has an "AI-conducted"
    format column. Make it match Ch 6's five items, and point Ch 6:287-289 at that checklist.
  - _Reviewer: pedagogy._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:89-90 and
  10-fde-decomposition-and-customer-sim.mdx:75-76 — **Two openers ask a question that their
  chapters never answer.**
  - **What is wrong.**
    - Ch 1 asks "which of the two unrehearsed rounds costs you more?". Nothing in Ch 1 answers it.
    - Ch 10 asks "of the four dimensions … which did you just lose". The Pitfall (78-84) never names
      a dimension.
  - **Fix.**
    - **Ch 1, at the end of the Pitfall.** Say that the costlier round is the one the posting's work
      centres on and in which you have the larger gap. That is the weight × gap rule the chapter goes
      on to teach.
    - **Ch 10, in its Pitfall.** Say that the round marks down Trade-off Awareness: you chose a
      design before you had chosen a problem. Communication suffers too, because no discovery came
      before the proposal.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [should-fix] Durable prose that leans on a callout's position or content — **These sentences
  break or lose their support if the callout is cut or goes stale.**
  - **Evidence.**
    - 00:117 "One page, four stages, and the rule changes twice."
    - 02:165 "The same company, two rounds, two kinds of rule".
    - 05:111-113 "the last two callouts in this section give one team's redesign and one author's
      case".
    - 05:272-274 "The three callouts below describe it in the companies' own words".
    - 06:378-380 "under the rule quoted above, the duty … sits with the employer".
    - 08:178-179 and 194-196 "two companies' published fixes look familiar … Read as evaluation
      design".
    - 09:184-185 "one published take-home says so in as many words".
    - 10:107-108 "Notice what that recollection asks for".
  - **Fix.** State each point as the guide's own and let the callout illustrate it. For example:
    - 05:111-113: "A take-home designed one year can be solved outright by a model released the
      next, so some teams redesign or drop it (see the callouts)".
    - 06:378-380: "Where a law puts the audit duty on the employer, a vendor's statement about its
      own audits does not discharge it."
    - 08:178: "Interview loops calibrate human judges the same way: a rubric fixed in advance, raters
      paired, a weak instrument replaced for the property it measures badly".
  - _Reviewer: pedagogy._
  - _Shared with block A, B, C: edit only your own files._

- [should-fix] src/content/interview-loops/01-loop-map-by-role.mdx:224-234 and
  11-deep-dive-and-behavioral.mdx:134-141 — **The map has no row for core-expertise questions or
  for ML design.**
  - **What is wrong.**
    - Ch 1's Perplexity callout names a "Core Expertise" round type (:116-117). Ch 11 quotes it
      testing "technical depth in a discipline of their choosing".
    - Ch 1's ML-engineer family points at "design (of a learning system…)" (:175).
    - The map has no row for either, and no chapter prepares the exchange about a discipline, as
      opposed to a project. For ML and research engineers this is a real gap.
  - **Fix.**
    - Add a map row "Core expertise / fundamentals", marked "ask" for most families. Link it to Ch
      11 and to the depth guides (LLM Foundations, Agent Engineering).
    - Add a paragraph in Ch 11 on the discipline variant: how to choose the discipline, and how to
      answer at three depths.
    - Note in Ch 7 that a learning-system design round shares its clock, and link LLM App
      Engineering for depth.
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [should-fix] src/data/loops_*_demo.json (worst: loops_deep_dive_and_behavioral_demo.json, all six
  items) — a wording cue. Wrong candidates carry a "since/so/because" justification in 50 of 228 (22%)
  against 2 of 76 correct answers (3%). In 24 of 76 items, two or three distractors give such a reason
  and the correct answer gives none; in the deep-dive quiz that holds for every item (`opening-minute`,
  `why-not`, `your-part`, `ai-use`, `silence`, `failure-story`), so "pick the one option without a
  'since' clause" scores 6/6 there, and 4/7 in the capstone quiz. CLAUDE.md allows a candidate its own
  reasoning; the problem is that the form now predicts the verdict. Fix: in each quiz, give some
  correct answers a reason clause ("…, since the interviewer is scoring you, not the team") and strip
  it from some distractors, so the presence of a reason stops tracking wrongness.
  - _Reviewer: demos._

- [should-fix] src/content/interview-loops/12-mock-loop-capstone.mdx:69-70,76,288-289;
  companion/interview-loops/mock-loop-scripts.md:452,475 — three targets for the opening of a project
  story. Ch 11, which owns delivery, teaches a one-or-two-sentence headline of about thirty seconds,
  then a menu and units "of a minute or so" (11-deep-dive-and-behavioral.mdx:96-107); its quiz items
  `opening-minute` and `silence` say "first thirty seconds" and "a crisp thirty-second headline". Ch 12's
  opener times the story at "three minutes", its practice answer rehearses "with a two-minute timer",
  and Script 9's first probe asks for "the two-minute version" and watches for "about two minutes, then a
  checkpoint". A partner running Script 9 will score down a candidate who does what Ch 11 teaches. Fix:
  Ch 12:69-70 "Your project headline is timed at thirty seconds and ends with a menu"; :76 "the story
  ran nine minutes before the decision arrived"; :288-289 "a thirty-second headline and a checkpoint
  question"; Script 9 "Give me the short version: the problem, the decision, what changed" and "a
  headline in about thirty seconds, then a menu; units of a minute or so".
  - _Reviewer: demos._
  - _Shared with block E: edit only your own files._

- [should-fix] src/data/loops_agentic_coding_round_demo.json:20 (item `agent-says-done`);
  src/data/loops_ai_conducted_interviews_demo.json:7, :59, :72 (items `thin-follow-up`, `canvas-accept`,
  `ambiguous-question`) — each prompt quotes words attributed to a model: the agent's report "Done. All
  tests pass.", and the AI interviewer's 'You said the migration went smoothly. …', 'Why did you keep
  the assistant's version …?' and 'Tell me about scaling.' The notes say "none contains model output"
  (agentic) and "no line is model output" (ai-conducted), and CLAUDE.md § House conventions rules out
  fabricated model output anywhere. Fix: report it rather than quote it: "The agent reports that it has
  finished and that all tests pass"; "The AI interviewer follows up by asking what 'smoothly' means and
  how you knew"; or keep the quotes and say in the note that the interviewer's questions were written
  for this guide.
  - _Reviewer: demos._
  - _Shared with block B: edit only your own files._

## nit

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:18 — The Codility label says "AI information"; the cached title is "Codility: information for AI assistants and LLMs".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:260 — The Mercor callout states rules of the platform running the interview (up to three retakes; no LLM-written responses), which the canon's default `recruiter` reminder covers, but it is set to `source`. Fix: split the rule from the product description, or switch.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:2, 53, 204 — The title, LOS-6.2 and a heading use "transcript" for the AI interview's record. The canon defines **Transcript** as the record of a session with an assistant. :104-106 draws the distinction, but the canon word is used in the other sense. Fix: "record" or "interview transcript".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:19 — The Fortune label is not the article's title. The cached title is "One of the fastest-growing jobs in Silicon Valley sends engineers straight to customers' offices to get AI up and running—and pays more than $188,000". Fix: the title cut short with an ellipsis, which keeps the pay figure out of the label.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:27; 11-deep-dive-and-behavioral.mdx:35 (`research_debt_addressed`) — Undated trends.
  - Ch 10: "customer-facing engineering roles are hiring fast". The only evidence is Fortune's secondary report on FDE postings.
  - Ch 11: "the question these rounds now ask". The body at :268 correctly says "You may be asked".
  - The field is not rendered (src/content.config.ts:32), hence nit.
  - _Reviewer: facts._

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:13, 21 — The Perplexity labels do not match the page titles, which are "Perplexity Core Expertise Interview: Candidate Guide" and "Perplexity Technical Interviewing Portal".
  - _Reviewer: facts._

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:269-270 — "'I barely use it' is either untrue or a sign that you have not tried" ignores a case the chapter names itself at :276-277: work whose rules forbid it. Fix: "…or a rule you work under, which you should then say".
  - _Reviewer: facts._

- [nit] The same URL is labelled differently across chapters:
  - Elicit: "Elicit engineering blog" (00:164) vs "Elicit blog" (03:286, 05:152).
  - Perplexity portal: "Perplexity, technical interviewing portal" (01:114, 02:317) vs "Perplexity interviewing resources" (11:261).
  - Perplexity hands-on page: three different labels at 02:129, 04:141 and 09:151.
  - OpenAI FDE posting: "OpenAI, job posting" (01:153) vs "OpenAI careers" (10:150, 10:246).
  - CoderPad cheating page: 02:304 vs 09:113.

  Fix: one `source` string per URL.
  - _Reviewer: facts._
  - _Shared with block A, B, C: edit only your own files._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:407-408 — "Chapter II, which
  contains it, has applied since 2025-02-02" is no longer exact for Chapter II as a whole. The Omnibus
  added Article 5 points that apply from 2026-12-02. Point (f) is unaffected.
  Evidence: [Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)(a), as
  amended: "Chapters I and II shall apply from 2 February 2025, with the exception of Article 5(1),
  first subparagraph, points (ba) and (bb), and Article 5(1a) and (1b) which shall apply from
  2 December 2026".
  Fix: "Article 5(1)(f) has applied since 2025-02-02 (Article 113)."
  - _Reviewer: currency._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:399-401 — From 2027-12-02, Chapter
  III covers an AI interviewer already on the market only if its design changes significantly. A
  reader may take 2027-12-02 as the date every recruitment system is covered.
  Evidence: [Article 111](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111)(2): "this
  Regulation shall apply to operators of high-risk AI systems … that have been placed on the market or
  put into service before the date of application of Chapter III referred to in Article 113, only if,
  as from that date, those systems are subject to significant changes in their designs."
  Fix: add one clause: "and to systems already in use before that date only if their design changes
  significantly (Article 111(2))".
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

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
  - _Reviewer: currency._

- [nit] src/content/interview-loops/00-why-the-loop-changed.mdx:256-257 — **The Practice answer
  disagrees with Ch 2 and Ch 11.** For the hiring manager it says "Question: none needed; prepare
  two project stories". Ch 2 asks about every round, including the values conversation (02:417),
  and Ch 11 recommends a bank of about six stories (11:213). Change it to "confirm no AI in one line
  of the rules message; prepare your deep-dive project and a few stories (Ch 11)".
  - _Reviewer: pedagogy._
  - _Shared with block A: edit only your own files._

- [nit] src/content/interview-loops/07-llm-system-design-round.mdx:51 and
  06-ai-conducted-interviews.mdx:54 — **Two LOS do not match their sections or practice.**
  - LOS 7.3 is `bloom: explain`, but its statement asks you to *raise* each concern "tied to a
    requirement as a choice with a price". The section and its quiz practise doing that, so `design`
    fits.
  - LOS 6.3's "judge whether a given notice, consent or audit rule applies to you from its
    jurisdiction…" is never practised: no Practice step or quiz item asks it. Add one quiz item, for
    example a job based in one city with a candidate living in another.
  - _Reviewer: pedagogy._
  - _Shared with block C: edit only your own files._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:449-452 — **The Practice
  answer drops one of the section's items.** The section lists five things to confirm (291-296).
  The answer lists four, omitting "what it evaluates".
  - _Reviewer: pedagogy._

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx — **The chapter never teaches
  the candidate's own questions to the interviewer.** Mock script 9 grades them ("Note whether they
  show the candidate has thought about this role", mock-loop-scripts.md:467-468). Add two sentences
  under "Make motivation specific".
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/content/interview-loops/12-mock-loop-capstone.mdx — **Ch 12 does not take up one task
  the Ch 11 Stretch hands it.** That Stretch (11:376-378) asks you to assign stories to rounds so no
  two interviewers hear the same one. Ch 12 never does this. Add it to "Choose the rounds from your
  map".
  - _Reviewer: pedagogy._
  - _Shared with block E: edit only your own files._

- [nit] src/data/loops_ai_conducted_interviews_demo.json:10 (item `thin-follow-up`) — the distractor
  "Give a round figure, such as 99.9% uptime, since a precise number reads as credible" calls the same
  number round and precise. Fix: "Give a figure, such as 99.9% uptime, since a precise number reads as
  credible".
  - _Reviewer: demos._

- [nit] src/content/interview-loops/06-ai-conducted-interviews.mdx:427 — the practice asks for "a
  60-to-90-second answer", and the model rewrite that follows is 93 words, about 37–43 seconds at
  130–150 words a minute. Fix: ask for "a 30-to-45-second answer", or lengthen the model answer.
  - _Reviewer: demos._

- [nit] companion/interview-loops/mock-loop-scripts.md:440-441 — Script 9 budgets 25 + 15 + 5 = 45
  minutes with no time for reading the rule, which every other script reserves (5 minutes) and which
  the "At the start of every round" routine (:36-44) requires. Fix: "5 for the rule, 25 of deep dive,
  10 of behavioral, 5 for the candidate's questions", which keeps the 25-minute deep dive that Ch 11's
  opener assumes (minute fifteen, "ten minutes left", 11-deep-dive-and-behavioral.mdx:70).
  - _Reviewer: demos._
  - _Shared with block E: edit only your own files._

- [nit] src/content/interview-loops/11-deep-dive-and-behavioral.mdx:326 — the model follow-up answer
  drops the questions the two labellers disagreed on ("we kept the question out of the set"), which
  removes the hard tenth from the measure behind "52% to 81%" and departs from Ch 8:116 ("where
  labellers disagree, success has not been defined yet"). Fix: "we settled the rule with the policy
  owner, relabelled them, and logged why".
  - _Reviewer: demos._

- [nit] src/content/interview-loops/10-fde-decomposition-and-customer-sim.mdx:317,325 — the practice
  asks each sub-problem for "the cost of a wrong answer", and *Bed-status updates* gives none; and the
  decomposition marks pharmacy reconciliation "model, no", while the "Not yet" answer offers "The model
  can flag mismatches". Fix: add "cost of error, low: a bed shows free late" and mark pharmacy "model,
  possibly later (flagging mismatches for the pharmacist)".
  - _Reviewer: demos._
